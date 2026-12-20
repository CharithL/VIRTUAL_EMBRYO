"""Write R04 input gap-junction totals and file hashes. Target files: hash only."""
import json
import sys
from collections import Counter
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])
INPUTS = {"Dataset4": 16, "Dataset5": 23, "Dataset6": 27}
ws = openpyxl.load_workbook(SRC / "tables/synapse_count_matrices.xlsx", read_only=True)["Dataset4"]
pre = list(next(ws.iter_rows(min_row=3, max_row=3, values_only=True)))[3:]
post = [r[2] for r in ws.iter_rows(min_row=5, max_col=3, values_only=True)]
cells = sorted(set(x for x in pre + post if x))


def totals(path):
    c = Counter()
    for g in json.loads(path.read_text()):
        for n in {g["n1"], g["n2"]}:
            c[n] += 1
    return c


files = {d: SRC / "data/synapses" / (d + "_gapjunctions.json") for d in
         ("Dataset4", "Dataset5", "Dataset6", "Dataset7", "Dataset8")}
early = {d: totals(files[d]) for d in INPUTS}
units = [n for n in cells if any(early[d][n] > 0 for d in INPUTS)]
save(HERE / "lock" / "early.json", {"hours": INPUTS, "units": units,
                                     "data": {d: {n: early[d][n] for n in units} for d in INPUTS}})
save(HERE / "lock" / "source.json", {
    "repo": "https://github.com/dwitvliet/nature2021",
    "commit": "0646af9d25896ae660f97d462eab2d67282f5625",
    "sha256": {str(p.relative_to(SRC)): sha(p) for p in files.values()}, "units": len(units)})
print(len(cells), "cells,", len(units), "units")
