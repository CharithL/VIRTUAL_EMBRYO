"""Validate duplicate sources and split columns. Never summarize withheld values here."""
import argparse
import csv
import hashlib
from io import BytesIO
import json
import math
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile

from openpyxl import load_workbook

MANIFEST = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))


def checked(data, digest):
    if hashlib.sha256(data).hexdigest() != digest:
        raise ValueError("Source checksum differs from the committed manifest")
    return data


def extract(archive, out):
    with ZipFile(BytesIO(checked(archive, MANIFEST["sha256"]))) as z:
        sheets = []
        for key in ("primary", "crosscheck"):
            member, sheet, checksum = MANIFEST[key]
            data = checked(z.read(member), checksum)
            sheets.append(load_workbook(BytesIO(data), data_only=False)[sheet])
    rows = {"train": [], "holdout": []}
    for col, label, age, group, n, split in MANIFEST["columns"]:
        if any(sheet[col + "1"].value != label for sheet in sheets):
            raise ValueError(f"Unexpected header for {col}")
        for r in range(2, max(s.max_row for s in sheets) + 1):
            address = f"{col}{r}"
            a, b = (s[address].value for s in sheets)
            if r > n + 1:
                if a is not None or b is not None:
                    raise ValueError(f"Extra measurement at {address}")
                continue
            if not all(type(v) in (float, int) and math.isfinite(v) and v >= 0 for v in (a, b)):
                raise ValueError(f"Missing or invalid measurement at {address}")
            if not math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-12):
                raise ValueError(f"Source copies disagree at {address}")
            rows[split].append((address, age, group, a))
    out.mkdir(parents=True, exist_ok=True)
    for split, values in rows.items():
        with (out / (split + ".csv")).open("x", encoding="utf-8", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(["cell", "h_apf", "group", "volume_um3"])
            writer.writerows(values)
        print(split, len(values), "observations")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("out", type=Path)
    p.add_argument("--archive", type=Path, help="Local MOESM4 ZIP instead of downloading")
    a = p.parse_args()
    if a.archive:
        data = a.archive.read_bytes()
    else:
        with urlopen(MANIFEST["archive"], timeout=90) as stream:
            data = stream.read()
    extract(data, a.out)
