import unittest
import numpy as np
from fit_g import partition,initialize,RATES,SEEDS,nn


class Fit(unittest.TestCase):
    def test_partition(self):
        split = dict(fit=list(range(84)),evaluation=list(range(84,105)))
        a,b,c = partition(split)
        self.assertEqual([len(x) for x in (a,b,c)],[63,21,21])
        split['evaluation'][2] = 1
        with self.assertRaises(ValueError):
            partition(split)

    def test_seeds(self):
        for model in nn.ARMS:
            w = initialize(model,4005).w
            alt = initialize(model,4006).w
            back = initialize(model,4005).w
            self.assertTrue(any(np.any(w[k]!=alt[k]) for k in w))
            for k in w:
                np.testing.assert_array_equal(w[k],back[k])

    def test_schedule(self):
        self.assertEqual(len(SEEDS),10)
        self.assertEqual(RATES,(.002,.002,.002,.002,.001,.001,.0005,.0005))


if __name__=='__main__':
    unittest.main()
