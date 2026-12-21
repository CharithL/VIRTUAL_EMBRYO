import unittest
import numpy as np
from types import SimpleNamespace
from networks import ARMS,Net,inherit,block_loss,Adam
from trajectories import inputs,stream,initial,forecast,tr
from scoring_d import unpack,windows,passage
from drift import STEPS,partitions


def fixture():
    rng = np.random.default_rng(104)
    frames = []
    for i,n in enumerate((9,10,10)):
        z = rng.normal(size=(n,9,13))
        edges = np.array([rng.choice(np.delete(np.arange(n),j),6,replace=False) for j in range(n)])
        origin = np.arange(n)
        if i==1:
            origin[-1] = 0
        if i==2:
            origin[-1] = -1
        target = rng.normal(size=(n,7))
        target[:,6] = np.arange(n)%2
        frames.append((z,edges,rng.normal(size=(n,3)),origin,target,np.arange(n)!=4))
    return frames


def demo():
    x = np.random.default_rng(105).normal(size=(12,3))
    s = SimpleNamespace(x=x,age=np.ones(12),pace=13.,size=np.ones(12),t=9,
                        names=['node'+str(j) for j in range(12)])
    return s,(np.repeat(x[:,None],9,axis=1),np.ones((12,9)))


class Benchmark(unittest.TestCase):
    def test_all_gradients(self):
        rng = np.random.default_rng(109)
        frames = fixture()
        for arm in ARMS:
            net = Net(arm,np.float64)
            _,grad = block_loss(net,frames)
            self.assertEqual(set(net.w),set(grad))
            for key,w in net.w.items():
                with self.subTest(arm=arm,weight=key):
                    direction = rng.normal(size=w.shape)/np.sqrt(w.size)
                    eps = 1e-6
                    backup = w.copy()
                    w[:] = backup+eps*direction
                    plus = block_loss(net,frames)[0]
                    w[:] = backup-eps*direction
                    minus = block_loss(net,frames)[0]
                    w[:] = backup
                    self.assertAlmostEqual((plus-minus)/(2*eps),float((grad[key]*direction).sum()),delta=1e-6)

    def test_daughter_symmetry(self):
        frames = fixture()
        for arm in ARMS:
            model = Net(arm,np.float64)
            value,grads = block_loss(model,frames)
            for frame in frames:
                frame[4][:,3:6] *= -1
            other,alt = block_loss(model,frames)
            self.assertEqual(value,other)
            for k,v in grads.items():
                np.testing.assert_array_equal(v,alt[k])

    def test_step(self):
        for arm in ARMS:
            net = Net(arm,np.float64)
            frames = fixture()
            start,g = block_loss(net,frames)
            Adam(net).apply(net,g,1e-5)
            self.assertLess(block_loss(net,frames)[0],start)

    def test_permutation(self):
        z,e,p,*_ = fixture()[0]
        perm = np.random.default_rng(11).permutation(len(z))
        inv = np.argsort(perm)
        for arm in ARMS:
            net = Net(arm,np.float64)
            y = net.forward(z,e,p)[0]
            alt = net.forward(z[perm],inv[e[perm]],p[perm])[0]
            np.testing.assert_allclose(y[perm],alt,atol=1e-12)

    def test_memory_and_division(self):
        a = Net('world',np.float64)
        z,e,p,*_ = fixture()[0]
        pred,h,_ = a.forward(z,e,p)
        self.assertGreater(np.linalg.norm(pred-a.forward(z,e,p,h)[0]),0.)
        m = inherit(h,np.array([4,4,-1]))
        np.testing.assert_array_equal(m[0],m[1])
        self.assertFalse(m[-1].any())
        start = tr.start(demo())
        split = np.arange(12)==0
        idx,x,b = tr.branch(start.x,split,np.ones_like(start.x))
        next_state = tr.advance(start,idx,x,b)
        self.assertEqual(len(x),13)
        self.assertTrue((next_state.age[:2]==0).all())
        np.testing.assert_allclose(x[:2].mean(0),start.x[0])
        self.assertTrue((next_state.mask[:2,:-1]==0).all())

    def test_contacts(self):
        state = tr.start(demo())
        state.history[:] = 0.
        _,idx,prior = inputs(state,np.eye(3),np.zeros(3))
        self.assertFalse((idx==np.arange(len(idx))[:,None]).any())
        self.assertTrue(np.isfinite(prior).all())

    def test_rollout_no_names(self):
        case = demo()
        ref = case[0].x.copy()
        for arm in ARMS:
            net = Net(arm)
            net.w['bias'][0,6] = -15.
            arr,fail = forecast(case,ref,net,0.)
            self.assertEqual(fail,0)
            self.assertEqual(len(unpack(arr,len(ref))),STEPS)
            case[0].names.reverse()
            np.testing.assert_array_equal(arr,forecast(case,ref,net,0.)[0])

    def test_guard(self):
        case = demo()
        net = Net('linear')
        net.w['bias'][0,6] = 30.
        a,f = forecast(case,case[0].x,net,0.)
        self.assertEqual(f,6)
        seq = unpack(a,12)
        np.testing.assert_array_equal(seq[f-1][0],seq[-1][0])

    def test_frames(self):
        import pandas as pd
        case = demo()
        s = case[0]
        names = s.names[1:]+[s.names[0]+'a',s.names[0]+'p']
        x = np.vstack((s.x[1:],s.x[0]-1,s.x[0]+1))
        df = pd.DataFrame(x,columns=list('XYZ'))
        df['cell_name'],df['time'] = names,10
        frame = next(stream(case,df,s.x))
        self.assertEqual(frame['target'][:,6].sum(),1)
        self.assertTrue(frame['keep'].all())
        np.testing.assert_allclose(frame['target'][:,:3],0.,atol=1e-6)
        self.assertAlmostEqual(np.linalg.norm(frame['target'][0,3:6]),np.sqrt(3),places=5)

    def test_windows_and_split(self):
        self.assertEqual(windows(np.r_[np.ones(20),np.zeros(60),np.full(20,2.),np.ones(8)]),(1.,2.,1.))
        self.assertIsNone(passage([100,200,349],350))
        with self.assertRaises(ValueError):
            partitions(list(range(56)),list(range(28)))


if __name__=='__main__':
    unittest.main()
