"""R09: forecast grade-11 vocabulary from grades 8-10."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
CSV = Path(sys.argv[1])
ALL = ("M0", "M1", "M2", "M6", "M7")


def fit(t, y, to, rule):
    t, y = np.asarray(t, float), np.asarray(y, float)
    if rule == "M0":
        return float(y[-1])
    f = (lambda s: s) if rule == "M1" else (lambda s: 1 - 2.0 ** (-s))
    x = f(t - t[0])
    a, b = np.linalg.lstsq(np.column_stack([np.ones_like(x), x]), y, rcond=None)[0]
    return float(a + b * f(to - t[0]))


rows = list(csv.DictReader(CSV.open()))
err, lines = {r: [] for r in ALL}, []
for i, r in enumerate(rows):
    try:
        y = [float(r["grade%d" % g]) for g in (8, 9, 10, 11)]
    except (ValueError, KeyError):
        continue
    p = {m: fit([8, 9, 10], y[:3], 11, m) for m in ("M0", "M1", "M2")}
    r1, r2 = y[1] - y[0], y[2] - y[1]
    p["M6"] = p["M2"] if r1 * r2 > 0 and abs(r2) < abs(r1) else p["M1"] if r1 * r2 > 0 else p["M0"]
    p["M7"] = (p["M0"] + p["M1"] + p["M2"]) / 3
    for m in ALL:
        err[m].append(abs(p[m] - y[3]))
    lines.append((r.get("rownames", str(i + 1)), y[3], *[p[m] for m in ALL]))
err = {m: np.asarray(v) for m, v in err.items()}
k = len(lines)
rng = np.random.Generator(np.random.PCG64(20261229))
idx = [rng.integers(0, k, k) for _ in range(10000)]
out = {"source": {"url": "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/heplots/VocabGrowth.csv",
                  "sha256": sha(CSV), "pupils": k},
       "mae": {m: float(err[m].mean()) for m in ALL}}
for cand, comps in (("M2", ("M0", "M1")), ("M6", ("M0", "M1")), ("M7", ("M0", "M1"))):
    for c in comps:
        d = [err[cand][i].mean() - err[c][i].mean() for i in idx]
        lo, hi = np.percentile(d, [2.5, 97.5])
        out[cand + "_minus_" + c] = {"diff": out["mae"][cand] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
out["pass"] = bool(k >= 12 and out["M2_minus_M0"]["hi"] < 0 and out["M2_minus_M1"]["hi"] < 0)
out["mean_increments"] = {"g8_9": float(np.mean([x for x in (np.nan,)])) if False else None}
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as fh:
    fh.write("pupil,actual_grade11," + ",".join(ALL) + "\n")
    for x in lines:
        fh.write("%s,%g," % x[:2] + ",".join("%.4f" % v for v in x[2:]) + "\n")
for kk, v in out.items():
    print(kk, v)
