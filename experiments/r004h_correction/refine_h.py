"""Train matched continuations on fitting records and tune only on calibration movies."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np
from base_h import inputs,base_record,SEEDS,ARMS,prepare,movie,require,digest,write,bundle
from study_e import read_model
import trajectories as data
from correction import refine,OFFSETS

FILES = ['correction.py','refine_h.py','test_correction.py']


def calibrators(root,keys):
    for k in keys:
        a = movie(root,k)
        case = prepare(a)
        start = case[0].t
        counts = a.groupby('time').size().reindex(range(start+1,start+101)).to_numpy()
        require(np.isfinite(counts).all(),'Missing calibration frame')
        yield case,counts


def optimize(net,shift,cal,ref):
    errors = []
    for offset in OFFSETS:
        total = []
        for case,obs in cal:
            arr,_ = data.forecast(case,ref,net,shift+offset)
            predicted = np.bincount(arr[:,0].astype(int))[1:101]
            total.append(float(np.abs(predicted-obs).mean()))
        errors.append(float(np.mean(total)))
    return OFFSETS[np.argmin(errors)],errors


def fit(job):
    root,path,seed,arm = job
    cache = path/'cache'
    blocks = json.loads((cache/'blocks.json').read_text())
    table = np.memmap(cache/'training.bin',mode='r',dtype=data.ROW)
    folder = path/'params'
    ref = np.load(folder/'reference.npy',allow_pickle=False)
    parent,shift = read_model(folder,seed,arm)
    keys = json.loads((folder/'split.json').read_text())['cal']
    cal = list(calibrators(root,keys))
    for own,label in ((False,'observed'),(True,'self')):
        net,_ = read_model(folder,seed,arm)
        log = refine(net,shift,table,blocks,seed,own)
        for k,w in net.w.items():
            orig = parent.w[k]
            if k in ('out','bias'):
                require(np.array_equal(w[:,3:6],orig[:,3:6]),'Sister offset changed')
                require(np.any(w[:,:3]!=orig[:,:3]) and np.any(w[:,6]!=orig[:,6]),'Frozen output')
            else:
                require(np.array_equal(w,orig),'Trunk changed')
        new = float(data.calibrate(table,blocks['cal'],net))
        offset,curve = optimize(net,new,cal,ref)
        where = path/'tuned'/f'{seed}_{arm}_{label}'
        np.savez(str(where)+'.npz',shift=new,offset=offset,**net.w)
        write(str(where)+'.json',dict(**log,seed=seed,model=arm,mode=label,fold=int(path.name),
            one_step=new,delta=offset,calibration=curve))
        print('Refined',path.name,arm,seed,label,flush=True)


def record(work):
    return dict(parent=digest(work/'BASE.json'),code={k:digest(k) for k in FILES},
                tuned=[bundle(work/str(i)/'tuned') for i in range(1,4)])


def main(root,work,workers):
    roster = inputs(root)
    require(base_record(work)==json.loads((work/'BASE.json').read_text()),'Changed baseline')
    for i,(fit_keys,cal,held) in roster.items():
        path = work/str(i)
        require(json.loads((path/'params'/'split.json').read_text())==dict(fit=fit_keys,cal=cal),'Roster')
        (path/'tuned').mkdir()
    jobs = [(root,work/str(i),seed,arm) for arm in ARMS for seed in SEEDS for i in roster]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(fit,jobs))
    write(work/'TUNED.json',record(work))
    print('All 120 continuations complete.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',type=int,default=8)
    args = p.parse_args()
    main(args.root,args.work,args.workers)
