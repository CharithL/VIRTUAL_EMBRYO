"""Cross-check fixed-window and threshold scores directly from raw records.

Run after score, with the same input directory, private work directory and --remote.
This check does not refit or change a forecast. Use a square padded assignment.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from study_d import validate,PREV
from sources import require,verify


def check(job):
    root,work,key,rows,endpoints = job
    raw = pd.read_table(root/'wang'/(key+'_raw_data.txt'),usecols=['time','X','Y','Z'])
    groups = raw.groupby('time',sort=True)
    counts = groups.size()
    t = int(counts[counts>=50].index[0])
    cross = int(counts[counts>=350].index[0])-t
    steps = sorted(set([*range(1,21),*range(81,101),cross]))
    target = {i:groups.get_group(t+i)[['X','Y','Z']].to_numpy()/[4.5,4.5,1] for i in steps}
    errors = []
    with np.load(work/'private'/(key+'.npz'),allow_pickle=False) as arrays:
        for row in rows.itertuples():
            endpoint = endpoints.loc[row.model]
            a = arrays[row.model]
            pred = np.histogram(a[:,0],bins=np.arange(.5,109.5))[0]
            hit = np.nonzero(pred>=350)[0]
            require(endpoint.observed_step==cross and row.hit350==int(bool(hit.size)),
                    'First passage or hit rate differs')
            require(endpoint.predicted_step==hit[0]+1 if hit.size else pd.isna(endpoint.predicted_step),
                    'Predicted passage differs')
            score = {}
            for j,y in target.items():
                x = a[a[:,0]==j,2:]
                n = max(len(x),len(y))
                matrix = np.full((n,n),10.)
                matrix[:len(x),:len(y)] = cdist(x,y).clip(max=10.)
                score[j] = matrix[linear_sum_assignment(matrix)].mean()
            early = np.mean([score[i] for i in range(1,21)])
            late = np.mean([score[i] for i in range(81,101)])
            count = np.mean(abs(pred[80:100]-counts.loc[t+81:t+100].to_numpy()))
            errors.extend(abs(np.array([early,late,late-early,count,score[cross],pred[cross-1]])-
                              [row.early,row.late,row.drift,row.late_count,endpoint.ospa,endpoint.predicted_n]))
    return len(rows),max(errors)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('work',type=Path)
    parser.add_argument('--remote',type=Path,required=True)
    args = parser.parse_args()
    validate(args.work,args.remote)
    split = verify(args.root,PREV/'audit')
    movies = pd.read_csv(args.work/'results/movies.csv')
    marks = pd.read_csv(args.work/'results/milestones.csv')
    jobs = [(args.root,args.work,k,movies[movies.movie==k],
             marks[(marks.movie==k)&(marks.mark==350)].set_index('model')) for k in split['fit']]
    with ProcessPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(check,jobs))
    n = sum(row[0] for row in results)
    worst = max(row[1] for row in results)
    require(n==420 and worst<1e-10,'Check failed')
    print('Checked',n,'forecasts. Max absolute discrepancy',worst)
