"""No network requests or biological data files. Use python -m unittest discover -v."""
from collections import Counter
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import hashlib
import io
import json
import unittest
import zipfile
import runner
import numpy as np
import anatomy as a
import metrics as m
import models as model


def toy():
    return {f'n{i:02d}':(f'family{i//2}',a.KINDS[i%4]) for i in range(26)}


def fixture(source,stages):
    names = list(toy())
    for d in stages:
        ids = names[:-1] if d==7 else names
        sk,sites,area = {},[],[','.join(['']+ids)]
        for i,cell in enumerate(ids):
            v = i+d*(1+i%4)
            sk[cell] = dict(length=v,arbor={'1':0},coords={'0':[i,0,i%3],'1':[i,v,i%3]},
                            nuclei=[[0]] if i%2 else [],open_ends=[1] if i%4==0 else [])
            row = [cell]
            for j,partner in enumerate(ids):
                if (i*7+j*3+d)%13==0 and i!=j:
                    sites.append(dict(pre=cell,post=[partner,partner]))
                row.append(str((i+j+d)%5 if i!=j else 0))
            area.append(','.join(row))
        data = dict(skeletons=json.dumps(sk),synapses=json.dumps(sites),areas='\n'.join(area))
        for k,key in a.paths(d).items():
            path = source/key
            path.parent.mkdir(parents=True,exist_ok=True)
            b = data[k].encode()
            path.write_bytes(b)
            blob = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
            a.PIN['files'][key] = dict(bytes=len(b),git_blob=blob)


class Tests(unittest.TestCase):
    def test_manifest_and_roster(self):
        self.assertEqual({k for d in range(1,9) for k in a.paths(d).values()},set(a.PIN['files']))
        self.assertEqual(len(a.cells()),180)
        self.assertNotIn('areas',a.paths(7))

    def test_direction_homologues(self):
        r = toy()
        self.assertEqual(model.fold('n00','n02',r),model.fold('n03','n01',r))
        self.assertEqual(model.fold('n00','n02',r),model.fold('n02','n00',r))

    def test_polyads(self):
        s = [dict(pre='a',post=['a','b','b','c','other']),dict(pre='b',post=['a'])]
        self.assertEqual(a.sites(s,{'a','b','c'}),Counter({('a','b'):1,('a','c'):1,('b','a'):1}))

    def test_position_weighting(self):
        x = a.shape(dict(length=4,coords={'0':[0,0,0],'1':[1,0,0],'2':[1,3,0]},
                         arbor={'1':0,'2':1},nuclei=[[0]]))
        np.testing.assert_allclose(x.center,[.875,1.125,0])
        np.testing.assert_allclose(x.nucleus,[0,0,0])
        self.assertIsNone(a.shape(dict(length=0)))

    def test_contacts(self):
        area,ids = a.contact_matrix(b',a,b\nb,4,0\na,0,4\n')
        self.assertEqual(ids,{'a','b'})
        self.assertEqual(area,{('a','b'):4.,('b','a'):4.})
        with self.assertRaises(ValueError):
            a.contact_matrix(b',a,b\na,0,2\nb,4,0\n')

    def test_ap_ties_and_no_events(self):
        self.assertAlmostEqual(m.ap([0,1,1],[1,1,0]),(.5+2/3)/2)
        self.assertAlmostEqual(m.ap([1,0,1],[1,1,0]),(.5+2/3)/2)
        self.assertAlmostEqual(m.ap([1,0,0],[.3,.3,.3]),1/3)
        self.assertIsNone(m.ap([1,1],[.4,.9]))
        self.assertIsNone(m.ap([],[]))

    def test_verdict(self):
        data = [dict(endpoint=d,delta_ap=.01,delta_brier=0) for d in ('D7','D8')]
        self.assertIn('Criterion met',m.verdict(data))
        data[0]['delta_brier'] = .001
        self.assertIn('worsened',m.verdict(data))
        data[0]['delta_ap'] = 0
        self.assertIn('unmet',m.verdict(data))
        data[1]['delta_ap'] = None
        self.assertIn('Inconclusive',m.verdict(data))

    def test_phase_guard(self):
        with self.assertRaisesRegex(ValueError,'boundary'):
            a.reader(None,None,a.EARLY)(a.paths(5)['synapses'])
        with self.assertRaisesRegex(ValueError,'boundary'):
            a.reader(None,None,a.LATE)(a.paths(2)['skeletons'])

    def test_eligibility_and_mask(self):
        with TemporaryDirectory() as tmp, patch.dict(a.PIN,files={}):
            src = Path(tmp)
            fixture(src,a.EARLY)
            hist = [a.snapshot(d,toy(),a.reader(src,src,a.EARLY)) for d in a.EARLY]
            hist[0].counts['n01','n02'] = 1
            for x in hist:
                x.counts.pop(('n02','n01'),None)
            hist[1].contacts.remove('n04')
            all_b = model.batch(hist,toy(),'all_pairs')
            touch = model.batch(hist,toy(),'touching')
            self.assertNotIn(('n01','n02'),all_b.pairs)
            self.assertIn(('n02','n01'),all_b.pairs)
            self.assertFalse(any('n04' in pair for pair in all_b.pairs))
            self.assertTrue(set(touch.pairs)<set(all_b.pairs))
            self.assertTrue(all(hist[-1].area.get(pair,0)>0 for pair in touch.pairs))
            _,ok = model.labels(all_b,set(toy())-{'n01'},Counter())
            self.assertFalse(ok[all_b.pairs.index(('n02','n01'))])
            with self.assertRaises(ValueError):
                model.batch(hist[1:],toy(),'touching')

    def test_modified_inputs(self):
        with TemporaryDirectory() as tmp, patch.dict(a.PIN,files={}):
            src = Path(tmp)
            fixture(src,[1])
            key = a.paths(1)['areas']
            (src/key).write_bytes(b'changed')
            with self.assertRaisesRegex(ValueError,'differs'):
                a.read_input(key,None,src)

    def test_pinned_download_and_cache(self):
        with TemporaryDirectory() as tmp, patch.dict(a.PIN,files={}), redirect_stdout(io.StringIO()):
            root = Path(tmp)
            fixture(root/'mirror',[1])
            key = a.paths(1)['areas']
            raw = (root/'mirror'/key).read_bytes()
            with patch('urllib.request.urlopen',return_value=io.BytesIO(raw)) as get:
                for _ in range(2):
                    self.assertEqual(a.read_input(key,root/'cache',None),raw)
                url = 'https://raw.githubusercontent.com/dwitvliet/nature2021/'+a.PIN['revision']+'/'+key
                get.assert_called_once_with(url,timeout=120)

    def test_forecast_excludes_held_group_from_both_transitions(self):
        with TemporaryDirectory() as tmp, patch.dict(a.PIN,files={}):
            src = Path(tmp)
            fixture(src,a.EARLY)
            hist = [a.snapshot(d,toy(),a.reader(src,src,a.EARLY)) for d in a.EARLY]
            batches = [model.batch(hist[:d],toy(),'touching') for d in (2,3)]
            rows,fits,_ = model.forecast(hist,toy(),'touching')
            for r in rows:
                held = r['fold']
                expected = sum(int((b.folds!=held).sum()) for b in batches)
                self.assertEqual(fits['full'][held]['training'],expected)
                self.assertEqual(held,model.fold(r['post'],r['pre'],toy()))

    def test_end_to_end(self):
        with TemporaryDirectory() as tmp, patch.dict(a.PIN,files={}), \
                patch.object(runner,'cells',side_effect=toy), redirect_stdout(io.StringIO()):
            work = Path(tmp)
            src = work/'offline'
            fixture(src,a.EARLY)
            runner.check(work,src)
            seal = runner.predict(work,src)
            with self.assertRaises(ValueError):
                runner.predict(work,src)
            with self.assertRaisesRegex(ValueError,'Seal mismatch'):
                runner.score(work,src,'a'*64)
            p = work/'frozen'/'predictions.csv'
            initial = p.read_bytes()
            p.write_bytes(initial+b'\n')
            with self.assertRaisesRegex(ValueError,'implementation'):
                runner.score(work,src,seal)
            p.write_bytes(initial)
            # No later inputs exist until now.
            fixture(src,a.LATE)
            runner.score(work,src,seal)
            with self.assertRaises(ValueError):
                runner.score(work,src,seal)
            with zipfile.ZipFile(work/'results'/'share.zip') as z:
                self.assertEqual(set(z.namelist()),{'REPORT.md','manifest.json','audit.json','coverage.csv',
                    'receipt.json','contrasts.csv','metrics.csv','calibration.csv'})
                receipt = json.loads(z.read('receipt.json'))
                self.assertEqual(receipt['seal'],seal)
                for name,h in receipt['files'].items():
                    self.assertEqual(hashlib.sha256(z.read(name)).hexdigest(),h)
                self.assertIn(b'D8',z.read('REPORT.md'))
                self.assertNotIn(b'n01',z.read('metrics.csv'))
                self.assertEqual(receipt['endpoints'][2]['traceable'],len(toy())-1)


if __name__=='__main__':
    unittest.main()
