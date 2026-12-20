import unittest
import tempfile
from pathlib import Path
import numpy as np
from d import (fixed, fit, tree, verify, cross, codehash, sha, dump, SOURCE,
               MODELS, NAMES)
from evaluate import paired, pct


class Tests(unittest.TestCase):
    def test_geometry(self):
        t = tree("1 3 0 0 0 1 -1\n2 3 1 0 0 1 1\n3 3 1 1 0 1 2\n4 3 1 0 1 1 2")
        self.assertEqual([t[k] for k in ['L','tips','branches','forks']],[3,2,3,1])
        self.assertAlmostEqual(t['hull'],1/6)
        self.assertAlmostEqual(tree("1 1 0 0 0 1 -1\n2 1 4 0 0 1 1")['spread'],4/np.sqrt(12))
        with self.assertRaises(ValueError):
            tree("1 3 0 0 0 1 -1\n2 3 0 0 0 1 3\n3 3 1 1 0 1 2")

    def test_baselines(self):
        self.assertAlmostEqual(fixed(dict(L1=1,L2=2,L3=3))['M1'],4)
        self.assertAlmostEqual(fixed(dict(L1=1,L2=3,L3=4))['M2'],4.5)
        self.assertEqual(fixed(dict(L1=20,L2=2,L3=1))['M1'],0)

    def test_masks_and_constant_columns(self):
        tr = [dict(id=i,L3=3,one=1) for i in range(2)]
        te = [dict(id=3,L3=7,one=9)]
        self.assertAlmostEqual(fit(tr,te,{0:4,1:6},['one'])[0],9)
        with self.assertRaises(ValueError):
            fit(tr,te,{0:4,1:6,3:20},['one'])

    def test_held_targets_invisible(self):
        rows = []
        for i in range(24):
            r = {c:i%3 for cols in MODELS.values() for c in cols}
            r.update(id=str(i),date=str(i//6),year='2018',group='Control',flag=0,L1=3,L2=5,L3=7+i)
            rows.append(r)
        y = {str(i):10+i for i in range(24)}
        p,_ = cross(rows,y,'date')
        y['0'] = 100000
        q,_ = cross(rows,y,'date')
        self.assertEqual(p[:6],q[:6])
        self.assertNotEqual(p[6:],q[6:])
        self.assertTrue(all(k in p[0] for k in NAMES))

    def test_resampling(self):
        a = paired(np.array([-1.,-1.,-1.]),['a','a','b'])
        self.assertEqual((a['units'],a['hi99']),(2,-1.))
        self.assertAlmostEqual(pct(2,4),50)
        self.assertEqual(pct(1,0),'')

    def test_modified_lock(self):
        with tempfile.TemporaryDirectory() as path:
            p = Path(path)
            f = p/'sample'
            f.write_text('ok')
            dump(p/'manifest.json',dict(source=SOURCE,scripts=codehash(),files={'sample':sha(f)}))
            digest = sha(p/'manifest.json')
            verify(p,digest)
            f.write_text('changed')
            with self.assertRaises(ValueError):
                verify(p,digest)


if __name__=='__main__':
    unittest.main()
