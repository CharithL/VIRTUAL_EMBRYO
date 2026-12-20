"""Offline checks. No pilot data or network required."""
import json
import sqlite3
import unittest

import intake as m


class IntakeTests(unittest.TestCase):
    def setUp(self):
        self.db = m.open_db(":memory:")
        self.addCleanup(self.db.close)
        self.reg = {"query": "demo", "max_pages": 2, "page_size": 3}
        self.hit = {"source": "example", "id": "x", "doi": "10.1000/Article",
                    "text": "daily imaging at stage 48", "locator": "Fig 1"}
        self.pkt = dict(origin="fixture", query="demo", records=[self.hit])

    def load(self):
        m.ingest(self.db, self.reg, self.pkt)
        return m.report(self.db)

    def test_span_and_offsets(self):
        for candidate in self.load()["candidates"]:
            self.assertEqual(self.hit["text"][candidate["start"]:candidate["stop"]],
                             candidate["literal"])
        self.assertEqual(len(m.report(self.db)["candidates"]), 2)

    def test_replay_preserves_hits(self):
        self.load()
        self.assertEqual(self.load()["summary"], {"runs": 2, "hits": 2, "failed_pages": 0,
                         "distinct_work_keys": 1, "located_texts": 1, "distinct_mentions": 2})

    def test_distinct_sections_same_doi(self):
        self.pkt["records"].append(dict(self.hit, locator="Fig 2", doi="https://doi.org/10.1000/article"))
        result = self.load()["summary"]
        self.assertEqual((result["distinct_work_keys"], result["located_texts"]), (1, 2))

    def test_missing_doi_and_same_title(self):
        self.hit.update(doi=None, title="Similar")
        self.pkt["records"].append(dict(self.hit, id="y"))
        self.assertEqual(self.load()["summary"]["distinct_work_keys"], 2)

    def test_missing_location_aborts_page(self):
        self.pkt["records"].append(dict(self.hit, locator=" "))
        with self.assertRaises(ValueError):
            self.load()
        self.assertEqual(m.report(self.db)["summary"]["hits"], 0)

    def test_review_is_not_forecast_permission(self):
        mid = self.load()["candidates"][0]["id"]
        m.review(self.db, mid, "verified_span", "reviewer", "checked source")
        m.review(self.db, mid, "uncertain", "reviewer", "scope unresolved")
        q = m.report(self.db)
        self.assertEqual(q["candidates"][0]["review"], "uncertain")
        self.assertFalse(q["eligible_for_forecasting"])
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM decisions").fetchone()[0], 2)
        with self.assertRaises(sqlite3.IntegrityError):
            self.db.execute("DELETE FROM decisions")

    def test_unknown_mention(self):
        with self.assertRaises(sqlite3.IntegrityError):
            m.review(self.db, "missing", "verified_span", "user", "checked")

    def test_error_page_is_not_empty_search(self):
        def unavailable(_):
            raise TimeoutError()
        with self.assertRaises(TimeoutError):
            m.discover(self.db, self.reg, unavailable)
        m.discover(self.db, self.reg, lambda _: b'{"resultList":{"result":[]}}')
        self.assertEqual([r[0] for r in self.db.execute("SELECT status FROM runs ORDER BY id")],
                         ["error", "empty"])

    def test_pagination_budget_and_metadata_only(self):
        seen = []
        def fetch(params):
            seen.append(params["cursorMark"])
            return json.dumps({"nextCursorMark": str(len(seen)), "resultList": {
                "result": [{"source": "MED", "id": str(len(seen))}]}}).encode()
        m.discover(self.db, self.reg, fetch)
        self.assertEqual(seen, ["*", "1"])
        self.assertEqual(m.report(self.db)["summary"]["hits"], 2)
        self.assertEqual(m.report(self.db)["candidates"], [])

    def test_repeated_cursor_and_abstract(self):
        def fetch(_):
            return b'{"nextCursorMark":"*","resultList":{"result":[{"source":"MED","id":"1","abstractText":"TrkB-MO"}]}}'
        m.discover(self.db, self.reg, fetch)
        r = m.report(self.db)
        self.assertEqual(r["summary"]["runs"], 1)
        self.assertEqual(r["candidates"][0]["granularity"], "abstract")

    def test_unknowns_stay_unknown(self):
        self.hit["text"] = "A month later, another group of fish was observed."
        self.assertEqual(self.load()["candidates"], [])

    def test_normalized_title_queues_review_without_merging(self):
        self.hit["title"] = "Neural architecture and function in developing animals."
        self.pkt["records"].append(dict(self.hit, id="new", doi="10.1000/different",
                                         title="Neural architecture and function in developing ANIMALS"))
        report = self.load()
        self.assertEqual(len(report["overlap_review"]), 1)
        self.assertEqual(report["summary"]["distinct_work_keys"], 2)

    def test_shared_age_units(self):
        self.assertEqual(list(m.candidates("3 and 5 dpf"))[0][3], "3 and 5 dpf")

    def test_resume_error_from_failed_page_only(self):
        cursors = []
        def source(params):
            cursors.append(params["cursorMark"])
            if len(cursors) == 2:
                raise TimeoutError()
            return b'{"nextCursorMark":"2","resultList":{"result":[{"id":"11","source":"MED"}]}}'
        with self.assertRaises(TimeoutError):
            m.discover(self.db, self.reg, source)
        with self.assertRaises(ValueError):
            m.discover(self.db, dict(self.reg, query="changed"), source, resume=True)
        m.discover(self.db, self.reg, source, resume=True)
        self.assertEqual(cursors, ["*", "2", "2"])
        self.assertEqual(m.report(self.db)["summary"]["failed_pages"], 1)
        with self.assertRaises(ValueError):
            m.discover(self.db, self.reg, source, resume=True)

    def test_keep_clocks_separate(self):
        fields = [x[0] for x in m.candidates("every 6 hrs from light onset (ZT0) at 4 dpf")]
        self.assertEqual(fields, ["sampling_interval", "clock_origin", "age_after_fertilization"])


if __name__ == "__main__":
    unittest.main()
