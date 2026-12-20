"""Read-only literature discovery and append-only evidence intake. Python 3.11+."""
import argparse
from collections import defaultdict
import hashlib
from html import unescape
import json
from pathlib import Path
import re
import sqlite3
import sys
from datetime import datetime, timezone
from urllib.parse import urlencode
from urllib.request import Request, urlopen

VERSION = "ch12.2"
BASE = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
HERE = Path(__file__).resolve().parent
REGISTER = HERE / "register.json"


def pack(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def sha(x):
    return hashlib.sha256(x if isinstance(x, bytes) else x.encode()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def require_text(entry, name):
    value = entry.get(name)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Missing {name}")
    return value


def identity(hit):
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "",
                 (hit.get("doi") or "").strip(), flags=re.I).lower()
    if re.fullmatch(r"10\.\d{4,9}/\S+", doi):
        return "doi:" + doi
    return "provider:" + pack([require_text(hit, "source"), require_text(hit, "id")])


# Each rule reports a literal span, never evidence of biological causality.
RULES = {
    "sampling_interval": r"\b(?:every\s+\d+(?:\.\d+)?\s*(?:h|hr|hrs|hours?|min|minutes?|days?)|daily)(?!\w)",
    "observation_duration": r"\b(?:over|for)\s+\d+\s+(?:days?|hours?|hrs?)(?!\w)",
    "clock_origin": r"\blight onset(?:\s*\(ZT0\))?",
    "age_after_fertilization": r"\b\d+(?:\s*(?:[-–,]|(?:and|or)\b)\s*\d+)*\s*dpf\b",
    "developmental_stage": r"\bstages?\s+\d+(?:\s*[-–]\s*\d+)?\b",
    "treatment_label": r"\b(?:p75|TrkB|CTRL)[-‐]MO\b",
    "assay": r"\b(?:calcium imaging|Sypb[-‐]EGFP)\b",
    "linkage_statement": r"\bsame (?:animals|cells|tadpoles|neurons|larvae)\b",
}
PROMPTS = {
    "treatment_label": "Find concurrent controls and batch identifiers. A label gives no concentration.",
    "linkage_statement": "Verify animal, cell and session keys in the source deposit.",
    "sampling_interval": "Verify observation times, age origin and the raw measured variable.",
    "developmental_stage": "Check the staging system and whether measurements are paired.",
    "assay": "Check the direct measurement and whether it is a proxy for the target.",
}


def candidates(text):
    for field, pattern in RULES.items():
        for match in re.finditer(pattern, text, flags=re.I):
            yield field, match.start(), match.end(), match.group()


def open_db(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.executescript("""
    PRAGMA foreign_keys=ON;
    CREATE TABLE IF NOT EXISTS runs(
      id INTEGER PRIMARY KEY, recorded TEXT, registry TEXT, registry_hash TEXT,
      code_hash TEXT, origin TEXT, query TEXT, status TEXT, meta TEXT, digest TEXT);
    CREATE TABLE IF NOT EXISTS hits(
      run INTEGER REFERENCES runs, position INTEGER, work TEXT, source TEXT, provider_id TEXT,
      title TEXT, url TEXT, report TEXT, PRIMARY KEY(run,position));
    CREATE TABLE IF NOT EXISTS passages(
      id TEXT PRIMARY KEY, work TEXT, source TEXT, provider_id TEXT, locator TEXT,
      text TEXT, digest TEXT, granularity TEXT);
    CREATE TABLE IF NOT EXISTS mentions(
      id TEXT PRIMARY KEY, passage TEXT REFERENCES passages, field TEXT, start INTEGER,
      stop INTEGER, literal TEXT, rule_version TEXT);
    CREATE TABLE IF NOT EXISTS decisions(
      seq INTEGER PRIMARY KEY, mention TEXT REFERENCES mentions, disposition TEXT
      CHECK(disposition IN ('verified_span','reject','uncertain')), reviewer TEXT,
      rationale TEXT, recorded TEXT);
    """)
    for table in ("runs", "hits", "passages", "mentions", "decisions"):
        for action in ("UPDATE", "DELETE"):
            db.execute(f"""CREATE TRIGGER IF NOT EXISTS {table}_{action}
                         BEFORE {action} ON {table}
                         BEGIN SELECT RAISE(ABORT,'append only'); END""")
    return db


def ingest(db, reg, packet, digest=None):
    """Commit a whole source page atomically. Replays retain hits and share exact spans."""
    origin, query = (require_text(packet, k) for k in ("origin", "query"))
    hits = packet["records"]
    if not isinstance(hits, list):
        raise ValueError("records must be a list")
    status = "error" if packet.get("error") else "ok" if hits else "empty"
    if status == "error" and hits:
        raise ValueError("failed page cannot supply hits")
    meta = pack({k: v for k, v in packet.items() if k != "records"})
    with db:
        run = db.execute("INSERT INTO runs VALUES(NULL,?,?,?,?,?,?,?,?,?)",
                         (now(), pack(reg), sha(pack(reg)), sha(Path(__file__).read_bytes()),
                          origin, query, status, meta, digest or sha(pack(packet)))).lastrowid
        for pos, hit in enumerate(hits, 1):
            src, uid = (require_text(hit, k) for k in ("source", "id"))
            work = identity(hit)
            body = hit.get("text") or ""
            locator = require_text(hit, "locator") if body else None
            pid = sha(pack([work, src, uid, locator, body])) if body else None
            if body:
                granularity = "abstract" if locator == "abstract" else "excerpt"
                db.execute("INSERT OR IGNORE INTO passages VALUES(?,?,?,?,?,?,?,?)",
                           (pid, work, src, uid, locator, body, sha(body), granularity))
                for field, start, stop, label in candidates(body):
                    mid = sha(pack([pid, field, start, stop, VERSION]))
                    db.execute("INSERT OR IGNORE INTO mentions VALUES(?,?,?,?,?,?,?)",
                               (mid, pid, field, start, stop, label, VERSION))
            db.execute("INSERT INTO hits VALUES(?,?,?,?,?,?,?,?)",
                       (run, pos, work, src, uid, hit.get("title"), hit.get("url"), pid))
    return run


def europe_page(obj):
    hits = obj["resultList"]["result"]
    if not isinstance(hits, list):
        raise ValueError("unexpected result list")
    return [{"source": str(row["source"]), "id": str(row["id"]), "title": row.get("title"),
             "doi": row.get("doi"), "text": row.get("abstractText"), "locator": "abstract",
             "url": "https://europepmc.org/article/" + str(row["source"]) + "/" + str(row["id"])}
            for row in hits]


def fetch_page(params):
    req = Request(BASE + "?" + urlencode(params), headers={"User-Agent": "CHARITH-lit/0.1"})
    with urlopen(req, timeout=25) as res:
        raw = res.read(12_000_001)
    if len(raw) > 12_000_000:
        raise ValueError("source page exceeds local limit")
    return raw


def discover(db, reg, fetch=fetch_page, resume=False):
    cursor, seen, start = "*", set(), 1
    if not (1 <= reg["max_pages"] <= 20 and 1 <= reg["page_size"] <= 100):
        raise ValueError("review page budget")
    if resume:
        last = db.execute("SELECT * FROM runs WHERE origin='Europe PMC' ORDER BY id DESC LIMIT 1").fetchone()
        if not last or last["status"] != "error" or last["registry_hash"] != sha(pack(reg)):
            raise ValueError("resume requires a failed search with unchanged register")
        previous = json.loads(last["meta"])
        cursor, start = previous["cursor"], previous["page"]
        if not isinstance(cursor, str) or not 1 <= start <= reg["max_pages"]:
            raise ValueError("invalid cursor or page")
        if start > 1:
            seen.add("*")
    for page in range(start, reg["max_pages"] + 1):
        seen.add(cursor)
        params = dict(query=reg["query"], format="json", resultType="core",
                      pageSize=reg["page_size"], cursorMark=cursor)
        pkt = dict(origin="Europe PMC", query=reg["query"], records=[], page=page,
                   cursor=cursor, endpoint=BASE, retrieved=now())
        raw = None
        try:
            raw = fetch(params)
            obj = json.loads(raw)
            rows = europe_page(obj)
            nxt = obj.get("nextCursorMark")
            stop = ("empty" if not rows else "last_cursor" if not nxt or nxt in seen
                    else "page_budget" if page == reg["max_pages"] else None)
            pkt.update(records=rows, total=obj.get("hitCount"), next_cursor=nxt, stop=stop)
            ingest(db, reg, pkt, sha(raw))
        except (OSError, ValueError, TypeError, AttributeError, KeyError) as exc:
            pkt.update(records=[], error=type(exc).__name__, http_status=getattr(exc, "code", None),
                       stop="retrieval_or_parse_error")
            ingest(db, reg, pkt, sha(raw) if raw is not None else None)
            raise
        if stop:
            return
        cursor = nxt


def review(db, mid, disposition, reviewer, rationale):
    if not reviewer.strip() or not rationale.strip():
        raise ValueError("reviewer and rationale required")
    with db:
        db.execute("INSERT INTO decisions VALUES(NULL,?,?,?,?,?)",
                   (mid, disposition, reviewer, rationale, now()))


def overlap_queue(db):
    """Suggest review across identifiers. Never assert cohort equality from title alone."""
    groups = defaultdict(set)
    for work, title in db.execute("SELECT DISTINCT work,title FROM hits WHERE title IS NOT NULL"):
        plain = re.sub(r"<[^>]*>", " ", unescape(title)).casefold()
        words = re.findall(r"\w+", plain)
        if len(words) >= 5:
            groups[" ".join(words)].add(work)
    return [{"work_keys": sorted(keys), "reason": "same normalized title",
             "next": "Verify publication versions, shared accession and specimen overlap."}
            for _, keys in sorted(groups.items()) if len(keys) > 1]


def report(db):
    summary = dict(db.execute("""SELECT
      (SELECT COUNT(*) FROM runs) runs,
      (SELECT COUNT(*) FROM runs WHERE status='error') failed_pages,
      (SELECT COUNT(*) FROM hits) hits,
      (SELECT COUNT(DISTINCT work) FROM hits) distinct_work_keys,
      (SELECT COUNT(*) FROM passages) located_texts,
      (SELECT COUNT(*) FROM mentions) distinct_mentions""").fetchone())
    rows = []
    for x in db.execute("""SELECT m.id, p.work, p.locator, p.digest, m.field, m.start, m.stop,
                           m.literal, p.granularity, COALESCE(d.disposition,'pending') review
                           FROM mentions m JOIN passages p ON p.id=m.passage
                           LEFT JOIN decisions d ON d.seq=(SELECT MAX(seq) FROM decisions
                           WHERE mention=m.id) ORDER BY p.work, p.id, m.start, m.field"""):
        row = dict(x)
        row["follow_up"] = PROMPTS.get(row["field"], "Verify scope, units and clock in the source.")
        rows.append(row)
    return dict(summary=summary, candidates=rows, overlap_review=overlap_queue(db),
                eligible_for_forecasting=False)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--db", type=Path, required=True)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("import").add_argument("file", type=Path)
    sub.add_parser("discover").add_argument("--resume", action="store_true")
    sub.add_parser("report")
    reviewer = sub.add_parser("review")
    for name in ("id", "disposition", "reviewer", "rationale"):
        reviewer.add_argument(name)
    args = p.parse_args()
    reg = json.loads(REGISTER.read_text(encoding="utf-8"))
    db = open_db(args.db)
    try:
        if args.cmd == "import":
            raw = args.file.read_bytes()
            ingest(db, reg, json.loads(raw), sha(raw))
        elif args.cmd == "discover":
            discover(db, reg, resume=args.resume)
        elif args.cmd == "review":
            review(db, args.id, args.disposition, args.reviewer, args.rationale)
        print(json.dumps(report(db), ensure_ascii=False, indent=2))
    finally:
        db.close()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError, OSError, sqlite3.Error) as e:
        sys.exit(f"Intake stopped ({type(e).__name__}): {e}")
