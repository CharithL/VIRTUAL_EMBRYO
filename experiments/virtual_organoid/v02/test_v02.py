import unittest
from run_v02 import a, f, ml, measurements, np, partition, SEEDS, CAL, readout


class Check(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.paths=measurements.verified()
        cls.data=ml.load_tracks(cls.paths['spikes.mat'].parent)
        cls.counts,radii=measurements.growth(cls.paths)
        cls.rs={d:r['observed_um'] for d,r in radii.items()}
        cls.t,_=a.fit(cls.counts,cls.rs)

    def test_splits(self):
        train,test=partition(self.paths)
        self.assertEqual((len(train),len(test)),(60,60))
        self.assertFalse(set(CAL)&set(SEEDS))
        self.assertTrue(all(r['quadrant'] in ('BL','BR') and r['window']>=30 for r in test))

    def test_source(self):
        self.assertEqual(len(self.data),64)
        self.assertEqual(len(set(c for c,_ in self.data)),4)
        self.assertTrue(all(len(p)==7 for p in self.data.values()))

    def test_fitting_guard(self):
        with self.assertRaises(ValueError):
            a.fit(self.counts,dict(self.rs)|{50:1000})
        with self.assertRaises(ValueError):
            ml.predict(self.rs,25,[42],{})

    def test_forecast_causality(self):
        train={k:v for k,v in self.rs.items() if k<=25}
        models=ml.learn(self.data)
        single=ml.predict(train,25,[42],models)
        many=ml.predict(train,25,[28,31,42],models)
        self.assertEqual(single[42],many[42])
        self.assertEqual(set(single[42]),set(ml.METHODS))

    def test_105_days(self):
        h,p=a.lineage(self.t,101)
        self.assertEqual(len(h),106)
        self.assertTrue(all(r['total']==r['S']+r['A']+r['N']==24000+r['divisions']-r['lost'] for r in h))
        self.assertGreater(h[105]['N'],h[42]['N'])
        self.assertTrue(np.all(np.diff(p['born'])>=0))
        self.assertTrue(np.all(np.linalg.norm(p['start'],axis=1)<=1+1e-9))
        self.assertEqual(a.rates(42,1e6,self.t),a.rates(43,1e6,self.t))

    def test_repulsion(self):
        pts=np.array([[-1.,0,0],[1.,0,0]])
        q,k,move=a.relax(pts,100.)
        self.assertEqual(k,1)
        self.assertTrue(0<move<=12.)
        self.assertTrue(q[1,0]>1.)
        np.testing.assert_allclose(q.sum(axis=0),0)
        q,_,_=a.relax(np.array([[99.,0,0],[100.,0,0]]),100.)
        self.assertTrue(np.all(np.linalg.norm(q,axis=1)<=100))

    def test_kinetics(self):
        x,y=f.chemistry(1.,True)
        x2,y2=f.chemistry(x,True)
        self.assertAlmostEqual(x+y,1.)
        self.assertLess(y2,y)
        x3,y3=f.chemistry(x2,False)
        self.assertTrue(x2<x3<1 and y3==0.)
        for _ in range(1000):
            x3,_=f.chemistry(x3,True)
        self.assertTrue(0<x3<1)

    def test_observation(self):
        fired=np.zeros((500,4),bool)
        fired[4::100,:]=True
        grid=f.observe(fired,np.zeros((4,3)),10.,4)
        self.assertEqual(grid.sum(),fired.sum())
        self.assertEqual(grid.shape,(20,16))
        v=np.ones((1200,64),dtype=int)
        _,det=readout(1,'joint',{49:v},1.)
        self.assertEqual(det[0]['active_channels'],64)

    def test_repeat(self):
        x=np.arange(8)+40
        e=np.eye(8,k=1,dtype=bool)
        args=(9,x,x<41,e,np.zeros((8,8)),np.zeros(8),104,60)
        s,available,release=f.epoch(*args)
        np.testing.assert_array_equal(s,f.epoch(*args)[0])
        self.assertTrue(0<available<1 and release>0)


if __name__=='__main__':
    unittest.main()
