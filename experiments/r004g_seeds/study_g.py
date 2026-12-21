"""Prefix-only worker, commitments, replay and single outcome pass for R004G."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np
import pandas as pd
from fit_g import SEEDS,inputs,header,nn,study_d,tr
from sources import require,digest,write
from movies import cutoff,movie
from experiment import prepare
from study_e import read_model
from trajectories import forecast
from fusion import Model,setup,simulate
from drift import STEPS,LIMIT,pack,predict

FILES = ['study_g.py','outcomes_g.py','test_study_g.py']
LEARNED = nn.ARMS+('fusion','atlas_gnn')
FIXED = ('atlas','static','clock')
LAYOUT = [(name,seed) for seed in SEEDS for name in LEARNED]+[(name,0) for name in FIXED]


def check_fit(root,work):
    fit,cal,test = inputs(root)
    state = dict(**header(),parameters_sha256=study_d.bundle(work/'params'))
    require(state==json.loads((work/'FIT.json').read_text()),'Training commitment mismatch')
    require(json.loads((work/'params'/'split.json').read_text())==dict(fit=fit,cal=cal),'Roster mismatch')
    return test


def commitment(work):
    return dict(fit=json.loads((work/'FIT.json').read_text()),code={k:digest(k) for k in FILES},
                scope='Long horizon on earlier R004B evaluation set, development evidence',
                forecast_sha256=study_d.bundle(work/'private'))


def validate(work,remote):
    local = work/'LOCK.json'
    require(remote and remote.resolve()!=local.resolve(),'Separate GitHub lock required')
    require(remote.read_bytes()==local.read_bytes(),'Remote mismatch')
    require(json.loads(remote.read_text())==commitment(work),'Changed forecast or code')


def atlas(folder):
    with np.load(folder/'atlas.npz',allow_pickle=False) as a:
        t = object.__new__(tr.Schedule)
        t.index = {k:i for i,k in enumerate(a['names'].tolist())}
        t.unknown = len(t.index)
        for key in study_d.TABLE:
            setattr(t,key,a[key])
        template = dict(zip(a['keys'].tolist(),a['xyz']))
        return (template,t,None),int(a['period'])


def simple(case,period=None):
    s = case[0]
    x,v = s.x.copy(),s.speed.copy()
    frames = []
    stop = 0
    for j in range(1,STEPS+1):
        idx = np.arange(len(x))
        if period and not stop:
            if j%period==0 and 2*len(x)>LIMIT:
                stop = j
            else:
                x = x+v
                if j%period==0:
                    half = np.zeros_like(x)
                    half[:,(j//period-1)%3] = 1.
                    idx,x,_ = tr.branch(x,np.ones(len(x),bool),half)
                    v = v[idx]
        frames.append((idx,x))
    return pack(frames),stop


def label(arm,seed):
    return f'{arm}_{seed}'


def strip(root,dest,test):
    (dest/'wang').mkdir(parents=True,exist_ok=False)
    for key in test:
        name = 'wang/'+key+'_raw_data.txt'
        a = pd.read_table(root/name,keep_default_na=False,dtype=str)
        t = cutoff(a[['time']].astype(int))
        a.loc[a.time.astype(int)<=t].to_csv(dest/name,sep=chr(9),index=False)


def predict_one(job):
    short,params,dest,key,repeat = job
    a = movie(short,key)
    require(a.time.max()==cutoff(a),'Prediction copy must stop at launch')
    case = prepare(a)
    ref = np.load(params/'reference.npy',allow_pickle=False)
    base,period = atlas(params)
    arr,stops = {},{}
    def add(arm,seed,result):
        name = label(arm,seed)
        arr[name],stops[name] = result
    for seed in SEEDS:
        models = {arm:read_model(params,seed,arm) for arm in nn.ARMS}
        for arm,net in models.items():
            add(arm,seed,forecast(case,ref,*net))
        model = Model(base,{},ref,models['gru'],models['graph'])
        start = setup(case,model)
        for name,weight in [('fusion',.05),('atlas_gnn',0.)]:
            frames,fail = simulate(start,model,(weight,.1))
            add(name,seed,(pack(frames),fail))
    add('atlas',0,predict(case,base,{},'atlas'))
    add('static',0,simple(case))
    add('clock',0,simple(case,period))
    require(list(arr)==[label(*x) for x in LAYOUT],'Missing arm')
    path = dest/(key+'.npz')
    if repeat:
        # Recreate the serialized trajectory bytes. No fitted weights or predictions are modified.
        import io,hashlib
        f = io.BytesIO()
        np.savez(f,**arr)
        require(hashlib.sha256(f.getvalue()).hexdigest()==digest(path),'Trajectory replay mismatch')
    else:
        np.savez(path,**arr)
    return key,dict(t=case[0].t,names=case[0].names,fail=stops)


def generate(root,work,test,workers,repeat):
    short = work/('replay' if repeat else 'prefix')
    dest = work/'private'
    if not repeat:
        dest.mkdir(exist_ok=False)
    strip(root,short,test)
    jobs = [(short,work/'params',dest,k,repeat) for k in test]
    meta = {}
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for key,v in pool.map(predict_one,jobs):
            meta[key] = v
            print('Replayed' if repeat else 'Predicted',len(meta),'of',len(test),flush=True)
    require(list(meta)==test,'Incomplete roster')
    if repeat:
        require(meta==json.loads((dest/'info.json').read_text()),'Replay metadata mismatch')
        print('All 21 trajectory bundles and metadata identical on fresh truncated copies.')
    else:
        write(dest/'info.json',meta)
        write(work/'LOCK.json',commitment(work))
        print('Verify the remote lock before scoring.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=('freeze','replay','score'))
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--remote',type=Path)
    a = p.parse_args()
    test = check_fit(a.root,a.work)
    if a.action=='freeze':
        generate(a.root,a.work,test,a.workers,False)
    else:
        validate(a.work,a.remote)
        if a.action=='replay':
            generate(a.root,a.work,test,a.workers,True)
        else:
            from outcomes_g import score
            score(a.root,a.work,test,a.workers)
