"""Time-ordered, study-level comparison. These data cannot be joined per organoid."""
from pathlib import Path
import csv
import numpy as np

ROOT=Path(__file__).resolve().parent
METHODS=('last','linear_age','log_age','area','gene','combined','previous_only','cell_scenario')
TYPES=('area','ntrk2','excitatory','inhibitory','rate')


def stages():
    result={k:{} for k in TYPES}
    with (ROOT/'stages.csv').open() as handle:
        for r in csv.DictReader(handle):
            result[r['measurement']][int(r['day'])]=float(r['value'])
    return result


def latest(series,before):
    """Strictly earlier observations only. Never fill backwards."""
    valid=[d for d in series if d<before]
    if not valid:
        return None,None
    d=max(valid)
    return d,series[d]


def inputs(data,day,cut=None):
    stop=day if cut is None else min(cut,day)
    area_day,area=latest(data['area'],stop)
    gene_day,gene=latest(data['ntrk2'],stop)
    cell_day,e=latest(data['excitatory'],stop)
    _,i=latest(data['inhibitory'],stop)
    # Neutral until two cell measurements are available. No cellular slope is estimable.
    ratio=1.
    if cell_day is not None and cell_day>min(data['excitatory']):
        first=min(data['excitatory'])
        ratio=(e+i)/(data['excitatory'][first]+data['inhibitory'][first])
    return dict(day=day,area_day=area_day,gene_day=gene_day,cell_day=cell_day,
        area=area,gene=gene,cell_ratio=ratio)


def estimate(data,prior,target):
    if max(prior)>=target:
        raise ValueError('future electrical label')
    earlier=[inputs(data,d) for d in prior]
    full=inputs(data,target)
    stale=inputs(data,target,max(prior)+1)
    y=np.array([data['rate'][d] for d in prior])
    design=np.log([[r[k] for k in ('day','area','gene')] for r in earlier])
    mu=design.mean(0)
    logy=np.log(y)
    def ridge(cols,x):
        # Penalize slopes only, using equal log-ratio units. Constant columns contribute zero.
        a=(design-mu)[:,cols]
        b=np.linalg.solve(a.T@a+.10*np.eye(len(cols)),a.T@(logy-logy.mean()))
        z=np.log([x['day'],x['area'],x['gene']])-mu
        return float(np.exp(logy.mean()+z[cols]@b))
    pred=ridge([0,1,2],full)
    return dict(day=target,previous_day=max(prior),area_day=full['area_day'],
        gene_day=full['gene_day'],cell_day=full['cell_day'],last=float(y[-1]),
        linear_age=float(np.polyval(np.polyfit(prior,y,1),target)),
        log_age=ridge([0],full),area=ridge([0,1],full),gene=ridge([0,2],full),
        combined=pred,previous_only=ridge([0,1,2],stale),
        cell_scenario=pred*full['cell_ratio'])


def evaluate(data):
    days=sorted(data['rate'])
    rows=[]
    for i,target in enumerate(days[2:],2):
        pred=estimate(data,days[:i],target)
        pred['observed']=data['rate'][target]
        rows.append(pred)
    return rows,{m:float(np.mean([abs(r[m]-r['observed']) for r in rows])) for m in METHODS}


def sensitivity(data,n=1000):
    rng=np.random.default_rng(302)
    trials=[]
    for _ in range(n):
        altered={k:{d:(v*rng.uniform(.85,1.15) if k in ('rate','ntrk2','area') else v)
                    for d,v in series.items()} for k,series in data.items()}
        trials.append(evaluate(altered)[1])
    return {m:dict(mae_p10_p90=np.percentile([r[m] for r in trials],[10,90]).tolist(),
               beats_linear_and_log=float(np.mean([r[m]<min(r['linear_age'],r['log_age'])
                                                  for r in trials])))
            for m in ('combined','cell_scenario','previous_only')}
