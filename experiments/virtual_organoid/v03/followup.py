"""Exploratory checks prompted by the main outcomes. No changes to primary scores."""
import argparse
import copy
from pathlib import Path
import numpy as np
from run_v03 import ROOT, dev, act, measurements, save, write


def gene_check(data):
    forecasts=[]
    for i,d in enumerate(sorted(data['rate'])[2:],2):
        prior=sorted(data['rate'])[:i]
        new=dev.estimate(data,prior,d)
        freeze=copy.deepcopy(data)
        freeze['ntrk2']={t:v for t,v in data['ntrk2'].items() if t<=prior[-1]}
        old=dev.estimate(freeze,prior,d)
        forecasts.append(dict(day=d,observed=data['rate'][d],log_age=new['log_age'],
                updated_gene=new['gene'],earlier_gene=old['gene']))
    return forecasts,{k:float(np.mean([abs(r[k]-r['observed']) for r in forecasts]))
                for k in ('log_age','updated_gene','earlier_gene')}


def sensitivity(data):
    rng=np.random.default_rng(302)
    outcomes=[]
    for _ in range(1000):
        new={k:{d:(v*rng.uniform(.85,1.15) if k in ('rate','ntrk2','area') else v)
                 for d,v in s.items()} for k,s in data.items()}
        outcomes.append(gene_check(new)[1])
    return {k:float(np.mean([r[k]<r['log_age'] for r in outcomes]))
            for k in ('updated_gene','earlier_gene')}


def slow_model(train):
    if train.shape!=(6000,16):
        raise ValueError('Use 300 training seconds')
    bins=np.searchsorted([50,500],train.reshape(300,20,16).sum((1,2)),side='right')
    marginal=np.bincount(bins,minlength=3)/len(bins)
    count=np.zeros((3,3),int)
    np.add.at(count,(bins[:-1],bins[1:]),1)
    transition=(count+marginal[None,:])/(count.sum(1)[:,None]+1)
    banks=[train[np.repeat(bins==j,20)] for j in range(3)]
    return transition,banks,int(bins[-1])


def generate(model,seed):
    transition,banks,last=model
    rng=np.random.default_rng(seed)
    result=[]
    for _ in range(300):
        last=int(rng.choice(3,p=transition[last]))
        pool=banks[last]
        # Generate the second by resampling individual 50 ms vectors, never copying a run.
        result.append(pool[rng.integers(len(pool),size=20)])
    return np.vstack(result)


def onset(model,grid):
    prev=np.r_[model['final'],act.state(grid)[:-1]]
    low=prev<4
    target=act.state(grid)[low]==4
    train=act.state(model['train'])
    hist=train[1:][train[:-1]<4]
    p=np.mean(hist==4)
    return dict(eligible=int(low.sum()),onsets=int(target.sum()),
        baseline=float(np.mean((p-target)**2)),markov=float(np.mean(
            (model['trans'][prev[low],4]-target)**2)))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT/'results')
    out=p.parse_args().out
    out.mkdir(exist_ok=True,parents=True)
    d=dev.stages()
    forecasts,gene=gene_check(d)
    records=list(measurements.recording(measurements.verified()))
    rows,win=[],[]
    for j,c in enumerate(('TL','TR','BL','BR')):
        train=np.vstack([b for q,w,b in records if q==c and w<30])
        test=np.vstack([b for q,w,b in records if q==c and w>=30])
        model=act.fit(train)
        model['train']=train
        rows.append(dict(quadrant=c,**onset(model,test)))
        slow=slow_model(train)
        for seed in range(101,113):
            bins=generate(slow,[seed,j,306])
            if bins.shape!=(6000,16):
                raise RuntimeError('Simulation clock')
            for window,g in enumerate(bins.reshape(30,200,16)):
                win.append(dict(quadrant=c,seed=seed,window=window,**act.describe(g)))
    summary={k:float(np.median([r[k] for r in win if r[k] is not None])) for k in act.METRICS}
    summary['events_p90']=float(np.percentile([r['events_s'] for r in win],90))
    save(out/'slow_windows.csv',win)
    save(out/'onsets.csv',rows)
    save(out/'gene_check.csv',forecasts)
    result=dict(gene_mae=gene,gene_beats_log_age_with_perturbation=sensitivity(d),
        slow_windows=summary,onset_brier={k:float(np.mean([r[k] for r in rows]))
                                        for k in ('baseline','markov')})
    write(out/'exploratory.json',result)
    print(result)

if __name__=='__main__':
    main()
