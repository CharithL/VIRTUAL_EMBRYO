"""List the data files that a traced process opened. Reads the strace file written by isolate.sh.

  python trace_summary.py TRACE_FILE PRIVATE_ROOT OUT.json
Paths below PRIVATE_ROOT are reported relative to it, so that no private location is published.
"""
import json
import re
import sys
from pathlib import Path

DATA = (".npz", ".npy", ".h5ad", ".h5", ".zip", ".pkl", ".csv", ".parquet", ".json")


def summarize(text, root):
    opened, refused = set(), set()
    for line in text.splitlines():
        m = re.search(r'\bopen(?:at|at2)?\((?:AT_FDCWD, |\d+, )?"([^"]+)".*?(?:\)\s*=\s*(-?\d+)|<unfinished)', line)
        if not m or not m.group(1).endswith(DATA) or "/site-packages/" in m.group(1):
            continue
        p, code = m.group(1), int(m.group(2) or 0)      # an unfinished call counts as opened
        p = "PRIVATE/" + p[len(root):].lstrip("/") if p.startswith(root) else "OUTSIDE/" + Path(p).name
        (opened if code >= 0 else refused).add(p)
    return {"data_files_opened": sorted(opened), "data_files_not_found_or_refused": sorted(refused - opened)}


if __name__ == "__main__":
    trace, root, out = sys.argv[1:]
    result = summarize(Path(trace).read_text(encoding="utf-8", errors="replace"), str(Path(root).resolve()))
    with open(out, "x", encoding="utf-8") as f:
        json.dump(result, f, indent=1)
        f.write("\n")
    print(json.dumps(result, indent=1))
