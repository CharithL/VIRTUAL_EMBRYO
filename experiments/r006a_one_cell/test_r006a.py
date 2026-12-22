"""Offline tests. All trajectories are synthetic."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import zipfile
sys.path.insert(0, str(Path(__file__).resolve().parent))

import numpy as np
import inputs as I
import metrics as M
import simulator as S
import run


def toy():
    fr = {"ABa": [9, 0, 0], "ABp": [0, 9, 0], "P2": [-9, 0, 0], "EMS": [0, -9, 0]}
    rows = [{"P0": [0, 0, 0]}, {"AB": [3, 0, 0], "P1": [-3, 0, 0]}]
    for i in range(7):
        rows += [fr]*23
        fr = {k: [x, y, z + j] for p, (x, y, z) in fr.items()
              for j, k in enumerate(I.SPECIAL.get(p, (p+"a", p+"p")))}
    return rows+[fr]


class Tests(unittest.TestCase):
    def test_bad_input(self):
        header = b"time\tcell_name\tX\tY\tZ\n"
        row = b"1\tP0\t0\t0\t0\n"
        for tail in (row, b"3\tAB\t0\t0\t0\n", b"2\tAB\tnan\t0\t0\n", b"2\t\t0\t0\t0\n"):
            with self.assertRaises(ValueError):
                I.parse(header+row+tail)

    def test_cohort_rules(self):
        rows = toy()
        self.assertTrue(I.check(rows)["eligible"])
        self.assertFalse(I.check(rows[1:])["eligible"])
        self.assertFalse(I.check(rows[:-1])["eligible"])
        rows[1].pop("AB")
        self.assertFalse(I.check(rows)["eligible"])

    def test_detect_track_reappearance(self):
        rows = toy()
        rows[4] = dict(rows[4])
        del rows[4]["P2"]
        self.assertGreater(I.check(rows)["track_gaps"], 0)

    def test_archive_bytes_checked_first(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/"inx-2.7z").write_bytes(b"invalid")
            with self.assertRaisesRegex(ValueError, "Archive mismatch"):
                I.unpack(root, "inx-2")

    def test_translation_duplicate(self):
        a = toy()[:3]
        b = [{k: np.array(p)+[5, 3, 4] for k, p in fr.items()} for fr in a]
        self.assertEqual(I.fingerprint(a), I.fingerprint(b))

    def test_no_mutant_training(self):
        wt = {f"WT-EMB{i:02}" for i in range(1, 29)}
        folds = S.split(wt)
        self.assertEqual(len(folds), 4)
        for k, v in folds.items():
            self.assertNotIn(k, v)
            self.assertEqual(set(v), wt-{k})
            self.assertTrue(set(v).isdisjoint(I.MUTANTS))
        with self.assertRaises(ValueError):
            S.split(wt|set(I.MUTANTS))

    def test_anonymous_geometry(self):
        x = np.asarray([[1, 2, 3], [5, 4, 3], [9, -1, 8]])
        np.testing.assert_allclose(S.geometry(x), S.geometry(x[::-1, [1, 2, 0]]+14))
        self.assertTrue(np.all(S.geometry(x[:1]) == 0))

    def test_two_p0_minimum(self):
        with self.assertRaisesRegex(ValueError, "Insufficient P0"):
            S.fit({"only": toy(), "other": toy()[2:]})

    def test_distinct_clocks_and_displacements(self):
        a, b = toy(), toy()
        pre, post = S.fit({"a": a, "b": b})
        post["ABa"].lifetime = 2
        post["ABa"].offsets["ABaa"] += 2
        r = list(S.rollout((pre, post), "recursive", 4))[-1]
        c = list(S.rollout((pre, post), "local_clock", 4))[-1]
        atlas = list(S.rollout((pre, post), "atlas", 4))[-1]
        self.assertEqual(set(r), set(c))
        self.assertIn("ABa", atlas)
        np.testing.assert_allclose(r["ABaa"]-c["ABaa"], 2)

    def test_full_horizon(self):
        a = toy()
        models = S.forecast({"a": a, "b": a})
        truth = M.truth(a)
        ref = M.summarize(truth)
        for name, saved in models.items():
            self.assertEqual(len(saved), 241)
            s = M.compare(truth, saved, {"early": slice(1, 70)}, ref, M.summarize(saved))
            self.assertEqual(s["crossings"]["350"]["missed"], int(name == "persistence"))
            if name != "persistence":
                self.assertEqual(s["early"]["count_mae"], 0)
                self.assertAlmostEqual(s["early"]["spacing_mae"], 0, places=6)
        self.assertEqual(M.passage([1, 2], 4), 241)

    def test_no_tie_win(self):
        fake = {"early": {"count_mae": 1., "spacing_mae": 2.},
                "crossings": {"50": {"timing_ae": 1, "missed": 0}}}
        self.assertFalse(M.decision([{"atlas": fake, "recursive": fake}]*3)["screen"])

    @patch("builtins.print")
    def test_seal_tampering_and_repeat(self, _quiet):
        with tempfile.TemporaryDirectory() as d, patch.object(run, "fetch") as download, \
             patch.object(run, "train_predictions", return_value=b"{}"):
            w = Path(d)
            run.freeze(w, "synthetic", {}, "none")
            download.assert_called_once_with(w/"input", [I.WT])
            sha = I.digest((w/"seal.json").read_bytes())
            self.assertEqual(run.verify(w, "synthetic", {}, sha), {})
            for rev, seal in [("changed", sha), ("synthetic", "wrong")]:
                with self.assertRaises(ValueError):
                    run.verify(w, rev, {}, seal)
            (w/"private_predictions.json").write_bytes(b"other")
            with self.assertRaises(ValueError):
                run.verify(w, "synthetic", {}, sha)
            (w/"score.started").touch()
            with self.assertRaisesRegex(ValueError, "already started"):
                run.evaluate(w, "synthetic", {}, sha)
            with self.assertRaisesRegex(ValueError, "Already sealed"):
                run.freeze(w, "synthetic", {}, "none")

    @patch("builtins.print")
    def test_end_to_end_synthetic_score(self, _quiet):
        row = toy()
        bundle = {k: {"training": [], "models": {m: [[["P0"], [[0, 0, 0]]]]*241
                                                for m in S.MODELS}}
                  for k in I.CASES[I.WT]+("transfer",)}
        with tempfile.TemporaryDirectory() as d, patch.object(run, "verify", return_value=bundle), \
             patch.object(run, "fetch"), patch.object(run, "audit", return_value={}), \
             patch.object(run, "unpack", return_value={k: b"" for v in I.CASES.values() for k in v}), \
             patch.object(run, "parse", return_value=row):
            w = Path(d)
            (w/"seal.json").write_bytes(b"{}")
            run.evaluate(w, "synthetic", {}, "fake")
            with zipfile.ZipFile(w/"share.zip") as z:
                self.assertEqual(set(z.namelist()), {"seal.json", "audit.json", "results.json",
                                                     "execution.json", "sources.json"})
                result = json.loads(z.read("results.json"))
                self.assertFalse(result["both_screens"])
                self.assertEqual(result["groups"]["mutant_transfer"]["n"], 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
