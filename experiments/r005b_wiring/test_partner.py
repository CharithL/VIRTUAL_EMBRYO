"""Offline synthetic tests. No real outcomes or internet access."""
from contextlib import redirect_stdout
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch
from collections import Counter
import csv
import hashlib
import io
import json
import unittest
import zipfile
import runner
import sources as s
import forecast as f
import evaluate as e
import robustness as rb
from sources import np


def roster():
    return {f'n{i:02d}':(f'group{i//2}',f.KINDS[i%4]) for i in range(56)}


def input_file(src,key,data,source='witvliet'):
    p = src/key
    p.parent.mkdir(exist_ok=True,parents=True)
    b = data.encode()
    p.write_bytes(b)
    s.PINS['files'][key] = dict(bytes=len(b),source=source,git_blob=hashlib.sha1(
        b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest())


def fake_data(src,stages):
    ids = list(roster())
    for d in stages:
        sk,sites,area = {},[],[','.join(['']+ids)]
        for i,a in enumerate(ids):
            v = 4+(i+d)%8
            sk[a] = dict(arbor={'1':0,'2':1,'3':1},coords={'0':[i,0,1],'1':[i,v,1],
                '2':[i+2,v,i%3],'3':[i-1,v+1,1]},length=v+3,nuclei=[],open_ends=[])
            row = [a]
            for j,b in enumerate(ids):
                if (7*i+5*j+3*d)%19==0 and a!=b:
                    sites.append(dict(pre=a,post=[b,b]))
                row.append(str((i+j+d)%7 if a!=b else 0))
            area.append(','.join(row))
        for part,data,ext in [('skeletons',json.dumps(sk),'json'),('synapses',json.dumps(sites),'json'),
                              ('physical_contact','\n'.join(area),'csv')]:
            if d>6 and ext=='csv':
                continue
            suffix = 'adjacency' if ext=='csv' else part
            input_file(src,f'data/{part}/Dataset{d}_{suffix}.{ext}',data)


def fake_white(src):
    for d,w in enumerate(['N2U','JSH']):
        ids = list(roster())[:len(roster())-d]
        out = ['pre\tpost\ttype\tsynapses']
        for i,a in enumerate(ids):
            out.append(f'{a}\t{ids[(i+1)%len(ids)]}\telectrical\t1')
            for j,b in enumerate(ids):
                if i!=j and (i*11+j*2+d)%17==0:
                    out.append(f'{a}\t{b}\tchemical\t{1+i%2}')
        input_file(src,'data/zhen_data/white_1986_'+w.lower()+'.csv','\n'.join(out),'white')


class Tests(unittest.TestCase):
    def test_manifest(self):
        self.assertEqual(len(s.cells()),180)
        self.assertEqual(Counter(s.phase_of(k) for k in s.PINS['files']),
                         Counter(early=18,training=4,expression=1,white=2))
        for phase,group in [('check','training'),('predict','white'),('score','early')]:
            key = next(k for k in s.PINS['files'] if s.phase_of(k)==group)
            with self.assertRaisesRegex(ValueError,'Forbidden'):
                s.reader(None,None,phase)(key)

    def test_white_directions(self):
        ids = {'a','b','c'}
        raw = b'pre\tpost\ttype\tsynapses\na\tb\tchemical\t2\nc\ta\telectrical\t1'
        with patch.dict(s.WORMS,N2U=3):
            names,c = s.white('N2U',ids,lambda k:raw)
            self.assertEqual(names,ids)
            self.assertEqual(c,{('a','b'):2})
            with self.assertRaises(ValueError):
                s.white('N2U',ids,lambda k:raw+b'\na\tb\tchemical\t1')

    def test_missing_is_unknown(self):
        rows = [dict(pre='a',post=x,**{k:.1*i for k in e.MAIN}) for i,x in enumerate(['b','c','d'])]
        res = e.evaluate(rows,{'N2U':({'a','b','d'},Counter({('a','d'):1}))})
        self.assertEqual(res['coverage'][0]['unknown'],1)
        self.assertEqual(res['metrics'][0]['sender_ap'],1)
        self.assertIsNone(next(r for r in res['metrics'] if r['sites']==2)['ap'])

    def test_decision_and_ties(self):
        r = dict(delta_ap=.1,delta_sender_ap=.01,delta_brier=0,delta_log_loss=-.001)
        self.assertEqual(e.decision(r),'Pass')
        for k,v in [('delta_sender_ap',0),('delta_log_loss',.01),('delta_ap',0),('delta_brier',.01)]:
            self.assertEqual(e.decision({**r,k:v}),'Criterion unmet')
        self.assertEqual(e.decision(dict(r,delta_sender_ap=None)),'Inconclusive')
        ap,n = e.sender_ap(np.array([1,0,0]),np.array([1,1,0]),np.array(['a','a','b']))
        self.assertEqual((ap,n),(.5,1))

    def test_exact_mapping(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp)/'panel.csv'
            p.write_text('cell_type,syg-1,syg-2,nrx-1,nlg-1\ngroup0,3,4,1,2\nn01,2,3,4,5\n')
            genes = s.gene_table(p,roster())
            self.assertEqual(set(genes),{'n00','n01'})
            self.assertAlmostEqual(genes['n01'][0],np.log(3))

    def test_url_and_input_integrity(self):
        with TemporaryDirectory() as tmp,patch.dict(s.PINS,files={}),redirect_stdout(io.StringIO()):
            root = Path(tmp)
            input_file(root,'data/toy','ABC')
            with patch('urllib.request.urlopen',return_value=io.BytesIO(b'ABC')) as request:
                read = s.reader(root,None,'check')
                self.assertEqual(read('data/toy'),b'ABC')
                self.assertEqual(read('data/toy'),b'ABC')
                request.assert_called_once_with('https://raw.githubusercontent.com/'+'/'.join(
                    s.PINS['pins']['witvliet'])+'/data/toy',timeout=150)
            (root/'cache/data/toy').write_bytes(b'ZZZ')
            with self.assertRaisesRegex(ValueError,'Wrong pinned'):
                read('data/toy')

    def test_group_exclusion_and_history(self):
        with TemporaryDirectory() as tmp,patch.dict(s.PINS,files={}):
            root = Path(tmp)
            fake_data(root,range(1,9))
            read = s.reader(root,root,'predict')
            hist = s.history(roster(),read)
            hist[0].counts['n00','n01'] = 2
            for h in hist:
                h.counts.pop(('n01','n00'),None)
            hist[-1].area['n01','n00'] = 2
            prep = f.panel(hist,roster(),{})
            self.assertNotIn(('n00','n01'),prep.pairs)
            self.assertIn(('n01','n00'),prep.pairs)
            self.assertEqual(f.fold('n01','n02',roster()),f.fold('n03','n00',roster()))
            adults = [s.adult(d,roster(),read) for d in (7,8)]
            p,records = f.fit(prep,prep,adults,'CT')
            for k,r in enumerate(records):
                self.assertEqual(r['training'],2*int((prep.folds!=k).sum()))
            # A label edit inside a held fold cannot change predictions for that fold.
            hold = prep.folds==0
            for pair,chosen in zip(prep.pairs,hold):
                if chosen:
                    adults[0][1][pair] = 1
            q,_ = f.fit(prep,prep,adults,'CT')
            np.testing.assert_array_equal(p[hold],q[hold])

    def run_flow(self,molecular):
        with TemporaryDirectory() as tmp,patch.dict(s.PINS,files={}),patch.dict(s.WORMS,N2U=len(roster()),JSH=len(roster())-1), \
              patch.object(runner,'cells',side_effect=roster),patch.object(rb,'DRAWS',100),redirect_stdout(io.StringIO()):
            work = Path(tmp)
            source = work/'data_root'
            fake_data(source,range(1,7))
            genes = {n:np.log1p([i%7,i%5,i%3,i%11]) for i,n in enumerate(roster())}
            value = (genes,'extracted') if molecular else ({},'declined_before_scoring')
            with patch.object(runner,'expression',return_value=value):
                runner.check(work,source,'auto')
                fake_data(source,[7,8])
                seal = runner.freeze(work,source,'none')
                logged = runner.utc()
                with self.assertRaises(ValueError):
                    runner.freeze(work,source,'none')
                with self.assertRaisesRegex(ValueError,'Wrong seal'):
                    runner.score(work,source,'a'*64,logged)
                with self.assertRaisesRegex(ValueError,'log time'):
                    runner.score(work,source,seal,'2000-01-01T00:00:00Z')
                p = work/'frozen'/'predictions.csv'
                original = p.read_bytes()
                self.assertEqual(b'with_products' in original,molecular)
                p.write_bytes(original+b'\n')
                with self.assertRaisesRegex(ValueError,'Changed'):
                    runner.score(work,source,seal,logged)
                p.write_bytes(original)
                fake_white(source)
                runner.score(work,source,seal,logged)
                with self.assertRaises(ValueError):
                    runner.score(work,source,seal,logged)
            with zipfile.ZipFile(work/'results'/'share.zip') as z:
                self.assertEqual(set(z.namelist()),{'REPORT.md','metrics.csv','coverage.csv',
                    'calibration.csv','contrasts.csv','manifest.json','audit.json','receipt.json',
                    'intervals.csv','decisions.csv','agreement.csv','repeat_ranking.csv'})
                receipt = json.loads(z.read('receipt.json'))
                self.assertEqual(receipt['seal'],seal)
                self.assertEqual(receipt['operator_logged_utc'],logged)
                self.assertEqual(receipt['prior_external_access'],'none')
                self.assertLessEqual(logged,receipt['external_read_started_utc'])
                read = lambda name:list(csv.DictReader(io.StringIO(z.read(name+'.csv').decode())))
                self.assertEqual(len(read('agreement')),4)
                self.assertEqual(len(read('intervals')),24)
                self.assertEqual([(r['version'],r['animal']) for r in read('decisions')
                                  if r['primary']=='1'],[('v2','N2U')])
                self.assertEqual(len(read('repeat_ranking')),2*len(e.MAIN))
                for n,h in receipt['files'].items():
                    self.assertEqual(hashlib.sha256(z.read(n)).hexdigest(),h)
                self.assertNotIn(b'n00',z.read('metrics.csv'))

    def test_core(self):
        self.run_flow(False)

    def test_expression(self):
        self.run_flow(True)


if __name__=='__main__':
    unittest.main()
