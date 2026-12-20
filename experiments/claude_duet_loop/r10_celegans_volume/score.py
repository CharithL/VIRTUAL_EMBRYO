"""Score R10 after the lock was verified on GitHub (commit 1bcca5c)."""
import csv
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=HERE / "lock", check=True)
for rel, h in load(HERE / "lock" / "source.json")["sha256"].items():
    if sha(SRC / rel) != h:
        raise ValueError("Hash changed: " + rel)
pred = load(HERE / "lock" / "predictions.json")["units"]
units = sorted(pred["volume"])
pc = SRC / "data/physical_contact"
vol8 = {r["Cell"]: float(r["Volume_nm^3"]) for r in csv.DictReader((pc / "Dataset8_volumes.csv").open())}
rows = list(csv.reader((pc / "Dataset8_adjacency.csv").open()))
head = rows[0][1:]
import openpyxl  # noqa: E402
ws = openpyxl.load_workbook(SRC / "tables/synapse_count_matrices.xlsx", read_only=True)["Dataset4"]
pre = list(next(ws.iter_rows(min_row=3, max_row=3, values_only=True)))[3:]
post = [r[2] for r in ws.iter_rows(min_row=5, max_col=3, values_only=True)]
cells = set(x for x in pre + post if x)
con8 = {r[0]: sum(float(v) for h, v in zip(head, r[1:]) if h in cells) for r in rows[1:] if r[0] in cells}
names = set(units)


def cluster(n):
    if n[-1] in "LR" and (n[:-1] + ("R" if n[-1] == "L" else "L")) in names:
        return n[:-1]
    return n


out = {}
for key, target in (("volume", vol8), ("volume_d6x1.331", vol8), ("contact", con8)):
    actual = np.array([target.get(n, 0.0) for n in units])
    err = {r: np.abs(np.array([pred[key][n][r] for n in units]) - actual) for r in RULES}
    out[key] = {"by_unit": paired_boot(err, units, 20261230),
                "by_lr_pair": paired_boot(err, [cluster(n) for n in units], 20261230),
                "mean_actual": float(actual.mean()),
                "mean_signed_error": {r: float(np.mean(np.array([pred[key][n][r] for n in units]) - actual)) for r in RULES}}
    if key == "volume":
        with (HERE / "results" / "observations.csv").open("x") as fh:
            fh.write("cell,actual_volume_nm3,M0,M1,M2\n")
            for i, n in enumerate(units):
                fh.write("%s,%.0f,%.0f,%.0f,%.0f\n" % (n, actual[i], pred[key][n]["M0"], pred[key][n]["M1"], pred[key][n]["M2"]))
save(HERE / "results" / "scores.json", out)
for k, v in out.items():
    for kk in ("by_unit", "by_lr_pair"):
        vv = v[kk]
        print(k, kk, vv["units"], {r: "%.4g" % x for r, x in vv["mae"].items()},
              "M2-M0 [%.4g, %.4g]" % (vv["M2_minus_M0"]["lo"], vv["M2_minus_M0"]["hi"]),
              "M2-M1 [%.4g, %.4g]" % (vv["M2_minus_M1"]["lo"], vv["M2_minus_M1"]["hi"]), "PASS" if vv["pass"] else "no")
    print("  mean %.4g" % v["mean_actual"], {r: "%.3g" % x for r, x in v["mean_signed_error"].items()})
