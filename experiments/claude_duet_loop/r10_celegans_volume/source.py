"""Write R10 inputs (volumes and contact totals at 16, 23, 27 h) and hashes. Target: names only."""
import csv
import sys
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
pc = SRC / "data/physical_contact"
files = {d: (pc / (d + "_volumes.csv"), pc / (d + "_adjacency.csv")) for d in list(INPUTS) + ["Dataset8"]}


def volumes(p):
    return {r["Cell"]: float(r["Volume_nm^3"]) for r in csv.DictReader(p.open())}


def contact(p):
    rows = list(csv.reader(p.open()))
    head = rows[0][1:]
    keep = set(cells)
    return {r[0]: sum(float(v) for h, v in zip(head, r[1:]) if h in keep) for r in rows[1:] if r[0] in keep}


vol = {d: volumes(files[d][0]) for d in INPUTS}
con = {d: contact(files[d][1]) for d in INPUTS}
target_names = set(r["Cell"] for r in csv.DictReader(files["Dataset8"][0].open()))
units = [n for n in cells if n in target_names and all(vol[d].get(n, 0) > 0 for d in INPUTS)]
save(HERE / "lock" / "early.json", {"hours": INPUTS, "units": units,
     "volume": {d: {n: vol[d][n] for n in units} for d in INPUTS},
     "contact": {d: {n: con[d].get(n, 0.0) for n in units} for d in INPUTS}})
save(HERE / "lock" / "source.json", {
    "repo": "https://github.com/dwitvliet/nature2021", "commit": "0646af9d25896ae660f97d462eab2d67282f5625",
    "sha256": {str(p.relative_to(SRC)): sha(p) for pair in files.values() for p in pair}, "units": len(units)})
print(len(cells), "cells,", len(units), "units")
