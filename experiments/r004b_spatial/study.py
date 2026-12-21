"""Separate entry points for fitting, prediction lock verification and outcome scoring."""
import argparse
import json
from pathlib import Path
import platform
import numpy as np
import pandas as pd
import scipy
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from sources import digest,write,verify,require
from movies import cutoff,snapshot,movie,truth,completed,H
from atlas import template_for,infer,named_pose,mechanics,Atlas
from models import Network,features,targets,decode
from cycles import Cycles,observed

FAMILIES = ('M6','M7','M7_current','M8')
CODE = ['sources.py','movies.py','atlas.py','models.py','cycles.py','study.py','test_study.py',
        'requirements.txt','README.md']


def ospa(x,y,cap=10.):
    n,m = len(x),len(y)
    if min(n,m)==0:
        return cap if max(n,m) else 0.
    cost = np.minimum(cdist(x,y),cap)
    return (cost[linear_sum_assignment(cost)].sum()+cap*abs(n-m))/max(n,m)


def view(a):
    t = cutoff(a)
    prefix = a.loc[a.time<=t].copy()
    return prefix,snapshot(prefix)


def fit(root,keys):
    train,examples = [],[]
    for key in keys:
        a = movie(root,key)
        prefix,s = view(a)
        y,_ = truth(a,s)
        train.append((s,y))
    template = template_for(train)
    atlas = Atlas(train,template)
    samples = {False:[],True:[]}
    for key,(s,y) in zip(keys,train):
        a = movie(root,key)
        nr = named_pose(s,template)
        for n,g,p in observed(a[a.time<=s.t],s,nr):
            v = completed(a,n)
            if v is not None:
                examples.append((n,g,p,v@nr))
        r,_ = infer(s,template)
        t,mask = targets(s,r,y)
        for current in samples:
            samples[current].append((features(s,r,current),t,mask))
    cycles = Cycles(examples)
    nets = {label:Network(label).fit(samples[label=='M7_current']) for label in FAMILIES}
    design = np.concatenate([d[0].reshape(len(k),-1)[k] for d,t,k in samples[False]])
    dy = np.concatenate([t[k,:3] for d,t,k in samples[False]])
    ridge = np.linalg.solve(design.T@design+10*np.eye(design.shape[1]),design.T@dy)
    return atlas,cycles,nets,ridge


def forecast(prefix,atlas,cycles,nets,ridge):
    s = snapshot(prefix)
    nr = named_pose(s,atlas.template)
    r,names = infer(s,atlas.template)
    pred = dict(M0=s.x[:,None], M1=(s.x+H*s.speed)[:,None],
                M2=atlas.predict(s,nr,s.names,0.), M2_offset=atlas.predict(s,nr,s.names,1.),
                M3=atlas.predict(s,r,names,0.),M3_offset=atlas.predict(s,r,names,1.),
                M3_shrink=atlas.predict(s,r,names,atlas.rho),M5=(s.x+mechanics(s))[:,None])
    data = features(s,r)
    pred['ridge'] = (s.x+data[0].reshape(len(names),-1)@ridge@r.T)[:,None]
    for label,net in nets.items():
        out,_ = net.forward(features(s,r,True) if label=='M7_current' else data)
        pred[label] = decode(s,r,out)
    birth = observed(prefix,s,nr)
    return dict(t=s.t,names=s.names,inferred=names,nr=nr.tolist(),
                predictions={k:[g.tolist() for g in sets] for k,sets in pred.items()},
                newborns=int((s.age==0).sum()),ancestry=len(birth),cycles=cycles.predict(birth))


def commitment(audit, private):
    return dict(code={f:digest(f) for f in CODE},
                inputs={f:digest(audit/f) for f in ('files.csv','inventory.csv','overlap.csv','split.json')},
                predictions=digest(private/'forecasts.json'), scope='development only')


def freeze(root,split,audit,private,lock):
    require(not lock.exists() and not (private/'forecasts.json').exists(),'Use a fresh run directory')
    private.mkdir(parents=True,exist_ok=True)
    atlas,cycles,nets,ridge = fit(root,split['fit'])
    payload = {}
    for key in split['evaluation']:
        prefix,_ = view(movie(root,key))
        payload[key] = forecast(prefix,atlas,cycles,nets,ridge)
    meta = dict(python=platform.python_version(),numpy=np.__version__,scipy=scipy.__version__,
                pandas=pd.__version__,rho=atlas.rho,phi=cycles.phi,
                free=None if cycles.free is None else cycles.free.tolist(),
                supported_identities=sorted(cycles.stats))
    write(private/'forecasts.json',dict(movies=payload,fit=meta))
    write(lock,commitment(audit,private))
    print('Frozen',len(payload),'development movies.',meta)
    print('Publish the lock and verify the remote copy before running score.')


def metrics(sets,y,cloud):
    pred = np.concatenate(sets)
    valid = [(p,g) for p,g in zip(sets,y) if g is not None]
    row = {f'ospa{c}':ospa(pred,cloud,c) if cloud is not None else np.nan for c in (5,10,15)}
    row.update(count_error=abs(len(pred)-len(cloud)) if cloud is not None else np.nan,
               linked=np.mean([ospa(p,g) for p,g in valid]) if valid else np.nan,
               centroid=np.mean([np.linalg.norm(p.mean(0)-g.mean(0)) for p,g in valid]) if valid else np.nan,
               split_errors=sum((len(p)>1)!=(len(g)>1) for p,g in valid),
               predicted_splits=sum(len(p)>1 for p in sets))
    return row


def score(root,split,audit,private,lock,out,expected):
    require(expected==digest(lock),'Remote lock digest mismatch')
    require(json.loads(lock.read_text())==commitment(audit,private),'Lock mismatch')
    data = json.loads((private/'forecasts.json').read_text())
    require(set(data['movies'])==set(split['evaluation']),'Evaluation roster changed')
    rows,cycles,counts = [],[],[]
    for key,item in data['movies'].items():
        a = movie(root,key)
        _,s = view(a)
        require((s.t,s.names)==(item['t'],item['names']),'Track order changed')
        y,cloud = truth(a,s)
        for label,sets in item['predictions'].items():
            require(len(sets)==len(y),'Missing founder')
            rows.append(dict(movie=key,model=label,**metrics(list(map(np.asarray,sets)),y,cloud)))
        ncycle = 0
        for n,rec in item['cycles'].items():
            v = completed(a,n)
            if v is None:
                continue
            ncycle += 1
            z = (v@np.array(item['nr'])-rec['mean'])/rec['sd']
            for label,p in rec['forecasts'].items():
                cycles.append(dict(movie=key,model=label,mae=np.mean(np.abs(z-p))))
        counts.append(dict(movie=key,founders=len(y),complete=int(cloud is not None),
                           unresolved=sum(g is None for g in y),
                           splits=sum(g is not None and len(g)>1 for g in y),
                           correct=sum(n==p for n,p in zip(s.names,item['inferred'])),
                           newborns=item['newborns'],ancestry=item['ancestry'],
                           supported=len(item['cycles']),cycle_scored=ncycle))
    out.mkdir(parents=True,exist_ok=False)
    cov = pd.DataFrame(counts)
    cov.to_csv(out/'coverage.csv',index=False)
    df = pd.DataFrame(rows)
    df.to_csv(out/'movies.csv',index=False)
    summary = df.groupby('model').mean(numeric_only=True).sort_values('ospa10')
    summary.to_csv(out/'spatial.csv')
    pair = df.pivot(index='movie',columns='model',values='ospa10')
    delta = (pair.M7-pair.M3).dropna()
    write(out/'contrast.json',dict(movies=len(delta),mean=None if delta.empty else float(delta.mean()),
          m7_better=int((delta<0).sum()),m3_better=int((delta>0).sum()),ties=int((delta==0).sum())))
    write(out/'fit.json',data['fit'])
    c = pd.DataFrame(cycles,columns=['movie','model','mae'])
    m = c.groupby(['movie','model']).mae.mean().reset_index()
    m.to_csv(out/'cycle_movies.csv',index=False)
    m.groupby('model').mae.agg(['count','mean']).to_csv(out/'cycles.csv')
    print(cov.sum(numeric_only=True),summary,m.groupby('model').mae.mean(),sep='\n')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=['freeze','score'])
    p.add_argument('root',type=Path)
    p.add_argument('--audit',type=Path,default=Path('audit'))
    p.add_argument('--private',type=Path,default=Path('private'))
    p.add_argument('--lock',type=Path,default=Path('LOCK.json'))
    p.add_argument('--out',type=Path,default=Path('results'))
    p.add_argument('--verified-sha256')
    args = p.parse_args()
    split = verify(args.root,args.audit)
    common = args.root,split,args.audit,args.private,args.lock
    if args.action=='freeze':
        freeze(*common)
    else:
        score(*common,args.out,args.verified_sha256)
