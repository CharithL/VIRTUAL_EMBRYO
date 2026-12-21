import unittest
from base_h import roster, SEEDS, ARMS, g


class Base(unittest.TestCase):
    def test_splits(self):
        keys = list(range(84))
        groups = roster(keys,list(range(84,105)))
        self.assertEqual(len(groups),3)
        for fit,cal,held in groups.values():
            self.assertEqual(tuple(map(len,(fit,cal,held))),(42,14,28))
            self.assertEqual(set(fit+cal+held),set(keys))
        self.assertEqual(sorted(k for a,b,h in groups.values() for k in h),keys)
        with self.assertRaises(ValueError):
            roster(keys,[5])

    def test_budget(self):
        self.assertEqual((len(SEEDS),len(g.RATES),ARMS),(10,8,('gru','graph')))
