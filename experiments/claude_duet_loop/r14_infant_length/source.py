"""R14 source: brokenstick smocc_200 at a pinned commit; store input visits only (never printed)."""
import hashlib
import sys
import tempfile
import urllib.request
from pathlib import Path

import rdata

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from common import save  # noqa: E402

HERE = Path(__file__).resolve().parent
COMMIT = "008044f6226be6a1712cea07dffac59f54b1c4b0"
URL = "https://raw.githubusercontent.com/stefvanbuuren/brokenstick/%s/data/smocc_200.rda" % COMMIT
WINDOWS = {"primary": [3, 6, 9, 12], "secondary": [6, 9, 12, 15]}


def fetch():
    b = urllib.request.urlopen(URL, timeout=60).read()
    return b, hashlib.sha256(b).hexdigest()


def frame(b):
    with tempfile.NamedTemporaryFile(suffix=".rda") as f:
        f.write(b)
        f.flush()
        return rdata.read_rda(f.name)["smocc_200"]


def pick(df):
    """Return {child: {nominal_month: (age_years, hgt)}} choosing the closest visit within ±1 month."""
    out = {}
    for cid, g in df.groupby("id"):
        out[str(int(cid))] = {}
        for a in (3, 6, 9, 12, 15):
            d = (g["age"] * 12 - a).abs()
            if len(d) and d.min() <= 1.0:
                r = g.loc[d.idxmin()]
                out[str(int(cid))][a] = (float(r["age"]), None if r["hgt"] != r["hgt"] else float(r["hgt"]), str(r["sex"]))
    return out


def main():
    b, h = fetch()
    v = pick(frame(b))
    early = {"windows": {}, "excluded": {}}
    for name, ages in WINDOWS.items():
        units, excl = {}, []
        for c, vis in v.items():
            if all(a in vis and vis[a][1] is not None for a in ages):
                units[c] = {"t": [vis[a][0] for a in ages[:3]], "y": [vis[a][1] for a in ages[:3]],
                            "t_target": vis[ages[3]][0], "sex": vis[ages[0]][2]}
            else:
                excl.append(c)
        early["windows"][name] = {"nominal_months": ages, "units": units}
        early["excluded"][name] = excl
    save(HERE / "lock" / "source.json", {"url": URL, "sha256": h})
    save(HERE / "lock" / "early.json", early)
    print({k: len(w["units"]) for k, w in early["windows"].items()}, {k: len(x) for k, x in early["excluded"].items()})


if __name__ == "__main__":
    main()
