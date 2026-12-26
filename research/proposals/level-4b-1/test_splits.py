"""Checks on the Level 4B-0 split logic. Needs no ZSCAPE data.

    python -m unittest -v test_splits.py
"""
import os, sys, unittest
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from splits import gene_split, embryo_split, half_rank, CHALLENGE_TARGET_IDS


class TestGeneSplit(unittest.TestCase):
    def setUp(self):
        self.genes = [f"ENSDARG{i:011d}" for i in range(8153)]

    def test_deterministic(self):
        self.assertEqual(gene_split(self.genes), gene_split(list(self.genes)))

    def test_disjoint_and_complete(self):
        v, h = gene_split(self.genes)
        self.assertEqual(set(v) & set(h), set())
        # the synthetic IDs above happen to include three real challenge targets
        # (tbx16, phox2a, smo), which gene_split is meant to drop
        self.assertEqual(set(v) | set(h),
                         set(self.genes) - set(CHALLENGE_TARGET_IDS))

    def test_balanced(self):
        v, h = gene_split(self.genes)
        self.assertLessEqual(abs(len(v) - len(h)), 1)

    def test_order_independent(self):
        shuffled = list(self.genes)
        np.random.default_rng(0).shuffle(shuffled)
        self.assertEqual(gene_split(self.genes), gene_split(shuffled))

    def test_targets_excluded(self):
        with_targets = self.genes + list(CHALLENGE_TARGET_IDS)
        v, h = gene_split(with_targets)
        for t in CHALLENGE_TARGET_IDS:
            self.assertNotIn(t, v)
            self.assertNotIn(t, h)


class TestEmbryoSplit(unittest.TestCase):
    def setUp(self):
        self.embryos = [f"GAP14.{a}.{a}hpf-P2_{c}{n}"
                        for a in range(18, 38, 2)
                        for c in "ABCDEFGH" for n in range(1, 6)]

    def test_deterministic(self):
        self.assertEqual(embryo_split(self.embryos), embryo_split(list(self.embryos)))

    def test_disjoint_and_complete(self):
        tr, te = embryo_split(self.embryos)
        self.assertEqual(set(tr) & set(te), set())
        self.assertEqual(set(tr) | set(te), set(self.embryos))

    def test_fraction(self):
        tr, te = embryo_split(self.embryos, frac=0.75)
        # a hash threshold gives a binomial spread around frac, not an exact count
        self.assertAlmostEqual(len(tr) / len(self.embryos), 0.75, delta=0.06)

    def test_adding_an_embryo_does_not_move_the_others(self):
        tr, te = embryo_split(self.embryos)
        tr2, te2 = embryo_split(self.embryos + ["GAP14.18.18hpf-P2_Z9"])
        moved = (set(tr) - set(tr2)) | (set(te) - set(te2))
        self.assertEqual(moved - {"GAP14.18.18hpf-P2_Z9"}, set())


class TestHalfAssignment(unittest.TestCase):
    def setUp(self):
        self.cells = [f"AACGTT{i:06d}-1" for i in range(999)]

    def test_deterministic(self):
        self.assertEqual(half_rank(self.cells), half_rank(list(self.cells)))

    def test_near_equal_sizes(self):
        h = half_rank(self.cells)
        a = sum(1 for x in h.values() if x == 0)
        self.assertLessEqual(abs(a - (len(self.cells) - a)), 1)

    def test_every_cell_assigned_once(self):
        h = half_rank(self.cells)
        self.assertEqual(set(h), set(self.cells))
        self.assertTrue(all(v in (0, 1) for v in h.values()))

    def test_independent_of_input_order(self):
        shuffled = list(self.cells)
        np.random.default_rng(1).shuffle(shuffled)
        self.assertEqual(half_rank(self.cells), half_rank(shuffled))

    def test_halves_are_not_correlated_with_name_order(self):
        # a split that just alternated the ORIGINAL order would put all even
        # indices in A; the hash sort should destroy that
        h = half_rank(self.cells)
        by_pos = [h[c] for c in self.cells]
        alternating = [i % 2 for i in range(len(self.cells))]
        agree = sum(x == y for x, y in zip(by_pos, alternating)) / len(by_pos)
        self.assertLess(abs(agree - 0.5), 0.08)


if __name__ == "__main__":
    unittest.main(verbosity=2)
