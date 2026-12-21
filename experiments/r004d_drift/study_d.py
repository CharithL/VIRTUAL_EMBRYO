"""Separate fitting, commitment, outcome scoring and independent prefix replay."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import hashlib
import json
import platform
import numpy as np
import pandas as pd
import scipy
import drift as d
from experiment import prepare,PREV
from exchange.methods import folds,network
from movies import cutoff,movie
from sources import verify,require,digest,write

C = Path('../r004c_rollout')
PARENT = '4573015348c457cf9abfbd365db33b86199b4a6859540135627b83d48461603d'
CODE = ['README.md','COVERAGE.md','reach.py','drift.py','study_d.py','scoring_d.py','test_d.py']
TABLE = ('child','hazard','present','means','sep')


def inputs():
    require(digest(C/'LOCK.json')==PARENT,'R004C lock mismatch')
    parent = json.loads((C/'LOCK.json').read_text())
    b = PREV/'hybrid/LOCK.json'
    require(digest(b)==parent['parent'],'R004B lock mismatch')
    for base,record in [(C,parent),(PREV,json.loads(b.read_text()))]:
        require(all(digest(base/p)==v for p,v in record['code'].items()),'Upstream code changed')
    require(all(digest(PREV/'audit'/p)==v for p,v in parent['inputs'].items()),'Audit changed')
    versions = dict(python=platform.python_version(),numpy=np.__version__,
                    scipy=scipy.__version__,pandas=pd.__version__)
    require(versions==parent['runtime'],'Different runtime')
    return dict(scope='exploratory 50 toward 350, development roster only',steps=d.STEPS,
                arms=list(d.ARMS),code={k:digest(k) for k in CODE},parent=PARENT,
                inputs=parent['inputs'],runtime=versions)


def bundle(folder):
    paths = sorted(folder.iterdir())
    require(paths and all(p.is_file() for p in paths),'Unexpected bundle')
    pairs = [(p.name,digest(p)) for p in paths]
    return hashlib.sha256(json.dumps(pairs).encode()).hexdigest()


def commitment(work):
    return dict(**inputs(),predictions_sha256=bundle(work/'private'),
                parameters_sha256=bundle(work/'params'))


def save(path,model,heads):
    template,table,net = model
    arrays = dict(keys=list(template),xyz=np.array(list(template.values())),names=list(table.index))
    arrays.update({k:getattr(table,k) for k in TABLE})
    arrays.update({'weight_'+k:v for k,v in net.w.items()})
    arrays.update({label+'_'+k:v for label,h in heads.items() for k,v in h.items()})
    np.savez(path,**arrays)


def load(path):
    with np.load(path,allow_pickle=False) as a:
        template = dict(zip(a['keys'].tolist(),a['xyz']))
        table = object.__new__(d.tr.Schedule)
        table.index = {name:j for j,name in enumerate(a['names'].tolist())}
        table.unknown = len(table.index)
        for k in TABLE:
            setattr(table,k,a[k])
        net = network('M6',9)
        net.w = {k:a['weight_'+k] for k in net.w}
        heads = {l:{k:a[l+'_'+k] for k in ('coef','scale','matched','rows')}
                 for l in ('rollout','teacher')}
    return (template,table,net),heads


def generate(folder,model,heads,cases):
    info = {}
    for k,case in cases.items():
        preds,fail = {},{}
        for arm in d.ARMS:
            preds[arm],fail[arm] = d.predict(case,model,heads,arm)
        np.savez(folder/(k+'.npz'),**preds)
        info[k] = dict(t=case[0].t,names=case[0].names,fail=fail)
    return info


def fit_one(job):
    root,work,cases,num,train,held = job
    fit,cal = d.partitions(train,held)
    model,n = d.fit_base(cases,{k:movie(root,k) for k in fit})
    print('Base fit',num,n,'transitions',flush=True)
    heads = d.calibrate(model,cases,{k:movie(root,k) for k in cal})
    save(work/'params'/f'fold{num}.npz',model,heads)
    print('Correction fits',num,flush=True)
    folder = work/'private'
    info = generate(folder,model,heads,{k:cases[k] for k in held})
    write(folder/f'fold{num}.json',dict(fold=num,fit=fit,cal=cal,held=held,
                                       transitions=n,movies=info))
    print('Frozen fold',num,flush=True)


def freeze(root,work,split,workers):
    work.mkdir(parents=True,exist_ok=False)
    for sub in ('params','private'):
        (work/sub).mkdir()
    cases = {k:prepare(movie(root,k)) for k in split['fit']}
    jobs = [(root,work,cases,i,tr,held) for i,(tr,held) in enumerate(folds(split),1)]
    print('Launching folds',flush=True)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(fit_one,jobs))
    write(work/'LOCK.json',commitment(work))
    print('Commit and verify the forecast hash on GitHub before scoring.')


def validate(work,remote):
    local = work/'LOCK.json'
    require(remote is not None and remote.resolve()!=local.resolve(),'Separate GitHub copy required')
    require(local.read_bytes()==remote.read_bytes(),'Remote lock differs')
    require(json.loads(remote.read_text())==commitment(work),'Forecast, parameters or code changed')


def rerun(job):
    out,param_dir,num,held = job
    model,heads = load(param_dir/f'fold{num}.npz')
    cases = {k:prepare(movie(out,k)) for k in held}
    require(all(movie(out,k).time.max()==s.t for k,(s,_) in cases.items()),'Future rows present')
    generate(out/'predictions',model,heads,cases)
    print('Regenerated fold',num,flush=True)


def replay(root,work,split,workers,out):
    require(out is not None,'Supply a fresh --out directory')
    out.mkdir(parents=True,exist_ok=False)
    (out/'wang').mkdir()
    (out/'predictions').mkdir()
    for k in split['fit']:
        path = 'wang/'+k+'_raw_data.txt'
        a = pd.read_csv(root/path,sep=chr(9),keep_default_na=False,dtype=str)
        t = cutoff(a[['time']].astype(int))
        a.loc[a.time.astype(int)<=t].to_csv(out/path,sep=chr(9),index=False)
    # Workers get the physically truncated copies and training parameters only.
    jobs = [(out,work/'params',i,held) for i,(_,held) in enumerate(folds(split),1)]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(rerun,jobs))
    hashes = lambda p:{q.name:digest(q) for q in p.glob('*.npz')}
    ref = hashes(work/'private')
    require(len(ref)==84 and ref==hashes(out/'predictions'),'Replay differs')
    print('All 84 prediction bundles byte-identical from truncated movies.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=('freeze','score','replay'))
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--remote',type=Path)
    p.add_argument('--out',type=Path)
    p.add_argument('--workers',type=int,choices=(1,2,3),default=3)
    args = p.parse_args()
    inputs()
    split = verify(args.root,PREV/'audit')
    args_main = args.root,args.work,split,args.workers
    if args.action=='freeze':
        freeze(*args_main)
    else:
        validate(args.work,args.remote)
        if args.action=='replay':
            replay(*args_main,args.out)
        else:
            from scoring_d import score
            score(*args_main)
