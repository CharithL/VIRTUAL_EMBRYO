"""R13 source: Rdatasets fishdata::adult_growth; store input days only (never printed)."""
import csv
import io
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save  # noqa: E402
import hashlib  # noqa: E402

HERE = Path(__file__).resolve().parent
BASE = "https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/fishdata/"
K = 60
STARTS = [30, 60, 90]
PRIMARY = 60


def fetch(name):
    b = urllib.request.urlopen(BASE + name, timeout=60).read()
    return b, hashlib.sha256(b).hexdigest()


def series(b):
    out = {}
    for r in csv.DictReader(io.StringIO(b.decode())):
        out.setdefault(r["fish_code"], {})[int(r["period"])] = float(r["position"])
    return out


def main():
    g, gsha = fetch("adult_growth.csv")
    a, asha = fetch("adults.csv")
    site = {r["fish_code"]: r["site"] for r in csv.DictReader(io.StringIO(a.decode()))}
    s = series(g)
    early = {"k": K, "primary_start": PRIMARY, "windows": {}}
    for st in STARTS:
        days = [st, st + K, st + 2 * K]
        tgt = st + 3 * K
        early["windows"][str(st)] = {"inputs": days, "target": tgt, "units": {
            f: [v[d] for d in days] for f, v in s.items() if tgt <= max(v) and all(d in v for d in days)}}
    early["site"] = {f: site.get(f) for f in s}
    save(HERE / "lock" / "source.json", {"adult_growth.csv": {"url": BASE + "adult_growth.csv", "sha256": gsha},
                                          "adults.csv": {"url": BASE + "adults.csv", "sha256": asha}})
    save(HERE / "lock" / "early.json", early)
    print({k: len(w["units"]) for k, w in early["windows"].items()})


if __name__ == "__main__":
    main()
