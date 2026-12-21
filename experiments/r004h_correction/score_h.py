"""Development-only scoring. No fit or calibration calls here."""
import json
import numpy as np
import pandas as pd
from trial_h import LAYOUT,label,fingerprint,ARMS,SEEDS,VARIANTS
from correction import OFFSETS
from sources import require
from movies import movie,cloud,cutoff,DT
from outcomes_g import errors,FIELDS
from scoring import trace,linked_error,split_scores
from scoring_d import unpack,passage

PAIRS = [('joint','control'),('joint','base'),('self','observed'),('joint','self'),
         ('control','observed'),('move','control'),('split','control'),
         ('joint','move'),('joint','split'),('observed','base'),('joint','atlas')]
METRICS = ['late','drift','early','matched','assignment','penalty','count_mae','count_bias',
           'at350','linked350','count350','first_mae','first_hit_rate','time_mae',
           'reached','missed','extra','fail','final_count','count100']
STEPS = list(range(1,21))+list(range(81,101))


def measure(arr,truth,n,observed,hit):
    seq = unpack(arr,n)
    counts = np.array([len(x) for x,ids in seq])
    crossing = passage(counts,350)
    which = sorted(set(STEPS+[hit]))
    frame = {}
    for j in which:
        x,y = seq[j-1][0],truth[j-1][0]
        loss = errors(x,y)
        frame[j] = dict(step=j,predicted=len(x),observed=len(y),**dict(zip(FIELDS,loss)))
    late = {k:np.mean([frame[j][k] for j in range(81,101)]) for k in FIELDS}
    early = np.mean([frame[j]['ospa'] for j in range(1,21)])
    score = late.pop('ospa')
    first = split_scores(truth,seq,n,100)
    time = (crossing-hit)*DT if crossing else np.nan
    result = dict(initial=n,late=score,early=early,drift=score-early,**late,**first,
        first_mae=DT*first['abs_gap_steps']/first['both'] if first['both'] else np.nan,
        first_hit_rate=first['within_step']/max(1,first['actual_first']),
        at350=frame[hit]['ospa'],count350=frame[hit]['count_mae'],
        linked350=linked_error(*seq[hit-1],*truth[hit-1]),observed_step=hit,
        predicted_step=crossing,reached=int(bool(crossing)),time_bias=time,time_mae=abs(time),
        count100=np.abs(counts[:100]-observed[:100]).mean(),final_count=counts[-1],
        coverage=len(observed),final_bias=counts[-1]-observed[-1] if len(observed)==108 else np.nan)
    return result,[frame[j] for j in which]


def score_one(job):
    root,key,fold,info,folder,out = job
    a = movie(root,key)
    t = cutoff(a)
    names = list(cloud(a,t).index)
    require(t==info['t'] and names==info['names'],'Launch mismatch')
    truth = trace(a,t,names)
    observed = np.array([len(x) for x,_,_ in truth])
    hit = passage(observed,350)
    require(len(observed)>=100 and hit,'Missing primary window or crossing')
    saved,rows,frame = {},[],[]
    for arm,seed,variant in LAYOUT:
        h,stop = info['results'][label(arm,seed,variant)]
        if h not in saved:
            arr = np.load(folder/(h+'.npy'),allow_pickle=False)
            require(fingerprint(arr)==h,'Changed trajectory')
            saved[h] = measure(arr,truth,len(names),observed,hit)
        row,steps = saved[h]
        head = dict(fold=fold,movie=key,model=arm,seed=seed,variant=variant)
        rows.append(dict(**head,**row,stop=stop,fail=int(stop>0)))
        frame.extend(dict(**head,**s) for s in steps)
    pd.DataFrame(rows).to_csv(out/(key+'_movies.csv'),index=False)
    pd.DataFrame(frame).to_csv(out/(key+'_steps.csv'),index=False)


def contrast(d):
    rows = []
    for arm in ARMS:
        sub = d[(d.model==arm)|(d.model=='atlas')]
        for metric in METRICS:
            mat = sub.pivot(index=['fold','movie'],columns=['variant','seed'],values=metric)
            for left,right in PAIRS:
                a = mat[left].loc[:,list(SEEDS)].to_numpy()
                b = mat[right].to_numpy() if right=='atlas' else mat[right].loc[:,list(SEEDS)].to_numpy()
                gap = a-b
                valid = np.isfinite(gap).all(1)
                if not valid.any():
                    continue
                folds = mat.index.get_level_values('fold').to_numpy()[valid]
                gap = gap[valid]
                by_seed,by_movie = gap.mean(0),gap.mean(1)
                fg = [by_movie[folds==k].mean() if np.any(folds==k) else np.nan for k in (1,2,3)]
                stable = bool(gap.mean()<0 and (by_seed<0).sum()>=8 and all(v<0 for v in fg))
                rows.append(dict(model=arm,metric=metric,left=left,right=right,n=len(gap),
                    delta=gap.mean(),fold1=fg[0],fold2=fg[1],fold3=fg[2],
                    seed_low=by_seed.min(),seed_high=by_seed.max(),seeds_lower=(by_seed<0).sum(),
                    movies_lower=(by_movie<0).sum(),movies_higher=(by_movie>0).sum(),
                    movies_equal=(by_movie==0).sum(),median= np.median(by_movie),
                    consistent_gain=stable if metric=='late' else None))
    return pd.DataFrame(rows)


def summarize(work):
    dest = work/'results'
    paths = sorted(dest.glob('*_movies.csv'))
    require(len(paths)==84,'Incomplete study')
    d = pd.concat([pd.read_csv(p) for p in paths],ignore_index=True)
    idx = ['model','variant','seed']
    require(len(d)==84*len(LAYOUT) and not d.duplicated(idx+['movie']).any(),'Unbalanced study')
    require(d.late.notna().all() and d.groupby('movie').fold.nunique().eq(1).all(),'Incomplete outcome')
    d.to_csv(dest/'movies.csv',index=False)
    per_seed = d.groupby(idx)[METRICS].mean().reset_index()
    summary = per_seed.groupby(idx[:2])[METRICS].mean()
    stats = per_seed.groupby(idx[:2]).late.agg(['std','min','max'])
    summary = summary.join(stats)
    per_fold = d.groupby(idx[:2]+['fold'])[METRICS].mean()
    per_seed.to_csv(dest/'seeds.csv',index=False)
    summary.to_csv(dest/'summary.csv')
    per_fold.to_csv(dest/'folds.csv')
    contrast(d).to_csv(dest/'contrasts.csv',index=False)
    training = []
    for i in (1,2,3):
        for p in sorted((work/str(i)/'tuned').glob('*.json')):
            row = json.loads(p.read_text())
            parent = json.loads((p.parent.parent/'logs'/f"{row['seed']}_{row['model']}.json").read_text())
            row.update({f'base_epoch_{j}':v for j,v in enumerate(parent['losses'],1)})
            row.update(base_shift=parent['shift'],base_updates=parent['updates'])
            row.update({f'cal_{off:+.2f}':v for off,v in zip(OFFSETS,row.pop('calibration'))})
            training.append(row)
    require(len(training)==120,'Missing continuations')
    pd.DataFrame(training).to_csv(dest/'training.csv',index=False)
    print(summary[['early','late','drift','matched','count_mae','first_mae','reached']].to_string())


