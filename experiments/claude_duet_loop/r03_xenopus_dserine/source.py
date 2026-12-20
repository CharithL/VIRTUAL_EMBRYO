"""Write R03 inputs (Day 0-2) and the file hash. Day 3 row is not read."""
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
BOOK = Path(sys.argv[1])
SHEETS = {"length": ("Fig 1C immature", "Fig 1C mature"), "tips": ("Fig 1D immature", "Fig 1D mature")}
b = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
data = {}
for key, sheets in SHEETS.items():
    for s in sheets:
        rows = list(b[s].iter_rows(min_row=1, max_row=5, values_only=True))  # title, groups, Day 0-2
        assert [r[0] for r in rows[2:5]] == ["Day 0", "Day 1", "Day 2"], s
        for j in range(1, len(rows[2])):
            y = [rows[i][j] for i in (2, 3, 4)]
            if all(isinstance(v, (int, float)) for v in y):
                unit = ("immature" if "immature" in s else "mature") + "_" + \
                       ("control" if j <= 16 else "dserine") + "_col%02d" % j
                data.setdefault(unit, {})[key] = [float(v) for v in y]
save(HERE / "lock" / "early.json", {"hours": [0, 24, 48], "forecast_hour": 72, "units": data})
save(HERE / "lock" / "source.json", {
    "paper": "https://doi.org/10.1038/s41598-023-39951-4", "pmcid": "PMC10435543",
    "url": "https://pmc-oa-opendata.s3.amazonaws.com/PMC10435543.1/41598_2023_39951_MOESM1_ESM.xlsx",
    "sha256": sha(BOOK), "sheets": SHEETS, "units": len(data)})
print(len(data), "units", sum("length" in v for v in data.values()), sum("tips" in v for v in data.values()))
