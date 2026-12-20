"""Read only the count block. Do not use the published rates or other panels."""
import argparse
import csv
from hashlib import sha256
from io import BytesIO
import json
import math
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from openpyxl import load_workbook

SPEC = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))
HOURS = SPEC["hours_from_light_onset_at_4_dpf"]
EARLY, LATE = HOURS[:5], HOURS[5:]
ROWS = list(range(SPEC["row_range"][0], SPEC["row_range"][1]+1))
PRIMARY = SPEC["primary_hour"]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def write_json(path, obj):
    with path.open("x", encoding="utf-8", newline="") as out:
        json.dump(obj, out, ensure_ascii=False, allow_nan=False, separators=(",", ":"))
        out.write("\n")


def count(x):
    if type(x) not in (int, float) or not math.isfinite(x) or x < 0 or int(x) != x:
        raise ValueError("Missing, non-numeric or invalid count")
    return int(x)


def extract(raw, out):
    if sha256(raw).hexdigest() != SPEC["sha256"]:
        raise ValueError("Workbook differs from the version in manifest.json")
    wb = load_workbook(BytesIO(raw), data_only=False, read_only=True)
    try:
        ws = wb[SPEC["sheet"]]
        cells = list(ws.iter_rows(min_row=2, max_row=ROWS[-1], min_col=2, max_col=11, values_only=True))
        if cells[0][0].strip() != SPEC["block"] or [str(h).strip() for h in cells[1][1:]] != [f"{h}h" for h in HOURS]:
            raise ValueError("Wrong measurement block or schedule")
        samples = cells[2:]
        labels = [str(row[0]).strip() for row in samples]
        if len(set(labels)) != SPEC["n_arbors"] or any(x in ("", "None") for x in labels):
            raise ValueError("Missing or repeated cell labels")
        out.mkdir(parents=True, exist_ok=True)
        for role, times, section in [("early", EARLY, slice(1,6)), ("late", LATE, slice(6,10))]:
            with (out / f"{role}.csv").open("x", encoding="utf-8", newline="") as f:
                writer = csv.writer(f, lineterminator="\n")
                writer.writerow(["sheet_row", "cell", *times])
                for r, cell, row in zip(ROWS, labels, samples, strict=True):
                    writer.writerow([r, cell, *map(count, row[section])])
            print(role, len(samples), "arbors,", len(times), "ages")
    finally:
        wb.close()


def read_counts(path, times):
    with path.open(encoding="utf-8", newline="") as f:
        lines = csv.reader(f)
        if next(lines) != ["sheet_row", "cell", *map(str,times)]:
            raise ValueError("Unexpected time columns")
        labels, vals = [], []
        for expected, row in zip(ROWS, lines, strict=True):
            if len(row) != 2+len(times) or int(row[0]) != expected or not row[1] or row[1] in labels:
                raise ValueError("Invalid row or label")
            labels.append(row[1])
            vals.append([count(float(x)) for x in row[2:]])
        return labels, np.array(vals, dtype=float)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--xlsx", type=Path)
    args = p.parse_args()
    if args.xlsx:
        source = args.xlsx.read_bytes()
    else:
        with urlopen(SPEC["source"], timeout=90) as s:
            source = s.read()
    extract(source, args.out)
