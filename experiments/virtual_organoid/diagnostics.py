"""Exploratory checks designed after the primary results. No model refit."""
from run import ROOT, SEEDS, report, save
from concurrent.futures import ProcessPoolExecutor
import argparse
import csv
from pathlib import Path
import json
from unittest.mock import patch
import numpy as np
import circuit
from growth import simulate
from measurements import recording, verified


def linear(rows):
    train = [r for r in rows if r['split']=='fit' and 17<=int(r['day'])<=25]
    test = [r for r in rows if r['split']=='test']
    slope, intercept = np.polyfit([int(r['day']) for r in train],
                                  [float(r['observed_um']) for r in train],1)
    y = np.array([float(r['observed_um']) for r in test])
    pred = slope*np.array([int(r['day']) for r in test])+intercept
    return dict(slope_um_per_day=float(slope),intercept_um=float(intercept),
                mae_um=float(np.mean(abs(pred-y))),mape_pct=float(100*np.mean(abs(pred/y-1))),
                days=[int(r['day']) for r in test],predictions_um=pred.tolist())


def matched_sample(grid, n, rng):
    """Draw n detected events uniformly without replacement from the model grid."""
    cumulative = np.cumsum(grid.ravel())
    indices = rng.choice(int(cumulative[-1]),size=n,replace=False)
    locations = np.searchsorted(cumulative,indices,side='right')
    return np.bincount(locations,minlength=grid.size).reshape(grid.shape)


def replicate(args):
    seed, theta, expected, targets = args
    h, p = simulate(theta,seed)
    grids = []
    original = circuit.virtual_grid
    def observe(fired,pos):
        observed = original(fired,pos)
        grids.append(observed)
        return observed
    # Capture the exact same day-84 ten-second probe without editing the model.
    with patch.object(circuit, 'virtual_grid', observe):
        rows,_,_ = circuit.run(seed,'coupled',h,p)
    if rows[-1]['day']!=84 or len(grids)!=3:
        raise RuntimeError('Unexpected probe schedule')
    for k in ('proxies','synapses','rate_hz','blocked_hz','mean_pair_corr','population_cv'):
        if not np.isclose(rows[-1][k],float(expected[k]),rtol=1e-10,atol=1e-12):
            raise RuntimeError(f'Primary probe changed at seed {seed} for {k}')
    grid = grids[-1]
    result = []
    for j,(q,w,n) in enumerate(targets):
        sample = matched_sample(grid,n,np.random.default_rng([seed,303,j]))
        if sample.sum()!=n or (sample>grid).any():
            raise RuntimeError('Event count check failed')
        result.append(dict(seed=seed,corner=q,window=w,events=n,
                           retained_fraction=float(n/grid.sum()),**circuit.summary(sample)))
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=ROOT/'results')
    parser.add_argument('--workers',type=int,default=2)
    args=parser.parse_args()
    out=args.out
    primary=json.loads((out/'summary.json').read_text())
    fit=primary['growth_fit']
    theta=np.array([fit[k] for k in ('loss','birth','commitment','output','radius_scale')])
    with (out/'probes.csv').open() as f:
        expected={int(r['seed']):r for r in csv.DictReader(f) if r['day']=='84' and r['mode']=='coupled'}
    with (out/'radii.csv').open() as f:
        straight=linear(list(csv.DictReader(f)))
    targets=[(c,w,int(b.sum())) for c,w,b in recording(verified())]
    if len(targets)!=240 or set(expected)!=set(SEEDS):
        raise RuntimeError('Unexpected number of windows or probes')
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        samples=[row for group in pool.map(replicate,[(s,theta,expected[s],targets) for s in SEEDS])
                 for row in group]
    keys=['mean_pair_corr','population_cv','fraction_bins_active','retained_fraction']
    by_seed=[]
    for seed in SEEDS:
        for q in primary['recording']:
            subset=[r for r in samples if r['seed']==seed and r['corner']==q]
            if len(subset)!=60:
                raise RuntimeError('Incomplete group')
            stats=report(subset,keys)
            by_seed.append(dict(seed=seed,corner=q,**{k:v['median'] for k,v in stats.items()}))
    save(out/'matched.csv',by_seed)
    result=dict(exploratory=True,linear_radius=straight,matched_samples=len(samples),
                day84_probes_verified=len(expected), per_quadrant={})
    for q,ref in primary['recording'].items():
        stats=report([r for r in by_seed if r['corner']==q],keys)
        for k in keys[:-1]:
            stats[k]['recorded_median']=ref[k]['median']
        result['per_quadrant'][q]=stats
    (out/'diagnostics.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print('Linear MAE',straight['mae_um'],'Matched windows',len(samples))


if __name__=='__main__':
    main()
