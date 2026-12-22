"""Scoring for frozen forecasts. All exported tables are aggregates."""
import numpy as np
from anatomy import require, TIMES
from models import PANELS, SPECS

CONTRASTS = [
    ('full','contact'), ('full','contact_now'), ('full','prevalence'),
    ('full','no_position'), ('full','no_growth'), ('full','no_contact'),
    ('contact','prevalence'), ('contact_now','distance'),
    ('full_type','contact_type'), ('full_type','full')
]


def ap(y,s):
    """Non-interpolated average precision. A tied score is a single threshold."""
    y = np.asarray(y,int)
    s = np.asarray(s,float)
    if len(y)==0 or y.min()==y.max():
        return None
    order = np.argsort(-s,kind='stable')
    end = np.flatnonzero(np.r_[np.diff(s[order])!=0,True])
    tp = np.cumsum(y[order])[end]
    return float(np.sum(np.diff(np.r_[0,tp]) * (tp/(end+1)))/tp[-1])


def gap(a,b):
    return None if a is None or b is None else a-b


def evaluate(rows,outcomes):
    require([o.stage for o in outcomes]==[5,6,7,8],'Four separate endpoints required')
    tables = {t:[] for t in ('metrics','contrasts','calibration','coverage')}
    for panel in PANELS:
        candidates = [r for r in rows if r['panel']==panel]
        pairs = [(r['pre'],r['post']) for r in candidates]
        require(pairs and len(set(pairs))==len(pairs),'Empty or duplicate pair list')
        p = {k:np.array([float(r[k]) for r in candidates]) for k in SPECS}
        require(all(((v>=0)&(v<=1)).all() for v in p.values()),'Invalid probabilities')
        closed = np.array([not int(r['open_ends']) for r in candidates])
        nucleus = np.array([float(r['nucleus_distance']) if r['nucleus_distance']!='' else np.nan
                            for r in candidates])
        for o in outcomes:
            known = np.array([a in o.available and b in o.available for a,b in pairs])
            count = np.array([o.counts.get(pair,0) for pair in pairs])
            base = dict(panel=panel,endpoint=f'D{o.stage}',hours=TIMES[o.stage])
            tables['coverage'].append(dict(**base,frozen=len(pairs),known=int(known.sum()),
                missing=int((~known).sum()),positive=int((known & (count>0)).sum()),
                two_or_more=int((known & (count>=2)).sum()),both_nuclei=int((known & np.isfinite(nucleus)).sum()),
                no_open_ends=int((known & closed).sum())))
            for subset,mask,threshold in [('standard',known,1),('two_sites',known,2),
                    ('nuclear',known & np.isfinite(nucleus),1),('closed',known & closed,1)]:
                y = (count[mask]>=threshold).astype(int)
                info = dict(**base,subset=subset,n=len(y),positive=int(y.sum()),
                            prevalence=float(y.mean()) if len(y) else None)
                scores = {k:v[mask] for k,v in p.items()}
                if subset=='nuclear':
                    scores['nucleus_distance'] = -nucleus[mask]
                result = {}
                for k,v in scores.items():
                    avg = ap(y,v)
                    brier = loss = None
                    if subset=='standard' and avg is not None:
                        brier = float(np.mean((v-y)**2))
                        q = np.clip(v,1e-12,1-1e-12)
                        loss = float(-np.mean(y*np.log(q)+(1-y)*np.log1p(-q)))
                        bins = np.minimum((v*10).astype(int),9)
                        for j in range(10):
                            keep = bins==j
                            if keep.any():
                                tables['calibration'].append(dict(**base,model=k,bin_lower=j/10,
                                     n=int(keep.sum()),predicted=float(v[keep].mean()),
                                     observed=float(y[keep].mean())))
                    result[k] = dict(**info,model=k,ap=avg,brier=brier,log_loss=loss)
                    tables['metrics'].append(result[k])
                for a,b in CONTRASTS:
                    x,z = result[a],result[b]
                    tables['contrasts'].append(dict(**info,model=a,reference=b,
                        delta_ap=gap(x['ap'],z['ap']),delta_brier=gap(x['brier'],z['brier'])))
    return tables


def verdict(primary):
    require([r['endpoint'] for r in primary]==['D7','D8'],'Both adult comparisons required')
    if any(r['delta_ap'] is None or r['delta_brier'] is None for r in primary):
        return 'Inconclusive. At least one adult lacks both outcome classes.'
    if all(r['delta_ap']>0 for r in primary):
        if all(r['delta_brier']<=0 for r in primary):
            return 'Criterion met. The full model improved ranking without worse Brier score in both adults.'
        return 'Ranking improved in both adults. Brier score worsened in at least one. Criterion unmet.'
    return 'Criterion unmet. Ranking did not improve in both adults.'


def fmt(x):
    return 'NA' if x is None else f'{x:.6f}'


def report(tables,seal):
    def primary(r):
        return r['panel']=='touching' and r['subset']=='standard' and r['endpoint'] in ('D7','D8')
    changes = [r for r in tables['contrasts'] if primary(r) and r['model']=='full']
    main = [r for r in changes if r['reference']=='contact']
    lines = ['# CHARITH R005A | Later chemical connections','',verdict(main),'',
             'Primary panel of directed pairs touching at D4 with no earlier record in that direction.',
             'AP measures ranking. Higher is better. Lower Brier score means smaller probability errors.',
             'The short training horizons differ from the adult horizon. Check calibration separately.','',
             '| Adult | Model | Pairs | Positive | Prevalence | AP | Brier |',
             '|---|---|---:|---:|---:|---:|---:|']
    for r in tables['metrics']:
        if primary(r):
            lines.append('| '+' | '.join([r['endpoint'],r['model'],str(r['n']),str(r['positive']),
                    fmt(r['prevalence']),fmt(r['ap']),fmt(r['brier'])])+' |')
    lines += ['','### Full model minus each reference','',
              '| Adult | Reference | AP difference | Brier difference |','|---|---|---:|---:|']
    for r in changes:
        lines.append(f"| {r['endpoint']} | {r['reference']} | {fmt(r['delta_ap'])} | {fmt(r['delta_brier'])} |")
    lines += ['','Use unrounded contrasts.csv for the decision. Check full against prevalence and the',
              'three omissions before attributing gains to any one feature. A weak reference can be beaten',
              'even when absolute prediction quality is poor. See coverage.csv for exclusions.','',
              'D5 and D6, all_pairs, two_sites, closed and nuclear are secondary. Empty scores are unavailable.',
              'A separate worm supplies each stage. These results cannot establish the time of synapse formation,',
              'causality, functional connectivity or individual growth. The main position variable describes',
              'neurite geometry. Growth represents between-animal length differences. Only two adults were tested.','',
              'Prediction seal `'+seal+'`','']
    return '\n'.join(lines)
