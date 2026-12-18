import unittest
import copy
from run_v03 import load,dev,act,pred
import numpy as np


class V03(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tracks,cls.roi,cls.mea=load()

    def test_input_alignment(self):
        self.assertEqual(len(self.tracks),64)
        self.assertEqual(len(self.mea),240)
        self.assertEqual([x.shape for x in self.roi],[(120,25),(25,2),(25,)])
        self.assertTrue(all(np.isfinite(x).all() for x in self.roi))

    def test_no_backward_imputation(self):
        data=dev.stages()
        self.assertIsNone(dev.inputs(data,64)['cell_day'])
        self.assertEqual(dev.inputs(data,93)['cell_day'],None)
        self.assertEqual(dev.inputs(data,161,121)['gene_day'],60)
        self.assertEqual(dev.inputs(data,161)['gene_day'],150)
        with self.assertRaises(ValueError):
            dev.estimate(data,[34,64,99],99)

    def test_no_future_electrical_label(self):
        d=dev.stages()
        for age in [99,120,161]:
            prior=[i for i in d['rate'] if i<age]
            changed=copy.deepcopy(d)
            for series in changed.values():
                for k in list(series):
                    if k>=age:
                        series[k]=1e6
            self.assertEqual(dev.estimate(d,prior,age),dev.estimate(changed,prior,age))

    def test_stale_inputs(self):
        d=dev.stages()
        original=dev.estimate(d,[34,64,99,120],161)['previous_only']
        d['ntrk2'][150]=7000.
        self.assertEqual(original,dev.estimate(d,[34,64,99,120],161)['previous_only'])

    def test_no_test_outcome_in_growth(self):
        base=pred.anatomy(self.tracks)[0]
        h=copy.deepcopy(self.tracks)
        c,i=next(iter(h))
        h[c,i][30]*=10
        alt=pred.anatomy(h)[0]
        checked=0
        for r,z in zip(base,alt):
            if r['organoid']==i and r['day']==30:
                checked+=1
                for k in ('radii','line_median','shared','radii_line'):
                    self.assertEqual(r[k],z[k])
        self.assertEqual(checked,2)

    def test_no_future_fluorescence(self):
        raw,coords,area=self.roi
        x,y,t=pred.calcium_design(*self.roi)
        alt=raw.copy()
        alt[100:]*=2
        z,_,_=pred.calcium_design(alt,coords,area)
        np.testing.assert_array_equal(x[t<=100],z[t<=100])
        self.assertEqual(int((t>=80).sum()),200)

    def test_train_clock(self):
        data=np.vstack([b for q,w,b in self.mea if q=='TL'])
        with self.assertRaises(ValueError):
            act.fit(data)
        model=act.fit(data[:6000])
        self.assertEqual(sum(len(b) for b in model['bank']),6000)
        np.testing.assert_allclose(model['trans'].sum(1),1.)
        self.assertTrue(all(0<=v<=1 for v in act.proper_score(model,data[6000:]).values()))

    def test_state_thresholds(self):
        a=np.zeros((8,16),int)
        a[:,0]=[0,1,2,4,5,19,20,99]
        self.assertEqual(act.state(a).tolist(),[0,1,2,2,3,3,4,4])

    def test_zero_event_chain(self):
        a=np.zeros((6000,16),int)
        model=act.fit(a)
        self.assertTrue(np.isfinite(model['trans']).all())
        np.testing.assert_array_equal(act.synth(model,np.random.default_rng(6),'markov'),a)

    def test_repeatable(self):
        g=np.vstack([b for q,w,b in self.mea if q=='BR' and w<30])
        mod=act.fit(g)
        rng=lambda:np.random.default_rng(42)
        np.testing.assert_array_equal(act.synth(mod,rng(),'markov'),act.synth(mod,rng(),'markov'))


if __name__=='__main__':
    unittest.main()
