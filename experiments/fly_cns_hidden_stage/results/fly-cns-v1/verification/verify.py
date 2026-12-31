"""Independent recomputation from the text of PROTOCOL.md. Does not import run.py, models.py or metrics.py.

  python verify.py PRIVATE_DIR OUT.json
Compares its own forecasts with the locked arrays and its own scores with scores.csv.
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

P, OUT = Path(sys.argv[1]), Path(sys.argv[2])
SPLIT = {r["id"]: r for r in csv.DictReader(open(Path(__file__).resolve().parents[3] / "split.csv"))}
EARLY = [(i, float(r["age_h"])) for i, r in SPLIT.items() if r["role"] in ("early", "anchor")]
LATE = [i for i, r in SPLIT.items() if r["role"] == "target"]
SEEDS, HOUR = (301226, 301227, 301228), 16.5


def draw(folder, name, seed):
    z = np.load(P / folder / f"{name}.npz")
    rank = sorted(range(len(z["bin_id"])), key=lambda k: str(z["bin_id"][k]))
    g = np.random.default_rng(int.from_bytes(hashlib.sha256(f"{name}|{seed}".encode()).digest()[:8], "little"))
    pick = [rank[k] for k in g.choice(len(rank), size=1000, replace=False)]
    return z["xyz"][pick], (z["counts"][pick].astype(float) if "counts" in z.files else None)


def assign(x, y):
    c = np.sqrt(((x[:, None] - y[None]) ** 2).sum(2))
    i, j = linear_sum_assignment(c)
    return y[j], c[i, j].mean()


def near(x):
    d, i = cKDTree(x).query(x, 13)
    keep = i != np.arange(len(x))[:, None]
    keep[keep.all(1), -1] = False
    return i[keep].reshape(len(x), 12)


def geometry(age, x, nb):
    o = x[nb] - x[:, None]
    r = np.sqrt((o ** 2).sum(2))
    cols = [np.full(len(x), age), *x.T, *(x ** 2).T, x[:, 0] * x[:, 1], x[:, 0] * x[:, 2], x[:, 1] * x[:, 2],
            *o.mean(1).T, *o.std(1).T, r.mean(1), r.max(1)]
    return np.column_stack(cols)


def ridge(blocks, pairs, x_last, dt):
    """Mean squared vector error + 0.1 |B|^2, standardized inputs, free intercept. Solved as augmented least squares."""
    a = np.vstack([np.column_stack((blocks[i], np.full(1000, h))) for i, h, _ in pairs])
    b = np.vstack([v for _, _, v in pairs])
    new = np.column_stack((blocks[-1], np.full(1000, dt)))
    m, s = a.mean(0), a.std(0)
    live = s >= 1e-8
    a, new = (a[:, live] - m[live]) / s[live], (new[:, live] - m[live]) / s[live]
    c = np.linalg.lstsq(np.vstack((a, np.sqrt(.1 * len(a)) * np.eye(live.sum()))), np.vstack((b - b.mean(0), np.zeros((live.sum(), 3)))), rcond=None)[0]
    return x_last + dt * (b.mean(0) + new @ c)


def rigid(x, y):
    x, y, best = x - x.mean(0), y - y.mean(0), np.inf
    for k in range(7):
        q, c = assign(x, y)
        best = min(best, c)
        if k < 6:
            r = Rotation.align_vectors(q, x)[0]
            if r.magnitude() < 1e-9:
                break
            x = r.apply(x)
    return best


report = {"forecast_max_abs_difference_um": {}, "score_max_abs_difference_um": 0., "scores_checked": 0}
table = {(r["id"], r["method"], int(r["seed"])): float(r["rigid_um"]) for r in csv.DictReader(open(P / "scored" / "scores.csv"))}
for seed in SEEDS:
    data = [draw("train", n, seed) for n, _ in EARLY]
    xs, ages, dt = [d[0] for d in data], [a for _, a in EARLY], HOUR - EARLY[-1][1]
    mine = {"M0": xs[-1]}
    total = [sum(assign(xs[a], xs[b])[1] for b in (5, 6, 7) if b != a) for a in (5, 6, 7)]
    mine["M0_medoid"] = xs[5 + int(np.argmin(np.round(total, 9)))]
    lag = np.array(ages[:-1]) - ages[-1]
    w = np.exp(lag / 3)
    moved = [assign(xs[-1], x)[0] - xs[-1] for x in xs[:-1]]
    mine["M1"] = xs[-1] + dt * sum(wi * li * m for wi, li, m in zip(w, lag, moved)) / (sum(w * lag ** 2) + 1)
    nb = [near(x) for x in xs]
    geo = [geometry(a, x, n) for a, x, n in zip(ages, xs, nb)]
    pairs = [(i, ages[j] - ages[i], (assign(xs[i], xs[j])[0] - xs[i]) / (ages[j] - ages[i]))
             for i in range(8) for j in range(i + 1, 8) if 1 <= ages[j] - ages[i] <= 5]
    mine["M2"] = ridge(geo, pairs, xs[-1], dt)
    # M5: springs on the union of nearest-neighbour edges, rest length = early length, stiffness 0.2 per hour, 12 Euler steps
    link = sorted({tuple(sorted((i, int(j)))) for i in range(1000) for j in nb[-1][i]})
    i, j = np.array(link).T
    rest, deg = np.linalg.norm(xs[-1][j] - xs[-1][i], axis=1), np.bincount(np.r_[i, j], minlength=1000)
    p, v = xs[-1].copy(), (mine["M2"] - xs[-1]) / dt
    for _ in range(12):
        e = p[j] - p[i]
        n = np.linalg.norm(e, axis=1)
        f = ((n - rest) / n)[:, None] * e
        pull = np.stack([np.bincount(i, f[:, k], 1000) - np.bincount(j, f[:, k], 1000) for k in range(3)], 1)
        p = p + dt / 12 * (v + .2 * pull / deg[:, None])
    mine["M5"] = p
    # M3: depth and its local mean, then six principal components of the 128 most variable log-normalized genes
    c = np.vstack([d[1] for d in data])
    umi = c.sum(1)
    depth = np.split(np.column_stack((np.log(1 + umi), np.log(1 + (c > 0).sum(1)))), 8)
    e = np.log(1 + 1e4 * c / np.maximum(umi, 1)[:, None])
    e = e - e.mean(0)
    top = sorted(range(e.shape[1]), key=lambda k: -e[:, k].var())[:128]
    val, vec = np.linalg.eigh(e[:, top].T @ e[:, top])
    pc = np.split(e[:, top] @ vec[:, ::-1][:, :6], 8)
    base = [np.column_stack((g, q, q[n].mean(1))) for g, q, n in zip(geo, depth, nb)]
    mine["M2_depth"] = ridge(base, pairs, xs[-1], dt)
    mine["M3"] = ridge([np.column_stack((b, q)) for b, q in zip(base, pc)], pairs, xs[-1], dt)
    mine["M4"] = ridge([np.column_stack((b, q, q[n].mean(1))) for b, q, n in zip(base, pc, nb)], pairs, xs[-1], dt)
    for m, x in mine.items():
        d = float(np.abs(x - np.load(P / "pred" / f"{m}_{seed}.npy")).max())
        report["forecast_max_abs_difference_um"][m] = max(d, report["forecast_max_abs_difference_um"].get(m, 0.))
    for name in LATE:
        y = draw("target", name, seed)[0]
        for m in ("M0", "M0_medoid", "M1", "M2", "M3", "M4", "M5"):
            report["score_max_abs_difference_um"] = max(report["score_max_abs_difference_um"], abs(rigid(mine[m], y) - table[name, m, seed]))
            report["scores_checked"] += 1
    print(seed, report, flush=True)
OUT.write_text(json.dumps(report, indent=1) + "\n")
