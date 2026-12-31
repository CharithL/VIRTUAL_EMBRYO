"""Exploratory checks made AFTER the scores were known. They change no forecast, score or registered decision.

  python post_hoc.py PRIVATE_DIR OUT.json

1 sizes      5th-95th percentile extents of every forecast and every hidden embryo
2 rotation   does a wider rotation search change the ranking of the main forecasts?
3 reference  how close another embryo of the hidden stage, or a leave-one-out average of the hidden stage, comes.
             Both use the outcome. They are yardsticks, never competitors.
4 rms        the squared-distance score of the earlier analysis, for the same forecasts
"""
import csv, json, sys, time
from itertools import product
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
EXP = HERE.parents[2]
sys.path[:0] = [str(EXP), str(HERE.parent / "audit" / "archive")]
import metrics, models, run
import cns_same_age_check as old

PRIVATE, OUT = Path(sys.argv[1]), Path(sys.argv[2])
SPEC = run.panel("target")
MAIN = ("M0", "M0_medoid", "M1", "M2", "M5", "M2_depth", "M3", "M3_shuffle", "M4", "M4_shuffle", "M4_null_neighbors")
EXTRA = ("C_linear", "C_position", "C_still")


def forecast(m, s):
    return np.load(PRIVATE / ("controls" if m in EXTRA else "pred") / f"{m}_{s}.npy", allow_pickle=False)


def width(a):
    return np.percentile(a, 95, axis=0) - np.percentile(a, 5, axis=0)


def turn(axis, deg):
    a, (i, j) = np.deg2rad(deg), [(1, 2), (0, 2), (0, 1)][axis]
    r = np.eye(3)
    r[i, i] = r[j, j] = np.cos(a)
    r[i, j], r[j, i] = np.sin(a), -np.sin(a)
    return r


def align(x, y, updates=6):
    """The registered alternation. Returns the lowest mean cost and the partner of every x, turned back into x's frame."""
    x, y = x - x.mean(0), y - y.mean(0)
    best, keep, k, total = np.inf, None, x, np.eye(3)
    for i in range(updates + 1):
        q, c = models.match(k, y)
        if c < best:
            best, keep = c, q @ total.T
        if i == updates:
            break
        u, _, vt = np.linalg.svd(k.T @ q)
        u[:, -1] *= np.sign(np.linalg.det(u @ vt))
        if np.linalg.norm(u @ vt - np.eye(3)) < 1e-8:
            break
        k, total = k @ (u @ vt), total @ (u @ vt)
    return best, keep


def average(clouds, start, rounds=4):
    """Average shape by repeated one-to-one matching."""
    q = clouds[start] - clouds[start].mean(0)
    for r in range(rounds):
        q = np.mean([align(q, c, 6 if r == 0 else 2)[1] for c in clouds], axis=0)
        q -= q.mean(0)
    return q


def main():
    stores, _ = run.read_panel(PRIVATE / "target", SPEC, False)
    names = [n for n, _ in SPEC]
    truth = {(n, s): run.sample(stores, n, None, s).xyz for n in names for s in models.SEEDS}
    out = {"note": "Exploratory, after unblinding", "targets": names}
    target = np.array([[width(truth[n, s]) for s in models.SEEDS] for n in names]).mean(1)
    out["sizes_um"] = {"hidden_embryos": {n: w.round(1).tolist() for n, w in zip(names, target)}, "hidden_mean": target.mean(0).tolist(),
                       "hidden_range": [target.min(0).tolist(), target.max(0).tolist()],
                       "forecasts": {m: np.mean([width(forecast(m, s)) for s in models.SEEDS], axis=0).tolist() for m in MAIN + EXTRA}}
    print("sizes done", flush=True)

    # 2. identity, 12 tilts of 20 and 40 degrees, 3 half turns
    starts = [np.eye(3)] + [turn(a, d) for a, d in product(range(3), (-40, -20, 20, 40))] + [turn(a, 180) for a in range(3)]
    s, table = models.SEEDS[0], {}
    for m in ("M0", "M1", "M2", "C_linear"):
        x = forecast(m, s)
        x = x - x.mean(0)
        rows = [[align(x @ r, truth[n, s])[0] for r in starts] for n in names]
        table[m] = {"registered_um": [r[0] for r in rows], "best_of_16_um": [min(r) for r in rows]}
    out["rotation"] = {"seed": s, **table, "means_um": {m: [float(np.mean(v["registered_um"])), float(np.mean(v["best_of_16_um"]))] for m, v in table.items()}}
    print("rotation done", flush=True)

    # 3. yardsticks that use the outcome
    pair, mean_shape, floor = {}, {}, {}
    for s in models.SEEDS:
        for i, a in enumerate(names):
            for b in names[i + 1:]:
                pair[a, b, s] = metrics.rigid_cost(truth[a, s], truth[b, s])
        for n in names:
            rest = [truth[k, s] for k in names if k != n]
            cost = [np.mean([pair[tuple(sorted((k, l), key=names.index)) + (s,)] for l in names if l not in (n, k)]) for k in names if k != n]
            mean_shape[n, s] = metrics.rigid_cost(average(rest, int(np.argmin(cost))), truth[n, s])
            x, order, _ = stores[n]
            rng = np.random.default_rng([99, names.index(n), s])
            p = rng.permutation(len(x))
            floor[n, s] = metrics.rigid_cost(x[p[:run.N]], x[p[run.N:2 * run.N]])
    other = {n: float(np.mean([v for (a, b, _), v in pair.items() if n in (a, b)])) for n in names}
    out["reference_um"] = {"another_embryo_of_the_hidden_stage": other, "leave_one_out_average_shape": {n: float(np.mean([mean_shape[n, s] for s in models.SEEDS])) for n in names},
                           "two_samples_of_the_same_embryo": {n: float(np.mean([floor[n, s] for s in models.SEEDS])) for n in names}}
    out["reference_mean_um"] = {k: float(np.mean(list(v.values()))) for k, v in out["reference_um"].items()}
    print("reference done", flush=True)

    # 4. earlier squared-distance score, no mirror, body frame start
    out["rms_um"] = {m: [float(np.mean([old.w2_rigid(forecast(m, s), truth[n, s], np.eye(3), truth[n, s].mean(0) - forecast(m, s).mean(0))[0] for s in models.SEEDS])) for n in names]
                     for m in ("M0", "M0_medoid", "M1", "M2")}
    OUT.write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    t = time.time()
    main()
    print(round(time.time() - t), "s")
