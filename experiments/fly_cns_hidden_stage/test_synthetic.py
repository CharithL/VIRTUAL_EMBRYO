"""Synthetic QA only. Run after verifying the code commit on GitHub."""
import csv
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import audit
import metrics
import models
import run


class Checks(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(723)
        self.xyz = self.rng.normal(size=(42, 3))*[20, 6, 3]

    def test_split(self):
        early = run.panel("early", "anchor")
        targets = run.panel("target")
        other = run.panel("audit_only")
        self.assertEqual([len(x) for x in (early, targets, other)], [8, 9, 4])
        self.assertEqual(len(set(n for n, _ in early+targets+other)), 21)
        self.assertTrue(max(t for _, t in early) < min(t for _, t in targets))
        self.assertEqual([t for _, t in targets][::8], [15.75, 17.61])

    def test_pose_and_units(self):
        x = self.xyz
        y = x[::-1] + [50, 0, 0]
        m = metrics.measures(x, y)
        self.assertAlmostEqual(m["rigid_um"], 0.)
        self.assertAlmostEqual(m["body_um"], 50.)
        self.assertGreater(metrics.rigid_cost(x, x*1.5), 0.)
        self.assertGreater(metrics.rigid_cost(x, x*[-1, 1, 1]), 0.)
        self.assertEqual(models.match(x, x[::-1])[1], 0.)

    def test_static_and_springs(self):
        train = [models.Sample(t, self.xyz) for _, t in run.panel("early", "anchor")]
        p = models.forecasts(train, 1)
        self.assertEqual(set(p), set(models.BASE))
        for value in p.values():
            np.testing.assert_allclose(self.xyz, value, atol=1e-9)
        x = self.xyz
        free = 1.1*x
        np.testing.assert_allclose(models.spring(x, free, models.neighbors(x), 2., 0.), free)
        with self.assertRaises(ValueError):
            models.forecasts(train+[models.Sample(16., x)], 1)

    def test_molecular_branch_and_controls(self):
        a = [models.Sample(t, self.xyz*(1+t/80), self.rng.poisson(2, (42, 12)))
             for _, t in run.panel("early", "anchor")]
        p = models.forecasts(a, 10)
        q = models.forecasts([models.Sample(s.age, s.xyz) for s in a], 10)
        self.assertEqual(set(p), set(models.BASE + models.RNA))
        for k in q:
            np.testing.assert_allclose(p[k], q[k])
        for value in p.values():
            self.assertTrue(np.isfinite(value).all())
        a[0].counts = None
        with self.assertRaises(ValueError):
            models.forecasts(a, 10)

    def test_legacy_matrix_and_bootstrap(self):
        h = np.array([s[1] for s in run.panel("anchor", "target", "audit_only")])
        d = abs(h[:, None]-h[None, :])
        r = audit.diagnostics(d, list(range(len(h))), h)
        self.assertEqual(r["n_pairs"], 120)
        self.assertEqual(r["bins"]["4_to_8h"]["pairs"], 22)
        self.assertAlmostEqual(r["rho"], 1.)
        self.assertEqual(r["permutation_p"], .0001)
        short = audit.diagnostics(d[3:-2, 3:-2], list(range(11)), h[3:-2])
        self.assertIsNone(short["bins"]["4_to_8h"]["median_um"])

    def test_summary_unit(self):
        rows = [{"id": str(i), "method": m, "seed": s, "rigid_um": i+z}
                for i in range(9) for s in models.SEEDS for m, z in [("M2", 1), ("M1", 3)]]
        item = metrics.summary(rows)["contrasts"]["M2 vs M1"]
        self.assertEqual(item["wins"], 9)
        self.assertEqual(item["bootstrap95_um"], [-2., -2.])
        self.assertAlmostEqual(item["paired_sign_p"], 2/512)
        with self.assertRaises(ValueError):
            metrics.summary(rows[:-1])

    def test_git_guard(self):
        with patch.object(run, "git", side_effect=["https://github.com/CharithL/VIRTUAL_EMBRYO",
                                                  "a"*40, "", "b"*40+" refs/heads/main"]):
            with self.assertRaises(RuntimeError):
                run.check_remote("main")

    def test_synthetic_run_and_tamper_check(self):
        # Small simulated fixtures exercise both processes without using any real specimen.
        with tempfile.TemporaryDirectory() as tmp, patch.object(run, "N", 36):
            root = Path(tmp)
            args = SimpleNamespace(train=root/"train", target=root/"test", mode="geometry",
                                   rna_reason="simulated", out=root/"private")
            for loc, spec in [(args.train, run.panel("early", "anchor")),
                              (args.target, run.panel("target"))]:
                loc.mkdir()
                for name, t in spec:
                    np.savez(loc/(name+".npz"), id=name, xyz=self.xyz*(1.+t/70),
                             bin_id=np.arange(len(self.xyz)).astype(str))
            (args.train/"future.npy").touch()
            with self.assertRaises(ValueError):
                run.predict(args, "a"*40)
            (args.train/"future.npy").unlink()
            run.predict(args, "a"*40)
            args.pred, args.out = args.out, root/"scores"
            (root/"locks").mkdir()
            args.lock = root/"locks/synthetic.json"
            args.lock.write_bytes((args.pred/"lock.json").read_bytes())
            with patch.object(run, "HERE", root), patch.object(run, "git", return_value=""):
                run.score(args, "b"*40)
                scores = json.loads((args.out/"summary.json").read_text())
                self.assertEqual(len(scores["target_order"]), 9)
                with (args.out/"scores.csv").open() as f:
                    self.assertEqual(len(list(csv.DictReader(f))), 9*3*5)
                next(args.pred.glob("*.npy")).write_bytes(b"corrupt")
                with patch.object(run, "read_panel", side_effect=AssertionError("early read")):
                    with self.assertRaisesRegex(ValueError, "hash mismatch"):
                        run.score(args, "b"*40)


if __name__ == "__main__":
    unittest.main()
