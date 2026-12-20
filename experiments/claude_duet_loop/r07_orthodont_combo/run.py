"""R07: forecast age-14 distance from ages 8-12 with M0, M1, M2, M6 and the combination M7."""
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


def predict(t, y, to):
    p = {r: max(0.0, fit(t, y, to, r)) for r in ("M0", "M1", "M2")}
    r1, r2 = (y[1] - y[0]) / (t[1] - t[0]), (y[2] - y[1]) / (t[2] - t[1])
    p["M6"] = p["M2"] if r1 * r2 > 0 and abs(r2) < abs(r1) else p["M1"] if r1 * r2 > 0 else p["M0"]
    p["M7"] = (p["M0"] + p["M1"] + p["M2"]) / 3
    return p


rows = list(csv.DictReader(CSV.open()))
kids = {}
for r in rows:
    kids.setdefault(r["Subject"], {"sex": r["Sex"], "y": {}})["y"][float(r["age"])] = float(r["distance"])
names = sorted(k for k in kids if all(a in kids[k]["y"] for a in (8.0, 10.0, 12.0, 14.0)))
err, lines = {r: [] for r in ALL}, []
for n in names:
    y = [kids[n]["y"][a] for a in (8.0, 10.0, 12.0)]
    p = predict([8, 10, 12], y, 14)
    for r in ALL:
        err[r].append(abs(p[r] - kids[n]["y"][14.0]))
    lines.append((n, kids[n]["sex"], kids[n]["y"][14.0], *[p[r] for r in ALL]))
err = {r: np.asarray(v) for r, v in err.items()}
rng = np.random.Generator(np.random.PCG64(20261226))
idx = [rng.integers(0, len(names), len(names)) for _ in range(10000)]
out = {"source": {"url": "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/nlme/Orthodont.csv",
                  "sha256": sha(CSV), "children": len(names)},
       "mae": {r: float(err[r].mean()) for r in ALL}}
for c in ("M0", "M1", "M2", "M6"):
    d = [err["M7"][i].mean() - err[c][i].mean() for i in idx]
    lo, hi = np.percentile(d, [2.5, 97.5])
    out["M7_minus_" + c] = {"diff": out["mae"]["M7"] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
for c in ("M0", "M1"):
    d = [err["M2"][i].mean() - err[c][i].mean() for i in idx]
    lo, hi = np.percentile(d, [2.5, 97.5])
    out["M2_minus_" + c] = {"diff": out["mae"]["M2"] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
out["pass"] = bool(len(names) >= 12 and out["M7_minus_M0"]["hi"] < 0 and out["M7_minus_M1"]["hi"] < 0)
for s in sorted(set(kids[n]["sex"] for n in names)):
    i = [j for j, n in enumerate(names) if kids[n]["sex"] == s]
    out["mae_" + s] = {"n": len(i), **{r: float(err[r][i].mean()) for r in ALL}}
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as fh:
    fh.write("subject,sex,actual_age14_mm," + ",".join(ALL) + "\n")
    for x in lines:
        fh.write("%s,%s,%g," % x[:3] + ",".join("%.4f" % v for v in x[3:]) + "\n")
for k, v in out.items():
    print(k, v)
