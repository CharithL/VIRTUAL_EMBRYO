"""Synthetic checks of R005B v2 safeguards. No test opens either external table."""
import unittest
from collections import Counter
from types import SimpleNamespace
from unittest.mock import patch
import runner
from sources import np
import evaluate as e
import forecast as f
import robustness as rb


class Amendment(unittest.TestCase):
    def setUp(self):
        self.roster = {a:(a[0],'inter') for a in ['AL','AR','BL','BR','CL','CR','DL','DR','XL']}
        self.pairs = [('AL','BL'),('AL','BR'),('AR','CL'),('AR','CR'),
                      ('BL','DR'),('BL','AL'),('DL','CR'),('DL','BR')]
        self.y = np.array([1,0,0,1,1,0,1,0])
        self.p = np.array([.3,.3,.1,.9,.5,.2,.8,.8])

    def test_mirror_policy(self):
        r = f.mirror_map(self.roster,self.roster)
        self.assertEqual(r['AL'],'AR')
        self.assertNotIn('XL',r)
        for a,b in r.items():
            self.assertEqual(r[b],a)
        from sources import cells
        real = cells()
        m = f.mirror_map(real,real)
        self.assertNotIn('RMED',m)
        self.assertNotIn('AVL',m)
        self.assertEqual(m['IL1DL'],'IL1DR')
        self.assertTrue(all(f.fold(a,b,real)==f.fold(m[a],m[b],real)
                            for a in m for b in m if a!=b))

    def test_prefix_direction_and_missing_mirror(self):
        earlier = SimpleNamespace(counts=Counter({('BL','AL'):2,('AR','BR'):1,('CL','AL'):2,
                                                  ('CL','BL'):1,('AL','absent'):1}))
        now = SimpleNamespace(counts=Counter({('CL','AL'):1,('AL','CL'):3}))
        blocks,stats = f.network_features([earlier,now],self.roster,
                                         [('AL','BL'),('AL','XL'),('AL','AR')],self.roster)
        np.testing.assert_array_equal(blocks['R'][0],[1,0])
        np.testing.assert_array_equal(blocks['I'],[[1,1,0],[0,0,0],[0,0,0]])
        # No repeat counts, self pairs, out-of-cohort partners or focal direction included.
        np.testing.assert_allclose(np.expm1(blocks['D'][0]),[1,1,1,0,1,1,0,0])
        self.assertEqual(stats['mirror_evaluable'],1)
        with self.assertRaises(ValueError):
            f.network_features([earlier],self.roster,[('BL','AL')],self.roster)
        self.assertEqual(f.SPECS['combined'],f.SPECS['network']+'HLGBQ')
        self.assertEqual(f.SPECS['expanded'],'CTHLGBQ')

    def test_weighted_ap_matches_replication(self):
        w = np.array([[2,0,1,0,1,2,3,1],[1]*8,[0]*8])
        result = rb.weighted_ap(self.y,self.p,w)
        for line,got in zip(w[:2],result[:2]):
            self.assertAlmostEqual(got,e.ap(np.repeat(self.y,line),np.repeat(self.p,line)))
        self.assertTrue(np.isnan(result[2]))
        np.testing.assert_array_equal(rb.weights(np.array([[2,3],[0,4]]),np.array([0,1,0]),
                                                np.array([1,0,0])),[[6,6,2],[0,0,0]])

    def test_delete_both_roles_and_reproducibility(self):
        with patch.object(rb,'DRAWS',100):
            k,run = rb.score_draws(self.pairs,self.y,{'a':self.p},self.roster)
            replay = rb.score_draws(self.pairs,self.y,{'a':self.p},self.roster)[1]
        self.assertEqual(k,4)
        np.testing.assert_equal(run['a'],replay['a'])
        keep = np.array([a[0]!='A' and b[0]!='A' for a,b in self.pairs])
        subset = self.y[keep]
        subprob = self.p[keep]
        self.assertAlmostEqual(run['a'][1,0],e.ap(subset,subprob))
        self.assertAlmostEqual(run['a'][1,1],e.sender_ap(subset,subprob,np.array(self.pairs)[keep,0])[0])
        self.assertAlmostEqual(run['a'][1,2],np.mean((subprob-subset)**2))

    def test_interval_thresholds(self):
        def verdict(ap=.01,sender=.01,brier=0.,loss=0.,low=.001):
            delta = dict(zip(rb.METRICS,[ap,sender,brier,loss]))
            intervals = [dict(animal='N2U',model='combined',reference='network',metric=k,
                              low95=low if 'ap' in k else -.003,delta=v) for k,v in delta.items()]
            row = dict(animal='N2U',**{'delta_'+k:v for k,v in delta.items()})
            return rb.verdict(row,intervals)
        self.assertEqual(verdict(),'Pass')
        for arg in [dict(ap=.00999999),dict(sender=.00999999),dict(low=0.),dict(brier=.000001),
                    dict(loss=.000001)]:
            self.assertEqual(verdict(**arg),'Criterion unmet')
        self.assertEqual(verdict(low=None),'Inconclusive')
        self.assertEqual(verdict(ap=None),'Inconclusive')

    def test_agreement_is_directed_and_masks_unknown(self):
        known = set(self.roster)
        a = (known,Counter({self.pairs[i]:2 for i in (0,1,2,6)}))
        b = (known-{'CL'},Counter({self.pairs[i]:1 for i in (0,5,6)}))
        result,_,_,_ = e.agreement(self.pairs,a,b,'A','B',1)
        self.assertEqual([result[k] for k in ['both','first_only','second_only','neither','excluded']],
                         [2,1,1,3,1])
        self.assertEqual(result['jaccard'],.5)
        self.assertEqual(e.agreement(self.pairs,a,b,'A','B',2)[0]['both'],0)
        self.assertIsNone(e.agreement(self.pairs,a,b,'A','B',3)[0]['jaccard'])

    def test_empty_outcomes_and_unavailable_intervals(self):
        out = rb.summarize('N2U',[],np.array([]),{},self.roster)
        self.assertTrue(all(r['low95'] is None for r in out))
        self.assertEqual(rb.DRAWS,2000)
        self.assertEqual(rb.SEED,5002)

    def test_no_mixed_sender_is_unavailable(self):
        pairs = [('AL','BL'),('AR','CR')]
        y = np.array([0,1])
        p = np.array([.3,.7])
        with patch.object(rb,'DRAWS',12):
            _,run = rb.score_draws(pairs,y,{'a':p},self.roster)
        self.assertTrue(np.isnan(run['a'][:,1]).all())
        self.assertEqual(run['a'][0,0],1.)
        self.assertIsNone(e.sender_ap(y,p,np.array(['AL','AR']))[0])


if __name__=='__main__':
    unittest.main()
