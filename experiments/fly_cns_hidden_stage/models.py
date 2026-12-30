"""Frozen geometric and molecular forecasts. No file or target access here."""
from dataclasses import dataclass
from itertools import combinations

import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist

FORECAST_H = 16.50
SEEDS = (301226, 301227, 301228)
N = 1000
K = 12
BASE = ("M0", "M0_medoid", "M1", "M2", "M5")
RNA = ("M2_depth", "M3", "M4", "M3_shuffle", "M4_shuffle", "M4_null_neighbors")


@dataclass
class Sample:
    age: float
    xyz: np.ndarray
    counts: np.ndarray | None = None


def match(x, y):
    """Minimum sum of Euclidean costs, given pose. No lineage interpretation."""
    cost = cdist(x, y)
    i, j = linear_sum_assignment(cost)
    return y[j], float(cost[i, j].mean())


def neighbors(x):
    d = cdist(x, x)
    np.fill_diagonal(d, np.inf)
    return d.argsort(axis=1, kind="stable")[:, :K]


def local_features(s, nn):
    x = s.xyz
    offset = x[nn] - x[:, None, :]
    length = np.linalg.norm(offset, axis=2)
    return np.column_stack((np.full(len(x), s.age), x, x*x, x[:, 0]*x[:, 1],
                            x[:, 0]*x[:, 2], x[:, 1]*x[:, 2],
                            offset.mean(1), offset.std(1), length.mean(1), length[:, -1]))


def molecule_features(samples):
    # Only sampled early CNS bins. All specimens contribute the same number.
    c = np.vstack([s.counts for s in samples]).astype(float)
    umi = c.sum(1)
    depth = np.column_stack((np.log1p(umi), np.log1p((c > 0).sum(1))))
    x = np.log1p(1e4*c/np.maximum(umi[:, None], 1))
    x -= x.mean(0)
    x = x[:, np.argsort(-x.var(0), kind="stable")[:128]]
    if np.linalg.matrix_rank(x) < 6:
        raise ValueError("Insufficient RNA rank for the frozen six-component design")
    _, _, vt = np.linalg.svd(x, full_matrices=False)
    return np.split(depth, len(samples)), np.split(x @ vt[:6].T, len(samples))


def trend(samples):
    """An age-only template. Correspondence to the latest reference is geometric."""
    ref = samples[-1].xyz
    lag = np.array([s.age - samples[-1].age for s in samples[:-1]])
    aligned = np.stack([match(ref, s.xyz)[0] for s in samples[:-1]])
    w = np.exp(lag / 3.0)
    velocity = np.einsum("i,ijk->jk", w*lag, aligned-ref) / ((w*lag**2).sum()+1.0)
    return ref + (FORECAST_H - samples[-1].age)*velocity


def transitions(samples):
    # The same embryo occurs in many pairs. These are training proxies only.
    rows = []
    for i, j in combinations(range(len(samples)), 2):
        dt = samples[j].age - samples[i].age
        if 1.0 <= dt <= 5.0:
            x = samples[i].xyz
            y, _ = match(x, samples[j].xyz)
            rows.append((i, dt, (y-x)/dt))
    if not rows:
        raise ValueError("No admissible early pairs")
    return rows


def drift(samples, rows, features):
    """Equal pair weights. Minimize mean squared velocity error + .1 ||B||^2."""
    def design(i, dt):
        return np.column_stack((features[i], np.full(len(features[i]), dt)))
    x = np.vstack([design(i, dt) for i, dt, _ in rows])
    y = np.vstack([v for _, _, v in rows])
    future_dt = FORECAST_H - samples[-1].age
    new = design(-1, future_dt)
    mu, sd = x.mean(0), x.std(0)
    scale = np.where(sd < 1e-8, 1.0, sd)
    x = (x - mu)/scale
    z = (new - mu)/scale
    z[:, sd < 1e-8] = 0
    b = np.linalg.solve(x.T @ x + .1*len(x)*np.eye(x.shape[1]), x.T @ (y-y.mean(0)))
    return samples[-1].xyz + future_dt * (y.mean(0) + z @ b)


def spring(x, free, nn, dt, stiffness=.2):
    """Overdamped network, fixed source rest lengths and M2 driving velocity."""
    edges = np.column_stack((np.repeat(np.arange(len(x)), nn.shape[1]), nn.ravel()))
    i, j = np.unique(np.sort(edges, axis=1), axis=0).T
    rest = np.linalg.norm(x[j]-x[i], axis=1)
    degree = np.bincount(np.r_[i, j], minlength=len(x))[:, None]
    v = (free-x)/dt
    p = x.copy()
    for _ in range(12):
        d = p[j]-p[i]
        length = np.linalg.norm(d, axis=1)
        force = (1-rest/np.maximum(length, 1e-12))[:, None]*d
        total = np.zeros_like(p)
        np.add.at(total, i, force)
        np.add.at(total, j, -force)
        p += (dt/12)*(v+stiffness*total/degree)
    return p


def forecasts(samples, seed):
    if len(samples) < 4 or not np.all(np.diff([s.age for s in samples]) > 0):
        raise ValueError("Need chronologically ordered early specimens")
    if samples[-1].age > 13.79:
        raise ValueError("Future specimen in training")
    a = samples[-3:]
    cost = np.zeros(3)
    for i, j in combinations(range(3), 2):
        cost[[i, j]] += match(a[i].xyz, a[j].xyz)[1]
    pred = {"M0": a[-1].xyz, "M0_medoid": a[int(cost.argmin())].xyz,
            "M1": trend(samples)}
    nn = [neighbors(s.xyz) for s in samples]
    geom = [local_features(s, n) for s, n in zip(samples, nn)]
    rows = transitions(samples)
    pred["M2"] = drift(samples, rows, geom)
    pred["M5"] = spring(a[-1].xyz, pred["M2"], nn[-1], FORECAST_H-a[-1].age)
    if all(s.counts is None for s in samples):
        return pred
    if any(s.counts is None for s in samples):
        raise ValueError("Partial molecular panel. Use the explicit geometry branch")
    depth, pcs = molecule_features(samples)
    def add(*blocks):
        return [np.column_stack(parts) for parts in zip(*blocks)]
    def context(values):
        return [v[n].mean(1) for v, n in zip(values, nn)]
    rng = np.random.default_rng(seed + 800)
    perm = [rng.permutation(v, axis=0) for v in pcs]
    local_null = [rng.permutation(v, axis=0) for v in context(pcs)]
    # Depth-only control and nested RNA comparisons share capture covariates.
    ctrl = add(geom, depth, context(depth))
    for key, blocks in {
        "M2_depth": ctrl, "M3": add(ctrl, pcs), "M4": add(ctrl, pcs, context(pcs)),
        "M3_shuffle": add(ctrl, perm), "M4_shuffle": add(ctrl, perm, context(perm)),
        "M4_null_neighbors": add(ctrl, pcs, local_null),
    }.items():
        pred[key] = drift(samples, rows, blocks)
    return pred
