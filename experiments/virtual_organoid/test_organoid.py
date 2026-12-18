import unittest
import numpy as np
import circuit as c
import growth as g
from measurements import verified, growth, recording
from run import forecast_rows,score


class TestOrganoid(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths=verified()
        cls.counts,cls.observations=growth(cls.paths)
        cls.train={d:r['observed_um'] for d,r in cls.observations.items() if d<=25}
        cls.theta,_=g.fit(cls.counts,cls.train)

    def test_no_later_training(self):
        with self.assertRaises(ValueError):
            g.fit(self.counts,dict(self.train) | {28:1.})
        a,_=g.fit(self.counts,self.train)
        changed={d:r['observed_um'] if d<=25 else 9999 for d,r in self.observations.items()}
        b,_=g.fit(self.counts,{d:r for d,r in changed.items() if d<=25})
        np.testing.assert_array_equal(a,b)

    def test_growth_and_lineage(self):
        h, cells=g.simulate(self.theta,101)
        self.assertEqual(len(h),43)
        self.assertTrue(np.all(np.linalg.norm(cells['pos'],axis=1)<=1+1e-12))
        self.assertTrue(np.all(np.diff(cells['born'])>=0))
        self.assertGreater(len(cells['born']),1)
        self.assertTrue(np.all((cells['founder']>=0)&(cells['founder']<g.FOUNDERS)))
        self.assertTrue(all(r['total']==r['S']+r['A']+r['N']==24000+r['divisions']-r['lost'] for r in h))
        self.assertTrue(all(v['clones']<=u['clones'] and v['N']>=u['N'] for u,v in zip(h,h[1:])))
        self.assertEqual(h[10]['N'],0)
        self.assertLess(abs(h[-1]['total']/g.expected(self.theta)[-1].sum()-1),.2)

    def test_reproducibility(self):
        h,p=g.simulate(self.theta,345)
        h2,p2=g.simulate(self.theta,345)
        self.assertEqual(h,h2)
        for k in p: np.testing.assert_array_equal(p[k],p2[k])

    def test_no_self_edges_or_immature_source(self):
        ages=np.array([0,1,3,30]*5)
        d=np.zeros((20,20))
        e=c.contacts(d,ages,d)
        self.assertFalse(np.diag(e).any())
        self.assertTrue((e.sum(axis=0)<=c.K).all())
        self.assertFalse(e[ages<2].any())
        self.assertFalse(e[:,ages<1].any())
        self.assertFalse(c.contacts(d+1200,ages,d).any())

    def test_recurrent_block(self):
        n=20
        a=np.zeros((n,n))
        age=np.ones(n)*40
        inh=np.arange(n)%5==0
        edges=c.contacts(a,age,a)
        left=c.window(edges,a,age,inh,56,42,block=True)
        right=c.window(edges&False,a,age,inh,56,42)
        np.testing.assert_array_equal(left,right)
        self.assertGreater(left.sum(),0)

    def test_causal_order(self):
        spikes=np.zeros((500,2),bool)
        spikes[10::20,0]=True
        spikes[11::20,1]=True
        e=~np.eye(2,dtype=bool)
        x=c.update(np.zeros((2,2)),e,spikes,'coupled',101,42)
        self.assertGreater(x[0,1],0)
        self.assertLess(x[1,0],0)
        self.assertFalse(c.update(x,e,spikes,'geometry',101,42).any())

    def test_recordings(self):
        measured=list(recording(self.paths))
        self.assertEqual(len(measured),240)
        self.assertTrue(all(b.shape==(200,16) for _,_,b in measured))
        self.assertIsNone(c.summary(np.zeros((200,16)))['mean_pair_corr'])
        self.assertAlmostEqual(c.summary(np.tile(np.arange(200)[:,None],(1,16)))['mean_pair_corr'],1)

    def test_forecast_scores(self):
        rows=forecast_rows(self.train,self.observations,g.radius(g.expected(self.theta).sum(axis=1),self.theta))
        self.assertEqual([r['day'] for r in rows if r['split']=='test'],[28,31,32,35,37,38,42])
        for r in rows:
            if r['split']=='test':r['simulated_um']=r['observed_um']
            else:r['simulated_um']=0
        self.assertEqual(score(rows)['simulated_um']['mae_um'],0)


if __name__=='__main__':
    unittest.main()
