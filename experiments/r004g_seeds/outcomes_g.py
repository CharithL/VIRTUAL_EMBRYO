"""Read held-out post-launch observations only in the locked scoring stage."""
import json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from study_g import label,LAYOUT,FIXED,LEARNED,SEEDS,nn,STEPS
from sources import require,write
from movies import DT,movie,cutoff,cloud
from scoring_d import passage,unpack
from scoring import trace,linked_error

FIELDS = ('ospa','matched','assignment','penalty','count_mae','count_bias')


def errors(x,y):
    n,m = len(x),len(y)
    require(min(n,m)>0,'Empty point set')
    matrix = cdist(x,y).clip(max=10.)
    cost = matrix[linear_sum_assignment(matrix)].sum()
    large,small = max(n,m),min(n,m)
    term = cost/large
    penalty = 10.*abs(n-m)/large
    return term+penalty,cost/small,term,penalty,abs(n-m),n-m


def average(a):
    return np.mean(a) if len(a) else np.nan


def one(job):
    root,work,k,meta = job
    a = movie(root,k)
    t = cutoff(a)
    start = list(cloud(a,t).index)
    require(t==meta['t'] and start==meta['names'],'Launch mismatch')
    truth = trace(a,t,start)
    counts = [len(v[0]) for v in truth]
    obs = passage(counts,350)
    outcomes,frames = [],[]
    with np.load(work/'private'/(k+'.npz'),allow_pickle=False) as z:
        require(set(z.files)=={label(*v) for v in LAYOUT},'Arm missing')
        for arm,seed in LAYOUT:
            key = label(arm,seed)
            seq = unpack(z[key],len(start))
            h = passage([len(x) for x,_ in seq],350)
            head = dict(movie=k,model=arm,seed=seed)
            rows = []
            for j,(x,px) in enumerate(seq,1):
                measured = j<=len(counts)
                loss = errors(x,truth[j-1][0]) if measured else [np.nan]*len(FIELDS)
                row = dict(**head,step=j,minutes=j*DT,predicted=len(x),
                           observed=counts[j-1] if measured else np.nan,**dict(zip(FIELDS,loss)))
                rows.append(row)
            frames.extend(rows)
            late = {f:average([r[f] for r in rows[80:100]]) for f in FIELDS}
            early = average([r['ospa'] for r in rows[:20]])
            hit = dict(at350=np.nan,at350_count=np.nan,at350_matched=np.nan,linked350=np.nan,
                       founders350=np.nan)
            if obs:
                x,px = seq[obs-1]
                y,py,valid = truth[obs-1]
                mark = rows[obs-1]
                hit.update(at350=mark['ospa'],at350_count=mark['count_mae'],
                           at350_matched=mark['matched'],linked350=linked_error(x,px,y,py,valid),
                           founders350=int(valid.sum()))
            when = (h-obs)*DT if (h and obs) else np.nan
            outcomes.append(dict(**head,**late,**hit,initial=len(start),coverage=len(counts),
                failure_step=meta['fail'][key],early=early,drift=late['ospa']-early,
                first100=average([r['ospa'] for r in rows[:100]]),
                observed_step=obs,predicted_step=h,reached=int(bool(h)),joint=int(bool(h and obs)),
                after_followup=int(bool(h and h>len(counts))),time_bias=when,time_mae=abs(when),
                final_count=rows[-1]['predicted'],final_bias=rows[-1]['count_bias']))
    return outcomes,frames


def summarize(d):
    by_seed = d.groupby(['model','seed'],as_index=False).agg(
        n=('movie','size'),late_n=('ospa','count'),late=('ospa','mean'),matched=('matched','mean'),
        assignment=('assignment','mean'),penalty=('penalty','mean'),count_mae=('count_mae','mean'),
        count_bias=('count_bias','mean'),early=('early','mean'),drift=('drift','mean'),
        first100=('first100','mean'),reached=('reached','sum'),observed350=('observed_step','count'),
        at350=('at350','mean'),at350_count=('at350_count','mean'),
        at350_matched=('at350_matched','mean'),linked350=('linked350','mean'),
        joint=('joint','sum'),time_mae=('time_mae','mean'),time_bias=('time_bias','mean'),
        after_followup=('after_followup','sum'),final_count=('final_count','mean'),
        final_n=('final_bias','count'),final_bias=('final_bias','mean'),
        failures=('failure_step',lambda s:int((s>0).sum())))
    anon = by_seed.model.isin(nn.ARMS)
    by_seed.loc[anon,'rank'] = by_seed[anon].groupby('seed').late.rank()
    require(by_seed.n.eq(21).all() and by_seed.late_n.min()>0,'Missing full late windows')
    mean = by_seed.drop(columns='seed').groupby('model').mean(numeric_only=True)
    stats = by_seed.groupby('model').agg(seeds=('seed','size'),sd=('late','std'),
              low=('late','min'),high=('late','max'),rank_low=('rank','min'),
              rank_high=('rank','max'),hit_min=('reached','min'),hit_max=('reached','max'),
              first=('rank',lambda v:(v==1).sum()))
    out = mean.join(stats)
    out.loc[~out.index.isin(nn.ARMS),'first'] = np.nan
    out.loc[list(FIXED),'seeds'] = 0
    return by_seed,out.reset_index()


def contrasts(d):
    comp = [('gru',k) for k in nn.ARMS if k!='gru']
    comp += [('fusion','atlas'),('atlas_gnn','atlas'),('fusion','atlas_gnn'),('gru','atlas'),
             ('gru','static'),('gru','clock')]
    rows = []
    for metric in ('ospa','matched','count_mae','at350','linked350'):
        for left,right in comp:
            def matrix(arm):
                sub = d[d.model==arm].pivot(index='movie',columns='seed',values=metric).sort_index()
                if arm in FIXED:
                    return np.broadcast_to(sub[[0]].to_numpy(),(len(sub),len(SEEDS)))
                return sub[list(SEEDS)].to_numpy()
            diff = matrix(left)-matrix(right)
            mask = np.isfinite(diff).all(1)
            diff = diff[mask]
            if len(diff):
                seed,gap = diff.mean(0),diff.mean(1)
                rows.append(dict(left=left,right=right,metric=metric,n=len(diff),delta=seed.mean(),
                                 low=seed.min(),high=seed.max(),seed_wins=(seed<0).sum(),
                                 movie_wins=(gap<0).sum(),ties=(gap==0).sum(),movie_losses=(gap>0).sum()))
    return pd.DataFrame(rows)


def score(root,work,test,workers):
    # Disallow an accidental second scoring invocation.
    out = work/'results'
    out.mkdir(exist_ok=False)
    info = json.loads((work/'private'/'info.json').read_text())
    jobs = [(root,work,k,info[k]) for k in test]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        blocks = list(pool.map(one,jobs))
    movies = pd.DataFrame([r for rows,_ in blocks for r in rows])
    frames = pd.DataFrame([r for _,frame in blocks for r in frame])
    require(len(movies)==len(LAYOUT)*21 and len(frames)==len(movies)*108,'Incomplete scores')
    movies.to_csv(out/'movies.csv',index=False)
    frames.to_csv(out/'frames.csv',index=False)
    by_seed,summary = summarize(movies)
    paired = contrasts(movies)
    profile = frames.groupby(['model','step','minutes'],as_index=False).agg(
        n=('movie','size'),available=('observed','count'),predicted=('predicted','mean'),
        observed=('observed','mean'),ospa=('ospa','mean'),matched=('matched','mean'),
        count_mae=('count_mae','mean'),count_bias=('count_bias','mean'))
    logs = []
    for file in sorted((work/'logs').glob('*.json')):
        row = json.loads(file.read_text())
        row.update({f'loss_{i+1}':v for i,v in enumerate(row.pop('losses'))})
        logs.append(row)
    for name,tab in dict(seeds=by_seed,summary=summary,contrasts=paired,
                         profile=profile,training=pd.DataFrame(logs)).items():
        tab.to_csv(out/(name+'.csv'),index=False)
    print(summary[['model','late','low','high','first','matched','count_mae','reached','failures']].to_string(index=False))
