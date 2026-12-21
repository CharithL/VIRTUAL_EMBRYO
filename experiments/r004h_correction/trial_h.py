"""Publish only a digest. Verify original inputs and regenerate each forecast before scoring."""
import argparse, hashlib, json, re, tempfile
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from base_h import inputs,base_record,SEEDS,ARMS,G,digest,require,write,bundle,prepare,movie
from refine_h import record
from correction import VARIANTS,mix
import study_g as trial
from study_e import read_model
from trajectories import forecast
from drift import predict
from movies import cutoff

FILES = ['trial_h.py','score_h.py','test_trial_h.py','RUN.md']
G_PINS = dict(study_g='c2da61dce6862ef1bf3017c0df114253180d1a8136d22d5317995e0cd2455ecb',
              outcomes_g='6f1e894457b01e6158b9bbdc78cd56844952829435817953cffc860858ee92a0')
LAYOUT = [('atlas',0,'atlas')]+[(arm,seed,k) for arm in ARMS for seed in SEEDS for k in VARIANTS]


def check(root,work):
    groups = inputs(root)
    require(all(digest(G/(f+'.py'))==v for f,v in G_PINS.items()),'Changed R004G code')
    require(base_record(work)==json.loads((work/'BASE.json').read_text()),'Base changed')
    require(record(work)==json.loads((work/'TUNED.json').read_text()),'Tuning changed')
    for i,(train,cal,held) in groups.items():
        p = work/str(i)/'params'/'split.json'
        require(json.loads(p.read_text())==dict(fit=train,cal=cal),'Wrong model for fold')
    return groups


def label(arm,seed,k):
    return f'{arm}_{seed}_{k}'


def variants(path,arm,seed):
    base = read_model(path/'params',seed,arm)
    def read(mode):
        name = arm+'_'+mode
        from networks import Net
        net = Net(arm)
        with np.load(path/'tuned'/f'{seed}_{name}.npz',allow_pickle=False) as z:
            net.w = {k:z[k] for k in net.w}
            shift,offset = float(z['shift']),float(z['offset'])
        return net,shift,shift+offset
    a,v,c = read('observed')
    b,u,d = read('self')
    return dict(base=base,observed=(a,v),control=(a,c),self=(b,u),move=(mix(b,a),c),
                split=(mix(a,b),d),joint=(b,d))


def fingerprint(array):
    require(array.dtype==np.float64 and array.ndim==2 and array.shape[1]==5,'Forecast format')
    return hashlib.sha256(array.tobytes(order='C')).hexdigest()


def generate(job):
    src,path,key,expected,dest = job
    a = movie(src,key)
    t = cutoff(a)
    require(a.time.max()==t,'Future frame in forecast')
    case = prepare(a)
    ref = np.load(path/'params'/'reference.npy',allow_pickle=False)
    atlas,_ = trial.atlas(path/'params')
    out = {}
    def accept(tag,arr,stop):
        h = fingerprint(arr)
        out[tag] = [h,int(stop)]
        if expected is not None:
            require(expected['results'][tag]==out[tag],'Forecast replay failed')
            p = dest/key/(h+'.npy')
            if not p.exists():
                np.save(p,arr,allow_pickle=False)
    if dest is not None:
        (dest/key).mkdir()
    accept(label('atlas',0,'atlas'),*predict(case,atlas,{},'atlas'))
    for arm in ARMS:
        for seed in SEEDS:
            cache = {}
            for name,(net,shift) in variants(path,arm,seed).items():
                token = (id(net),shift)
                if token not in cache:
                    cache[token] = forecast(case,ref,net,shift)
                accept(label(arm,seed,name),*cache[token])
    require(list(out)==[label(*x) for x in LAYOUT],'Missing variant')
    info = dict(t=int(t),names=case[0].names,results=out)
    if expected is not None:
        require(info==expected,'Replay roster mismatch')
    return key,info


def manifest(work):
    return dict(base=digest(work/'BASE.json'),tuned=digest(work/'TUNED.json'),
                code={f:digest(f) for f in FILES},upstream=G_PINS,forecasts=bundle(work/'forecasts'),
                entries=84*len(LAYOUT),folds=3,seeds=list(SEEDS),steps=108)


def freeze(root,work,groups,workers):
    dest = work/'forecasts'
    dest.mkdir()
    short = work/'prefix'
    test = [k for a,b,h in groups.values() for k in h]
    trial.strip(root,short,test)
    jobs = [(short,work/str(i),k,None,None) for i,(_,_,held) in groups.items() for k in held]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        for j,(key,info) in enumerate(pool.map(generate,jobs),1):
            write(dest/(key+'.json'),info)
            print('Frozen',j,'of 84',flush=True)
    write(work/'MANIFEST.json',manifest(work))
    print('Digest only for publication',digest(work/'MANIFEST.json'))


def validate(work,remote):
    p = work/'MANIFEST.json'
    require(remote and remote.name=='MANIFEST.sha256','Public checksum required')
    checksum = remote.read_text().strip()
    require(re.fullmatch('[a-f0-9]{64}',checksum) and checksum==digest(p),'Wrong digest')
    require(json.loads(p.read_text())==manifest(work),'Code, model or forecast altered')


def evaluate(root,work,groups,workers,remote):
    validate(work,remote)
    from score_h import score_one,summarize
    out = work/'results'
    out.mkdir(exist_ok=False)
    short = work/'replay'
    trial.strip(root,short,[k for _,_,held in groups.values() for k in held])
    for i,(_,_,held) in groups.items():
        info = {k:json.loads((work/'forecasts'/(k+'.json')).read_text()) for k in held}
        # Temporary trajectory files are private to this fold. The scoring function
        # is reached only after every trajectory in that fold reproduces exactly.
        with tempfile.TemporaryDirectory(dir=work) as tmp:
            path = Path(tmp)
            jobs = [(short,work/str(i),k,info[k],path) for k in held]
            with ProcessPoolExecutor(max_workers=workers) as pool:
                for j,(key,x) in enumerate(pool.map(generate,jobs),1):
                    require(x==info[key],'Changed forecast')
                    if j%7==0:
                        print('Verified fold',i,j,'of 28',flush=True)
            jobs = [(root,key,i,info[key],path/key,out) for key in held]
            with ProcessPoolExecutor(max_workers=workers) as pool:
                for j,_ in enumerate(pool.map(score_one,jobs),1):
                    if j%7==0:
                        print('Scored fold',i,j,'of 28',flush=True)
    summarize(work)


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('action',choices=['freeze','evaluate'])
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',type=int,default=8)
    p.add_argument('--remote',type=Path)
    a = p.parse_args()
    groups = check(a.root,a.work)
    if a.action=='freeze':
        freeze(a.root,a.work,groups,a.workers)
    else:
        evaluate(a.root,a.work,groups,a.workers,a.remote)
