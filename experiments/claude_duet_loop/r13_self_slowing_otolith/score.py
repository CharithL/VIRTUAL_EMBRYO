"""Score R13 after the lock at 941694e was read back from GitHub."""
import csv
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import load, save, verify_remote  # noqa: E402
import source  # noqa: E402

HERE = Path(__file__).resolve().parent
LOCK = "941694e209b2fec1efe47fa9bc69654d41880290"
P = "experiments/claude_duet_loop/r13_self_slowing_otolith/"
verify_remote(LOCK, [P + x for x in ["PROTOCOL.md", "source.py", "forecast.py", "lock/early.json",
                                      "lock/predictions.json", "lock/source.json", "lock/SHA256SUMS"]])
src = load(HERE / "lock" / "source.json")
early = load(HERE / "lock" / "early.json")
pred = load(HERE / "lock" / "predictions.json")["windows"]
b, h = source.fetch("adult_growth.csv")
if h != src["adult_growth.csv"]["sha256"]:
    raise SystemExit("hash changed")
s = source.series(b)
ALL = ("M0", "M1", "M2", "M9")
rows = []
for st, w in early["windows"].items():
    for f, y in w["units"].items():
        if [s[f][d] for d in w["inputs"]] != y:
            raise SystemExit("input mismatch")
        rows.append({"fish": f, "site": early["site"][f], "start": int(st), "target_day": w["target"],
                     "actual": s[f][w["target"]], **pred[st][f]})


def boot(sel, cand, comps, seed=20261220, n=10000):
    fish = sorted({r["fish"] for r in sel})
    err = {m: np.array([np.mean([abs(r[m] - r["actual"]) for r in sel if r["fish"] == u]) for u in fish]) for m in ALL}
    rng = np.random.Generator(np.random.PCG64(seed))
    out = {"units": len(fish), "mae": {m: float(err[m].mean()) for m in ALL}}
    idx = [rng.integers(0, len(fish), len(fish)) for _ in range(n)]
    for c in comps:
        d = np.array([err[cand][i].mean() - err[c][i].mean() for i in idx])
        lo, hi = np.percentile(d, [2.5, 97.5])
        out[cand + "_minus_" + c] = {"diff": out["mae"][cand] - out["mae"][c], "lo": float(lo), "hi": float(hi)}
    out["pass"] = bool(len(fish) >= 12 and all(out[cand + "_minus_" + c]["hi"] < 0 for c in comps))
    return out


prim = [r for r in rows if r["start"] == 60]
res = {"lock_commit": LOCK,
       "primary_M9": boot(prim, "M9", ("M0", "M1")),
       "secondary_M2_primary_window": boot(prim, "M2", ("M0", "M1")),
       "secondary_M9_all_windows": boot(rows, "M9", ("M0", "M1")),
       "by_site_primary_mae": {st: {m: float(np.mean([abs(r[m] - r["actual"]) for r in prim if r["site"] == st])) for m in ALL}
                               for st in sorted({r["site"] for r in prim})},
       "r_primary": {"median": float(np.median([r["r"] for r in prim])), "n_clipped_0": sum(r["r"] == 0 for r in prim),
                     "n_clipped_1": sum(r["r"] == 1 for r in prim)}}
res["primary_pass"] = res["primary_M9"]["pass"]
save(HERE / "results" / "scores.json", res)
with (HERE / "results" / "observations.csv").open("x", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=list(rows[0]))
    wr.writeheader()
    wr.writerows(rows)
for k in ("primary_M9", "secondary_M2_primary_window", "secondary_M9_all_windows"):
    v = res[k]
    print(k, v["units"], {m: round(x, 3) for m, x in v["mae"].items()},
          {kk: [round(vv[x], 3) for x in ("diff", "lo", "hi")] for kk, vv in v.items() if "_minus_" in kk}, "pass", v["pass"])
print(res["by_site_primary_mae"], res["r_primary"])
