"""Lock all predictions before measuring descriptive performance."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sources import require, verify, digest, write
from movies import movie, truth
from study import view, metrics
from exchange.methods import folds, history
from exchange.run import commitment as parent_commitment, targets_for, private_bytes
from .learn import ARMS, centers, recenter, fit_fold

FILES = ['hybrid/'+f for f in ('README.md','__init__.py','learn.py','run.py','test_hybrid.py')]
EXCHANGE_LOCK = 'cb889756ff2194a40ed4f241187eab1e3248ccba066ebe9eebc45e013f102638'


def commitment(private):
    lock = parent_commitment(private)
    prev = Path('exchange/LOCK.json')
    require(digest(prev)==EXCHANGE_LOCK,'Changed exchange commitment')
    old = json.loads(prev.read_text())
    require(all(lock[k]==old[k] for k in ('code','inputs','runtime')), 'Parent replay mismatch')
    lock.update(scope='R004B hybrid, exposed development movies only',parent=EXCHANGE_LOCK)
    lock['code'].update({p:digest(p) for p in FILES})
    return lock


def train_one(args):
    root,cases,train,held = args
    training = {k:targets_for(root,k,cases[k][0]) for k in train}
    return fit_fold(cases,training,held)


def freeze(root,work,split,workers):
    require(not work.exists(),'Use a fresh output path')
    cases = {}
    for k in split['fit']:
        prefix,s = view(movie(root,k))
        cases[k] = (s,history(prefix,s))
    jobs = [(root,cases,train,held) for train,held in folds(split)]
    print('Training 3 outer folds with 4 inner folds each',flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        runs = list(pool.map(train_one,jobs))
    private = work/'private'/'predictions.json'
    private.parent.mkdir(parents=True,exist_ok=False)
    private.write_bytes(private_bytes(runs))
    write(work/'LOCK.json',commitment(private))
    print('Frozen',sum(len(r['held']) for r in runs),'movies and',sum(len(r['pairs']) for r in runs),'swaps')
    print('Verify GitHub lock before scoring')


def locked(work,remote):
    require(remote is not None and remote.resolve()!=(work/'LOCK.json').resolve(),
            'Separate verified GitHub lock required')
    require(remote.read_bytes()==(work/'LOCK.json').read_bytes(),'Remote lock differs')
    private = work/'private'/'predictions.json'
    require(json.loads(remote.read_text())==commitment(private),'Commitment mismatch')
    return json.loads(private.read_bytes())


def evaluate(m,s,groups,cloud,fold,key):
    require(m['t']==s.t and m['names']==s.names and set(m['points'])==set(ARMS),'Wrong movie')
    center = centers(groups)
    valid = np.isfinite(center).all(1)
    divided = np.array([g is not None and len(g)==2 for g in groups])
    require(valid.any() and all(g is None or len(g) in (1,2) for g in groups),'Invalid endpoints')
    rows = []
    for arm in ARMS:
        points = np.array(m['points'][arm])
        require(points.shape==center.shape and np.isfinite(points).all(),'Invalid prediction')
        keyset = 'atlas_sets' if arm=='atlas' else ('timing_sets' if arm in ('timing','no_motion') else 'graph_sets')
        sets = recenter([np.array(g) for g in m[keyset]],points)
        loss = np.linalg.norm(points-center,axis=1)
        split = np.array([len(g)>1 for g in sets])
        q = metrics(sets,groups,cloud)
        rows.append(dict(fold=fold,movie=key,model=arm,error=loss[valid].mean(),
                         ospa10=q['ospa10'],linked=q['linked'],count_error=q['count_error'],
                         divided_sum=loss[divided].sum(),intact_sum=loss[valid&~divided].sum(),
                         tp=int((split&divided).sum()),fp=int((split&~divided&valid).sum()),
                         fn=int((~split&divided).sum())))
    coverage = dict(fold=fold,movie=key,founders=len(valid),resolved=int(valid.sum()),
                    splits=int(divided.sum()),complete=int(cloud is not None))
    return rows,coverage,center


def pair_error(movies,actual,pair,fold):
    a,b = pair['keys']
    i,j = pair['idx']
    require([movies[a]['names'][l] for l in i]==[movies[b]['names'][l] for l in j],
            'Mismatched paired names')
    mask = np.isfinite(actual[a][i]).all(1)&np.isfinite(actual[b][j]).all(1)
    row = dict(fold=fold,first=a,second=b,matched=len(i),scored=int(mask.sum()))
    for arm in ('atlas','hybrid','no_motion','swapped'):
        errs = []
        for pos,(k,idx) in enumerate([(a,i),(b,j)]):
            p = (np.array(pair['swapped'][pos]) if arm=='swapped'
                 else np.array(movies[k]['points'][arm])[idx])
            require(p.shape==actual[k][idx].shape and np.isfinite(p).all(),'Bad swap')
            if mask.any():
                errs.append(np.linalg.norm((p-actual[k][idx])[mask],axis=1).mean())
        row[arm] = np.mean(errs) if errs else np.nan
    return row


def summarize(df,cov):
    g = df.groupby('model')
    mean = g[['error','ospa10','linked','count_error']].mean()
    totals = g[['tp','fp','fn','divided_sum','intact_sum']].sum()
    mean[['tp','fp','fn']] = totals[['tp','fp','fn']]
    mean['divided_pooled'] = totals.divided_sum/cov.splits.sum()
    mean['intact_pooled'] = totals.intact_sum/(cov.resolved.sum()-cov.splits.sum())
    contrasts = []
    for metric in ('error','ospa10','linked'):
        table = df.pivot(index=['fold','movie'],columns='model',values=metric)
        for label in ARMS:
            if label=='hybrid':
                continue
            delta = (table.hybrid-table[label]).dropna()
            contrasts.append(dict(metric=metric,reference=label,n=len(delta),difference=delta.mean(),
                                  better=(delta<0).sum(),worse=(delta>0).sum(),ties=(delta==0).sum(),
                                  median=delta.median(),minimum=delta.min(),maximum=delta.max(),
                                  **{'fold_'+str(k):v for k,v in delta.groupby(level=0).mean().items()}))
    return mean,pd.DataFrame(contrasts)


def score(root,work,split,remote):
    data = locked(work,remote)
    out = work/'results'
    require(len(data)==3 and not out.exists(),'Expected fresh scoring and 3 folds')
    rows,cov,pairs,weights = [],[],[],[]
    for num,(r,(train,held)) in enumerate(zip(data,folds(split)),1):
        require(r['train']==train and r['held']==held and set(r['movies'])==set(held),'Roster changed')
        weights.append(dict(fold=num,**r['weights']))
        actual = {}
        for k in held:
            a = movie(root,k)
            _,s = view(a)
            y,cloud = truth(a,s)
            block,c,actual[k] = evaluate(r['movies'][k],s,y,cloud,num,k)
            rows.extend(block)
            cov.append(c)
        used = set()
        for pair in r['pairs']:
            keys = set(pair['keys'])
            require(len(keys)==2 and not used&keys and keys<=set(held),'Invalid pair')
            used.update(keys)
            pairs.append(pair_error(r['movies'],actual,pair,num))
    df,coverage,p = map(pd.DataFrame,(rows,cov,pairs))
    mean,diffs = summarize(df,coverage)
    out.mkdir()
    for label,table in [('movies',df),('coverage',coverage),('pairs',p),('contrasts',diffs)]:
        table.to_csv(out/(label+'.csv'),index=False)
    mean.to_csv(out/'summary.csv')
    write(out/'weights.json',weights)
    print(coverage.sum(numeric_only=True))
    print(mean.to_string())
    print(diffs[diffs.metric=='error'].to_string(index=False))
    if len(p):
        print('Paired',len(p),'own better',int((p.hybrid<p.swapped).sum()))
        print(p[['atlas','hybrid','no_motion','swapped']].mean())


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action',choices=['freeze','score'])
    parser.add_argument('root',type=Path)
    parser.add_argument('work',type=Path)
    parser.add_argument('--remote',type=Path)
    parser.add_argument('--workers',type=int,choices=[1,2,3],default=3)
    args = parser.parse_args()
    split = verify(args.root,Path('audit'))
    if args.action=='freeze':
        freeze(args.root,args.work,split,args.workers)
    else:
        score(args.root,args.work,split,args.remote)
