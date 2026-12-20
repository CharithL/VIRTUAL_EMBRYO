import unittest
import li


class Test(unittest.TestCase):
    def test_key(self):
        self.assertEqual(list(li.named([[' Anzu* ','x'],['','n'],['10','r']])),['anzu'])
        with self.assertRaises(ValueError):
            li.named([['Brie','x'],['brie','y']])

    def test_holdout(self):
        rows=[dict(target='length_um',id=str(i),start=i,tips=2,span_root=4,end=i+1) for i in range(10)]
        p=li.predict(rows)
        rows[0]['end']=1e5
        q=li.predict(rows)
        self.assertEqual(p[0],q[0])
        self.assertNotEqual(p[1],q[1])
        self.assertEqual(p[0]['F1'],6.)

    def test_matched(self):
        rows=[dict(target='RF_match',id=str(i),start=.3,end=.4) for i in range(9)]
        p=li.predict(rows)
        a,b=li.metrics(rows,p)
        self.assertAlmostEqual(a[0]['mae'],.1)
        self.assertAlmostEqual(a[2]['mae'],0.)
        self.assertEqual(b[-1]['decision'],'inconclusive')
