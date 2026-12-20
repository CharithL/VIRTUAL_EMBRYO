"""Score R12 after the lock at 70b21dd was read back from GitHub. Descriptive only (9 arbors)."""
import csv
import sys
import tempfile
import urllib.request
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha, verify_remote  # noqa: E402
import source  # noqa: E402

HERE = Path(__file__).resolve().parent
LOCK = "70b21dd3ed7ac52908af55e818163f6f96d646b6"
P = "experiments/claude_duet_loop/r12_zebrafish_daily_synapses/"
verify_remote(LOCK, [P + x for x in ["PROTOCOL.md", "source.py", "forecast.py", "lock/early.json",
                                      "lock/predictions.json", "lock/source.json", "lock/SHA256SUMS"]])
src = load(HERE / "lock" / "source.json")
early = load(HERE / "lock" / "early.json")
pred = load(HERE / "lock" / "predictions.json")["windows"]
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "du.xlsx"
    p.write_bytes(urllib.request.urlopen(source.URL, timeout=60).read())
    if sha(p) != src["sha256"]:
        raise SystemExit("hash changed")
    cells = source.table(p)
rows = []
for w, pw in zip(early["windows"], pred):
    for c, y in w["units"].items():
        if [cells[c][x] for x in w["inputs"]] != y:
            raise SystemExit("input mismatch")
        rows.append({"cell": c, "inputs": "-".join(map(str, w["inputs"])), "target_dpf": w["target"],
                     "y_in": y, "actual": cells[c][w["target"]], **pw["units"][c]})


def summary(sel):
    units = sorted({r["cell"] for r in sel})
    err = {m: np.array([np.mean([abs(r[m] - r["actual"]) for r in sel if r["cell"] == u]) for u in units]) for m in RULES}
    return paired_boot(err, units, 20261220)


prim = summary([r for r in rows if r["target_dpf"] == 7])
roll = summary(rows)
per_target = {t: {m: float(np.mean([abs(r[m] - r["actual"]) for r in rows if r["target_dpf"] == t])) for m in RULES}
              for t in (6, 7, 8, 9)}
res = {"lock_commit": LOCK, "descriptive_only": True, "primary_4_5_6_to_7": prim,
       "rolling_all_windows": roll, "mae_by_target_day": per_target}
save(HERE / "results" / "scores.json", res)
with (HERE / "results" / "observations.csv").open("x", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for k in ("primary_4_5_6_to_7", "rolling_all_windows"):
    v = res[k]
    print(k, v["units"], {m: round(x, 1) for m, x in v["mae"].items()},
          "M2-M0", [round(v["M2_minus_M0"][x], 1) for x in ("diff", "lo", "hi")],
          "M2-M1", [round(v["M2_minus_M1"][x], 1) for x in ("diff", "lo", "hi")])
print({t: {m: round(x, 1) for m, x in v.items()} for t, v in per_target.items()})
print("mean actual by day", {t: round(np.mean([r["actual"] for r in rows if r["target_dpf"] == t]), 1) for t in (6, 7, 8, 9)})
