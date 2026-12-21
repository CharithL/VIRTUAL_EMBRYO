"""Calibration, prediction commitment, prefix replay and outcome scoring."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import chdir
from itertools import combinations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sources import require,digest,write
from exchange.methods import folds
from movies import movie,cutoff,DT
from experiment import prepare
from study import ospa
from drift import partitions,tr,STEPS
import study_e as e
from study_d import bundle
from fusion import GRID,MIXES,REFS,ARMS,load,choose,setup,simulate,mixes,references

E = Path('../r004e_architectures')
PARENT = '210f6e2ba449a545fe21f5fdbc54f410eba703b750ae856ac43c316542bc00c2'
CODE = ['README.md','fusion.py','study_f.py','test_f.py','check_f.py']


def preflight(root,old,new):
    require(digest(E/'LOCK.json')==PARENT,'Changed parent lock')
    root,old,new = (x.resolve() for x in (root,old,new))
    with chdir(E):
        split = e.preflight(root,old)
        e.validate(new,Path('LOCK.json'))
    for num,(train,held) in enumerate(folds(split),1):
        fit,cal = partitions(train,held)
        for folder in (old,new):
            info = json.loads((folder/'private'/f'fold{num}.json').read_text())
            require((fit,cal,held)==(info['fit'],info['cal'],info['held']),'Different folds')
    return split


def commitment(work):
    return dict(scope='R004F 50 toward 350, three development folds',parent=PARENT,
                arms=list(ARMS),steps=STEPS,runtime=json.loads((E/'LOCK.json').read_text())['runtime'],
                code={f:digest(f) for f in CODE},predictions_sha256=bundle(work/'private'),
                parameters_sha256=bundle(work/'params'))


def validate(work,remote):
    local = work/'LOCK.json'
    require(remote and remote.resolve()!=local.resolve(),'Fetch separate committed lock')
    require(remote.read_bytes()==local.read_bytes(),'Remote bytes differ')
    require(json.loads(remote.read_text())==commitment(work),'Model, code or trajectory changed')


def calibrate(job):
    root,old,new,num,key = job
    model = load(old/'params',new/'params',num)
    a = movie(root,key)
    case = prepare(a)
    start = setup(case,model)
    obs = tr.frame_map(a,case[0].t)
    scores = []
    for pair in GRID:
        frames,_ = simulate(start,model,pair)
        scores.append(float(np.mean([ospa(frames[j-1][1],obs[j][1]) for j in range(81,101)])))
    return num,key,scores


def settings(records):
    require(len(records)==14,'Expected 14 calibration movies')
    loss = dict(zip(GRID,np.mean(np.array(list(records.values())),axis=0).tolist()))
    return dict(choices=choose(loss),grid=[dict(a=a,b=b,loss=loss[a,b]) for a,b in GRID],
                calibration=records)


def forecast_job(job):
    root,work,old,new,num,keys,choices = job
    model = load(old/'params',new/'params',num)
    parent = json.loads((new/'private'/f'fold{num}.json').read_text())
    info = {}
    for k in keys:
        case = prepare(movie(root,k))
        s = case[0]
        prev = parent['movies'][k]
        require((s.t,s.names)==(prev['t'],prev['names']),'Launch changed')
        pred,fail = mixes(case,model,choices)
        with np.load(new/'private'/(k+'.npz'),allow_pickle=False) as z:
            require(np.array_equal(z['atlas'],pred['atlas']),'Atlas replay changed')
            require(prev['fail']['atlas']==fail['atlas'],'Atlas ceiling mismatch')
            for arm in REFS:
                pred[arm],fail[arm] = z[arm],prev['fail'][arm]
        np.savez(work/'private'/(k+'.npz'),**pred)
        info[k] = dict(t=s.t,names=s.names,fail=fail)
    return num,info


def freeze(root,work,old,new,split,workers):
    work.mkdir(parents=True,exist_ok=False)
    for p in ('params','private'):
        (work/p).mkdir()
    jobs,roster = [],{}
    for n,(train,held) in enumerate(folds(split),1):
        fit,cal = partitions(train,held)
        roster[n] = dict(fold=n,fit=fit,cal=cal,held=held,movies={})
        jobs.extend((root,old,new,n,k) for k in cal)
    collected = {n:{} for n in roster}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for j,(n,k,v) in enumerate(pool.map(calibrate,jobs),1):
            collected[n][k] = v
            if j%7==0:
                print('Calibrated',j,'of 42 movie-fold combinations',flush=True)
    jobs = []
    for n,meta in roster.items():
        require(list(collected[n])==meta['cal'],'Calibration roster changed')
        config = settings(collected[n])
        write(work/'params'/f'fold{n}.json',config)
        for i in range(0,len(meta['held']),4):
            jobs.append((root,work,old,new,n,meta['held'][i:i+4],config['choices']))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for n,info in pool.map(forecast_job,jobs):
            roster[n]['movies'].update(info)
            if len(roster[n]['movies'])==28:
                print('Frozen fold',n,flush=True)
    for n,meta in roster.items():
        require(list(meta['movies'])==meta['held'],'Incomplete forecasts')
        write(work/'private'/f'fold{n}.json',meta)
    write(work/'LOCK.json',commitment(work))
    print('Verify GitHub commitment before evaluation.')


def regenerate(job):
    out,old,new,n,keys,choices = job
    model = load(old,new,n)
    for k in keys:
        a = movie(out,k)
        require(a.time.max()==cutoff(a),'Future data present')
        case = prepare(a)
        pred,_ = mixes(case,model,choices)
        pred.update(references(case,model))
        np.savez(out/'predictions'/(k+'.npz'),**pred)


def replay(root,work,old,new,split,workers,out):
    require(out is not None,'Supply fresh --out')
    out.mkdir(parents=True,exist_ok=False)
    (out/'wang').mkdir()
    (out/'predictions').mkdir()
    for k in split['fit']:
        name = 'wang/'+k+'_raw_data.txt'
        a = pd.read_table(root/name,keep_default_na=False,dtype=str)
        t = cutoff(a[['time']].astype(int))
        a.loc[a.time.astype(int)<=t].to_csv(out/name,sep=chr(9),index=False)
    jobs = []
    for n,(_,held) in enumerate(folds(split),1):
        choices = json.loads((work/'params'/f'fold{n}.json').read_text())['choices']
        jobs.extend((out,old/'params',new/'params',n,held[j:j+4],choices)
                    for j in range(0,len(held),4))
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for i,_ in enumerate(pool.map(regenerate,jobs),1):
            if i%7==0:
                print('Regenerated',4*i,'movies',flush=True)
    hashes = lambda p:{f.name:digest(f) for f in p.glob('*.npz')}
    original = hashes(work/'private')
    require(len(original)==84 and original==hashes(out/'predictions'),'Replay discrepancy')
    print('84 byte-identical bundles from physically truncated movies.')


def division_job(job):
    from scoring import trace,split_scores
    from scoring_d import unpack
    root,work,n,k,meta = job
    a = movie(root,k)
    truth = trace(a,meta['t'],meta['names'])
    n0 = len(meta['names'])
    rows = []
    with np.load(work/'private'/(k+'.npz'),allow_pickle=False) as data:
        for label in ARMS:
            seq = unpack(data[label],n0)
            rows.append(dict(movie=k,fold=n,model=label,**split_scores(truth,seq,n0,100)))
    return rows


def score(root,work,split,workers):
    import scoring_d as scorer
    scorer.ARMS = ARMS
    scorer.PAIRS = list(combinations(ARMS,2))
    scorer.score(root,work,split,workers)
    folder = work/'results'
    movies = pd.read_csv(folder/'movies.csv')
    fold = movies.groupby(['model','fold'],as_index=False).agg(
        n=('movie','count'),early=('early','mean'),late=('late','mean'),drift=('drift','mean'),
        late_count=('late_count','mean'),hit350=('hit350','sum'),first100=('first100','mean'))
    fold.to_csv(folder/'folds.csv',index=False)
    weights,grid,jobs = [],[],[]
    for n in (1,2,3):
        par = json.loads((work/'params'/f'fold{n}.json').read_text())
        for arm in MIXES:
            a,b = par['choices'][arm]
            weights.append(dict(fold=n,model=arm,gru_motion=a,graph_risk=b))
        grid.extend(dict(fold=n,**r) for r in par['grid'])
        info = json.loads((work/'private'/f'fold{n}.json').read_text())
        jobs.extend((root,work,n,k,meta) for k,meta in info['movies'].items())
    pd.DataFrame(weights).to_csv(folder/'weights.csv',index=False)
    pd.DataFrame(grid).to_csv(folder/'calibration.csv',index=False)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        div = pd.DataFrame([r for block in pool.map(division_job,jobs) for r in block])
    div.to_csv(folder/'divisions.csv',index=False)
    sums = div.drop(columns=['movie','fold']).groupby('model',as_index=False).sum()
    sums['first_mae_min'] = sums.abs_gap_steps*DT/sums.both
    sums.to_csv(folder/'first_divisions.csv',index=False)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=('freeze','score','replay'))
    for key in ('root','work','old','new'):
        p.add_argument(key,type=Path)
    p.add_argument('--remote',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,choices=range(1,10),default=8)
    args = p.parse_args()
    split = preflight(args.root,args.old,args.new)
    inputs = args.root,args.work,args.old,args.new,split,args.workers
    if args.action=='freeze':
        freeze(*inputs)
    else:
        validate(args.work,args.remote)
        if args.action=='score':
            score(args.root,args.work,split,args.workers)
        else:
            replay(*inputs,args.out)
