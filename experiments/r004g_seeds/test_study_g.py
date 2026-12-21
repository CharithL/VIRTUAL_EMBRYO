import unittest
from types import SimpleNamespace
import numpy as np
import pandas as pd
from study_g import LAYOUT,LEARNED,SEEDS,nn,simple
from outcomes_g import errors,unpack,passage,summarize,contrasts


class Protocol(unittest.TestCase):
    def test_metrics(self):
        a = np.zeros((1,3))
        b = np.array([[3.,4.,0.],[50.,0.,0.]])
        np.testing.assert_allclose(errors(a,b),[7.5,5.,2.5,5.,1,-1])
        np.testing.assert_allclose(errors(b,a),[7.5,5.,2.5,5.,1,1])
        self.assertEqual(errors(a,b[1:])[1],10.)

    def test_baselines(self):
        x = np.zeros((50,3))
        c = (SimpleNamespace(x=x,speed=np.ones_like(x)),None)
        static,f = simple(c)
        self.assertEqual(f,0)
        self.assertEqual(len(unpack(static,50)[-1][0]),50)
        moved,f = simple(c,34)
        v = unpack(moved,50)
        self.assertEqual(passage([len(i) for i,_ in v],350),102)
        np.testing.assert_allclose(v[-1][0].mean(0),108.)
        self.assertEqual(f,0)

    def test_replicates(self):
        self.assertEqual(len(LAYOUT),93)
        rows = []
        for name,seed in LAYOUT:
            for k in range(21):
                score = (0.25 if name=='gru' else 1.)+k
                rows.append(dict(movie=k,model=name,seed=seed,ospa=score,matched=score,assignment=score,
                    penalty=0.,count_mae=0.,count_bias=0.,early=1.,drift=score-1,first100=score,
                    reached=1,observed_step=90,at350=score,at350_count=0.,at350_matched=score,
                    linked350=score,joint=1,time_mae=2.,time_bias=1.,after_followup=0,
                    final_count=360,final_bias=5,failure_step=0))
        d = pd.DataFrame(rows)
        seeds,s = summarize(d)
        self.assertEqual(len(seeds),93)
        self.assertEqual(s.set_index('model').loc['gru','first'],10)
        self.assertEqual(s.set_index('model').loc['gru','late'],10.25)
        c = contrasts(d)
        row = c.query("metric=='ospa' and left=='gru' and right=='atlas'").iloc[0]
        self.assertEqual((row.delta,row.movie_wins,row.seed_wins),(-.75,21,10))

    def test_labels(self):
        self.assertEqual(len(nn.ARMS),7)
        self.assertTrue(len(set(LAYOUT))==len(LAYOUT))
        self.assertEqual(len(SEEDS)*len(LEARNED),90)


if __name__=='__main__':
    unittest.main()
