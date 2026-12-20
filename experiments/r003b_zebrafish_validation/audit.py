"""Private custodian step. Emit metadata only, never display measurements."""
import argparse
import csv
from hashlib import sha256
from io import StringIO
from collections import Counter, defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import openpyxl
from common import SPEC, GRID, EARLY, LATE, array_ok, check_keys, digest, require, save, slug

TIERS = ("external_lab", "external_study", "internal", "transfer")


def hour(v):
    m = re.fullmatch(r"(\d+)\s*(?:h|hrs?|hours?)?", str(v).strip().lower())
    return int(m[1]) if m else None


def clock(row):
    # Nominal elapsed hours, including denser monotonic grids.
    for start, val in enumerate(row):
        if hour(val) != 0:
            continue
        pos = []
        prev = -1
        for j in range(start, len(row)):
            t = hour(row[j])
            if t is None or t <= prev:
                break
            if t == GRID[len(pos)]:
                pos.append(j)
                if len(pos) == len(GRID):
                    yield pos
                    break
            prev = t


def archive_check(raw):
    """Recreate the exact R003A CSV serialization in memory without printing counts."""
    hashes = {}
    for part, times, cols in [("early", EARLY, slice(1,6)), ("late", LATE, slice(6,10))]:
        buf = StringIO(newline="")
        writer = csv.writer(buf, lineterminator="\n")
        writer.writerow(["sheet_row", "cell", *times])
        for idx, row in enumerate(raw, start=4):
            writer.writerow([idx, str(row[0]).strip(), *row[cols]])
        hashes[part] = sha256(buf.getvalue().encode("utf-8")).hexdigest()
    require(hashes == SPEC["archived_split_sha256"], "Mismatch with frozen R003A split")
    return hashes


def workbook(path):
    ref = SPEC["excluded"]
    require(digest(path) == ref["sha256"], "Du workbook hash mismatch")
    book = openpyxl.load_workbook(path, read_only=True, data_only=False)
    try:
        ws = book[ref["sheet"]]
        require(ws["B2"].value == ref["block"], "Wrong block")
        raw = list(ws.iter_rows(min_row=4, max_row=19, min_col=2, max_col=11,
                                values_only=True))
        require(len(raw) == len({r[0] for r in raw if r[0]}) == 16, "Bad reference IDs")
        require(array_ok([r[1:] for r in raw], 9), "Invalid reference counts")
        old = {tuple(r[1:]) for r in raw}
        sheets, blocks = [], []
        for tab in book:
            values = list(tab.values)
            sheets.append(tab.title)
            for rowno, header in enumerate(values, 1):
                for cols in clock(header):
                    block = []
                    for row in values[rowno:]:
                        y = tuple(row[j] for j in cols)
                        if not array_ok([y], 9):
                            break
                        block.append(y)
                    blocks.append(dict(sheet=tab.title, header_row=rowno,
                                       columns_1based=[j+1 for j in cols],
                                       complete_integer_rows=len(block),
                                       matched_old=sum(y in old for y in block)))
        require(any(r["sheet"] == ref["sheet"] and r["header_row"] == 3
                    and r["columns_1based"] == list(range(3,12))
                    and r["matched_old"] == 16 for r in blocks), "Reference grid mismatch")
        return old, dict(sha256=ref["sha256"], sheets=sheets, clocks=blocks,
                         archived_split_sha256=archive_check(raw),
                         excluded_arbors=len(raw), excluded_larvae=ref["n_larvae"],
                         distinct_old_series=len(old))
    finally:
        book.close()


def admission(c, folder):
    name = slug(c["id"])
    for k in ("accession locator raw_filename extraction rights start phase lighting "
              "temperature imaging intervention grouping_evidence cluster_evidence "
              "independence_evidence comparability ids_namespace").split():
        require(isinstance(c[k], str) and c[k].strip().lower() not in
                ("", "unknown", "unresolved", "pending"), "Missing evidence: " + k)
    require(all(c[k] is True for k in ("independent", "grouping_verified", "forecasts_public"))
            and type(c["observations_public"]) is bool, "Approval incomplete")
    require(c["species"] == "Danio rerio" and c["reporter"] == "Sypb-EGFP"
            and c["target"] == "RGC arbor puncta count" and c["tier"] in TIERS,
            "Incompatible source")
    if c["tier"] != "transfer":
        require((c["start"], c["phase"], c["lighting"], c["intervention"]) ==
                ("4 dpf", "ZT0", "14L:10D", "none"), "Incompatible direct design")
    require(Path(c["raw_filename"]).name == c["raw_filename"], "Use a local basename")
    source = folder / c["raw_filename"]
    export = folder / (name + ".csv")
    require(digest(source) == c["raw_sha256"] and digest(export) == c["csv_sha256"],
            "Source or export hash mismatch")
    return export


def extract(path):
    table = defaultdict(dict)
    clusters = {}
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = csv.reader(f)
        require(next(rows, None) == ["cluster","fish","arbor","hour","count"], "CSV header")
        for row in rows:
            require(len(row) == 5, "Malformed row")
            block, fish, arbor = map(slug, row[:3])
            require(clusters.setdefault(fish, block) == block, "Fish spans clusters")
            try:
                t = Decimal(row[3])
            except InvalidOperation:
                raise ValueError("Invalid elapsed hour") from None
            require(t.is_finite() and t >= 0, "Bad time")
            obs = table[(block, fish, arbor)]
            require(t not in obs, "Duplicate time")
            v = row[4].strip()
            require(not v or re.fullmatch(r"[0-9]+", v), "Invalid count")
            obs[t] = int(v) if v else None
    require(table, "Empty export")
    complete = {k:tuple(r[t] for t in GRID) for k,r in sorted(table.items())
                if all(r.get(t) is not None for t in GRID)}
    return complete, set(clusters), len(table) - len(complete)


def audit(reference, sources, out):
    old, details = workbook(reference)
    entries = SPEC["approved_cohorts"]
    report = dict(reference=details, decisions=[], eligible=[])
    require(len({c["id"] for c in entries}) == len(entries), "Duplicate cohort ID")
    if not entries:
        report["status"] = "independent validation not performed"
        return report
    require(out and sources and not out.exists(), "Supply private sources and fresh output")
    staged, seen, ids = {}, Counter(), Counter()
    for c in entries:
        data, fish, missing = extract(admission(c, sources))
        staged[c["id"]] = (data, fish, missing)
        seen.update(data.values())
        ids.update((c["ids_namespace"], f) for f in fish)
    for c in entries:
        name = c["id"]
        data, fish, missing = staged[name]
        keys = [list(k) for k in data]
        reasons = []
        if not data:
            reasons.append("no complete arbors")
        if any(v in old for v in data.values()):
            reasons.append("R003A trajectory match")
        if any(seen[v] > 1 for v in data.values()):
            reasons.append("repeated trajectory")
        if any(ids[c["ids_namespace"], f] > 1 for f in fish):
            reasons.append("shared fish across cohorts")
        n = len({k[0] for k in keys})
        report["decisions"].append(dict(id=name, tier=c["tier"], reasons=reasons,
            arbors=len(keys), missing_arbors=missing, source_fish=len(fish),
            fish=len({k[1] for k in keys}), clusters=n))
        if reasons:
            continue
        check_keys(keys)
        folder = out / name
        folder.mkdir(parents=True)
        save(folder/"late.json", dict(cohort=name, keys=keys, hours=LATE,
                                       counts=[v[5:] for v in data.values()]))
        save(folder/"early.json", dict(cohort=name, keys=keys, hours=EARLY,
            counts=[v[:5] for v in data.values()], source=c["raw_sha256"],
            export=c["csv_sha256"], late_sha256=digest(folder/"late.json")))
        report["eligible"].append((TIERS.index(c["tier"]), -n, c["accession"], name))
    report["eligible"] = [r[-1] for r in sorted(report["eligible"])]
    report["status"] = "eligible for lock" if report["eligible"] else "independent validation not performed"
    return report


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("reference", type=Path)
    p.add_argument("report", type=Path)
    p.add_argument("--sources", type=Path)
    p.add_argument("--out", type=Path)
    a = p.parse_args()
    require(not a.report.exists(), "Use a new report")
    result = audit(a.reference, a.sources, a.out)
    save(a.report, result)
    print(result["status"])
