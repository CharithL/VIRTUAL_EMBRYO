"""Score R14 after the lock at 32ca8f1 was read back from GitHub."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import load, save, verify_remote  # noqa: E402
import source  # noqa: E402

HERE = Path(__file__).resolve().parent
LOCK = "32ca8f1f5f36b08d707d0bcdf726c9be2206b801"
P = "experiments/claude_duet_loop/r14_infant_length/"
verify_remote(LOCK, [P + x for x in ["PROTOCOL.md", "source.py", "forecast.py", "lock/early.json",
                                      "lock/predictions.json", "lock/source.json", "lock/SHA256SUMS"]])
early = load(HERE / "lock" / "early.json")
pred = load(HERE / "lock" / "predictions.json")["windows"]
b, h = source.fetch()
if h != load(HERE / "lock" / "source.json")["sha256"]:
    raise SystemExit("hash changed")
vis = source.pick(source.frame(b))
ALL = ("M0", "M1", "M2", "M2q", "M9")
rows = []
for name, w in early["windows"].items():
    a = w["nominal_months"]
    for c, u in w["units"].items():
        if [vis[c][m][1] for m in a[:3]] != u["y"] or vis[c][a[3]][0] != u["t_target"]:
            raise SystemExit("input mismatch")
        rows.append({"window": name, "child": c, "sex": u["sex"], "actual": vis[c][a[3]][1], **pred[name][c]})


def boot(sel, cand, comps, seed=20261220, n=10000):
    err = {m: np.array([abs(r[m] - r["actual"]) for r in sel]) for m in ALL}
    k = len(sel)
    rng = np.random.Generator(np.random.PCG64(seed))
    idx = [rng.integers(0, k, k) for _ in range(n)]
    out = {"units": k, "mae": {m: float(err[m].mean()) for m in ALL}}
    for c in comps:
        d = np.array([err[cand][i].mean() - err[c][i].mean() for i in idx])
        lo, hi = np.percentile(d, [2.5, 97.5])
        out[cand + "_minus_" + c] = {"diff": out["mae"][cand] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
    out["pass"] = bool(k >= 12 and all(out[cand + "_minus_" + c]["hi"] < 0 for c in comps))
    return out


pr = [r for r in rows if r["window"] == "primary"]
se = [r for r in rows if r["window"] == "secondary"]
res = {"lock_commit": LOCK, "primary_M2": boot(pr, "M2", ("M0", "M1")),
       "primary_M9": boot(pr, "M9", ("M0", "M1")), "primary_M2q": boot(pr, "M2q", ("M0", "M1")),
       "secondary_window_M2": boot(se, "M2", ("M0", "M1")), "secondary_window_M9": boot(se, "M9", ("M0", "M1")),
       "by_sex_primary_mae": {s: {m: float(np.mean([abs(r[m] - r["actual"]) for r in pr if r["sex"] == s])) for m in ALL}
                              for s in sorted({r["sex"] for r in pr})}}
res["primary_pass"] = res["primary_M2"]["pass"]
save(HERE / "results" / "scores.json", res)
with (HERE / "results" / "observations.csv").open("x", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
    wr.writeheader()
    wr.writerows(rows)
for k, v in res.items():
    if isinstance(v, dict) and "mae" in v:
        print(k, v["units"], {m: round(x, 3) for m, x in v["mae"].items()},
              {kk: [round(vv[x], 3) for x in ("diff", "lo", "hi")] for kk, vv in v.items() if "_minus_" in kk}, "pass", v["pass"])
print(res["by_sex_primary_mae"])
