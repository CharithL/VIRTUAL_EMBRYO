"""Paired movie-level scores for locked predictions. Never imported by the forecast."""
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
import pandas as pd
from drift import STEPS,ARMS,LIMIT,partitions
from exchange.methods import folds
from movies import DT,movie,cutoff,cloud
from sources import require
from scoring import trace,linked_error
from study import ospa

MARKS = (100,200,300,350)
PAIRS = [('rollout','base'),('rollout','teacher'),('teacher','base'),
         ('joint','base'),('joint','rollout'),('atlas','base'),('rollout','atlas')]


def unpack(a,n):
    require(a.ndim==2 and a.shape[1]==5 and np.isfinite(a).all(),'Invalid forecast')
    labels = a[:,0].astype(int)
    require(np.array_equal(np.unique(labels),np.arange(1,STEPS+1)) and
            np.array_equal(labels,a[:,0]) and (np.diff(labels)>=0).all(),'Invalid steps')
    origin = np.arange(n)
    result = []
    for block in np.split(a,np.cumsum(np.bincount(labels)[1:-1])):
        idx = block[:,1].astype(int)
        require(len(idx)<=LIMIT and np.array_equal(idx,block[:,1]) and
                idx.min()>=0 and idx.max()<len(origin),'Invalid parent')
        require(np.isin(np.bincount(idx,minlength=len(origin)),[1,2]).all(),'Broken division')
        origin = origin[idx]
        result.append((block[:,2:],origin))
    return result


def passage(counts,k):
    hit = np.flatnonzero(np.asarray(counts)>=k)
    return int(hit[0]+1) if hit.size else None


def windows(values):
    require(len(values)>=100 and np.isfinite(values[:100]).all(),'Incomplete endpoint')
    early,late = np.mean(values[:20]),np.mean(values[80:100])
    return early,late,late-early


def score_one(job):
    root,folder,num,k,meta = job
    a = movie(root,k)
    t = cutoff(a)
    names = list(cloud(a,t).index)
    require((t,names)==(meta['t'],meta['names']),'Wrong launch state')
    actual = trace(a,t,names)
    counts = [len(y) for y,_,_ in actual]
    require(len(actual)>=100 and max(counts)>=350,'Coverage changed')
    frames,results,marks = [],[],[]
    with np.load(folder/(k+'.npz'),allow_pickle=False) as z:
        require(set(z.files)==set(ARMS),'Missing arm')
        for arm in ARMS:
            meta_row = dict(movie=k,fold=num,model=arm)
            seq = unpack(z[arm],len(names))
            pred = [len(x) for x,_ in seq]
            errors,abs_count = [],[]
            for j,(x,px) in enumerate(seq,1):
                n,err,ae,penalty = [np.nan]*4
                if j<=len(actual):
                    y = actual[j-1][0]
                    n,err,ae = len(y),ospa(x,y),abs(len(y)-len(x))
                    penalty = 10*ae/max(len(x),n)
                    errors.append(err)
                    abs_count.append(ae)
                frames.append(dict(**meta_row,step=j,minutes=j*DT,observed=n,predicted=len(x),
                                   ospa=err,abs_count=ae,count_penalty=penalty,
                                   assignment_component=err-penalty))
            early,late,drift = windows(errors)
            ec,lc,dc = windows(abs_count)
            results.append(dict(**meta_row,initial=len(names),followup=len(actual),
                                failure_step=meta['fail'][arm],early=early,late=late,drift=drift,
                                first100=np.mean(errors[:100]),early_count=ec,late_count=lc,
                                count_drift=dc,final_count=pred[-1],hit350=int(max(pred)>=350)))
            for mark in MARKS:
                j,h = passage(counts,mark),passage(pred,mark)
                y,py,v = actual[j-1]
                x,px = seq[j-1]
                dt = (h-j)*DT if h else np.nan
                marks.append(dict(**meta_row,mark=mark,observed_step=j,predicted_step=h,
                                  observed_n=len(y),predicted_n=len(x),hit=int(h is not None),
                                  beyond_followup=int(bool(h and h>len(actual))),
                                  signed_min=dt,abs_min=abs(dt),ospa=errors[j-1],
                                  abs_count=abs_count[j-1],linked=linked_error(x,px,y,py,v),
                                  traceable=v.sum(),founders=len(names)))
    return frames,results,marks


def contrasts(df):
    rows = []
    for group in (0,1,2,3):
        block = df if not group else df[df.fold==group]
        for lhs,rhs in PAIRS:
            sub = lambda a:block.loc[block.model==a].set_index('movie').sort_index()
            a,b = sub(lhs),sub(rhs)
            require(a.index.equals(b.index) and a.index.is_unique,'Unpaired movies')
            for metric in ('drift','late','early','first100','late_count','final_count','hit350'):
                diff = a[metric]-b[metric]
                rows.append(dict(fold=group,left=lhs,right=rhs,metric=metric,n=len(diff),
                                 mean=diff.mean(),median=diff.median(),lower=(diff<0).sum(),
                                 equal=(diff==0).sum(),higher=(diff>0).sum()))
    return pd.DataFrame(rows)


def score(root,work,split,workers):
    folder = work/'private'
    jobs = []
    for num,(train,held) in enumerate(folds(split),1):
        info = json.loads((folder/f'fold{num}.json').read_text())
        require((info['fit'],info['cal'])==partitions(train,held) and
                info['held']==held and info['fold']==num,'Invalid fold')
        jobs.extend((root,folder,num,k,info['movies'][k]) for k in held)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        records = list(pool.map(score_one,jobs))
    frames,movies,marks = [pd.DataFrame([row for block in records for row in block[i]])
                           for i in range(3)]
    require(len(frames)==84*len(ARMS)*STEPS and len(movies)==84*len(ARMS) and
            len(marks)==len(movies)*len(MARKS),'Incomplete study')
    profile = frames.groupby(['model','step','minutes'],as_index=False).agg(
        available=('observed','count'),observed=('observed','mean'),
        predicted_all=('predicted','mean'),ospa=('ospa','mean'),abs_count=('abs_count','mean'),
        count_penalty=('count_penalty','mean'),assignment_component=('assignment_component','mean'))
    summary = movies.groupby('model',as_index=False).agg(
        n=('movie','count'),failures=('failure_step',lambda v:(v>0).sum()),
        early=('early','mean'),late=('late','mean'),drift=('drift','mean'),
        first100=('first100','mean'),late_count=('late_count','mean'),
        hit350=('hit350','sum'),final_count=('final_count','mean'))
    endpoints = marks.groupby(['mark','model'],as_index=False).agg(
        reached=('hit','sum'),after_followup=('beyond_followup','sum'),
        observed_n=('observed_n','mean'),predicted_n=('predicted_n','mean'),
        count_mae=('abs_count','mean'),ospa=('ospa','mean'),linked=('linked','mean'),
        linked_n=('linked','count'),timing_mae=('abs_min','mean'),bias_min=('signed_min','mean'),
        traced=('traceable','sum'),founders=('founders','sum'))
    tables = dict(frames=frames,profile=profile,movies=movies,milestones=marks,
                  summary=summary,endpoints=endpoints,contrasts=contrasts(movies))
    out = work/'results'
    out.mkdir(exist_ok=False)
    for key,table in tables.items():
        table.to_csv(out/(key+'.csv'),index=False)
    print(summary.to_string(index=False))
    print(endpoints[endpoints.mark==350].to_string(index=False))
