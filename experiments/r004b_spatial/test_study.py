import unittest
from types import SimpleNamespace
import numpy as np
import pandas as pd
from movies import truth,completed,parent,snapshot
from atlas import register
from models import Network,objective
from cycles import PHI,law
from study import ospa,view


def frame(rows):
    return pd.DataFrame([(t,n,x,0.,0.,3.) for t,n,x in rows],
                        columns=['time','cell_name','X','Y','Z','diam'])


class Study(unittest.TestCase):
    def test_ospa(self):
        x = np.array([[0.,0,0],[3,4,0]])
        self.assertEqual(ospa(x,x[::-1]),0)
        self.assertEqual(ospa(x,x[:1]),5.)
        self.assertEqual(ospa(x[:1],x[1:]),5.)
        self.assertEqual(ospa(x,x+100),10.)

    def test_binary_and_lost(self):
        a = frame([(0,'ABal',1)]+[(t,n,2) for t in range(1,5) for n in ['ABala','ABalp']])
        s = SimpleNamespace(t=0,names=['ABal'])
        y,cloud = truth(a,s)
        self.assertEqual((len(y[0]),len(cloud)),(2,2))
        self.assertIsNone(truth(a.drop(index=1),s)[0][0])
        self.assertIsNone(truth(a[a.time!=2],s)[1])

    def test_cycle(self):
        a = frame([(0,'EMS',0),(1,'E',1),(1,'MS',0),(2,'E',5),(3,'Ea',6),(3,'Ep',7)])
        np.testing.assert_allclose(completed(a,'E'),[2.,0,0])
        self.assertIsNone(completed(a[a.time<3],'E'))
        self.assertEqual(parent('E'),'EMS')
        np.testing.assert_allclose(law(np.eye(2),PHI),[-PHI**3,-PHI**2])

    def test_landmark(self):
        a = frame([(t,'c'+str(i),i+t) for t,n in [(0,49),(1,52),(2,55)] for i in range(n)])
        _,s = view(a)
        self.assertEqual(s.t,1)
        a.loc[a.time>1,'X'] = -12000
        np.testing.assert_equal(s.hist,view(a)[1].hist)
        with self.assertRaises(ValueError):
            snapshot(a)

    def test_pose(self):
        rng = np.random.default_rng(11)
        x = rng.normal(size=(50,3))*[12,7,4]
        x -= x.mean(0)
        r,idx = register(x[::-1]+3,x)
        np.testing.assert_equal(idx,np.arange(len(x))[::-1])
        np.testing.assert_allclose(r,np.eye(3),atol=.02)

    def test_gradients_and_permutation(self):
        rng = np.random.default_rng(433)
        x = rng.normal(size=(7,5,13))
        adj = np.ones((7,7))/7
        mech = rng.normal(size=(7,3))
        y = rng.normal(size=(7,7))
        y[:,6] = np.arange(7)%2
        mask = np.ones(7,bool)
        for label in ['M6','M7','M8']:
            net = Network(label,width=6)
            data = (x,adj,mech)
            pred,back = net.forward(data)
            perm,_ = net.forward((x[::-1],adj[::-1,::-1],mech[::-1]))
            np.testing.assert_allclose(pred,perm[::-1],atol=1e-9)
            gradients = back(objective(pred,y,mask)[1])
            self.assertEqual(set(gradients),set(net.w))
            for k,w in net.w.items():
                v = rng.normal(size=w.shape)
                base = w.copy()
                def value(eps):
                    w[:] = base+eps*v
                    return objective(net.forward(data)[0],y,mask)[0]
                approx = (value(1e-6)-value(-1e-6))/2e-6
                w[:] = base
                self.assertAlmostEqual(approx,(gradients[k]*v).sum(),places=5,msg=label+k)


if __name__=='__main__':
    unittest.main()
