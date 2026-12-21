import unittest
from types import SimpleNamespace
import numpy as np
from fusion import GRID,MIXES,choose,step,simulate,Model
from drift import Track,tr,evolve,STEPS
from study_f import settings
from scoring_d import windows,passage,unpack
from rollout import pack


class Dummy:
    def __init__(self,out):
        self.out = np.asarray(out,float)
    def forward(self,z,edges,prior):
        return np.tile(self.out,(len(z),1)),None,None


def demo():
    x = np.random.default_rng(7).normal(size=(10,3))
    s = tr.State(np.repeat(x[:,None],9,axis=1),np.ones((10,9)),np.arange(10),
                 np.ones(10),12.)
    eye = np.eye(3)
    track = Track(s,np.zeros(10,int),np.ones(10),eye,x.mean(0))
    table = SimpleNamespace(hazard=np.full((2,81),.1),child=np.array([[1,1],[1,1]]))
    table.propose = lambda state,*args:(np.full_like(state.x,.2),np.ones_like(state.x))
    # Deliberately extreme unused heads must not affect this combination.
    gru = Dummy([1.,-1.,2.,51.,51.,51.,-100.])
    graph = Dummy([90.,90.,90.,81.,81.,81.,np.log(9.)])
    return (track,eye),Model((None,table,None),{},None,(gru,0.),(graph,0.))


class Blend(unittest.TestCase):
    def test_selection(self):
        losses = {(a,b):a+b for a,b in GRID}
        best = choose(losses)
        self.assertEqual(best['free'],(0.,0.))
        self.assertEqual(best['fusion'],(.05,.10))
        self.assertEqual(best['no_gru'],(0.,.1))
        self.assertEqual(best['no_gnn'],(.05,0.))
        self.assertEqual(tuple(best),MIXES)
        tied = choose({pair:1. for pair in GRID})
        self.assertEqual(tied,best)
        with self.assertRaises(ValueError):
            choose({(0.,0.):0.})

    def test_calibration(self):
        scores = [(a-.15)**2+(b-.30)**2 for a,b in GRID]
        result = settings({k:scores for k in range(14)})
        self.assertEqual(result['choices']['fusion'],(.15,.30))
        self.assertEqual(result['choices']['best_gnn'],(0.,.30))
        self.assertEqual(result['choices']['best_gru'],(.15,0.))
        with self.assertRaises(ValueError):
            settings({0:scores})

    def test_separate_outputs(self):
        (t,r),m = demo()
        idx,x,born,labels,remain = step(t,r,m,.5,0.)
        self.assertFalse(born.any())
        np.testing.assert_allclose(x,t.state.x+[.6,-.4,1.1])
        np.testing.assert_allclose(remain,.9)
        idx,x,born,labels,remain = step(t,r,m,0.,1.)
        self.assertTrue(born.all() and (labels==1).all())
        np.testing.assert_allclose((x[::2]+x[1::2])/2.,t.state.x+.2)
        np.testing.assert_allclose(x[1::2]-x[::2],2.)
        np.testing.assert_array_equal(remain,np.ones(20))

    def test_rotation_and_history(self):
        (t,_),m = demo()
        r = np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,1.]])
        p = step(t,r,m,.5,1.)
        u = evolve(t,p,p[1])
        np.testing.assert_allclose(u.state.x[::2]+1,t.state.x+[.6,.6,1.1])
        self.assertTrue((u.state.age==0).all())
        self.assertTrue((u.state.mask[:,:-1]==0.).all())
        self.assertEqual(t.state.step,0)
        self.assertEqual(u.state.step,1)

    def test_survival(self):
        (t,r),m = demo()
        for j in range(7):
            p = step(t,r,m,0.,0.)
            self.assertEqual(p[2].all(),j==6)
            t = evolve(t,p,p[1])

    def test_ceiling(self):
        start,m = demo()
        seq,f = simulate(start,m,(.15,1.))
        self.assertEqual(f,7)
        self.assertEqual(len(seq),STEPS)
        self.assertEqual(len(seq[-1][0]),640)
        unpack(pack(seq),10)
        np.testing.assert_array_equal(seq[-1][1],seq[5][1])
        self.assertEqual(start[0].state.step,0)
        with self.assertRaises(ValueError):
            simulate(start,m,(.999,.999))

    def test_conditions(self):
        self.assertIsNone(passage([50,200,349],350))
        self.assertEqual(windows(np.r_[np.ones(20),np.zeros(60),np.full(20,3.),np.ones(8)]),(1.,3.,2.))


if __name__=='__main__':
    unittest.main()
