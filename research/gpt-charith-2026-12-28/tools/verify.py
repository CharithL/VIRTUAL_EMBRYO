"""Run with python3 from any working directory. Uses only the standard library."""
from pathlib import Path
import csv
import hashlib
import io
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def require(ok, reason):
    if not ok:
        raise ValueError(reason)

def rows(path):
    with (ROOT / path).open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

def keyed(table, key):
    out = {r[key]: r for r in table}
    require(len(out) == len(table) and "" not in out, "Missing or duplicate " + key)
    return out

def verify():
    manifest = keyed(rows("MANIFEST.csv"), "Path")
    for rel, record in manifest.items():
        path = (ROOT / rel).resolve()
        require(ROOT in path.parents, rel)
        data = path.read_bytes()
        require(len(data) == int(record["Bytes"]), rel + " size")
        require(hashlib.sha256(data).hexdigest() == record["SHA256"], rel + " checksum")
        if path.suffix in (".xlsx", ".docx", ".zip"):
            with zipfile.ZipFile(path) as z:
                require(z.testzip() is None, rel + " ZIP error")
    print("Verified", len(manifest), "files against the manifest")
    register = keyed(rows("pubmed/CHARITH-Round8.csv"), "PMID")
    early = keyed(rows("pubmed/CHARITH-PubMed-Expansion.csv"), "PMID")
    third = keyed(rows("pubmed/round-3-parents.csv"), "PMID")
    require(len(early) == 706 and len(third) == 188, "initial rounds")
    require(third == {k:r for k,r in early.items() if r["Earliest round"] == "3"}, "round 3 parents")
    require(all(register[k]["Expanded in round 4 onward"] == "4" for k in third), "round 4 parents")
    with zipfile.ZipFile(ROOT / "pubmed/CHARITH-Round-History.zip") as z:
        parents = {Path(k).name for k in z.namelist() if k.startswith("rec/")}
        require(len(parents) == 316 and parents == {k for k,r in register.items() if r["Expanded in round 4 onward"]}, "parent lists")
        for n, count in enumerate([298, 518, 706, 4666, 5365, 6377, 6574, 6634], 1):
            ids = {k for k,r in register.items() if int(r["Earliest round"]) <= n}
            require(len(ids) == count, "round " + str(n))
            if n == 3:
                require(ids == set(early), "initial set changed")
            if n >= 4:
                data = z.read(f"CHARITH-Round{n}.csv")
                saved = list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))
                require(set(keyed(saved, "PMID")) == ids, "archived PMIDs")
                if n == 8:
                    require(register == keyed(saved, "PMID"), "final snapshot")
    screen = keyed(rows("previous/architecture/CHARITH-6571-screen.csv"), "pmid")
    joined = keyed(rows("pubmed/screen-crosswalk.csv"), "PMID")
    require(set(joined) == set(register) and set(screen) <= set(register), "PMID join")
    require(len(screen) == 6571 and len(joined) == 6634, "screen counts")
    require({k for k,r in screen.items() if r["status"] != "read"} == {"29567716", "21386859"}, "quote checks")
    for pmid, rec in joined.items():
        old = screen.get(pmid, {})
        require(rec["Separate abstract screen status"] == old.get("status", "Absent from supplied screen"), pmid)
        require(rec["Expansion label"] == register[pmid]["Screen status"], pmid)
        for target, field in [("Interface","interface"),("Recorded grade","grade"),("Relevance","relevance"),("Developmental","developmental")]:
            require(rec[target] == old.get(field, ""), pmid)
    print("Verified 8 rounds, 188 third-round parents, 6,634 PMIDs and 6,569 usable screen records")
    table = rows("interfaces/CHARITH-Relationships.csv")
    require(len(keyed(table,"ID")) == 46 and len({x["PMID"] for x in table}) == 27, "measurement ledger")
    require(len(rows("models/CHARITH-Model-Decisions.csv")) == 82, "decision table")
    original = rows("models/CHARITH-Virtual-Cell-Models.csv")
    later = rows("models/CHARITH-Virtual-Cell-Models-R2.csv")
    require(len(original)==27 and len(keyed(later,"Model or platform"))==48, "model registers")
    require(all(all(r[k]==v for k,v in orig.items()) for orig,r in zip(original,later)), "pass 1 changed")
    require([r["Search pass"] for r in later] == ["1"]*27 + ["2"]*21, "search pass")
    require(sum(bool(t["GitHub repository"]) for t in later)==34, "repository count")
    require(len(rows("models/ten-paper-review.csv")) == 10, "paper review")
    require(len(rows("previous/modelling/adjudicated-papers.csv")) == 134, "historical decisions")
    require(len(rows("previous/modelling/reviewed-repositories.csv")) == 11, "repository snapshots")
    print("Verified measurements, earlier decisions, model registers and ten-paper review")

    earlier = rows("validation/Rounds-1-8.csv")
    table = rows("validation/reports/CHARITH-Evidence-29.csv")
    require(len(table) == 162 and all(len(t) == 18 and None not in t for t in table), "Round 29 schema")
    require(len(earlier) == 60 and all(t in table for t in earlier), "Round 29 inherited records")
    links = [t["bioRxiv record reviewed"] for t in table if "biorxiv.org/content/" in t["bioRxiv record reviewed"]]
    require(len(links) == len({u.split("/content/")[1].split("v")[0] for u in links}) == 157, "preprint count")
    require(len(rows("validation/reports/CHARITH-Log-29.csv")) == 186, "search log")
    print("Verified 162 records through Round 29, including 60 earlier rows, and 186 search queries")

    current = rows("validation/reports/CHARITH-Evidence-30.csv")
    queries = rows("validation/reports/CHARITH-Log-30.csv")
    require(len(current) == 169 and current[:162] == table, "Round 30 evidence history")
    require(all(len(t) == 18 and None not in t and None not in t.values() for t in current), "Round 30 schema")
    require(all(t["Round"] == "30" for t in current[162:]), "Round 30 additions")
    require(len(queries) == 209 and queries[:186] == rows("validation/reports/CHARITH-Log-29.csv"), "Round 30 query history")
    require([(q["Round"], q["Key"]) for q in queries[186:]] == [("30", f"R30-{i}") for i in range(23)], "Round 30 query IDs")
    dois = [r["bioRxiv record reviewed"].split("/content/")[1].split("v")[0]
            for r in current if "biorxiv.org/content/" in r["bioRxiv record reviewed"]]
    require(len(dois) == len(set(dois)) == 164, "Round 30 preprints")
    hits = " ".join(q["Raw DOI hits including noise and references"] for q in queries[186:]).split()
    require(set(dois[-7:]) <= set(hits), "Round 30 DOI coverage")
    print("Verified 169 cumulative evidence records, 209 queries and seven Round 30 additions")

    from decimal import Decimal
    from statistics import median
    pairs = rows("validation/Round-30-odor-comparison.csv")
    require([int(r["Table S3 sample"]) for r in pairs] == list(range(1, 20)), "Table S3 sample order")
    for odor, cells in (("Farnesol", 9904), ("Pyrrolidine", 9799)):
        require(sum(int(r[odor + " cells"]) for r in pairs) == cells, odor + " cell total")
        require(all(Decimal(r[odor + " responders (%)"]) + Decimal(r[odor + " non-responders (%)"]) == 100
                    for r in pairs), odor + " percentages")
    diffs = [Decimal(r["Pyrrolidine responders (%)"]) - Decimal(r["Farnesol responders (%)"]) for r in pairs]
    require(diffs == [Decimal(r["Pyrrolidine minus farnesol (percentage points)"]) for r in pairs], "Table S3 differences")
    require(sum(d > 0 for d in diffs) == 17 and median(diffs) == Decimal("9.6"), "Table S3 comparison")
    print("Verified the Round 30 paired calculation for all 19 Table S3 samples")

    prefix = "validation/reports/CHARITH-Adaptive-Learning-"
    findings = rows(prefix + "Evidence.csv")
    topics = keyed(rows(prefix + "Saturation.csv"), "Concept")
    retrieved = {i for row in rows(prefix + "Search-Log.csv") for i in row["Retrieved PMIDs"].split()}
    papers = {row["PMID"] for row in findings}
    require(len(retrieved) == 2636 and papers <= retrieved, "Adaptive learning retrieval")
    require(len(findings) == 44 and len(papers) == 43, "Adaptive learning extraction")
    require(len(topics) == 14 and all(t["Status"] == "Open" for t in topics.values()), "Adaptive learning topics")
    print("Verified 2,636 retrieved PMIDs, 43 papers, 44 findings and 14 open topics")

if __name__ == "__main__":
    verify()
