import json
from pathlib import Path
import unittest
import numpy as np
from types import SimpleNamespace
from exchange.methods import folds
from .learn import inner_parts, combine, recenter, movement, bounded_fit, swap, centers


class HybridTests(unittest.TestCase):
    def test_nested_movies(self):
        split = json.loads(Path('audit/split.json').read_text())
        for train,held in folds(split):
            seen = []
            for a,b in inner_parts(train):
                self.assertEqual((len(a),len(b)),(42,14))
                self.assertFalse(set(a)&set(b))
                self.assertFalse(set(a+b)&set(held+split['evaluation']))
                seen.extend(b)
            self.assertEqual(seen,train)

    def test_weight_recovery_and_bounds(self):
        rng = np.random.default_rng(104)
        x = rng.normal(size=(150,3,2))
        weights = np.ones(len(x))/len(x)
        np.testing.assert_allclose(bounded_fit(x,x@[.21,.72],weights),[.21,.72],atol=1e-6)
        y = bounded_fit(x,x@[-.3,1.5],weights)
        self.assertTrue(np.all((0<=y)&(y<=1)))

    def test_limits(self):
        a = np.zeros((4,3))
        p = dict(A=a,T=a+3,G=a+5)
        for alpha,beta,want in [(0,0,0),(1,0,3),(1,1,5),(0,1,2),(.5,.5,2.5)]:
            fit = dict(a=alpha,b=beta,timing=.2,blend=.5,ridge=np.zeros(8))
            pts,home,resid = combine(p,fit,np.zeros((4,3,8)))
            np.testing.assert_allclose(pts['hybrid'],want)
            np.testing.assert_allclose(home+resid,pts['hybrid'])
            np.testing.assert_allclose(pts['half'],pts['blend'])

    def test_division_preserved(self):
        sets = [np.array([[1.,2,0],[3.,4,0]]),np.array([[8,9,0]])]
        p = np.array([[10.,2,3],[3,4,5]])
        moved = recenter(sets,p)
        np.testing.assert_allclose(centers(moved),p)
        np.testing.assert_allclose(moved[0][1]-moved[0][0],sets[0][1]-sets[0][0])
        self.assertEqual([len(g) for g in moved],[2,1])

    def test_motion_mask_and_shift(self):
        x = np.random.default_rng(77).normal(size=(10,3))
        hist = np.repeat(x[:,None],9,axis=1)
        hist[:,0] += 80
        mask = np.ones((10,9))
        mask[:,0] = 0
        cases = {0:(SimpleNamespace(x=x),(hist,mask))}
        np.testing.assert_allclose(movement(cases,0),0)
        hist[:,7] -= 1
        v = movement(cases,0)
        np.testing.assert_allclose(v[:,:,:2],1)
        shifted = {0:(SimpleNamespace(x=x+12),(hist+12,mask))}
        np.testing.assert_allclose(movement(shifted,0),v,atol=1e-12)

    def test_swap_rotation(self):
        r = np.array([[0.,1,0],[-1,0,0],[0,0,1.]])
        p = np.array([[1.,3,2]])
        np.testing.assert_allclose(swap(p,p,np.eye(3),r),[[-2.,4,4]])
        np.testing.assert_allclose(swap(p,p,r,r),2*p)
