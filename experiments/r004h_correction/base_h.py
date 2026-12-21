"""R004H development folds. No evaluation-time data are used by the fit jobs."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import json
import numpy as np
from sources import digest,require,write
from movies import movie
from experiment import prepare
from exchange.methods import folds
from drift import partitions
from study_d import bundle
import fit_g as g

ARMS = ('gru','graph')
SEEDS = g.SEEDS
FILES = ['README.md','base_h.py','test_base_h.py']
G = Path('../r004g_seeds')
PARENT = '52c86317e218dfc10430564a6d3dfe9f95296815de74c20882d4534cfb8cdf9d'


def roster(keys,reserved):
    split = dict(fit=keys,evaluation=reserved)
    groups = {}
    for i,(others,held) in enumerate(folds(split),1):
        fit,cal = partitions(others,held)
        groups[i] = (fit,cal,held)
    require(sorted(k for fit,cal,test in groups.values() for k in test)==sorted(keys),'Coverage')
    return groups


def inputs(root):
    require(digest(G/'fit_g.py')==PARENT,'R004G dependency changed')
    a,b,reserved = g.inputs(root)
    return roster(a+b,reserved)


def build(job):
    root,path,fit,cal = job
    path.mkdir()
    for name in ('params','cache','logs'):
        (path/name).mkdir()
    cases = {k:prepare(movie(root,k)) for k in fit+cal}
    ref = cases[fit[0]][0].x.copy()
    np.save(path/'params'/'reference.npy',ref,allow_pickle=False)
    write(path/'params'/'split.json',dict(fit=fit,cal=cal))
    n = g.data.cache(path/'cache',ref,cases,fit,cal,lambda k:movie(root,k))
    g.build_atlas(root,path,fit,cases)
    print('Fold',path.name,'training transitions',n,flush=True)


def base_record(work):
    return dict(upstream=PARENT,code={k:digest(k) for k in FILES},
                parameters=[bundle(work/str(i)/'params') for i in range(1,4)],
                cache=[bundle(work/str(i)/'cache') for i in range(1,4)],
                runtime=json.loads((g.F/'LOCK.json').read_text())['runtime'])


def run(root,work,workers):
    groups = inputs(root)
    work.mkdir(parents=True,exist_ok=False)
    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(build,[(root,work/str(i),a,b) for i,(a,b,_) in groups.items()]))
    jobs = [(work/str(i),arm,seed) for arm in ARMS for seed in SEEDS for i in groups]
    with ProcessPoolExecutor(max_workers=workers) as pool:
        list(pool.map(g.fit_one,jobs))
    require(all(len(list((work/str(i)/'logs').glob('*.json')))==20 for i in groups),'Missing fit')
    write(work/'BASE.json',base_record(work))
    print('Finished 60 eight-epoch base fits.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('work',type=Path)
    p.add_argument('--workers',default=8,type=int)
    a = p.parse_args()
    run(a.root,a.work,a.workers)
