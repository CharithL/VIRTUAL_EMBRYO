"""R003D. CLI stages are separate. See PROTOCOL.md before execution."""
import argparse
import csv
import hashlib
import json
import math
import re
import urllib.request
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.spatial import ConvexHull

SOURCE = 'db6db940aaedc6472ca599863153c378151cd1e58ea3c8be5cee2ef6586310f7'
HIST = '5a2df5c12c52bf11ec7ef34079e4e53fb36c95e68c6c2bd815c5cad0224b1d05'
GROUPS = ['Control', 'TrkB-MO', 'p75-MO']
C = Path('../r003c_xenopus/lock')
B = ['L3', 'growth12', 'growth23']
T = ['is_' + g for g in GROUPS]
G = ['tips3', 'density3', 'spread3', 'hull_scale3']
MODELS = {'LB': B, 'M3': B+T, 'M4': B+G, 'M5': B+G+T,
          'LB_year': B+['y18'], 'M3_year': B+['y18']+T}
NAMES = ['M0','M1','M2'] + list(MODELS)
SEED = 20261220
NREP = 20000
PAIRS = [('M3','LB'),('M4','LB'),('M5','LB'),('M5','M4'),('M5','M3')]


def need(test, msg):
    if not test:
        raise ValueError(msg)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def dump(p, obj):
    p.write_text(json.dumps(obj, indent=1, sort_keys=True, allow_nan=False)+'\n')


def save(p, rows):
    with p.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def read(p):
    with p.open() as f:
        return list(csv.DictReader(f))


def tree(s, early=True):
    xyz, parent = {}, {}
    for line in s.splitlines():
        a = line.partition('#')[0].split()
        if not a:
            continue
        need(len(a) >= 7, 'short SWC line')
        i = int(a[0])
        need(i >= 0 and i not in xyz, 'invalid node')
        xyz[i] = tuple(map(float, a[2:5]))
        need(all(map(math.isfinite, xyz[i])), 'bad XYZ')
        parent[i] = int(a[6])
    roots = {i for i,p in parent.items() if p == -1 or (p == 0 and 0 not in parent)}
    need(len(roots) == 1, 'expected single root')
    seen = set(roots)
    for i in xyz:
        path = set()
        while i not in seen:
            need(i in parent and i not in path, 'broken tree')
            path.add(i)
            i = parent[i]
        seen.update(path)
    edge = [(xyz[i],xyz[p]) for i,p in parent.items() if i not in roots]
    lengths = [math.dist(a,b) for a,b in edge]
    total = math.fsum(lengths)
    need(total > 0, 'empty tree')
    if not early:
        return total
    children = Counter(p for i,p in parent.items() if i not in roots)
    forks = sum(v >= 2 for v in children.values())
    tips = len(xyz)-len(children)
    # Exact uniform line-segment second moment, invariant to linear subdivisions.
    ends = np.asarray(edge)
    mid = ends.mean(axis=1)
    center = np.average(mid,axis=0,weights=lengths)
    r2 = ((mid-center)**2).sum(axis=1) + np.square(lengths)/12
    spread = math.sqrt(np.average(r2,weights=lengths))
    pts = np.array(list(xyz.values()))
    hull = ConvexHull(pts).volume if np.linalg.matrix_rank(pts-pts.mean(0)) == 3 else 0.
    return dict(L=total, tips=tips, forks=forks, branches=tips+forks-len(roots & {i for i,n in children.items() if n>=2}),
                density=100*forks/total, spread=spread, hull=hull, hull_scale=hull**(1/3))


def extract(source, files, fetch):
    need(sha(source) == SOURCE, 'source version mismatch')
    manifest = json.loads(source.read_text())
    rec = [r for r in manifest['records'] if r['kind']=='daily']
    need(len(rec)==len({r['id'] for r in rec})==len({r['key'] for r in rec})==37, 'daily IDs')
    need(Counter(r['group'] for r in rec)==dict(zip(GROUPS,[15,12,10])), 'group counts')
    used, early, late, files_used = set(), [], {}, []
    files.mkdir(parents=True, exist_ok=True)
    for r in rec:
        a = dict(id=r['id'],group=r['group'],date=r['batch'],year=r['batch'][:4],flag=int(r['flag']))
        need(re.fullmatch('201[78][0-9]{4}',a['date']), 'date')
        need(set(r['frames'])==set('1234'), 'incomplete trajectory')
        for day in '1234':
            fid = str(r['frames'][day])
            item = manifest['sources'][fid]
            need(item['article']=='22184155' and fid.isdigit(), 'wrong collection')
            p = files/fid
            if not p.exists() and fetch:
                with urllib.request.urlopen('https://ndownloader.figshare.com/files/'+fid, timeout=90) as response:
                    data = response.read()
                    need(hashlib.sha256(data).hexdigest()==item['sha256'], 'download hash')
                    p.write_bytes(data)
            dig = sha(p)
            need(dig == item['sha256'] and dig not in used, 'changed or reused source '+fid)
            used.add(dig)
            files_used.append(dict(id=a['id'],day=day,file_id=fid,sha256=dig))
            obj = tree(p.read_text(encoding='utf-8-sig'), day!='4')
            if day=='4':
                late[a['id']] = obj
            else:
                a.update({k+day:v for k,v in obj.items()})
        a.update(growth12=a['L2']-a['L1'],growth23=a['L3']-a['L2'],y18=int(a['year']=='2018'))
        a.update({'is_'+g:int(a['group']==g) for g in GROUPS})
        early.append(a)
    need(len(set(tuple(r['L'+d] for d in '123') for r in early))==37, 'reused early trace')
    need(len({r['date'] for r in early})>=5, 'too few batches')
    return early,late,files_used


def fixed(r):
    y = [r['L'+d] for d in '123']
    res = {'M0':y[-1]}
    for m in ['M1','M2']:
        def design(t):
            x = np.array(t)/24
            return np.column_stack([np.ones(len(x)), x if m=='M1' else 1-np.exp2(-x)])
        beta = np.linalg.lstsq(design([0,24,48]), y, rcond=None)[0]
        res[m] = float(np.maximum(0,design([72])@beta)[0])
    return res


def fit(train, test, labels, cols):
    need(set(labels)=={r['id'] for r in train} and not set(labels)&{r['id'] for r in test}, 'leakage')
    def matrix(rows):
        return np.array([[r[c] for c in cols] for r in rows],dtype=float)
    x, z = matrix(train),matrix(test)
    y = np.array([labels[r['id']]-r['L3'] for r in train])
    mu, sd = x.mean(0), x.std(0)
    use = sd > 1e-12
    x = (x[:,use]-mu[use])/sd[use]
    z = (z[:,use]-mu[use])/sd[use]
    beta = np.linalg.solve(x.T@x + 0.5*len(train)*np.eye(x.shape[1]), x.T@(y-y.mean()))
    return np.maximum(0,np.array([r['L3'] for r in test])+y.mean()+z@beta)


def cross(early, late, split):
    preds, folds = [], []
    for key in sorted({r[split] for r in early}):
        train = [r for r in early if r[split]!=key]
        test = [r for r in early if r[split]==key]
        need(len(train)>=12, 'training fold too small')
        labels = {r['id']:late[r['id']] for r in train}
        sets = lambda arr: ' '.join(r['id'] for r in arr)
        folds.append(dict(split=split,held=key,ntrain=len(train),ntest=len(test),
                          train=sets(train),test=sets(test),
                          unseen=' '.join(sorted({r['group'] for r in test}-{r['group'] for r in train}))))
        model = {name:fit(train,test,labels,cols) for name,cols in MODELS.items()}
        for i,r in enumerate(test):
            p = {k:r[k] for k in ('id','date','year','group','flag')}
            p.update(split=split, **fixed(r))
            p.update({name:float(y[i]) for name,y in model.items()})
            need(all(math.isfinite(p[m]) for m in NAMES), 'nonfinite prediction')
            preds.append(p)
    return preds,folds


def codehash():
    return {p:sha(Path(p)) for p in ['d.py','evaluate.py','test_d.py','requirements.txt','PROTOCOL.md']}


def freeze(args):
    need(re.fullmatch('[0-9a-f]{40}',args.code), 'need verified code SHA')
    a,y,h = extract(args.archive/'source.json',args.files,args.fetch)
    hist = args.archive/'predictions.json'
    need(sha(hist)==HIST, 'R003C forecast provenance')
    old = {r['id']:r['predictions'] for r in json.loads(hist.read_text())['rows']
           if r['kind']=='daily' and r['metric']=='length'}
    preds, folds = [], []
    for split in ('date','year'):
        p,f = cross(a,y,split)
        preds.extend(p)
        folds.extend(f)
    need(all(abs(r[m]-old[r['id']][m][0])<1e-8 for r in preds for m in NAMES[:3]), 'baseline drift')
    lock = args.out
    lock.mkdir(parents=True,exist_ok=False)
    for file, rows in [('early.csv',a),('predictions.csv',preds),('folds.csv',folds),('sources.csv',h)]:
        save(lock/file,rows)
    dump(lock/'manifest.json',dict(code=args.code,files={p.name:sha(p) for p in sorted(lock.glob('*.csv'))},
                                  scripts=codehash(),source=SOURCE,historical_predictions=HIST,
                                  trajectory_count=len(a),target='day 4 cable length um',cutoff_h=48,
                                  horizon_h=24, label_access='other folds only',seed=SEED,draws=NREP))
    print('Locked',len(preds),'rows. Verify remotely before scoring.',sha(lock/'manifest.json'))


def verify(lock, expected):
    need(sha(lock/'manifest.json')==expected, 'wrong lock')
    obj = json.loads((lock/'manifest.json').read_text())
    need(obj['source']==SOURCE and obj['scripts']==codehash(), 'code/source mismatch')
    for k,digest in obj['files'].items():
        need(sha(lock/k)==digest, 'modified '+k)
    return obj


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('code')
    parser.add_argument('--archive',type=Path,default=C)
    parser.add_argument('--files',type=Path,default=Path('work/files'))
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--out',type=Path,default=Path('lock'))
    freeze(parser.parse_args())
