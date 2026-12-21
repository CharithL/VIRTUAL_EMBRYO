import unittest
import numpy as np
import networks as nn
import trajectories as data
from base_h import g
from correction import features,restart,advance,supervise,gradient,mix,refine,windows


class Correction(unittest.TestCase):
    def test_head_and_grad(self):
        rng = np.random.default_rng(6)
        z = rng.normal(size=(14,9,13)).astype('f4')
        edges = rng.integers(0,14,(14,6))
        for arm in ('gru','graph'):
            net = g.initialize(arm,4005)
            h = features(net,z,edges)
            y,_,back = net.forward(z,edges,None)
            np.testing.assert_array_equal(y,h@net.w['out']+net.w['bias'])
            target = np.zeros_like(y)
            target[0,6] = .25
            keep = np.arange(len(y))<12
            grad,cost = gradient(h,y,target,keep)
            d = np.zeros_like(y)
            d[:,:3] = y[:,:3]
            d[:,6] = 1/(1+np.exp(-y[:,6]))-target[:,6]
            full,_ = back(d*keep[:,None]/12.)
            for k in grad:
                np.testing.assert_allclose(grad[k],full[k],atol=1e-6)
                self.assertFalse(grad[k][:,3:6].any())

    def labels(self,x,pred,truth,obs,split,keep=None):
        n = max(pred)+1
        target = np.zeros((len(obs),7))
        target[:,6] = split
        if keep is None:
            keep = np.ones(len(obs),bool)
        xyz = lambda v:np.column_stack((v,np.zeros((len(v),2))))
        return supervise(xyz(x),np.array(pred),np.array(truth),xyz(obs),target,keep,
                         np.arange(n+1)<n,True)

    def test_sisters(self):
        d,k = self.labels([3.,-3.],[0,0],[0,0],[-4.,4.],[0,0])
        np.testing.assert_allclose(d[:,0],[.25,-.25])
        self.assertTrue(k.all())

    def test_early_and_delayed(self):
        d,k = self.labels([0.,1.,3.],[0,1,1],[0,0,1],[4.,6.,3.],[0,0,1])
        np.testing.assert_allclose(d[:,0],[.5,.25,.25])
        np.testing.assert_allclose(d[:,6],[.25,0.,0.])
        self.assertTrue(k.all())
        d,k = self.labels([1.],[0],[0],[1.],[1])
        self.assertEqual(d[0,6],1.)

    def test_mask(self):
        d,k = self.labels([3.,-3.],[0,0],[0,0],[-4.,4.],[0,0],np.array([True,False]))
        self.assertFalse(k.any())
        d,k = self.labels([3.],[0],[0,0],[-4.,4.],[1,0])
        self.assertFalse(k.any())

    def test_simulated_steps(self):
        z = np.zeros((8,9,13),'f4')
        z[:,:,6] = 1.
        z[:,-1,7] = .4
        z[:,:,9] = 12/108.
        s = restart(z)
        self.assertEqual(s.step,12)
        y = np.zeros((8,7))
        y[:,0] = 1.
        y[:,6] = -10.
        y[0,6] = 2.
        y[0,4] = 1.
        t,surv,idx = advance(s,np.ones(8),y,0.)
        self.assertEqual(len(t.x),9)
        self.assertTrue(np.all(t.age[:2]==0) and np.all(t.age[2:]==11))
        np.testing.assert_equal(t.x[:2],[[1.,-1.,0.],[1.,1.,0.]])
        np.testing.assert_array_equal(surv[:2],[1.,1.])
        self.assertTrue((s.x==0).all())

    def test_mix(self):
        x,y = [g.initialize('gru',seed) for seed in (4006,4007)]
        z = mix(x,y)
        np.testing.assert_equal(z.w['out'][:,:6],x.w['out'][:,:6])
        np.testing.assert_equal(z.w['out'][:,6],y.w['out'][:,6])

    def test_matched_windows(self):
        table = np.zeros(8*15,dtype=data.ROW)
        frames = [(8*i,8*i+8) for i in range(15)]
        for j,(lo,hi) in enumerate(frames):
            table['z'][lo:hi,:,9] = (j%13)/108
            table['z'][lo:hi,:,6] = 1
            table['origin'][lo:hi] = np.arange(8)
            table['keep'][lo:hi] = True
        blocks = [[f] for f in frames]
        self.assertEqual(list(map(len,windows(table,blocks))),[12,1,2])
        for own in (False,True):
            net = g.initialize('gru',4005)
            before = {k:v.copy() for k,v in net.w.items()}
            stat = refine(net,0.,table,dict(fit=blocks),4005,own)
            self.assertEqual(stat['steps'],15)
            np.testing.assert_array_equal(before['input'],net.w['input'])
            self.assertTrue(np.any(before['out'][:,6]!=net.w['out'][:,6]))
            np.testing.assert_array_equal(before['out'][:,3:6],net.w['out'][:,3:6])
