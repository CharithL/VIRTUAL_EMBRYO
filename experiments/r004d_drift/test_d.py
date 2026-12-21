import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
import numpy as np
import drift as d
from scoring_d import windows,unpack,passage,ospa
from study_d import save,load


class Drift(unittest.TestCase):
    def test_folds(self):
        fit,cal = d.partitions(list(range(56)),list(range(56,84)))
        self.assertEqual(len(set(fit)|set(cal)),56)
        with self.assertRaises(ValueError):
            d.partitions(list(range(56)),list(range(55,83)))

    def test_endpoints(self):
        x = np.r_[np.ones(20),np.zeros(60),np.full(20,4.),np.full(8,9.)]
        self.assertEqual(windows(x),(1.,4.,3.))
        self.assertIsNone(passage([5,7,10],11))
        self.assertEqual(passage([5,7,10],6),2)
        self.assertEqual(ospa(np.zeros((2,3)),np.zeros((1,3))),5.)

    def test_bound(self):
        x = np.zeros((2,3,8))
        x[1,:,:] = 100.
        out = d.correction(x,np.ones(8))
        np.testing.assert_allclose(np.linalg.norm(out,axis=1),[0.,.5])

    def test_feedback(self):
        errors = d.Errors()
        f = np.zeros((3,3,8))
        f[:,0,0] = 1.
        for j in range(d.STEPS):
            errors.add(j,np.zeros((3,3)),np.array([1,2,2]),f,
                       np.ones((4,3)),{1:0,2:1})
        h = errors.fit()
        np.testing.assert_array_equal(h['matched'],np.full(4,27))
        np.testing.assert_allclose(h['scale'],np.exp(.5))
        self.assertTrue((h['coef'][:,0]>0).all())

    def test_ancestry(self):
        a = d.pack([(np.array([0,0]),np.zeros((2,3)))]+
                   [(np.arange(2),np.zeros((2,3)))]*(d.STEPS-1))
        np.testing.assert_array_equal(unpack(a,1)[-1][1],[0,0])
        a[3,1] = 0
        with self.assertRaises(ValueError):
            unpack(a,1)

    def test_recurrent(self):
        from types import SimpleNamespace
        rng = np.random.default_rng(123)
        x = rng.normal(size=(10,3))
        names = list('abcdefghij')
        records = d.tr.Records()
        for n,pt in zip(names,x):
            records.add(n,0,1,False,pt,np.zeros(3),np.zeros(3),())
        s = SimpleNamespace(x=x,names=names,age=np.ones(10),size=np.ones(10),pace=1.)
        case = s,(np.repeat(x[:,None],9,axis=1),np.ones((10,9)))
        model = dict(zip(names,x)),d.tr.Schedule(records),d.network('M6',9)
        h = dict(coef=np.zeros((4,8)),scale=np.ones(d.STEPS),matched=np.ones(4),rows=np.ones(4))
        heads = dict(rollout=h,teacher=h)
        with TemporaryDirectory() as tmp:
            p = Path(tmp)/'model.npz'
            save(p,model,heads)
            m,g = load(p)
        base = d.predict(case,model,heads,'base')[0]
        np.testing.assert_array_equal(base,d.predict(case,m,g,'joint')[0])
        g['rollout']['coef'][:,4] = .1
        changed = d.predict(case,m,g,'rollout')[0]
        self.assertFalse(np.array_equal(changed,base))
        np.testing.assert_array_equal(case[1][0][:,-1],x)


if __name__=='__main__':
    unittest.main()
