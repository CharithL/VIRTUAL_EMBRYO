"""R05: rolling three-point forecasts of child height; run once after the code lock is verified."""
import sys
from pathlib import Path

import numpy as np
import pyreadr

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
RDA = Path(sys.argv[1])


def fc(t, y, to, rule):
    t, y = np.asarray(t, float), np.asarray(y, float)
    if rule == "M0":
        return max(0.0, float(y[-1]))
    t0 = t[0]
    x = (t - t0) if rule == "M1" else 1 - 2.0 ** (-(t - t0))
    xo = (to - t0) if rule == "M1" else 1 - 2.0 ** (-(to - t0))
    X = np.column_stack([np.ones_like(x), x])
    a, b = np.linalg.lstsq(X, y, rcond=None)[0]
    return max(0.0, float(a + b * xo))


r = pyreadr.read_r(str(RDA))
age = np.asarray(r["age"]).ravel() if "age" in r else None
if age is None:
    raise ValueError("components: " + ",".join(r.keys()))
kids = {}
for key, sex in (("hgtm", "boy"), ("hgtf", "girl")):
    m = np.asarray(r[key], float)
    if m.shape[0] != len(age):
        m = m.T
    if not np.isfinite(m).all():
        raise ValueError("non-finite height in " + key)
    for j in range(m.shape[1]):
        kids["%s%02d" % (sex, j + 1)] = m[:, j]
rows, per_kid = [], {r_: [] for r_ in RULES}
names = sorted(kids)
bands = {"<=3": [], "3.5-8": [], "8.5-13": [], "13.5-18": []}
for n in names:
    y = kids[n]
    e = {r_: [] for r_ in RULES}
    for k in range(2, len(age) - 1):
        t_in, y_in, to = age[k - 2:k + 1], y[k - 2:k + 1], age[k + 1]
        p = {r_: fc(t_in, y_in, to, r_) for r_ in RULES}
        for r_ in RULES:
            e[r_].append(abs(p[r_] - y[k + 1]))
        rows.append((n, float(to), float(y[k + 1]), p["M0"], p["M1"], p["M2"]))
    for r_ in RULES:
        per_kid[r_].append(float(np.mean(e[r_])))
err = {r_: np.asarray(v) for r_, v in per_kid.items()}
out = {"source": {"url": "https://raw.githubusercontent.com/cran/fda/master/data/growth.rda",
                  "sha256": sha(RDA), "ages": age.tolist(), "children": len(names)},
       "primary": paired_boot(err, names, 20261224)}
for sex in ("boy", "girl"):
    idx = [i for i, n in enumerate(names) if n.startswith(sex)]
    out["mae_" + sex] = {"n": len(idx), **{r_: float(err[r_][idx].mean()) for r_ in RULES}}
R = np.array([[row[1], row[2], row[3], row[4], row[5]] for row in rows])
for b, (lo, hi) in {"<=3": (0, 3), "3.5-8": (3.25, 8), "8.5-13": (8.25, 13), "13.5-18": (13.25, 18)}.items():
    s = (R[:, 0] > lo) & (R[:, 0] <= hi)
    out["band_" + b] = {"windows": int(s.sum()), **{r_: float(np.mean(np.abs(R[s, 2 + i] - R[s, 1]))) for i, r_ in enumerate(RULES)}}
(HERE / "results").mkdir(exist_ok=True)
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "windows.csv").open("x") as fh:
    fh.write("child,target_age,actual_cm,M0,M1,M2\n")
    for row in rows:
        fh.write("%s,%.2f,%.2f,%.3f,%.3f,%.3f\n" % row)
p = out["primary"]
print("PRIMARY", p["units"], {k: round(v, 3) for k, v in p["mae"].items()},
      "M2-M0", [round(p["M2_minus_M0"][k], 3) for k in ("diff", "lo", "hi")],
      "M2-M1", [round(p["M2_minus_M1"][k], 3) for k in ("diff", "lo", "hi")], "PASS" if p["pass"] else "no pass")
for k, v in out.items():
    if k.startswith(("mae_", "band_")):
        print(k, {kk: (round(vv, 3) if isinstance(vv, float) else vv) for kk, vv in v.items()})
