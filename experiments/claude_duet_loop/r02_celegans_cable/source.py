"""Write R02 inputs (16, 23, 27 h) and hashes. Adult skeletons: names only."""
import json
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
INPUTS = {"Dataset4": 16, "Dataset5": 23, "Dataset6": 27}
TARGETS = ("Dataset7", "Dataset8")
SCALE = {"Dataset6": 1.1}

ws = openpyxl.load_workbook(SRC / "tables/synapse_count_matrices.xlsx", read_only=True)["Dataset4"]
pre = list(next(ws.iter_rows(min_row=3, max_row=3, values_only=True)))[3:]
post = [r[2] for r in ws.iter_rows(min_row=5, max_col=3, values_only=True)]
cells = sorted(set(x for x in pre + post if x))

files = {d: SRC / "data/skeletons" / (d + "_skeletons.json") for d in list(INPUTS) + list(TARGETS)}
early, names = {}, {}
for d in INPUTS:
    s = json.loads(files[d].read_text())
    early[d] = {n: {"length": s[n]["length"] * SCALE.get(d, 1.0), "ends": len(s[n]["ends"])}
                for n in cells if n in s}
for d in TARGETS:
    names[d] = sorted(n for n in json.loads(files[d].read_text()) if n in cells)
units = [n for n in cells if all(n in early[d] and early[d][n]["length"] > 0 for d in INPUTS)
         and n in names["Dataset8"]]
save(HERE / "lock" / "early.json", {"hours": INPUTS, "units": units,
                                     "data": {d: {n: early[d][n] for n in units} for d in INPUTS}})
save(HERE / "lock" / "source.json", {
    "repo": "https://github.com/dwitvliet/nature2021",
    "commit": "0646af9d25896ae660f97d462eab2d67282f5625",
    "sha256": {str(p.relative_to(SRC)): sha(p) for p in files.values()},
    "units": len(units), "in_Dataset7": sum(n in names["Dataset7"] for n in units),
    "scale": SCALE})
print(len(cells), "cells,", len(units), "units")
