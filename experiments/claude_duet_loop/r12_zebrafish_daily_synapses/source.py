"""R12 source: download Du et al. 2023 Source Data, hash it, and store input days only.
Values are never printed. Targets are read only by score.py."""
import sys
import tempfile
import urllib.request
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10238477.1/41467_2023_38973_MOESM3_ESM.xlsx"
SHEET = "Figure S1c"
PRIMARY = ([4, 5, 6], 7)
WINDOWS = [([3, 4, 5], 6), ([4, 5, 6], 7), ([5, 6, 7], 8), ([6, 7, 8], 9)]


def table(path):
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True)[SHEET]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    hdr = next(r for r in rows if any(isinstance(c, str) and c.endswith("dpf") for c in r))
    day_col = {int(c[:-3]): j for j, c in enumerate(hdr) if isinstance(c, str) and c.endswith("dpf")}
    cells = {}
    for r in rows:
        if len(r) > 1 and isinstance(r[1], str) and r[1].startswith("Cell"):
            cells[r[1]] = {d: (float(r[j]) if isinstance(r[j], (int, float)) else None) for d, j in day_col.items()}
    return cells


def main(d):
    p = Path(d) / "du.xlsx"
    p.write_bytes(urllib.request.urlopen(URL, timeout=60).read())
    cells = table(p)
    early = {"windows": []}
    for ins, tgt in WINDOWS:
        w = {"inputs": ins, "target": tgt, "units": {}}
        for c, v in cells.items():
            if all(v.get(x) is not None for x in ins) and v.get(tgt) is not None:
                w["units"][c] = [v[x] for x in ins]
        early["windows"].append(w)
    save(HERE / "lock" / "source.json", {"url": URL, "sha256": sha(p), "sheet": SHEET})
    save(HERE / "lock" / "early.json", early)
    print([(w["inputs"], w["target"], len(w["units"])) for w in early["windows"]])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        main(d)
