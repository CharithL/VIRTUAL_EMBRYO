"""Hash the workbook, check labels, write early (input) totals only. No adult values read."""
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import sha, save  # noqa: E402

HERE = Path(__file__).resolve().parent
SRC = Path(sys.argv[1])  # path to nature2021 checkout
BOOK = SRC / "tables" / "synapse_count_matrices.xlsx"
COMMIT = "0646af9d25896ae660f97d462eab2d67282f5625"
INPUTS = {"Dataset4": 16, "Dataset5": 23, "Dataset6": 27}
TARGETS = {"Dataset7": 50, "Dataset8": 50}


def labels(ws):
    rows = ws.iter_rows(min_row=1, max_row=ws.max_row, max_col=3, values_only=True)
    post = [r[2] for r in rows][4:]
    pre = list(next(ws.iter_rows(min_row=3, max_row=3, values_only=True)))[3:]
    return pre, post


def matrix(ws):
    rows = list(ws.iter_rows(min_row=5, values_only=True))
    return [[int(v or 0) for v in r[3:]] for r in rows]


b = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
pre0, post0 = labels(b["Dataset4"])
for name in list(INPUTS) + list(TARGETS):
    if labels(b[name]) != (pre0, post0):
        raise ValueError("Label mismatch in " + name)
early = {}
for name in INPUTS:
    m = matrix(b[name])
    early[name] = {"column_totals": {pre0[j]: sum(r[j] for r in m) for j in range(len(pre0))},
                   "pairs": {pre0[j] + ">" + post0[i]: m[i][j] for i in range(len(post0))
                             for j in range(len(pre0)) if m[i][j]}}
save(HERE / "lock" / "early.json", {"hours": INPUTS, "data": early})
save(HERE / "lock" / "source.json", {
    "repo": "https://github.com/dwitvliet/nature2021", "commit": COMMIT,
    "file": "tables/synapse_count_matrices.xlsx", "sha256": sha(BOOK),
    "inputs": INPUTS, "targets": TARGETS, "n_pre": len(pre0), "n_post": len(post0)})
print("early written", len(pre0), len(post0))
