"""Run from the v02 folder. External reference values enter only at scoring time."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):
    os.environ[key]='1'
import argparse
import csv
import json
import sys
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
import numpy as np
import measurements
import circuit
import anatomy as a
import physiology as f
import forecast as ml

SEEDS=tuple(range(101,113))
CAL=(901,902,903)


def save(path,rows):
    with path.open('w',newline='') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def median(vals):
    x=[v for v in vals if v is not None]
    return float(np.median(x)) if x else None


def describe(rows,keys):
    return {k:median([r[k] for r in rows]) for k in keys}


def one(args):
    seed,t=args
    h,p=a.lineage(t,seed)
    path=a.positions(p,h)
    if seed in CAL:
        return float(f.develop(seed,'joint',h,p,path,calibrate=True)[2][84].sum()/30)
    daily,paired,graphs,probes,frames=[],[],{},{},{}
    for mode in f.MODES:
        rows,graphs[mode],probes[mode],frames[mode]=f.develop(seed,mode,h,p,path,seed==SEEDS[0])
        daily.extend(rows)
    for d in graphs['joint']:
        for control in f.MODES[1:]:
            left=graphs['joint'][d]
            right=graphs[control][d]
            shared=min(len(path[d][0]),len(path[42][0])) if control=='frozen' else len(path[d][0])
            def sub(graph):
                return {(u,v) for u,v in graph if max(u,v)<shared}
            paired.append(dict(seed=seed,day=d,control=control,
                all_edges=circuit.distance(left,right),shared_units_only=circuit.distance(sub(left),sub(right))))
    playback=None
    if seed==SEEDS[0]:
        playback=dict(frames=frames,proxies=dict(inhibitory=p['inhibitory'].tolist(),
                     born=p['born'].tolist(),founder=p['founder'].tolist()))
    return daily,paired,probes,playback


def partition(paths):
    train,test=[],[]
    for quadrant,window,bins in measurements.recording(paths):
        if quadrant in ('TL','TR') and window<30:
            train.append(float(bins.sum()/10))
        if quadrant in ('BL','BR') and window>=30:
            test.append({'quadrant':quadrant,'window':window,
                'events_s':float(bins.sum()/10),**circuit.summary(bins)})
    if len(train)!=60 or len(test)!=60:
        raise ValueError('Expected two disjoint blocks of 60 windows')
    return train,test


def readout(seed,mode,probes,prob):
    rows,other=[],[]
    for d,grid in probes.items():
        # Same calibration in all arms. No test-window event matching.
        observed=np.random.default_rng([seed,706,d]).binomial(grid,prob)
        if d==84:
            for j,b in enumerate(observed.reshape(3,200,16)):
                rows.append(dict(seed=seed,mode=mode,window=j,events_s=float(b.sum()/10),
                                 **circuit.summary(b)))
        else:
            counts=observed.sum(0)
            active=counts>=5
            other.append(dict(seed=seed,mode=mode,day=d,active_channels=int(active.sum()),
                         active_rate=float(counts[active].mean()) if active.any() else None))
    return rows,other


def forecasts(paths,out,fetch):
    counts,h9=measurements.growth(paths)
    sizes={d:r['observed_um'] for d,r in h9.items()}
    tracks=ml.load_tracks(paths['spikes.mat'].parent,fetch)
    clone_rows=ml.validation(tracks)
    save(out/'clone_test.csv',clone_rows)
    models=ml.learn(tracks)
    rows=[]
    def predict(cut,targets):
        train={d:v for d,v in sizes.items() if d<=cut}
        t,bounds=a.fit(counts,train)
        r=a.radii(t,a.mean_path(t))
        z=ml.predict(train,cut,targets,models)
        for d in targets:
            z[d]['lineage']=float(r[d])
        return t,bounds,r,z
    testdays=sorted(d for d in sizes if d>25)
    early=predict(25,testdays)[-1]
    for d in testdays:
        rows.append(dict(cohort='H9',day=d,observed=sizes[d],**early[d]))
    t,bounds,r,late=predict(42,[50,100])
    with (ROOT/'reference.csv').open() as stream:
        ref=list(csv.DictReader(stream))
    for x in ref:
        if x['measure'].endswith('_diameter') and x['usage']!='context':
            d=int(x['day'])
            rows.append(dict(cohort=x['measure'].split('_')[0],day=d,
                         observed=float(x['mean'])/2,**late[d]))
    save(out/'forecast_um.csv',rows)
    comparison={name:ml.mae([x for x in rows if x['cohort']==name],ml.METHODS+['lineage'])
                for name in ('H9','dorsal','ventral')}
    comparison['clone_holdout']=ml.mae(clone_rows)
    curves=[dict(day=d,observed_um=sizes.get(d),simulated_um=float(r[d])) for d in range(a.END+1)]
    return t,bounds,comparison,ref,curves,rows


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--out',type=Path,default=ROOT/'results')
    args=parser.parse_args()
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    paths=measurements.verified(args.fetch)
    t,bounds,scores,ref,curves,forecast=forecasts(paths,out,args.fetch)
    print('Radius MAE in micrometres',scores,flush=True)
    train,test=partition(paths)
    daily,pairs,wins,external=[],[],[],[]
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        jobs=pool.map(one,[(s,t) for s in CAL+SEEDS])
        calibration=[next(jobs) for _ in CAL]
        prob=float(np.mean(train)/np.mean(calibration))
        if not 0<prob<=1:
            raise ValueError('Invalid detection probability')
        print('Detection probability',prob,flush=True)
        for seed,(rows,matched,probes,playback) in zip(SEEDS,jobs):
            if playback:
                replay=playback
            daily.extend(rows)
            pairs.extend(matched)
            for mode,probe in probes.items():
                w,e=readout(seed,mode,probe,prob)
                wins.extend(w)
                external.extend(e)
            print('Completed',seed,flush=True)
    save(out/'development.csv',daily)
    save(out/'wiring.csv',pairs)
    save(out/'virtual_mea.csv',wins)
    save(out/'external_mea.csv',external)
    metrics=['events_s','population_cv','mean_pair_corr','fraction_bins_active','nonconstant_channels']
    mea={mode:describe([z for z in wins if z['mode']==mode],metrics) for mode in f.MODES}
    mea['recorded']=describe(test,metrics)
    mea['n_valid_corr']={m:sum(z['mean_pair_corr'] is not None for z in wins if z['mode']==m)
                         for m in f.MODES}
    mea['n_valid_corr']['recorded']=sum(z['mean_pair_corr'] is not None for z in test)
    daykeys=['total','S','A','N','radius_um','units','contacts','added','removed','proxy_hz',
             'nearby_pairs','relax_um','mean_available','release_per_unit','bias']
    course={d:{m:describe([r for r in daily if r['day']==d and r['mode']==m],daykeys)
               for m in f.MODES} for d in (28,42,49,70,84,100,105)}
    diffs={d:{m:describe([r for r in pairs if r['day']==d and r['control']==m],
                 ['all_edges','shared_units_only']) for m in f.MODES[1:]} for d in (42,49,84,100,105)}
    checks=[]
    for seed in SEEDS:
        def series(m):
            return [r for r in daily if r['seed']==seed and r['mode']==m]
        j,fr,sh=map(series,f.MODES)
        checks.append({'seed':seed,'same_prefix':all(
           all(r[k]==q[k] for k in r if k!='mode') for r,q in zip(j[:43],fr[:43])),
           'frozen_constant':all(r['total']==fr[42]['total'] and r['units']==fr[42]['units'] for r in fr[43:]),
           'same_anatomy':all(r['total']==q['total'] and r['radius_um']==q['radius_um']
                              and r['units']==q['units'] for r,q in zip(j,sh)),
           'growth':j[-1]['total']>j[42]['total'] and j[-1]['radius_um']>j[42]['radius_um']
                    and j[-1]['units']>j[42]['units'],
           'ongoing':all(r['total']>q['total'] and r['proxy_hz']>0 and r['contacts']>0
                          for q,r in zip(j[42:-1],j[43:])),
           'activity_change':j[105]['proxy_hz']!=j[42]['proxy_hz']})
    save(out/'checks.csv',checks)
    validation={k:sum(row[k] for row in checks) for k in checks[0] if k!='seed'}
    ex=[]
    for record in ref:
        if record['measure'].startswith('active'):
            d=int(record['day'])
            k=record['measure']
            ex.append(dict(day=d,metric=k,observed=float(record['mean']),
                 **{m:median([r[k] for r in external if r['day']==d and r['mode']==m])
                    for m in ('joint','frozen')}))
    summary=dict(parameters=dict(zip(a.KEYS,t.tolist())),active_bounds=bounds,
        radius_mae_um=scores,detection_probability=prob,rate_calibration_events_s=list(calibration),
        calibration_measured_events_s=float(np.mean(train)),day84=mea,external=ex,
        course=course,paired=diffs,passed_seeds=validation)
    (out/'summary.json').write_text(json.dumps(summary,indent=2,allow_nan=False)+'\n')
    replay.update(histories={m:[r for r in daily if r['mode']==m and r['seed']==SEEDS[0]]
                             for m in f.MODES},curves=curves,external=[r for r in forecast if r['cohort']=='dorsal'])
    html=(ROOT/'viewer.html.in').read_text().replace('/*SIM_DATA*/',
                         json.dumps(replay,separators=(',',':'),allow_nan=False))
    (out/'organoid-v02.html').write_text(html)
    print('Checks',validation,'Day 84',mea,flush=True)


if __name__=='__main__':
    main()
