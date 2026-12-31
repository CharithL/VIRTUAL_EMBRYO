"""Further synthetic QA for the frozen models, scorer and decision rule. No real specimen. Run after the remote check."""
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np

import decide
import extra_controls
import metrics
import models
import run

EARLY = [t for _, t in run.panel("early", "anchor")]
LATE = [t for _, t in run.panel("target")]


def errors(cloud, seed, rna=False):
    """Fit on the eight early ages, score at the nine target ages. cloud(rng, t) draws a new invented animal."""
    rng = np.random.default_rng(seed)
    train = []
    for t in EARLY:
        x, c = cloud(rng, t)
        train.append(models.Sample(t, x, c if rna else None))
    truth = [cloud(rng, t)[0] for t in LATE]
    pred = models.forecasts(train, seed)
    return {m: float(np.mean([metrics.rigid_cost(p, y) for y in truth])) for m, p in pred.items()}, train, truth


def average(cloud, rna=False, seeds=(1, 2, 3)):
    runs = [errors(cloud, s, rna)[0] for s in seeds]
    return {m: float(np.mean([r[m] for r in runs])) for m in runs[0]}


def rod(rng, n=250, half=200., sd=15.):
    return np.column_stack((rng.uniform(-half, half, n), rng.normal(0, sd, n), rng.normal(0, sd, n)))


def shrinking(rate):
    def cloud(rng, t):
        return rod(rng) * [1 - rate * (t - 7.33), 1, 1], None
    return cloud


def two_types(rng, kind):
    a, b = np.where(kind, 5., .5)[:, None], np.where(kind, .5, 5.)[:, None]
    n = len(kind)
    return np.column_stack((rng.poisson(a, (n, 12)), rng.poisson(b, (n, 12))))


def crossing_bands(rng, t, n=320):
    """Alternating bands, marked by genes, move past each other. Position alone gives the wrong direction later on."""
    x = rng.uniform(-200, 200, n)
    band = np.floor((x + 200) / 50).astype(int) % 2 == 0
    y = np.where(band, 1., -1.) * (-20 + 4 * (t - 7.33)) + rng.normal(0, 5, n)
    return np.column_stack((x, y, rng.normal(0, 8, n))), two_types(rng, band)


def mixed_types(rng, t, n=320):
    """Two intermixed types. One contracts, the other stays. Genes name the type, position does not."""
    kind, x = rng.random(n) < .5, rng.uniform(-200, 200, n)
    x = np.where(kind, x * max(0., 1 - .1 * (t - 7.33)), x)
    return np.column_stack((x, rng.normal(0, 8, n), rng.normal(0, 8, n))), two_types(rng, kind)


class Geometry(unittest.TestCase):
    def test_translation_and_proper_rotation(self):
        x = np.random.default_rng(4).uniform(-1, 1, (60, 3)) * [200, 40, 30]
        a = np.deg2rad(3.)
        for i, j in ((0, 1), (0, 2), (1, 2)):
            r = np.eye(3)
            r[[i, j], [i, j]] = np.cos(a)
            r[i, j], r[j, i] = np.sin(a), -np.sin(a)
            y = x @ r + [30, -20, 10]
            self.assertLess(metrics.rigid_cost(x, y), 1e-6)
            self.assertGreater(metrics.measures(x, y)["body_um"], 1.)

    def test_springs(self):
        x = rod(np.random.default_rng(5), 150)
        nn = models.neighbors(x)
        # A uniform shift stretches nothing, so M5 must equal the driving forecast.
        np.testing.assert_allclose(models.spring(x, x + [5, -3, 2], nn, 2.71), x + [5, -3, 2], atol=1e-9)
        free = x * [.5, 1, 1]
        change = lambda p: np.abs(np.linalg.norm(p[nn] - p[:, None], axis=2) - np.linalg.norm(x[nn] - x[:, None], axis=2)).mean()
        self.assertLess(change(models.spring(x, free, nn, 2.71)), change(free))

    def test_age_and_gap_only_shift_the_whole_cloud(self):
        # Consequence of the registered linear model. The rigid score removes any uniform shift.
        rng = np.random.default_rng(6)
        train = [models.Sample(t, shrinking(.05)(rng, t)[0]) for t in EARLY]
        nn = [models.neighbors(s.xyz) for s in train]
        rows = models.transitions(train)
        self.assertEqual(len(rows), 17)
        geom = [models.local_features(s, n) for s, n in zip(train, nn)]
        older = [g.copy() for g in geom]
        older[-1][:, 0] += 5.
        d = models.drift(train, rows, older) - models.drift(train, rows, geom)
        self.assertLess(np.ptp(d, axis=0).max(), 1e-8)


class Motion(unittest.TestCase):
    def test_planted_motion_is_found(self):
        e = average(shrinking(.07))
        print("\nplanted motion", {k: round(v, 2) for k, v in e.items()})
        self.assertLessEqual(e["M1"], .9 * e["M0"])
        self.assertLessEqual(e["M2"], .9 * e["M0"])

    def test_no_motion_does_not_reach_the_registered_threshold(self):
        """A regression can smooth sampling noise and look a little better with no change at all. It must stay below 10%."""
        e = average(shrinking(0.))
        print("\nno motion", {k: round(v, 2) for k, v in e.items()})
        for m in ("M1", "M2", "M5"):
            self.assertGreater(e[m], .9 * e["M0"])


class ExtraControls(unittest.TestCase):
    def fitted(self, rate, seed):
        rng = np.random.default_rng(seed)
        cloud = shrinking(rate)
        train = [models.Sample(t, cloud(rng, t)[0]) for t in EARLY]
        twins = [cloud(rng, t)[0] for t in EARLY]
        truth = [cloud(rng, t)[0] for t in LATE]
        p = {**models.forecasts(train, seed), **extra_controls.fit(train, twins)}
        return {m: np.mean([metrics.rigid_cost(v, y) for y in truth]) for m, v in p.items()}

    def test_uniform_shrinkage_is_caught_and_the_still_control_stays_still(self):
        runs = [self.fitted(.07, s) for s in (1, 2, 3)]
        e = {m: float(np.mean([r[m] for r in runs])) for m in runs[0]}
        print("\nextra controls, planted motion", {k: round(v, 2) for k, v in e.items()})
        self.assertLessEqual(e["C_linear"], .9 * e["M0"])
        self.assertGreater(e["C_still"], .9 * e["M0"])

    def test_twin_bins_are_new(self):
        x = rod(np.random.default_rng(2), 90)
        stores = {"e": (x, np.random.default_rng(3).permutation(90), None)}
        with patch.object(run, "N", 36):
            a, b = run.sample(stores, "e", 9., 301226).xyz, extra_controls.twin(stores, "e", 301226)
            self.assertEqual(len(np.unique(np.vstack((a, b)), axis=0)), 72)
            with self.assertRaises(ValueError):
                extra_controls.twin({"e": (x[:60], np.arange(60), None)}, "e", 301226)

    def test_predict_and_score(self):
        with tempfile.TemporaryDirectory() as t, patch.object(run, "N", 36):
            root, rng = Path(t), np.random.default_rng(8)
            for loc, roles in (("train", ("early", "anchor")), ("target", ("target",))):
                (root / loc).mkdir()
                for name, age in run.panel(*roles):
                    np.savez(root / loc / (name + ".npz"), id=name, xyz=shrinking(.05)(rng, age)[0][:90], bin_id=np.arange(90).astype(str))
            run.predict(SimpleNamespace(train=root / "train", mode="geometry", rna_reason="simulated", out=root / "pred"), "a" * 40)
            extra_controls.predict(SimpleNamespace(train=root / "train", mode="geometry", out=root / "controls"), "a" * 40)
            (root / "locks").mkdir()
            (root / "locks/m.json").write_bytes((root / "pred/lock.json").read_bytes())
            (root / "locks/c.json").write_bytes((root / "controls/controls-lock.json").read_bytes())
            args = SimpleNamespace(pred=root / "pred", lock=root / "locks/m.json", controls=root / "controls",
                                   controls_lock=root / "locks/c.json", target=root / "target", out=root / "scored")
            with patch.object(run, "HERE", root), patch.object(run, "git", return_value=""):
                extra_controls.score(args, "b" * 40)
                s = json.loads((root / "scored/controls-summary.json").read_text())
                self.assertEqual(set(s["contrasts"]), {f"{a} vs {b}" for a, b in extra_controls.CONTRASTS})
                (root / "controls/C_still_301226.npy").write_bytes(b"corrupt")
                with patch.object(run, "read_panel", side_effect=AssertionError("early read")):
                    with self.assertRaisesRegex(ValueError, "hash mismatch"):
                        extra_controls.score(args, "b" * 40)


class Molecules(unittest.TestCase):
    def test_marked_spatial_domains_can_be_found(self):
        """Positive control. If this fails, a negative M3 on real data would mean nothing."""
        e = average(crossing_bands, rna=True)
        print("\nmarked bands", {k: round(v, 2) for k, v in e.items()})
        for other in ("M2", "M2_depth", "M3_shuffle"):
            self.assertLessEqual(e["M3"], .9 * e[other])

    def test_known_blind_spot_for_intermixed_types(self):
        """Documents a limit. Matching ignores RNA and RNA enters additively, so M3 and M4 miss type-specific motion."""
        e = average(mixed_types, rna=True)
        oracle = []
        for s in (1, 2, 3):
            _, train, truth = errors(mixed_types, s, rna=True)
            kind = train[-1].counts[:, :12].sum(1) > train[-1].counts[:, 12:].sum(1)
            f = max(0., 1 - .1 * (models.FORECAST_H - 7.33)) / (1 - .1 * (train[-1].age - 7.33))
            x = train[-1].xyz * np.column_stack((np.where(kind, f, 1.), np.ones(len(kind)), np.ones(len(kind))))
            oracle.append(np.mean([metrics.rigid_cost(x, y) for y in truth]))
        print("\nintermixed types", {k: round(v, 2) for k, v in e.items()}, "oracle", round(float(np.mean(oracle)), 2))
        self.assertLessEqual(np.mean(oracle), .9 * e["M2"])          # the genes do carry the answer
        for m in ("M3", "M4"):
            self.assertGreaterEqual(e[m], .95 * e["M2"])             # and the registered design cannot use it


class Inputs(unittest.TestCase):
    def setUp(self):
        self.rng = np.random.default_rng(9)
        self.x = rod(self.rng, 60)
        self.ids = np.array([f"{i}-s" for i in range(60)])
        self.c = self.rng.poisson(2, (60, 8))

    def test_row_order_and_joint_rows(self):
        def draw(p, c):
            return run.sample({"e": (self.x[p], self.ids[p].argsort(kind="stable"), c)}, "e", 9., 301226)
        p = self.rng.permutation(60)
        with patch.object(run, "N", 36):
            a, b = draw(np.arange(60), self.c), draw(p, self.c[p])
            wrong = draw(np.arange(60), self.c[p])
        np.testing.assert_array_equal(a.xyz, b.xyz)
        np.testing.assert_array_equal(a.counts, b.counts)
        self.assertTrue((a.counts != wrong.counts).any())

    def test_reader_refuses_bad_files(self):
        good = dict(id=np.array("e"), xyz=self.x, bin_id=self.ids, counts=self.c, genes=np.array([f"g{i}" for i in range(8)]))
        bad_x, dup = self.x.copy(), self.ids.copy()
        bad_x[3, 1], dup[1] = np.nan, dup[0]
        cases = [dict(xyz=bad_x), dict(xyz=self.x[:, :2]), dict(xyz=self.x * [1, 1, 0]), dict(bin_id=dup), dict(id=np.array("f")),
                 dict(counts=self.c.astype(float)), dict(counts=-self.c), dict(counts=self.c[:-1]), dict(bin_id=np.arange(60)),
                 dict(genes=np.array(["g0"] * 8)), dict(extra=np.zeros(3)), dict(xyz=self.x[:30], bin_id=self.ids[:30], counts=self.c[:30])]
        with tempfile.TemporaryDirectory() as t, patch.object(run, "N", 36):
            root = Path(t)
            np.savez(root / "e.npz", **good)
            run.read_panel(root, [("e", 9.)], True)
            for n, change in enumerate(cases):
                with self.subTest(case=n):
                    np.savez(root / "e.npz", **{**good, **change})
                    with self.assertRaises(ValueError):
                        run.read_panel(root, [("e", 9.)], True)
            np.savez(root / "e.npz", **{k: v for k, v in good.items() if k != "bin_id"})
            with self.assertRaises(ValueError):
                run.read_panel(root, [("e", 9.)], True)
            (root / "e.npz").unlink()
            with self.assertRaises(ValueError):
                run.read_panel(root, [("e", 9.)], True)


class Decision(unittest.TestCase):
    def table(self, m2, spread=0.):
        base = dict(M0=20., M0_medoid=21., M1=22., M5=20., M2=m2)
        rows = [{"id": f"t{i}", "method": m, "seed": s, "rigid_um": v + i + (spread * (-1) ** i if m == "M2" else 0.)}
                for i in range(9) for s in models.SEEDS for m, v in base.items()]
        return decide.decide(metrics.summary(rows))

    def test_rule(self):
        win = self.table(12.)
        self.assertTrue(win["primary"]["prioritize_replication"])
        self.assertFalse(win["primary"]["fragile"])
        near = self.table(19.)                       # better everywhere but by less than 10 percent
        self.assertFalse(near["primary"]["prioritize_replication"])
        noisy = self.table(14., 12.)
        self.assertTrue(noisy["primary"]["fragile"])
        self.assertEqual(win["secondary"]["M3"]["status"], "BLOCKED")
        self.assertEqual(win["secondary"]["M5"]["status"], "scored")


if __name__ == "__main__":
    unittest.main()
