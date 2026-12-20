"""R06: rolling forecasts of chick weight with M0, M1, M2 and the adaptive M6."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import forecast, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
CSV = Path(sys.argv[1])
ALL = ("M0", "M1", "M2", "M6")


def m6(t, y, to):
    r1 = (y[1] - y[0]) / (t[1] - t[0])
    r2 = (y[2] - y[1]) / (t[2] - t[1])
    if r1 * r2 > 0:
        return forecast(t, y, to, "M2" if abs(r2) < abs(r1) else "M1")
    return forecast(t, y, to, "M0")


def boot(err, units, seed, cand, comps, n=10000):
    rng = np.random.Generator(np.random.PCG64(seed))
    k = len(units)
    out = {"units": k, "mae": {r: float(err[r].mean()) for r in ALL}}
    for c in comps:
        d = []
        for _ in range(n):
            i = rng.integers(0, k, k)
            d.append(err[cand][i].mean() - err[c][i].mean())
        lo, hi = np.percentile(d, [2.5, 97.5])
        out[cand + "_minus_" + c] = {"diff": out["mae"][cand] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
    return out


rows = list(csv.DictReader(CSV.open()))
chicks = {}
for r in rows:
    chicks.setdefault(r["Chick"], []).append((float(r["Time"]) * 24, float(r["weight"]), r["Diet"]))
per, diet, lines = {r: [] for r in ALL}, [], []
names = []
for c in sorted(chicks, key=lambda x: int(x)):
    s = sorted(chicks[c])
    if len(s) < 4:
        continue
    e = {r: [] for r in ALL}
    for k in range(len(s) - 3):
        t = [p[0] for p in s[k:k + 3]]
        y = [p[1] for p in s[k:k + 3]]
        to, yo = s[k + 3][0], s[k + 3][1]
        pr = {r: forecast(t, y, to, r) for r in ("M0", "M1", "M2")}
        pr["M6"] = m6(t, y, to)
        for r in ALL:
            e[r].append(abs(pr[r] - yo))
        lines.append((c, s[0][2], to / 24, yo, *[pr[r] for r in ALL]))
    names.append(c)
    diet.append(s[0][2])
    for r in ALL:
        per[r].append(np.mean(e[r]))
err = {r: np.asarray(v) for r, v in per.items()}
out = {"source": {"url": "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/ChickWeight.csv",
                  "sha256": sha(CSV), "rows": len(rows), "chicks_scored": len(names)},
       "primary_M6": boot(err, names, 20261225, "M6", ("M0", "M1", "M2")),
       "secondary_M2": boot(err, names, 20261225, "M2", ("M0", "M1"))}
p = out["primary_M6"]
p["pass"] = bool(p["units"] >= 12 and p["M6_minus_M0"]["hi"] < 0 and p["M6_minus_M1"]["hi"] < 0)
for d in sorted(set(diet)):
    idx = [i for i, x in enumerate(diet) if x == d]
    out["diet_" + d] = {"n": len(idx), **{r: float(err[r][idx].mean()) for r in ALL}}
L = np.array([[x[2], x[3], *x[4:]] for x in lines], float)
for b, (lo, hi) in {"day<=8": (0, 8), "day10-14": (9, 14), "day16-21": (15, 21)}.items():
    s_ = (L[:, 0] > lo) & (L[:, 0] <= hi)
    out["band_" + b] = {"windows": int(s_.sum()), **{r: float(np.mean(np.abs(L[s_, 2 + i] - L[s_, 1]))) for i, r in enumerate(ALL)}}
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "windows.csv").open("x") as fh:
    fh.write("chick,diet,target_day,actual_g,M0,M1,M2,M6\n")
    for x in lines:
        fh.write("%s,%s,%g,%g,%.3f,%.3f,%.3f,%.3f\n" % x)
for k, v in out.items():
    print(k, v if k == "source" else {kk: (round(vv, 3) if isinstance(vv, float) else
                                          ({a: round(b, 3) for a, b in vv.items()} if isinstance(vv, dict) else vv))
                                      for kk, vv in v.items()})
