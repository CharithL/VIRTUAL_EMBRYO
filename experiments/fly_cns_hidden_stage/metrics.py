"""Evaluation only. Target poses and measurements never enter a forecast."""
import numpy as np
from scipy.stats import binomtest

from models import match


def rigid_cost(pred, truth):
    # Body axes already canonical. Alternate assignment and proper rotation.
    # Approximate pose optimum. Exact assignment at each fixed pose.
    x = pred - pred.mean(0)
    y = truth - truth.mean(0)
    best = np.inf
    for i in range(7):
        paired, cost = match(x, y)
        best = min(cost, best)
        if i == 6:
            break
        u, _, vt = np.linalg.svd(x.T @ paired)
        u[:, -1] *= np.sign(np.linalg.det(u @ vt))
        rot = u @ vt
        if np.linalg.norm(rot - np.eye(3)) < 1e-8:
            break
        x = x @ rot
    return float(best)


def measures(pred, truth):
    width = lambda a: np.percentile(a, 95, axis=0) - np.percentile(a, 5, axis=0)
    size = np.abs(width(pred)-width(truth))
    return {"rigid_um": rigid_cost(pred, truth),
            "body_um": match(pred, truth)[1],
            "centroid_um": float(np.linalg.norm(pred.mean(0)-truth.mean(0))),
            **{axis+"_extent_um": float(v) for axis, v in zip(("AP", "DV", "LR"), size)}}


PAIRS = [
    ("M2", "M1"), ("M2", "M0"), ("M2", "M0_medoid"), ("M1", "M0"),
    ("M3", "M2"), ("M3", "M2_depth"), ("M3", "M3_shuffle"),
    ("M4", "M3"), ("M4", "M4_null_neighbors"), ("M4", "M4_shuffle"),
    ("M5", "M2"), ("M5", "M0"), ("M5", "M1"),
]


def paired(a, b):
    """Each value represents a target embryo. Negative delta favors a."""
    d = a - b
    n = len(d)
    draws = np.random.default_rng(11873).integers(0, n, (10000, n))
    delta = d[draws].mean(1)
    lo, hi = np.quantile(delta, [.025, .975])
    wins, losses = int((d < -1e-9).sum()), int((d > 1e-9).sum())
    p = binomtest(wins, wins + losses).pvalue if wins + losses else 1.
    reduction = float(100*(1-a.mean()/b.mean())) if b.mean() > 1e-12 else None
    return {"delta_um": float(d.mean()), "paired_median_delta_um": float(np.median(d)),
            "reduction_pct": reduction, "wins": wins, "losses": losses,
            "ties": n-wins-losses, "bootstrap95_um": [float(lo), float(hi)],
            "paired_sign_p": float(p),
            "loo_delta_um": [float(np.delete(d, i).mean()) for i in range(n)]}


def summary(rows):
    ids = sorted({r["id"] for r in rows})
    methods = sorted({r["method"] for r in rows})
    seeds = sorted({r["seed"] for r in rows})
    lookup = {(r["id"], r["method"], r["seed"]): r["rigid_um"] for r in rows}
    if len(rows) != len(lookup) or len(rows) != len(ids)*len(methods)*len(seeds):
        raise ValueError("Incomplete or repeated target scores")
    scores = {m: np.array([[lookup[t, m, s] for s in seeds] for t in ids]) for m in methods}
    per_target = {m: z.mean(1) for m, z in scores.items()}
    stats = {m: {"mean_um": float(z.mean()), "median_um": float(np.median(z)),
                 "target_means_um": z.tolist()} for m, z in per_target.items()}
    contrasts = {}
    for a, b in PAIRS:
        if a in methods and b in methods:
            item = paired(per_target[a], per_target[b])
            item["seed_deltas_um"] = (scores[a]-scores[b]).mean(0).tolist()
            contrasts[a+" vs "+b] = item
    # Conservative correction across the entire fixed family, including unavailable models.
    running = 0.
    for i, item in enumerate(sorted(contrasts.values(), key=lambda v: v["paired_sign_p"])):
        running = max(running, min(1., (len(PAIRS)-i)*item["paired_sign_p"]))
        item["holm_p"] = running
    return {"target_order": ids, "seed_order": seeds, "scores": stats,
            "contrasts": contrasts, "unit": "held-out embryo, conditional on this training panel"}
