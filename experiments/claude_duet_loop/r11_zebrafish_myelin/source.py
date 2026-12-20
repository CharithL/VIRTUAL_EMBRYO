"""R11 source: download the two eLife source-data files from the PMC open-access
bucket, hash them, and write lock/early.json with ONLY the three input frames per
cell. Target frames are not read here."""
import sys
import tempfile
import urllib.request
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save, sha  # noqa: E402

HERE = Path(__file__).resolve().parent
BASE = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10198724.1/"
FILES = {"fig5": "elife-82111-fig5-data1.xlsx", "fig9s1": "elife-82111-fig9-figsupp1-data1.xlsx"}
# (file, sheet, header-row label prefix, group name)
BLOCKS = [("fig5", "Fig 5B", "Dorsal oligodendrocyte", "control_dorsal"),
          ("fig5", "Fig 5B", "Ventral oligodendrocyte", "control_ventral"),
          ("fig9s1", "Fig 9.1B", "Rab5WT ventral", "rab5WT_ventral"),
          ("fig9s1", "Fig 9.1B", "rab5DN ventral", "rab5DN_ventral")]


def fetch(dest):
    out = {}
    for k, name in FILES.items():
        p = Path(dest) / name
        with urllib.request.urlopen(BASE + name, timeout=60) as r:
            p.write_bytes(r.read())
        out[k] = {"url": BASE + name, "sha256": sha(p), "path": str(p)}
    return out


def blocks(path, sheet, prefix):
    """Yield (frame header, list of (cell id, {col: value})) for one block, without
    exposing values to the caller beyond what it asks for."""
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True)[sheet]
    rows = [list(r) for r in ws.iter_rows(values_only=True)]
    start = next(i for i, r in enumerate(rows) if isinstance(r[0], str) and r[0].startswith(prefix))
    header = rows[start]
    cells = []
    for r in rows[start + 1:]:
        if not isinstance(r[0], (int, float)) or isinstance(r[0], bool):
            break
        cells.append((int(r[0]), r))
    return header, cells


def frames_for(header, row):
    obs = [j for j in range(2, len(row)) if isinstance(row[j], (int, float)) and not isinstance(row[j], bool)]
    s, e = obs[0], obs[-1]
    k = (e - s) // 3
    return s, e, k, obs


def main(dest):
    src = fetch(dest)
    early = {"frame_hours": 1 / 12, "groups": {}, "excluded": []}
    for f, sheet, prefix, g in BLOCKS:
        header, cells = blocks(src[f]["path"], sheet, prefix)
        early["groups"][g] = {}
        for cid, row in cells:
            s, e, k, obs = frames_for(header, row)
            cols = [s, s + k, s + 2 * k, s + 3 * k]
            if any(c not in obs for c in cols):
                early["excluded"].append({"group": g, "cell": cid, "reason": "missing frame"})
                continue
            early["groups"][g][str(cid)] = {
                "cols": cols, "normalized_frames": [header[c] for c in cols],
                "t_hours": [(c - s) / 12 for c in cols[:3]], "t_target": (cols[3] - s) / 12,
                "y_in": [float(row[c]) for c in cols[:3]]}  # target value deliberately not stored
    for v in src.values():
        v.pop("path")
    save(HERE / "lock" / "source.json", src)
    save(HERE / "lock" / "early.json", early)
    print({g: len(v) for g, v in early["groups"].items()}, "excluded", len(early["excluded"]))


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as d:
        main(d)
