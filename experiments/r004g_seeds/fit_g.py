"""Only fit and calibrate on the original development recordings. No evaluation states."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from contextlib import chdir
from pathlib import Path
import json
import numpy as np
from sources import digest,require,write,verify
from movies import movie
from experiment import prepare,PREV
from atlas import template_for
from drift import tr
import study_d
import networks as nn
import trajectories as data

SEEDS = tuple(range(4005,4015))
RATES = (.002,)*4+(.001,)*2+(.0005,)*2
D,E,F = map(Path,('../r004d_drift','../r004e_architectures','../r004f_fusion'))
PARENT = 'a05c872597063eb505f2cb99b6dfa96e990eb2aaa8764814c83d9126d801d165'
TRAIN_FILES = ['README.md','fit_g.py','test_fit_g.py']


def partition(split):
    fit,cal,test = split['fit'][:63],split['fit'][63:],split['evaluation']
    require((len(fit),len(cal),len(test))==(63,21,21) and len(set(fit+cal+test))==105,
            'Non-disjoint split')
    return fit,cal,test


def inputs(root):
    parent = PARENT
    for folder in (F,E,D):
        path = folder/'LOCK.json'
        require(digest(path)==parent,'Parent commitment changed')
        record = json.loads(path.read_text())
        require(all(digest(folder/f)==v for f,v in record['code'].items()),'Changed parent code')
        parent = record['parent']
    with chdir(D):
        study_d.inputs()
    return partition(verify(root,PREV/'audit'))


def header():
    return dict(parent=PARENT,code={p:digest(p) for p in TRAIN_FILES},
                runtime=json.loads((F/'LOCK.json').read_text())['runtime'],
                seeds=list(SEEDS),rates=list(RATES))


def initialize(name,seed):
    require(seed in SEEDS and name in nn.ARMS,'Invalid model')
    nn.SEED = seed
    return nn.Net(name)


def fit_one(job):
    work,name,seed = job
    path = work/'cache'
    table = np.memmap(path/'training.bin',mode='r',dtype=data.ROW)
    blocks = json.loads((path/'blocks.json').read_text())
    rng = np.random.default_rng(seed)
    net = initialize(name,seed)
    opt = nn.Adam(net)
    losses = []
    for step,lr in enumerate(RATES,1):
        total = 0.
        for index in rng.permutation(len(blocks['fit'])):
            cost,grad = nn.block_loss(net,data.fetch(table,blocks['fit'][index]))
            opt.apply(net,grad,lr)
            total += float(cost)
        losses.append(total/len(blocks['fit']))
        require(np.isfinite(losses[-1]),'Invalid fit')
        if step in (4,8):
            print('epoch',step,name,seed,flush=True)
    shift = data.calibrate(table,blocks['cal'],net)
    require(np.isfinite(shift),'Nonfinite calibration')
    np.savez(work/'params'/f'{seed}_{name}.npz',shift=shift,**net.w)
    info = dict(model=name,seed=seed,shift=shift,losses=losses,updates=opt.step,
                parameters=sum(w.size for w in net.w.values()))
    write(work/'logs'/f'{seed}_{name}.json',info)
    print('Completed',seed,name,flush=True)


def build_atlas(root,work,fit,cases):
    template = template_for([(cases[k][0],None) for k in fit])
    records = tr.Records()
    times = []
    for k in fit:
        a = movie(root,k)
        s = cases[k][0]
        counts = a.groupby('time').size()
        times.append(int(counts[counts>=2*len(s.x)].index.min()-s.t))
        for _ in tr.samples(a,cases[k],template,records):
            pass
    table = tr.Schedule(records)
    arrays = dict(keys=list(template),xyz=np.array(list(template.values())),
                  names=list(table.index),period=int(np.median(times)))
    arrays.update({k:getattr(table,k) for k in study_d.TABLE})
    np.savez(work/'params'/'atlas.npz',**arrays)
    print('Atlas fitted on',len(fit),'movies',flush=True)


def run(root,work,workers):
    fit,cal,_ = inputs(root)
    work.mkdir(parents=True,exist_ok=False)
    for folder in ('params','cache','logs'):
        (work/folder).mkdir()
    cases = {k:prepare(movie(root,k)) for k in fit+cal}
    reference = cases[fit[0]][0].x.copy()
    np.save(work/'params'/'reference.npy',reference,allow_pickle=False)
    write(work/'params'/'split.json',dict(fit=fit,cal=cal))
    print('Prepared development prefixes',flush=True)
    with ProcessPoolExecutor(max_workers=1) as bg:
        atlas = bg.submit(build_atlas,root,work,fit,{k:cases[k] for k in fit})
        size = data.cache(work/'cache',reference,cases,fit,cal,lambda k:movie(root,k))
        print('Training transitions',size,flush=True)
        atlas.result()
    order = ('transformer','stgraph','gru','world','graph','mechanical','linear')
    require(set(order)==set(nn.ARMS),'Roster changed')
    jobs = [(work,arm,seed) for arm in order for seed in SEEDS]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(fit_one,jobs))
    require(len(list((work/'logs').glob('*.json')))==70,'Incomplete fits')
    write(work/'FIT.json',dict(**header(),parameters_sha256=study_d.bundle(work/'params')))
    print('All fits complete. Verify forecast code before launching.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',type=int,default=8)
    a = p.parse_args()
    run(a.root,a.work,a.workers)
