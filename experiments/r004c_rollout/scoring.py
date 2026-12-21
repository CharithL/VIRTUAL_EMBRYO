"""Outcome access starts after byte-level forecast verification."""
from concurrent.futures import ProcessPoolExecutor
import json
import numpy as np
import pandas as pd
from sources import require
from study import ospa
from movies import movie,cutoff,cloud,DT
from transition import frame_map,links,STEPS
from exchange.methods import folds
from rollout import ARMS,unpack


def passage(count):
    idx = np.flatnonzero(np.asarray(count)>=100)
    return int(idx[0]+1) if idx.size else None


def trace(a,t,names):
    frames = frame_map(a,t)
    origin = np.arange(len(names))
    good = np.ones(len(names),bool)
    prev = names
    actual = []
    for step in range(1,STEPS+1):
        if step not in frames:
            break
        now,loc = frames[step]
        links_in,born,valid = links(prev,now)
        lost = origin[~valid]
        good[lost[lost>=0]] = False
        origin = np.where(links_in>=0,origin[links_in.clip(min=0)],-1)
        actual.append((loc,origin,good.copy()))
        prev = now
    return actual


def linked_error(x,px,y,py,valid):
    """Equal founder weights, even when one has multiple descendants."""
    keys = np.flatnonzero(valid)
    if not len(keys):
        return np.nan
    ix = np.bincount(px,minlength=len(valid))
    iy = np.bincount(py[py>=0],minlength=len(valid))
    singles = keys[(ix[keys]==1)&(iy[keys]==1)]
    nx = np.zeros(len(valid),int)
    ny = np.zeros(len(valid),int)
    nx[px] = np.arange(len(px))
    ny[py[py>=0]] = np.flatnonzero(py>=0)
    dist = np.linalg.norm(x[nx[singles]]-y[ny[singles]],axis=1)
    total = np.minimum(dist,10.).sum()
    for k in keys[(ix[keys]!=1)|(iy[keys]!=1)]:
        total += ospa(x[px==k],y[py==k])
    return total/len(keys)


def split_scores(actual,forecast,n,horizon):
    first = np.zeros((2,n),int)
    for j in range(horizon):
        for a,ids in enumerate((actual[j][1],forecast[j][1])):
            split = np.bincount(ids[ids>=0],minlength=n)>1
            first[a,split & (first[a]==0)] = j+1
    valid = actual[horizon-1][2]
    act,pred = first[:,valid]
    both = (act>0)&(pred>0)
    gap = np.abs(act[both]-pred[both])
    return dict(founders_scored=int(valid.sum()),actual_first=int((act>0).sum()),
                predicted_first=int((pred>0).sum()),both=int(both.sum()),
                missed=int(((act>0)&(pred==0)).sum()),extra=int(((pred>0)&(act==0)).sum()),
                exact=int((gap==0).sum()),within_step=int((gap<=1).sum()),
                abs_gap_steps=int(gap.sum()))


def score_movie(job):
    root,folder,key,info,ref,fold = job
    a = movie(root,key)
    t = cutoff(a)
    names = list(cloud(a,t).index)
    require((t,names)==(info['t'],info['names']),'Wrong landmark')
    actual = trace(a,t,names)
    require(bool(actual),'No follow up')
    counts = [len(r[0]) for r in actual]
    hit = passage(counts)
    frames,summary = [],[]
    with np.load(folder/(key+'.npz'),allow_pickle=False) as z:
        require(set(z.files)==set(ARMS),'Arm missing')
        for label in ARMS:
            seq = unpack(z[label],len(names))
            reach = passage([len(x) for x,_ in seq])
            head = dict(movie=key,fold=fold,model=label)
            block = []
            for j,((y,py,v),(x,px)) in enumerate(zip(actual,seq),1):
                row = dict(**head,step=j,minutes=j*DT,observed=len(y),predicted=len(x),
                           abs_count=abs(len(x)-len(y)),median_count=ref[j-1],
                           median_abs_count=abs(ref[j-1]-len(y)),ospa=ospa(x,y),
                           linked=linked_error(x,px,y,py,v),resolved=int(v.sum()))
                block.append(row)
            frames.extend(block)
            item = dict(**head,start=len(names),followed=len(actual),
                        failed=info['fail'][label],observed_hit=hit,predicted_hit=reach,
                        mean_ospa=float(np.mean([r['ospa'] for r in block])),
                        mean_count_error=float(np.mean([r['abs_count'] for r in block])))
            if hit:
                target = block[hit-1]
                item.update(**{'at_'+k:target[k] for k in
                            ('predicted','observed','ospa','linked','abs_count','median_abs_count')})
                item.update(split_scores(actual,seq,len(names),hit))
                if reach:
                    item.update(time_error=(reach-hit)*DT,abs_time_error=abs(reach-hit)*DT,
                                near=int(abs(reach-hit)<=1))
            summary.append(item)
    return frames,summary


def score(root,work,split,workers):
    folder = work/'private'
    out = work/'results'
    require(not out.exists(),'Already scored')
    jobs = []
    for i,(train,held) in enumerate(folds(split),1):
        record = json.loads((folder/f'fold{i}.json').read_text())
        require(record['train']==train and record['held']==held and record['fold']==i,
                'Changed evaluation roster')
        jobs.extend((root,folder,k,record['movies'][k],record['median'],i) for k in held)
    steps,movies = [],[]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for f,m in pool.map(score_movie,jobs):
            steps.extend(f)
            movies.extend(m)
    df,m = pd.DataFrame(steps),pd.DataFrame(movies)
    out.mkdir()
    df.to_csv(out/'frames.csv',index=False)
    m.to_csv(out/'movies.csv',index=False)
    profile = df.groupby(['model','step','minutes']).agg(
        movies=('movie','size'),observed=('observed','mean'),predicted=('predicted','mean'),
        count_mae=('abs_count','mean'),ospa=('ospa','mean'),linked=('linked','mean'),
        median_count_mae=('median_abs_count','mean'),resolved=('resolved','sum')).reset_index()
    profile.to_csv(out/'profile.csv',index=False)
    summary = []
    for label,x in m.groupby('model'):
        row = dict(model=label,movies=len(x),failures=int((x.failed>0).sum()),
                   observed_cross=int(x.observed_hit.count()),predicted_cross=int(x.predicted_hit.count()),
                   mean_ospa=x.mean_ospa.mean(),mean_count_error=x.mean_count_error.mean())
        for k in ('at_observed','at_predicted','at_abs_count','at_median_abs_count','at_ospa',
                  'at_linked','abs_time_error','time_error'):
            row[k] = x[k].mean() if k in x else np.nan
        for k in ('near','founders_scored','actual_first','predicted_first','both','exact','within_step',
                  'missed','extra','abs_gap_steps'):
            row[k] = x[k].sum() if k in x else np.nan
        row['joint'] = int((x.predicted_hit.notna() & x.observed_hit.notna()).sum())
        summary.append(row)
    summary = pd.DataFrame(summary).set_index('model')
    summary.to_csv(out/'summary.csv')
    comparisons = []
    for k in ('at_ospa','at_linked','at_abs_count','mean_ospa','mean_count_error'):
        if k not in m:
            continue
        p = m.pivot(index=['fold','movie'],columns='model',values=k)
        for name in ARMS:
            if name=='hybrid':
                continue
            d = (p.hybrid-p[name]).dropna()
            comparisons.append(dict(metric=k,reference=name,n=len(d),mean=d.mean(),
                wins=int((d<0).sum()),ties=int((d==0).sum()),losses=int((d>0).sum()),
                **{'fold_'+str(i):v for i,v in d.groupby(level=0).mean().items()}))
    pd.DataFrame(comparisons).to_csv(out/'contrasts.csv',index=False)
    print(summary.to_string())
    print(profile[(profile.model=='hybrid')&(profile.step%4==0)].to_string(index=False))
