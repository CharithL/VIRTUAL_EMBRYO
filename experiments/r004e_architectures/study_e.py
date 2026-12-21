"""R004E orchestration. Forecast, commit, verify, then score or replay."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import chdir
from itertools import combinations
import json
from pathlib import Path
import numpy as np
import pandas as pd
from sources import digest,require,verify,write
from movies import movie,cutoff
from exchange.methods import folds
import study_d as old
from experiment import prepare,PREV
from drift import partitions,STEPS,predict
from trajectories import cache,train,forecast
from networks import Net,ARMS

D = Path('../r004d_drift')
PARENT = '3709e67ac3c8cd497f545dd55d6eb252beb7554c8e83fca6afd1cedc77227e99'
REFS = ('atlas','base','rollout','joint')
ALL = ARMS+REFS
CODE = ['README.md','networks.py','trajectories.py','study_e.py','test_e.py','check_e.py']


def preflight(root,previous):
    require(digest(D/'LOCK.json')==PARENT,'Unexpected R004D lock')
    absolute = previous.resolve()
    with chdir(D):
        old.validate(absolute,Path('LOCK.json'))
    return verify(root,PREV/'audit')


def commitment(work):
    return dict(scope='R004E 50 toward 350, three development folds',parent=PARENT,
                candidates=list(ARMS),references=list(REFS),steps=STEPS,
                runtime=json.loads((D/'LOCK.json').read_text())['runtime'],
                code={f:digest(f) for f in CODE},predictions_sha256=old.bundle(work/'private'),
                parameters_sha256=old.bundle(work/'params'))


def validate(work,remote):
    local = work/'LOCK.json'
    require(remote and remote.resolve()!=local.resolve(),'Separate remote lock required')
    require(remote.read_bytes()==local.read_bytes(),'Different remote commitment')
    require(json.loads(remote.read_text())==commitment(work),'Changed code, parameters or predictions')


def build(job):
    root,work,num,train_keys,held,cases = job
    fit,cal = partitions(train_keys,held)
    reference = cases[fit[0]][0].x.copy()
    path = work/'cache'/str(num)
    path.mkdir()
    np.save(work/'params'/f'reference{num}.npy',reference,allow_pickle=False)
    n = cache(path,reference,cases,fit,cal,lambda k:movie(root,k))
    print('Training cache',num,n,'transitions',flush=True)
    return n


def fit_model(job):
    work,num,arm,held = job
    path = work/'cache'/str(num)
    blocks = json.loads((path/'blocks.json').read_text())
    net,shift,info = train(arm,path,blocks,num)
    dest = work/'params'/f'{num}_{arm}.npz'
    np.savez(dest,shift=shift,**net.w)
    ref = np.load(work/'params'/f'reference{num}.npy',allow_pickle=False)
    fail = {}
    for k,case in held.items():
        array,fail[k] = forecast(case,ref,net,shift)
        np.save(path/f'{k}_{arm}.npy',array,allow_pickle=False)
    print('Frozen',num,arm,flush=True)
    return num,arm,info,fail


def freeze(root,work,previous,split,workers):
    work.mkdir(parents=True,exist_ok=False)
    for name in ('params','private','cache'):
        (work/name).mkdir()
    cases = {k:prepare(movie(root,k)) for k in split['fit']}
    roster = list(enumerate(folds(split),1))
    jobs = [(root,work,num,tr,held,{k:cases[k] for k in tr}) for num,(tr,held) in roster]
    with ProcessPoolExecutor(max_workers=min(3,workers)) as pool:
        sizes = list(pool.map(build,jobs))
    # Start the most expensive candidates first.
    order = ('transformer','stgraph','gru','world','mechanical','graph','linear')
    jobs = [(work,num,arm,{k:cases[k] for k in held})
            for arm in order for num,(_,held) in roster]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        records = {(n,arm):(info,fail) for n,arm,info,fail in pool.map(fit_model,jobs)}
    for n,(tr,held) in roster:
        fit,cal = partitions(tr,held)
        before = json.loads((previous/'private'/f'fold{n}.json').read_text())
        require((fit,cal,held)==(before['fit'],before['cal'],before['held']),'Different folds')
        require(sizes[n-1]==before['transitions'],'Different training frames')
        info = dict(fold=n,fit=fit,cal=cal,held=held,transitions=sizes[n-1],movies={},
                    training={a:records[n,a][0] for a in ARMS})
        for k in held:
            s = cases[k][0]
            meta = before['movies'][k]
            require((s.t,s.names)==(meta['t'],meta['names']),'Different launch')
            fail = {a:records[n,a][1][k] for a in ARMS}
            pred = {a:np.load(work/'cache'/str(n)/f'{k}_{a}.npy',allow_pickle=False) for a in ARMS}
            with np.load(previous/'private'/(k+'.npz'),allow_pickle=False) as z:
                pred.update({a:z[a] for a in REFS})
                fail.update({a:meta['fail'][a] for a in REFS})
            np.savez(work/'private'/(k+'.npz'),**pred)
            info['movies'][k] = dict(t=s.t,names=s.names,fail=fail)
        write(work/'private'/f'fold{n}.json',info)
    write(work/'LOCK.json',commitment(work))
    print('Verify the remote commitment before scoring.')


def read_model(folder,n,arm):
    net = Net(arm)
    with np.load(folder/f'{n}_{arm}.npz',allow_pickle=False) as z:
        net.w = {k:z[k] for k in net.w}
        shift = float(z['shift'])
    return net,shift


def regenerate(job):
    out,params,old_params,n,held = job
    ref = np.load(params/f'reference{n}.npy',allow_pickle=False)
    models = {arm:read_model(params,n,arm) for arm in ARMS}
    old_net,heads = old.load(old_params/f'fold{n}.npz')
    for k in held:
        a = movie(out,k)
        require(a.time.max()==cutoff(a),'Untruncated replay')
        case = prepare(a)
        pred = {arm:forecast(case,ref,*models[arm])[0] for arm in ARMS}
        pred.update({arm:predict(case,old_net,heads,arm)[0] for arm in REFS})
        np.savez(out/'predictions'/(k+'.npz'),**pred)
    print('Replay fold',n,'movies',len(held),flush=True)


def replay(root,work,previous,split,workers,out):
    require(out is not None,'Supply --out')
    out.mkdir(parents=True,exist_ok=False)
    (out/'wang').mkdir()
    (out/'predictions').mkdir()
    for k in split['fit']:
        path = 'wang/'+k+'_raw_data.txt'
        a = pd.read_table(root/path,keep_default_na=False,dtype=str)
        t = cutoff(a[['time']].astype(int))
        a.loc[a.time.astype(int)<=t].to_csv(out/path,sep=chr(9),index=False)
    jobs = [(out,work/'params',previous/'params',n,held[j:j+7])
            for n,(_,held) in enumerate(folds(split),1) for j in range(0,len(held),7)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(regenerate,jobs))
    hashes = lambda p:{f.name:digest(f) for f in p.glob('*.npz')}
    verified = hashes(work/'private')
    require(len(verified)==84 and verified==hashes(out/'predictions'),'Replay mismatch')
    print('84 byte-identical bundles regenerated from physically truncated movies.')


def score(root,work,split,workers):
    # Use the unchanged R004D metrics, with this run's model roster.
    import scoring_d as scorer
    scorer.ARMS = ALL
    scorer.PAIRS = list(combinations(ALL,2))
    scorer.score(root,work,split,workers)
    folder = work/'results'
    movies = pd.read_csv(folder/'movies.csv')
    fold = movies.groupby(['model','fold'],as_index=False).agg(
        n=('movie','count'),early=('early','mean'),late=('late','mean'),drift=('drift','mean'),
        late_count=('late_count','mean'),hit350=('hit350','sum'),first100=('first100','mean'))
    fold.to_csv(folder/'folds.csv',index=False)
    training = []
    for n in (1,2,3):
        meta = json.loads((work/'private'/f'fold{n}.json').read_text())
        for k,v in meta['training'].items():
            losses = v.pop('losses')
            training.append(dict(model=k,fold=n,**v,**{f'loss{j+1}':x for j,x in enumerate(losses)}))
    pd.DataFrame(training).to_csv(folder/'training.csv',index=False)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=('freeze','score','replay'))
    for arg in ('root','work','previous'):
        p.add_argument(arg,type=Path)
    p.add_argument('--remote',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,choices=range(1,10),default=8)
    args = p.parse_args()
    split = preflight(args.root,args.previous)
    if args.action=='freeze':
        freeze(args.root,args.work,args.previous,split,args.workers)
    else:
        validate(args.work,args.remote)
        if args.action=='score':
            score(args.root,args.work,split,args.workers)
        else:
            replay(args.root,args.work,args.previous,split,args.workers,args.out)
