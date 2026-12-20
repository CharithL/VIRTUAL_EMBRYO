"""Synthetic checks only. No scientific input files used."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import numpy as np

from data import EARLY, LATE, count, read_counts
from forecast import models, PAIRS, groups, transferred_phase
from score import by_fish, contrast_stats, validate


class Tests(unittest.TestCase):
    def test_time_boundary(self):
        with self.assertRaises(ValueError):
            models(np.ones((16,6)))
        with TemporaryDirectory() as td:
            p=Path(td)/"table.csv"
            p.write_text("sheet_row,cell,0,6,12,18,24,30\n")
            with self.assertRaisesRegex(ValueError,"time columns"):
                read_counts(p,EARLY)

    def test_lock(self):
        with TemporaryDirectory() as td:
            p=Path(td)
            (p/"forecast.json").write_text("{}")
            with self.assertRaisesRegex(ValueError,"hash"):
                validate(p, "0"*64)

    def test_known_trends(self):
        t=np.array(EARLY+LATE)/24.0
        wave=4*np.sin(t*2*np.pi)-3*np.cos(t*2*np.pi)
        for name,y in [("M0",np.full(9,11.0)), ("M1",10+20*t),
                       ("M2",40-30*2**(-t)), ("M3",30+10*t+wave), ("M4",60-40*2**(-t)+wave)]:
            np.testing.assert_allclose(models(y[None,:5])[name][0],y[5:],atol=1e-10)

    def test_nonnegative(self):
        self.assertEqual(count(0),0)
        for bad in (-1, None, 0.25, np.nan):
            with self.assertRaises(ValueError):
                count(bad)
        declining=np.array([[4,3,2,1,0]])
        np.testing.assert_allclose(models(declining)["M1"],0,atol=1e-10)

    def test_weight(self):
        self.assertEqual(len(set(PAIRS)),120)
        for pair in PAIRS:
            self.assertEqual(len(groups(pair)),15)
            self.assertEqual(sorted(i for g in groups(pair) for i in g),list(range(16)))
        self.assertAlmostEqual(by_fish(np.array([3,9]+[0]*14),(0,1)).mean(),6/15)

    def test_other_fish(self):
        # Changing an arbor's sibling cannot change the transferred phase prediction for it.
        y = np.arange(80,dtype=float).reshape(16,5)+20
        v=transferred_phase(y,(0,1))
        y[1,1] += 50
        other=transferred_phase(y,(0,1))
        self.assertAlmostEqual(v[0],other[0])
        self.assertFalse(np.allclose(v[2:],other[2:]))

    def test_paired_resampling(self):
        idx=np.random.default_rng(3).integers(15,size=(32,15))
        for stat in contrast_stats(np.full((15,1),-3.0),idx):
            self.assertAlmostEqual(stat[0],-3.0)


if __name__=="__main__":
    unittest.main()
