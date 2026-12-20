"""Post-score reproducibility check only. No source downloads or new experiments.
Run from this directory after publication of the results. Uses the released
derived measurements, independently of access to the primary image files.
"""
from pathlib import Path
import os
import sys
import math
import json
import d
import evaluate as ev

ROOT = Path(__file__).resolve().parent
os.chdir(ROOT)
SISTER = ROOT.parent/'r003e_functional_prediction'
sys.path.insert(0,str(SISTER))
import E

D_LOCK = '8557eab68da96ec26ecd7c61be3af125f1494e3854686095654c9556b88fa60c'
E_LOCK = '782c7eb4a930b747303b447aa341f5a9d30f105d69d1eb14823938d53de4d8fa'


def compare(rows, archived, fields=None):
    d.need(len(rows)==len(archived),'record count')
    for i,(r,t) in enumerate(zip(rows,archived)):
        for k in fields or r.keys():
            if str(r[k]) != str(t[k]):
                d.need(math.isclose(float(r[k]),float(t[k]),rel_tol=1e-10,abs_tol=1e-10),
                       'mismatch at row '+str(i)+' '+k)


def xenopus():
    lock,out = Path('lock'),Path('results')
    d.verify(lock,D_LOCK)
    early = d.read(lock/'early.csv')
    for r in early:
        for k in r.keys()-{'id','group','date','year','flag'}:
            r[k] = float(r[k])
    obs = d.read(out/'observations.csv')
    y = {r['id']:float(r['observed']) for r in obs if r['split']=='date'}
    d.need(len(y)==37,'expected 37 day-four targets')
    forecast, folds, scores = [], [], []
    for split in ('date','year'):
        p,f = d.cross(early,y,split)
        forecast.extend(p)
        folds.extend(f)
        sub = [dict(r,observed=y[r['id']]) for r in p]
        scores.extend(dict(split=split,stratum='all',**row) for row in ev.summarize(sub))
        if split=='date':
            pairs = [ev.contrast(sub,m,b,'date') for m,b in d.PAIRS]
    compare(forecast,d.read(lock/'predictions.csv'))
    compare(folds,d.read(lock/'folds.csv'))
    compare(scores,[r for r in d.read(out/'metrics.csv') if r['stratum']=='all'])
    compare(pairs,[r for r in d.read(out/'paired.csv') if r['planned']=='1'])
    print('R003D OK. Both splits, predictions, folds, overall scores and five planned contrasts.')


def mouse():
    lock,out = SISTER/'lock',SISTER/'results'
    d.need(E.sha(lock/'manifest.json')==E_LOCK,'E lock')
    m = json.loads((lock/'manifest.json').read_text())
    for base,key in ((SISTER,'code'),(lock,'files')):
        for name,h in m[key].items():
            d.need(E.sha(base/name)==h,'E file changed '+name)
    group = {}
    for r in d.read(out/'neurons.csv'):
        key = (r['mouse'],r['cell'],E.TIMES.index(r['start']))
        group.setdefault(key,{})[r['target']] = (float(r['prior']),float(r['observed']))
    rows = []
    for k,pair in group.items():
        a,b = pair['spines_per_um'],pair['ISI_Hz']
        rows.append((*k,a[0],b[0],a[1],b[1]))
    mice,x,y = E.arrays(rows)
    pred = []
    for t in E.TARGETS:
        p = E.predict_target(mice,x,y[:,t-1],t)
        for i,r in enumerate(rows):
            pred.append({**E.key(r,t),**{model:float(p[model][i]) for model in E.MODELS}})
    archived = d.read(lock/'predictions.csv')
    compare(pred,archived)
    metrics,deltas,_ = E.analyze(rows,archived)
    compare(metrics,d.read(out/'metrics.csv'))
    compare(deltas,d.read(out/'contrasts.csv'))
    print('R003E OK. Both targets, all windows, predictions, mouse-weighted scores and paired contrasts.')


if __name__ == '__main__':
    xenopus()
    mouse()
