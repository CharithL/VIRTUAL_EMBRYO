"""R08: forecast Vineland socialization at 13 from 3, 5, 9 (primary) and at 9 from 2, 3, 5."""
import csv
import sys
from collections import Counter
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


def contrast(err, cand, comps, seed, n=10000):
    rng = np.random.Generator(np.random.PCG64(seed))
    k = len(err[cand])
    out = {"units": k, "mae": {r: float(err[r].mean()) for r in ALL}}
    idx = [rng.integers(0, k, k) for _ in range(n)]
    for c in comps:
        d = [err[cand][i].mean() - err[c][i].mean() for i in idx]
        lo, hi = np.percentile(d, [2.5, 97.5])
        out[cand + "_minus_" + c] = {"diff": out["mae"][cand] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
    return out


rows = list(csv.DictReader(CSV.open()))
kids, group, dup = {}, {}, Counter()
for r in rows:
    if r["vsae"] in ("", "NA"):
        continue
    age = float(r["age2"]) + 2
    dup[(r["childid"], age)] += 1
    kids.setdefault(r["childid"], {})[age] = float(r["vsae"])
    group[r["childid"]] = r["sicdegp"]
bad = {c for (c, a), k in dup.items() if k > 1}
out = {"source": {"url": "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/HLMdiag/autism.csv",
                  "sha256": sha(CSV), "rows": len(rows), "children_with_duplicate_ages": len(bad)}}
lines = []
for name, ages, to, seed in (("primary_3_5_9_to_13", (3.0, 5.0, 9.0), 13.0, 20261227),
                             ("secondary_2_3_5_to_9", (2.0, 3.0, 5.0), 9.0, 20261228)):
    ids = sorted(c for c in kids if c not in bad and all(a in kids[c] for a in ages + (to,)))
    err = {r: [] for r in ALL}
    for c in ids:
        p = predict(list(ages), [kids[c][a] for a in ages], to)
        for r in ALL:
            err[r].append(abs(p[r] - kids[c][to]))
        lines.append((name, c, group[c], kids[c][to], *[p[r] for r in ALL]))
    err = {r: np.asarray(v) for r, v in err.items()}
    res = contrast(err, "M2", ("M0", "M1"), seed)
    res.update({k: v for k, v in contrast(err, "M7", ("M0", "M1"), seed).items() if k.startswith("M7")})
    res.update({k: v for k, v in contrast(err, "M6", ("M0", "M1"), seed).items() if k.startswith("M6")})
    res["pass_M2"] = bool(len(ids) >= 12 and res["M2_minus_M0"]["hi"] < 0 and res["M2_minus_M1"]["hi"] < 0)
    for g in sorted(set(group[c] for c in ids)):
        i = [j for j, c in enumerate(ids) if group[c] == g]
        res["group_" + g] = {"n": len(i), **{r: float(err[r][i].mean()) for r in ALL}}
    out[name] = res
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as fh:
    fh.write("window,child,language_group,actual," + ",".join(ALL) + "\n")
    for x in lines:
        fh.write("%s,%s,%s,%g," % x[:4] + ",".join("%.4f" % v for v in x[4:]) + "\n")
for k, v in out.items():
    print(k)
    for kk, vv in v.items():
        print("   ", kk, vv)
