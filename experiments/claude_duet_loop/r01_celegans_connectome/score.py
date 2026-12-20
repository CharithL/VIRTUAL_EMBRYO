"""Score R01 after the lock was verified on GitHub. Reads adult sheets."""
import subprocess
import sys
from pathlib import Path

import numpy as np
import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import RULES, load, paired_boot, save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=HERE / "lock", check=True)
src = load(HERE / "lock" / "source.json")
BOOK = SRC / src["file"]
if sha(BOOK) != src["sha256"]:
    raise ValueError("Workbook hash changed")
pred = load(HERE / "lock" / "predictions.json")["units"]
b = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)


def read(name):
    ws = b[name]
    pre = list(next(ws.iter_rows(min_row=3, max_row=3, values_only=True)))[3:]
    rows = list(ws.iter_rows(min_row=5, values_only=True))
    post = [r[2] for r in rows]
    m = [[int(v or 0) for v in r[3:]] for r in rows]
    cells = {pre[j]: sum(r[j] for r in m) for j in range(len(pre))}
    pairs = {pre[j] + ">" + post[i]: m[i][j] for i in range(len(post)) for j in range(len(pre))}
    return cells, pairs


adult = {d: read(d) for d in ("Dataset7", "Dataset8")}


def cluster(name, names):
    if name[-1] in "LR" and (name[:-1] + ("R" if name[-1] == "L" else "L")) in names:
        return name[:-1]
    return name


def evaluate(level, target):
    units = sorted(pred[level])
    names = set(units)
    actual = np.array([target(u) for u in units], float)
    err = {r: np.abs(np.array([pred[level][u][r] for u in units]) - actual) for r in RULES}
    unit_cl = units if level == "cells" else [u.split(">")[0] for u in units]
    res = {"by_unit": paired_boot(err, unit_cl, 20261220)}
    if level == "cells":
        res["by_lr_pair"] = paired_boot(err, [cluster(u, names) for u in units], 20261220)
    rows = [(u, actual[i], *[pred[level][u][r] for r in RULES]) for i, u in enumerate(units)]
    return res, rows


out = {}
cells8, rows = evaluate("cells", lambda u: adult["Dataset8"][0][u])
out["primary_cells_Dataset8"] = cells8
out["cells_Dataset7"] = evaluate("cells", lambda u: adult["Dataset7"][0][u])[0]
out["cells_mean78"] = evaluate("cells", lambda u: (adult["Dataset7"][0][u] + adult["Dataset8"][0][u]) / 2)[0]
out["pairs_Dataset8_clustered_by_presynaptic_cell"] = evaluate(
    "pairs", lambda u: adult["Dataset8"][1].get(u, 0))[0]
(HERE / "results").mkdir(exist_ok=True)
save(HERE / "results" / "scores.json", out)
with (HERE / "results" / "observations.csv").open("x") as f:
    f.write("cell,actual_Dataset8,M0,M1,M2\n")
    for r in rows:
        f.write("%s,%g,%.4f,%.4f,%.4f\n" % r)
p = out["primary_cells_Dataset8"]["by_unit"]
print("PRIMARY", p["units"], p["mae"], p["M2_minus_M0"], p["M2_minus_M1"], "PASS" if p["pass"] else "no pass")
for k, v in out.items():
    for kk, vv in v.items():
        print(k, kk, {r: round(x, 2) for r, x in vv["mae"].items()},
              "M2-M0", round(vv["M2_minus_M0"]["lo"], 2), round(vv["M2_minus_M0"]["hi"], 2),
              "M2-M1", round(vv["M2_minus_M1"]["lo"], 2), round(vv["M2_minus_M1"]["hi"], 2), vv["pass"])
