import json
from pathlib import Path
import unittest
import numpy as np
import pandas as pd
from .methods import folds, history, pairing, exchange, network, tokens
from .run import losses
from study import view
from models import features


class ExchangeTest(unittest.TestCase):
    def test_folds(self):
        original = json.loads(Path('audit/split.json').read_text())
        seen = []
        for a,b in folds(original):
            self.assertEqual((len(a),len(b)), (56,28))
            self.assertFalse(set(a)&set(b))
            self.assertFalse(set(a+b)&set(original['evaluation']))
            seen.extend(b)
        self.assertEqual(seen,original['fit'])

    def test_pairing(self):
        rows = dict(a=(50,1), b=(50,3), c=(50,4), d=(50,6), e=(51,1))
        self.assertEqual(pairing(rows,2), [('a','b'),('c','d')])
        self.assertEqual(pairing(rows,1), [('b','c')])
        self.assertEqual(pairing(rows,0), [])
        rows.update(f=(51,1))
        self.assertEqual(pairing(rows,0), [('e','f')])
        self.assertEqual(pairing(dict(reversed(list(rows.items()))),2), pairing(rows,2))

    def test_pose_offset_and_translation(self):
        rot = np.array([[0.,1,0],[-1,0,0],[0,0,1]])
        a = dict(pose=np.eye(3), pred=dict(net=np.array([[3.,1,0],[2,0,0]]),
                                         net_timing=np.array([[3.,0,0],[2,0,0]])))
        b = dict(pose=rot, pred=dict(net=np.array([[12.,0,0],[11,0,0]]),
                                    net_timing=np.array([[10.,0,0],[10,0,0]])))
        out = exchange(a,b,[0,1],[1,0],'net','timing')
        np.testing.assert_allclose(out, [[3,1,0],[2,2,0]])
        out = exchange(a,b,[0,1],[1,0],'net','timing',True)
        np.testing.assert_allclose(out.mean(0),a['pred']['net'].mean(0))
        np.testing.assert_allclose(exchange(a,a,[0,1],[0,1],'net','timing'), a['pred']['net'])

    def test_history_masks_and_future(self):
        rows = [(t,'N'+str(i),i+t,t,i%3,3.) for t in range(10) for i in range(49+(t>=8))]
        frame = pd.DataFrame(rows,columns=['time','cell_name','X','Y','Z','diam'])
        def sample(df):
            pre,s = view(df)
            h = history(pre,s)
            return s, h
        s,h = sample(frame)
        self.assertEqual(s.t,8)
        frame.loc[frame.time>8,'X'] += 500
        _, other = sample(frame)
        np.testing.assert_equal(h[0],other[0])
        with self.assertRaises(ValueError):
            history(frame,s)
        frame.loc[frame.time<8,'X'] += 500
        u, moved = sample(frame)
        for steps in (5,9):
            plain = tokens(s, np.eye(3), h, steps, False)
            masked = tokens(s, np.eye(3), h, steps, True)
            altered = tokens(u, np.eye(3), moved, steps, True)
            for left,right in zip(masked,altered):
                np.testing.assert_array_equal(left,right)
            np.testing.assert_equal(plain[0][:,-5:],features(s,np.eye(3))[0])
            self.assertFalse(np.array_equal(plain[0],masked[0]))
            for family in ('M6','M7'):
                net = network(family,steps)
                output, backward = net.forward(plain)
                self.assertEqual(output.shape,(50,7))
                grads = backward(np.ones_like(output))
                self.assertEqual(grads['inp'].shape,net.w['inp'].shape)

    def test_errors(self):
        np.testing.assert_equal(losses([[0,0,0]], np.array([[0,3,4]])), [5.])
        with self.assertRaises(ValueError):
            losses([[np.nan,0,0]], np.zeros((1,3)))
