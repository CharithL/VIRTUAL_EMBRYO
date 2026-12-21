"""Private training, deterministic forecast commitment and separate outcome scorer."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import json
import hashlib
import platform
import numpy as np
import pandas as pd
import scipy
from sources import digest,write,require,verify
from movies import movie,snapshot,cutoff,truth
from exchange.methods import folds,history
from atlas import template_for
from rollout import ARMS,rollout,fit_legacy
from transition import fit,STEPS

PREV = Path('../r004b_spatial')
PARENT = '27a14f00ae185c78a84fb00bcda3196007b37528ae907ac45d3b8ff1d29f1a91'
CODE = ['README.md','transition.py','rollout.py','experiment.py','scoring.py','test_rollout.py']


def prepare(a):
    t = cutoff(a)
    prefix = a.loc[a.time<=t].copy()
    s = snapshot(prefix)
    return s, history(prefix,s)


def inputs():
    lock = PREV/'hybrid/LOCK.json'
    require(digest(lock)==PARENT,'Parent lock mismatch')
    prior = json.loads(lock.read_text())
    require(all(digest(PREV/path)==h for path,h in prior['code'].items()),'Parent code changed')
    require(all(digest(PREV/'audit'/path)==h for path,h in prior['inputs'].items()),'Source audit changed')
    versions = dict(python=platform.python_version(),numpy=np.__version__,
                    scipy=scipy.__version__,pandas=pd.__version__)
    require(versions==prior['runtime'],'Runtime differs from reference')
    return dict(scope='exploratory 50 to 100, original fitting movies only',parent=PARENT,
                code={k:digest(k) for k in CODE},inputs=prior['inputs'],runtime=versions)


def commitment(work):
    lock = inputs()
    folder = work/'private'
    files = sorted(p for p in folder.iterdir() if p.is_file())
    checks = [(p.name,digest(p)) for p in files]
    lock.update(predictions_sha256=hashlib.sha256(json.dumps(checks).encode()).hexdigest())
    return lock


def fit_one(job):
    root,folder,cases,num,train,held = job
    require(not set(train)&set(held),'Leaked evaluation movie')
    data = {k:movie(root,k) for k in train}
    training = {k:truth(a,cases[k][0])[0] for k,a in data.items()}
    template = template_for([(cases[k][0],y) for k,y in training.items()])
    legacy = fit_legacy(cases,training,template)
    print('Refit R004B for fold',num,flush=True)
    schedule,nets,n = fit(cases,data,template)
    print('Trained fold',num,'with',n,'one-step training transitions',flush=True)
    rosters = {k:a.time.value_counts() for k,a in data.items()}
    counts = np.array([[rosters[k].get(cases[k][0].t+j,np.nan)
                        for j in range(1,STEPS+1)] for k,a in data.items()])
    info = dict(fold=num,train=train,held=held,training_steps=n,
                median=np.nanmedian(counts,axis=0).tolist(),movies={})
    for key in held:
        preds,fail = {},{}
        for label in ARMS:
            preds[label],fail[label] = rollout(cases[key],(schedule,nets),legacy,template,label)
        s = cases[key][0]
        np.savez(folder/(key+'.npz'),**preds)
        info['movies'][key] = dict(t=s.t,names=s.names,fail=fail)
    write(folder/f'fold{num}.json',info)
    print('Frozen fold',num,flush=True)


def freeze(root,work,split,workers):
    require(not work.exists(),'Fresh output directory required')
    prefix = {k:prepare(movie(root,k)) for k in split['fit']}
    folder = work/'private'
    folder.mkdir(parents=True,exist_ok=False)
    jobs = [(root,folder,prefix,i,train,held) for i,(train,held) in enumerate(folds(split),1)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(fit_one,jobs))
    write(work/'LOCK.json',commitment(work))
    print('Verify GitHub lock before scoring.')


def validate(work,remote):
    local = work/'LOCK.json'
    require(remote is not None and remote.resolve()!=local.resolve(),'Separate GitHub copy required')
    require(local.read_bytes()==remote.read_bytes(),'Remote lock differs')
    require(json.loads(remote.read_text())==commitment(work),'Forecast, code or input mismatch')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=['freeze','score'])
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',type=int,choices=(1,2,3),default=3)
    p.add_argument('--remote',type=Path)
    args = p.parse_args()
    inputs()
    split = verify(args.root,PREV/'audit')
    if args.action=='freeze':
        freeze(args.root,args.work,split,args.workers)
    else:
        validate(args.work,args.remote)
        from scoring import score
        score(args.root,args.work,split,args.workers)
