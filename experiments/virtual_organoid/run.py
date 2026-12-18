"""Run the frozen CHARITH organoid pilot and export aggregate scores and one replay."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key] = '1'
import argparse
import csv
import json
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from measurements import ROOT, verified, growth, recording
from growth import fit, expected, radius, simulate
from circuit import MODES, distance, run, summary

SEEDS = tuple(range(101,113))


def report(rows, keys):
    result = {}
    for key in keys:
        values = [r[key] for r in rows if r[key] is not None]
        result[key] = dict(n=len(values),median=float(np.median(values)) if values else None,
                           range=[float(min(values)),float(max(values))] if values else [])
    return result


def one(arg):
    theta,seed = arg
    history,proxies = simulate(theta,seed)
    for r in history:
        if r['total'] != history[0]['total']+r['divisions']-r['lost']:
            raise RuntimeError('Cell accounting failed')
    probes,graphs,frames = [],{},{}
    for mode in MODES:
        rows,graphs[mode],frames[mode] = run(seed,mode,history,proxies,seed==SEEDS[0])
        probes.extend(rows)
    pairs = []
    for day in (28,42,84):
        lookup = {r['mode']:r for r in probes if r['day']==day}
        if len({r['blocked_hz'] for r in lookup.values()}) != 1:
            raise RuntimeError('Mismatched noise or anatomy')
        for comp in MODES[1:]:
            pairs.append(dict(seed=seed, day=day, control=comp,
                jaccard_distance=distance(graphs['coupled'][day], graphs[comp][day]),
                rate_difference_hz=lookup['coupled']['rate_hz']-lookup[comp]['rate_hz']))
    data = None
    if seed==SEEDS[0]:
        data = dict(history=history,frames=frames,proxies={
            k:(v.round(5).tolist() if k=='pos' else v.tolist()) for k,v in proxies.items()})
    return [dict(seed=seed,**r) for r in history],probes,pairs,data


def forecast_rows(training, all_days, forecast):
    x = np.array(sorted(d for d in training if d >= 17))
    coef = np.polyfit(x,np.log([training[d] for d in x]),1)
    return [dict(**all_days[d],split='fit' if d<=25 else 'test',
                 simulated_um=float(forecast[d]),flat_um=training[25],
                 exponential_um=float(np.exp(np.polyval(coef,d)))) for d in sorted(all_days)]


def score(rows):
    test = [r for r in rows if r['split']=='test']
    out = {}
    for method in ('simulated_um','flat_um','exponential_um'):
        delta = np.array([r[method]-r['observed_um'] for r in test])
        out[method] = dict(mae_um=float(np.abs(delta).mean()),
            mape_pct=float(np.abs(delta/[r['observed_um'] for r in test]).mean()*100))
    return out


def save(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--out',type=Path,default=ROOT/'results')
    parser.add_argument('--workers',type=int,default=2)
    args=parser.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    paths=verified(args.fetch)
    counts,all_days=growth(paths)
    training={d:r['observed_um'] for d,r in all_days.items() if d<=25}
    theta,bounds=fit(counts,training)
    forecast=radius(expected(theta).sum(axis=1),theta)
    histories,probes,pairs=[],[],[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for h,p,q,data in pool.map(one,[(theta,s) for s in SEEDS]):
            if data is not None:
                replay=data
            histories.extend(h)
            probes.extend(p)
            pairs.extend(q)
    curves=forecast_rows(training,all_days,forecast)
    save(out/'radii.csv',curves)
    save(out/'growth.csv',histories)
    save(out/'probes.csv',probes)
    save(out/'pairs.csv',pairs)
    recordings=[dict(corner=corner,window=i,**summary(bins)) for corner,i,bins in recording(paths)]
    measures=['mean_pair_corr','population_cv','fraction_bins_active','nonconstant_channels']
    reference={c:report([r for r in recordings if r['corner']==c],measures)
               for c in ('TL','TR','BL','BR')}
    scores=score(curves)
    result=dict(
        growth_fit=dict(zip(('loss','birth','commitment','output','radius_scale'),theta.tolist())),
        active_fit_bounds=bounds, observed_count_medians=counts,
        reference_rows=sum(r['observations'] for r in curves),
        forecast=scores,
        beats_both_baselines=bool(all(scores['simulated_um']['mae_um']<scores[k]['mae_um']
                                 for k in ('flat_um','exponential_um'))),
        network={},pairs={},recording=reference)
    for d in (28,42,84):
        result['network'][d]= {m:report([r for r in probes if r['day']==d and r['mode']==m],
            ['proxies','synapses','rate_hz','blocked_hz']+measures) for m in MODES}
        result['pairs'][d]= {m:report([r for r in pairs if r['day']==d and r['control']==m],
            ['jaccard_distance','rate_difference_hz']) for m in MODES[1:]}
    result['structural_check']=all(result['pairs'][84][m]['jaccard_distance']['median']>.05
                                   for m in MODES[1:])
    for m in MODES:
        r=result['network'][84][m]
        for metric in ('population_cv','mean_pair_corr'):
            values=[group[metric]['median'] for group in reference.values()]
            observed=r[metric]['median']
            r[metric]['in_reference_span']=observed is not None and min(values)<=observed<=max(values)
    (out/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    replay.update(result=result,curves=curves)
    viewer=(ROOT/'viewer.html.in').read_text().replace('/*SIM_DATA*/',json.dumps(replay,
        separators=(',',':'),allow_nan=False))
    (out/'organoid.html').write_text(viewer)
    print('Radius forecast',scores)
    print('Day 84 paired differences',result['pairs'][84])
    print('Outputs:',out)


if __name__=='__main__':
    main()
