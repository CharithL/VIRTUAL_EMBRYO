import unittest
import numpy as np
from trial_h import fingerprint,LAYOUT,label,ARMS,SEEDS,VARIANTS
from score_h import measure,contrast,METRICS
from drift import pack
import pandas as pd


class Trial(unittest.TestCase):
    def test_all(self):
        self.assertEqual(len(set(label(*k) for k in LAYOUT)),141)
        self.assertEqual(len(LAYOUT)*84,11844)

    def test_commitment(self):
        a = np.zeros((5,5))
        h = fingerprint(a)
        a[1,2] = 1.
        self.assertNotEqual(h,fingerprint(a))

    def test_perfect(self):
        x = np.arange(24,dtype=float).reshape(8,3)
        idx = np.arange(len(x))
        flags = np.ones(len(x),bool)
        truth = [(x,idx,flags)]*108
        arr = pack([(idx,x)]*108)
        metrics,frames = measure(arr,truth,8,np.full(108,8),95)
        self.assertEqual(len(frames),40)
        for k in ('drift','late','count_mae','linked350','reached'):
            self.assertEqual(metrics[k],0.)
        self.assertTrue(np.isnan(metrics['time_mae']))

    def test_decision(self):
        rows = []
        for fold in (1,2,3):
            for arm,seed,mode in LAYOUT:
                loss = 3.
                if mode=='joint':
                    loss = 1. if (fold!=3 or arm=='gru') else 4.
                rows.append(dict(model=arm,seed=seed,variant=mode,movie=fold,fold=fold,
                                 **{m:loss for m in METRICS}))
        d = contrast(pd.DataFrame(rows))
        p = d.query("metric=='late' and left=='joint' and right=='control'").set_index('model')
        self.assertTrue(p.loc['gru','consistent_gain'])
        self.assertFalse(p.loc['graph','consistent_gain'])
        self.assertEqual(p.loc['graph','movies_lower'],2)
        self.assertEqual(p.loc['gru','seeds_lower'],10)
