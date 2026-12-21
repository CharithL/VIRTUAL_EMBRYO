"""Rebuild predictions with no held-out movie file in each fold's input tree.

First create a launch case from history alone. Each fitting worker gets only those
cases and the 56 training files in its fold's private input directory. Compare the
result with the original forecast commitment. No scoring or retraining choices.
Run from this directory with the same environment as the main experiment:
python replay.py "$work/input" "$work/fresh_replay"
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from shutil import copyfile
import argparse
from experiment import fit_one, prepare, PREV, commitment
from exchange.methods import folds
from movies import movie, cutoff
from sources import verify, require, write


def replay(root,out):
    split = verify(root,PREV/'audit')
    require(not out.exists(),'Fresh directory required')
    dest = out/'private'
    dest.mkdir(parents=True)
    cases = {}
    for key in split['fit']:
        a = movie(root,key)
        t = cutoff(a)
        prefix = a.loc[a.time<=t].copy()
        del a
        cases[key] = prepare(prefix)
        require(t==cases[key][0].t==prefix.time.max(),'Cutoff changed')
    jobs = []
    for i,(train,held) in enumerate(folds(split),1):
        sub = out/('fit_'+str(i))
        (sub/'wang').mkdir(parents=True)
        for key in train:
            name = key+'_raw_data.txt'
            copyfile(root/'wang'/name,sub/'wang'/name)
        require(not any((sub/'wang'/(k+'_raw_data.txt')).exists() for k in held),
                'Test file in fitting tree')
        jobs.append((sub,dest,cases,i,train,held))
    with ProcessPoolExecutor(max_workers=3) as pool:
        list(pool.map(fit_one,jobs))
    write(out/'LOCK.json',commitment(out))
    print('Compare the replay lock byte for byte with the verified GitHub lock.')


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root',type=Path)
    p.add_argument('out',type=Path)
    args = p.parse_args()
    replay(args.root,args.out)
