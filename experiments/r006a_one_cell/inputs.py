"""BioStudies S-BIAD169. Validate bytes before decompressing. No raw data in git."""
from collections import Counter, defaultdict
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
import time
import urllib.request

import numpy as np
import py7zr

# Name, genotype, member prefix, movies, archive SHA-256.
PIN = {
    "WT-compressed": ("WT", "WT", 28, "b01fefc56a26b981499cec75f2e03af832725b5a5c7367a2f373910800ccc55e"),
    "WT-uncompressed": ("WT", "uncompressed", 10, "ac935d58a62053fac4f12fb2ed5041f94f339b878f1fc22b969ba512bb0609b3"),
    "glp-1": ("glp-1(e2142)", "glp-1", 8, "19a76a45225915e58868a1d3578dcd0d591180f3426403fc6b84ff2e47c29d29"),
    "hmp-2": ("hmp-2(qm39)", "hmp-2", 14, "46831f0c9c1908b35f2f4c801e93a333ce2d090cf5c403e2df02f08d321938c2"),
    "inx-2": ("inx-2(ok376)", "inx-2", 13, "b31915f63c743cad8f820e96193fc595d7a82518554032d7e7d72ac79824c019"),
    "jac-1": ("jac-1(ok3000)", "jac-1", 12, "746b9f7d9910a97aac3a3303489f0f8bb8026290a4935fa2b5814ee7b7c6f167"),
    "skn-1": ("skn-1(zu67)", "skn-1", 11, "809839b5de037d09924cfc6cc8eda9e2b6e7a9fd09e6a7d650aec322dd02381b"),
}
WT = "WT-compressed"
CASES = {WT: ("WT-EMB08", "WT-EMB21", "WT-EMB24"),
         "inx-2": ("inx-2-EMB05", "inx-2-EMB13"), "skn-1": ("skn-1-EMB10",)}
MUTANTS = CASES["inx-2"] + CASES["skn-1"]
ROOTS = ("https://ftp.ebi.ac.uk/biostudies/fire/S-BIAD/169/S-BIAD169/Files/",
         "https://www.ebi.ac.uk/biostudies/files/S-BIAD169/")
SPECIAL = {"P0": ("AB", "P1"), "AB": ("ABa", "ABp"), "P1": ("EMS", "P2"),
           "EMS": ("MS", "E"), "P2": ("C", "P3"), "P3": ("D", "P4"), "P4": ("Z2", "Z3")}
REVERSE = {x: p for p, children in SPECIAL.items() for x in children}
FOUR = {"ABa", "ABp", "EMS", "P2"}
SCALE = np.array([1/4.5, 1/4.5, 1.0])  # convention only, no physical units


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(x):
    return (json.dumps(x, allow_nan=False, sort_keys=True, separators=(",", ":")) + "\n").encode()


def parent(x):
    return REVERSE.get(x, x[:-1] if x[-1] in "aplrdv" else "")


def fetch(root, groups):
    root.mkdir(parents=True, exist_ok=True)
    for group in groups:
        p = root / (group + ".7z")
        if p.exists():
            require(digest(p.read_bytes()) == PIN[group][3], f"Bad cache entry {p}")
            continue
        suffix = f"Cell_lineage_and_positions/Cell_lineage_and_position_{group}.7z"
        for i in range(6):
            try:
                with urllib.request.urlopen(ROOTS[i % 2] + suffix, timeout=60) as response:
                    data = response.read(3_000_000)
                require(digest(data) == PIN[group][3], "unexpected SHA-256")
                with p.open("xb") as out:
                    out.write(data)
                break
            except (OSError, ValueError) as exc:
                print(group, "download attempt", i+1, str(exc), flush=True)
                if i == 5:
                    raise
                time.sleep(2 + i)


def unpack(root, group):
    prefix, total, sha = PIN[group][1:]
    data = (root / (group + ".7z")).read_bytes()
    require(digest(data) == sha, f"Archive mismatch {group}")
    expected = {f"{prefix}-EMB{i:02}.txt" for i in range(1, total + 1)}
    with tempfile.TemporaryDirectory() as tmp, py7zr.SevenZipFile(io.BytesIO(data)) as archive:
        members = archive.getnames()
        require(len(members) == total and set(members) == expected, "Archive members changed")
        archive.extractall(tmp)
        return {Path(n).stem: (Path(tmp) / n).read_bytes() for n in sorted(members)}


def parse(data):
    reader = csv.reader(io.StringIO(data.decode("utf-8-sig")), delimiter="\t")
    require(next(reader) == ["time", "cell_name", "X", "Y", "Z"], "Header mismatch")
    result = defaultdict(dict)
    for stamp, name, x, y, z in reader:
        t = int(stamp)
        require(re.fullmatch("[A-Za-z0-9]+", name) and name not in result[t], "Duplicate or bad name")
        result[t][name] = (float(x), float(y), float(z))
    require(result and sorted(result) == list(range(1, len(result)+1)), "Missing frame or invalid start")
    require(np.isfinite([v for row in result.values() for v in row.values()]).all(), "Bad coordinate")
    return [result[t] for t in sorted(result)]


def hit(movie, n):
    return next((i for i, fr in enumerate(movie) if len(fr) >= n), None)


def check(movie):
    counts = [len(x) for x in movie]
    end = hit(movie, 350)
    last = len(movie)-1 if end is None else end
    broken, gaps, seen = [], 0, set(movie[0])
    for i in range(1, len(movie)):
        prior, now = movie[i-1].keys(), movie[i].keys()
        new = now - prior
        gaps += len(new & seen)
        seen.update(new)
        if i <= last and Counter(map(parent, new)) != Counter({p: 2 for p in prior - now}):
            broken.append(i)
    n0 = sum(set(fr) == {"P0"} for fr in movie)
    root = n0 > 0 and all(set(fr) == {"P0"} for fr in movie[:n0])
    root = root and n0 < len(movie) and set(movie[n0]) == {"AB", "P1"}
    ok = root and end is not None and not broken and not gaps
    return dict(start=counts[0], p0_frames=n0, max_count=max(counts), reach350=end is not None,
                bad_transitions=len(broken), track_gaps=gaps, eligible=ok)


def fingerprint(movie):
    # Catch identical named tracks shifted by a constant translation.
    origin = np.array(movie[0][min(movie[0])])
    h = hashlib.sha256()
    for row in movie:
        names = sorted(row)
        h.update(encode(names))
        h.update((np.asarray([row[n] for n in names], dtype="<f8") - origin).tobytes())
    return h.hexdigest()


def audit(root, groups):
    report, seen = {}, set()
    for group in groups:
        rows = {}
        for name, raw in unpack(root, group).items():
            movie = parse(raw)
            key = fingerprint(movie)
            require(key not in seen, "Repeated movie in audit")
            seen.add(key)
            rows[name] = check(movie)
        ids = sorted(n for n, r in rows.items() if r["eligible"])
        require(ids == list(CASES.get(group, ())), f"Unexpected cohort {group}")
        report[group] = dict(movies=len(rows), starts=dict(Counter(x["start"] for x in rows.values())),
                             reach350=sum(r["reach350"] for r in rows.values()),
                             irregular=sum(r["bad_transitions"] > 0 for r in rows.values()),
                             gaps=sum(r["track_gaps"] for r in rows.values()), eligible=ids,
                             root_frames=[rows[n]["p0_frames"] for n in ids])
    return report
