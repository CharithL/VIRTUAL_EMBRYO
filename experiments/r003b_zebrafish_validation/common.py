"""Shared pure utilities. Importing this module never opens measurements."""
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SPEC = json.loads((ROOT / "manifest.json").read_text())
GRID = SPEC["grid_hours"]
EARLY, LATE = GRID[:5], GRID[5:]
MODELS = ["M0", "M1", "M2"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def slug(s):
    require(isinstance(s, str) and re.fullmatch(r"[A-Za-z0-9_-]{1,96}", s), "Unsafe ID")
    return s


def digest(p):
    with Path(p).open("rb") as handle:
        return hashlib.file_digest(handle, "sha256").hexdigest()


def load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def save(p, obj):
    with Path(p).open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, indent=2, sort_keys=True, allow_nan=False)
        f.write("\n")


def array_ok(rows, n):
    return all(len(row) == n and all(type(v) is int and v >= 0 for v in row)
               for row in rows)


def check_keys(keys):
    require(keys and all(len(k) == 3 and all(slug(v) for v in k) for k in keys),
            "Malformed identifiers")
    require(len({tuple(k[1:]) for k in keys}) == len(keys), "Repeated arbor")
    require(len({(k[0], k[1]) for k in keys}) == len({k[1] for k in keys}),
            "Inconsistent fish nesting")


def cohort(name):
    entries = [c for c in SPEC["approved_cohorts"] if c["id"] == slug(name)]
    require(len(entries) == 1, "Cohort not approved")
    return entries[0]
