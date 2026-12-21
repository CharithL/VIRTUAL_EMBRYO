"""Check the locks, grid selection, primary windows and 350-stage scores."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import argparse
import json
import pandas as pd
import numpy as np
from study_f import preflight,validate,require,REFS,ARMS,GRID
from verify_scores import check

if __name__=='__main__':
    p = argparse.ArgumentParser()
    for arg in ('root','work','old','new'):
        p.add_argument(arg,type=Path)
    p.add_argument('--remote',type=Path,required=True)
    a = p.parse_args()
    split = preflight(a.root,a.old,a.new)
    validate(a.work,a.remote)
    for n in (1,2,3):
        v = json.loads((a.work/'params'/f'fold{n}.json').read_text())
        meta = json.loads((a.work/'private'/f'fold{n}.json').read_text())
        require(set(v['calibration'])==set(meta['cal']),'Calibration leak')
        grid = {k:sum(row[j] for row in v['calibration'].values())/14 for j,k in enumerate(GRID)}
        rank = sorted(GRID,key=lambda k:(grid[k],sum(k),*k))
        chosen = {k:tuple(pair) for k,pair in v['choices'].items()}
        require(chosen['free']==rank[0] and chosen['fusion']==next(k for k in rank if min(k)>0),
                'Invalid selection')
        require(chosen['best_gru']==next((x,y) for x,y in rank if x>0 and y==0) and
                chosen['best_gnn']==next((x,y) for x,y in rank if x==0 and y>0),'Control selection')
        x,y = chosen['fusion']
        require(chosen['no_gru']==(0.,y) and chosen['no_gnn']==(x,0.),'Ablation changed')
    print('Selections and calibration partitions verified in all 3 folds.')
    movies = pd.read_csv(a.work/'results/movies.csv')
    marks = pd.read_csv(a.work/'results/milestones.csv')
    require(len(movies)==84*len(ARMS) and set(movies.model)==set(ARMS),'Model coverage')
    jobs = [(a.root,a.work,k,movies[movies.movie==k],
             marks[(marks.movie==k)&(marks.mark==350)].set_index('model')) for k in split['fit']]
    with ProcessPoolExecutor(max_workers=5) as pool:
        results = list(pool.map(check,jobs))
    total = sum(r[0] for r in results)
    worst = max(r[1] for r in results)
    require(total==84*len(ARMS) and worst<1e-10,'Raw record check failed')
    print('Checked',total,'forecasts. Max absolute discrepancy',worst)
    if (a.new/'results').exists():
        for f in ['movies','milestones','frames']:
            def sub(work):
                types = {'predicted_step':'Int64'} if f=='milestones' else {}
                v = pd.read_csv(work/'results'/(f+'.csv'),dtype=types,float_precision='round_trip')
                keys = [k for k in ['model','movie','step','mark'] if k in v]
                return v[v.model.isin(REFS+('atlas',))].sort_values(keys).reset_index(drop=True)
            pd.testing.assert_frame_equal(sub(a.work),sub(a.new),check_exact=True)
        print('Atlas and three R004E references verified exactly.')
