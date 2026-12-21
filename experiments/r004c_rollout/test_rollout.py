import unittest
from types import SimpleNamespace
from pathlib import Path
import json
import numpy as np
import pandas as pd
from transition import State,advance,branch,links,encode,next_step,Records,Schedule
from rollout import pack,unpack,STEPS
from experiment import prepare,PREV
from scoring import linked_error,passage,split_scores
from exchange.methods import folds


class Checks(unittest.TestCase):
    def test_prefix(self):
        rows = [(j,'N'+str(i),i,j,i%3,4.) for j in range(12) for i in range(49+(j>=8))]
        a = pd.DataFrame(rows,columns=['time','cell_name','X','Y','Z','diam'])
        s,h = prepare(a)
        b = a[a.time<9].copy()
        b.loc[len(b)] = (10,'impossible',1000,2000,-500,900)
        u,z = prepare(b)
        self.assertEqual(s.t,8)
        np.testing.assert_equal(h[0],z[0])
        np.testing.assert_equal(s.x,u.x)
        np.testing.assert_equal(s.age,u.age)

    def test_first_split(self):
        x = np.zeros((3,3))
        idx,y,born = branch(x,np.array([True,False,False]),np.ones_like(x))
        np.testing.assert_equal(idx,[0,0,1,2])
        np.testing.assert_equal(y[:2],[[-1.,-1,-1],[1,1,1]])
        state = State(np.zeros((3,9,3)),np.ones((3,9)),np.full(3,8),np.ones(3),9.)
        nxt = advance(state,idx,y,born)
        np.testing.assert_equal(nxt.age,[0,0,9,9])
        np.testing.assert_equal(nxt.mask[0],[0]*8+[1])
        np.testing.assert_equal(nxt.history[:,-1],y)

    def test_linked_vs_geometry(self):
        x = np.array([[0.,0,0],[7,0,0]])
        ids = np.arange(2)
        self.assertEqual(linked_error(x,ids,x[::-1],ids,np.ones(2,bool)),7.)
        p,b,v = links(['Ea','Eb'],['Eaa','Eap','Eb'])
        np.testing.assert_equal(p,[0,0,1])
        np.testing.assert_equal(v,[True,True])
        self.assertFalse(links(['Ea'],['Eaa'])[2][0])

    def test_lineage_stop_and_clock(self):
        x = np.zeros((3,3))
        first = (np.array([0,0,1]),x)
        a = unpack(pack([first]+[(np.arange(3),x)]*(STEPS-1)),2)
        np.testing.assert_equal(a[-1][1],[0,0,1])
        self.assertEqual(passage([51,99,102,104]),3)
        self.assertIsNone(passage([50,98]))
        y = [(x,p,np.ones(2,bool)) for x,p in a]
        self.assertEqual(split_scores(y,a,2,STEPS)['exact'],1)
        with self.assertRaises(ValueError):
            unpack(pack([first]*STEPS),2)

    def test_feedback_and_mask(self):
        h = np.random.default_rng(7).normal(size=(8,9,3))
        s = State(h,np.ones((8,9)),np.zeros(8,int),np.ones(8),5)
        plain = encode(s,np.eye(3),False)[0]
        masked = encode(s,np.eye(3),True)[0]
        h[:,:-1] += 13
        np.testing.assert_equal(encode(s,np.eye(3),True)[0],masked)
        self.assertFalse(np.array_equal(plain,encode(s,np.eye(3),False)[0]))
        rec = Records()
        rec.add('AB',0,0,True,np.zeros(3),np.zeros(3),np.ones(3),('ABa','ABp'))
        atlas = Schedule(rec)
        advanced,names,survival,idx = next_step(s,np.zeros(8,int),np.ones(8),np.eye(3),
                                                s.x.mean(0),(atlas,{}),'atlas')
        self.assertEqual(len(advanced.x),16)
        np.testing.assert_equal(survival,np.ones(16))
        self.assertEqual(len(encode(advanced,np.eye(3),False)[1]),16)

    def test_train_only(self):
        split = json.loads((PREV/'audit/split.json').read_text())
        seen = []
        for fit,held in folds(split):
            self.assertEqual((len(fit),len(held)),(56,28))
            self.assertFalse(set(fit)&set(held))
            self.assertFalse(set(fit+held)&set(split['evaluation']))
            seen.extend(held)
        self.assertEqual(seen,split['fit'])
