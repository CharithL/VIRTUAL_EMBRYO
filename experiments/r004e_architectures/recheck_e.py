"""Independent square-assignment check and exact comparisons with the four R004D controls."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import pandas as pd
import numpy as np
from study_e import preflight,validate,require,REFS,ALL
from verify_scores import check

if __name__=='__main__':
    p = argparse.ArgumentParser()
    for arg in ('root','work','previous'):
        p.add_argument(arg,type=Path)
    p.add_argument('--remote',type=Path,required=True)
    a = p.parse_args()
    split = preflight(a.root,a.previous)
    validate(a.work,a.remote)
    movies = pd.read_csv(a.work/'results/movies.csv')
    marks = pd.read_csv(a.work/'results/milestones.csv')
    require(len(movies)==84*len(ALL) and set(movies.model)==set(ALL),'Model coverage')
    jobs = [(a.root,a.work,k,movies[movies.movie==k],
             marks[(marks.movie==k)&(marks.mark==350)].set_index('model')) for k in split['fit']]
    with ProcessPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(check,jobs))
    n = sum(r[0] for r in results)
    worst = max(r[1] for r in results)
    require(n==84*len(ALL) and worst<1e-10,'Raw record check failed')
    print('Checked',n,'forecasts. Max absolute discrepancy',worst)
    if (a.previous/'results').exists():
        for f in ['movies','milestones','frames']:
            def sub(work):
                # Empty crossing times promote a whole CSV column to float.
                # Require integral values while retaining genuine missing observations.
                types = {'predicted_step':'Int64'} if f=='milestones' else {}
                v = pd.read_csv(work/'results'/(f+'.csv'),dtype=types,float_precision='round_trip')
                keys = [k for k in ['model','movie','step','mark'] if k in v]
                return v[v.model.isin(REFS)].sort_values(keys).reset_index(drop=True)
            pd.testing.assert_frame_equal(sub(a.work),sub(a.previous),check_exact=True)
        print('All four R004D references identical at frame, movie and milestone level.')
