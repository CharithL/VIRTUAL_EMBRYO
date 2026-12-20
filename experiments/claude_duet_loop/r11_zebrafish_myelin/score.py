"""Score R11 after the lock at 8a520b1 was read back from GitHub."""
import csv
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha, verify_remote  # noqa: E402
import source  # noqa: E402

HERE = Path(__file__).resolve().parent
LOCK = "8a520b1801d024c19e41778511a73714dc8c989e"
P = "experiments/claude_duet_loop/r11_zebrafish_myelin/"
verify_remote(LOCK, [P + x for x in ["PROTOCOL.md", "source.py", "forecast.py", "lock/early.json",
                                      "lock/predictions.json", "lock/source.json", "lock/SHA256SUMS"]])
early = load(HERE / "lock" / "early.json")
pred = load(HERE / "lock" / "predictions.json")["groups"]
srcl = load(HERE / "lock" / "source.json")
ALL = RULES + ("M6", "M7")

with tempfile.TemporaryDirectory() as d:
    actual, rows = {}, []
    for k, name in source.FILES.items():
        p = Path(d) / name
        import urllib.request
        p.write_bytes(urllib.request.urlopen(source.BASE + name, timeout=60).read())
        if sha(p) != srcl[k]["sha256"]:
            raise SystemExit("source hash changed: " + name)
    for f, sheet, prefix, g in source.BLOCKS:
        _, cells = source.blocks(Path(d) / source.FILES[f], sheet, prefix)
        for cid, row in cells:
            u = early["groups"][g].get(str(cid))
            if u is None:
                continue
            if [float(row[c]) for c in u["cols"][:3]] != u["y_in"]:
                raise SystemExit("input mismatch %s %s" % (g, cid))
            y = float(row[u["cols"][3]])
            actual[(g, str(cid))] = y
            rows.append({"group": g, "cell": cid, **{"in%d" % i: v for i, v in enumerate(u["y_in"])},
                         "t_target_h": u["t_target"], "actual": y,
                         **{r: pred[g][str(cid)][r] for r in ALL}})


def score(groups, seed=20261220):
    keys = [(g, c) for g in groups for c in sorted(pred[g], key=int)]
    err = {r: np.array([abs(pred[g][c][r] - actual[(g, c)]) for g, c in keys]) for r in ALL}
    out = paired_boot(err, ["%s/%s" % k for k in keys], seed)
    out["mae_exploratory"] = {r: float(err[r].mean()) for r in ("M6", "M7")}
    return out


res = {"lock_commit": LOCK,
       "primary_control": score(["control_dorsal", "control_ventral"]),
       "control_dorsal": score(["control_dorsal"]),
       "control_ventral": score(["control_ventral"]),
       "rab5WT_ventral": score(["rab5WT_ventral"]),
       "rab5DN_ventral": score(["rab5DN_ventral"])}
res["primary_pass"] = res["primary_control"]["pass"]
save(HERE / "results" / "scores.json", res)
with (HERE / "results" / "observations.csv").open("x", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
for k, v in res.items():
    if isinstance(v, dict) and "mae" in v:
        print(k, v["units"], {r: round(x, 2) for r, x in v["mae"].items()}, v["mae_exploratory"],
              "M2-M0", [round(v["M2_minus_M0"][x], 2) for x in ("diff", "lo", "hi")],
              "M2-M1", [round(v["M2_minus_M1"][x], 2) for x in ("diff", "lo", "hi")], "pass", v["pass"])
