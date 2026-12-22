"""Evaluate directed partner choice on the sealed candidates. Export aggregates only."""
from sources import np, require
from forecast import SPECS, MOLECULAR
from metrics import ap, gap, fmt
import robustness as rb

MAIN = [*SPECS,'short','short_shifted']
COMPARISONS = [('expanded',k) for k in ('reference','contact','no_type','no_contact',
               'no_length','no_growth','no_branch','no_proximity','no_persistence','short','short_shifted')]
COMPARISONS += [('reference','contact'),('with_position','expanded'),('short_shifted','short')]
COMPARISONS += [('contact_length','contact'),('network_length','network'),
                ('combined','network_length'),('combined','expanded')]
COMPARISONS += [(name,'reference') for name in
                ('reference_length','reverse','mirror','degree','network')]
COMPARISONS += [('combined','network')]+[('combined',k) for k in SPECS if k.startswith('combined_no_')]
EXTRA = [('with_expression','matched'),('with_products','matched'),('with_products','with_expression')]


def sender_ap(y,p,pre):
    scores = [ap(y[pre==a],p[pre==a]) for a in np.unique(pre)]
    valid = [s for s in scores if s is not None]
    return (float(np.mean(valid)) if valid else None),len(valid)


def agreement(pairs,one,two,first,second,threshold):
    """Coverage is the common observable set only. Never used in fitting."""
    ids = one[0]&two[0]
    keep = np.array([a in ids and b in ids for a,b in pairs],bool)
    left,right = [np.array([c.get(p,0)>=threshold for p in pairs],bool)[keep]
                  for _,c in (one,two)]
    both,either = left&right,left|right
    stats = dict(first=first,second=second,sites=threshold,common=int(keep.sum()),
                 excluded=int((~keep).sum()),both=int(both.sum()),first_only=int((left&~right).sum()),
                 second_only=int((right&~left).sum()),neither=int((~either).sum()),
                 jaccard=float(both.sum()/either.sum()) if either.any() else None)
    return stats,keep,both,either


def external_agreement(rows,animals):
    pairs = [(r['pre'],r['post']) for r in rows]
    counts,rank = [],[]
    for sites in (1,2):
        stats,keep,both,either = agreement(pairs,animals['JSH'],animals['N2U'],'JSH','N2U',sites)
        counts.append(stats)
        for name in MAIN:
            p = np.array([float(r[name]) for r in rows])[keep]
            rank.append(dict(sites=sites,model=name,common=len(p),both=int(both.sum()),
                single=int((either&~both).sum()),ap_both_vs_rest=ap(both,p),
                ap_both_vs_single=ap(both[either],p[either])))
    return counts,rank


def evaluate(rows,animals):
    pairs = [(r['pre'],r['post']) for r in rows]
    require(len(pairs)>0 and len(set(pairs))==len(pairs),'Invalid candidate list')
    tables = {k:[] for k in ['coverage','metrics','contrasts','calibration']}
    pre = np.array([a for a,b in pairs])
    for animal,(ids,counts) in animals.items():
        known = np.array([a in ids and b in ids for a,b in pairs])
        n = np.array([counts.get(p,0) for p in pairs])
        for panel in ('primary','expression'):
            if panel=='expression' and 'matched' not in rows[0]:
                continue
            selected = np.ones(len(rows),bool)
            names,comparisons = MAIN,COMPARISONS
            if panel=='expression':
                selected = np.array([r['matched']!='' for r in rows])
                names,comparisons = list(MOLECULAR),EXTRA
            mask = selected & known
            base = dict(animal=animal,panel=panel)
            tables['coverage'].append(dict(**base,roster_names=len(ids),frozen=int(selected.sum()),
                     unknown=int((selected&~known).sum()),evaluated=int(mask.sum()),
                     positive=int((n[mask]>=1).sum()),two_sites=int((n[mask]>=2).sum())))
            for threshold in (1,2):
                y = (n[mask]>=threshold).astype(int)
                meta = dict(**base,sites=threshold,n=len(y),positive=int(y.sum()),
                            observed=float(y.mean()) if len(y) else None)
                values = {}
                for k in names:
                    p = np.array([float(r[k]) for r,ok in zip(rows,mask) if ok])
                    require(((p>=0)&(p<=1)).all(),'Invalid probability')
                    rank = ap(y,p)
                    local,senders = sender_ap(y,p,pre[mask])
                    brier = logloss = predicted = bias = None
                    if threshold==1 and rank is not None:
                        predicted = float(p.mean())
                        bias = predicted-meta['observed']
                        brier = float(np.mean((p-y)**2))
                        q = np.clip(p,1e-12,1-1e-12)
                        logloss = float(-np.mean(y*np.log(q)+(1-y)*np.log1p(-q)))
                        bins = np.minimum((p*10).astype(int),9)
                        for b in np.unique(bins):
                            keep = bins==b
                            tables['calibration'].append(dict(**base,model=k,lower=float(b/10),
                                n=int(keep.sum()),predicted=float(p[keep].mean()),observed=float(y[keep].mean())))
                    values[k] = dict(**meta,model=k,ap=rank,sender_ap=local,senders=senders,
                                     mean_score=predicted,bias=bias,brier=brier,log_loss=logloss)
                    tables['metrics'].append(values[k])
                for a,b in comparisons:
                    diff = {'delta_'+k:gap(values[a][k],values[b][k])
                            for k in ('ap','sender_ap','brier','log_loss')}
                    tables['contrasts'].append(dict(**meta,model=a,reference=b,**diff))
    return tables


def diagnostics(rows,animals,roster,tables):
    pairs = [(r['pre'],r['post']) for r in rows]
    tables['agreement'],tables['repeat_ranking'] = external_agreement(rows,animals)
    tables['intervals'] = []
    tables['decisions'] = []
    for animal,(ids,counts) in animals.items():
        idx = [i for i,(a,b) in enumerate(pairs) if a in ids and b in ids]
        observed = [pairs[i] for i in idx]
        y = np.array([int(counts.get(p,0)>0) for p in observed])
        prob = {k:np.array([float(rows[i][k]) for i in idx])
                for k in {m for c in rb.CONTRASTS for m in c}}
        intervals = rb.summarize(animal,observed,y,prob,roster)
        tables['intervals'].extend(intervals)
        for v,(a,b) in [('v2',rb.PRIMARY),('v1',('expanded','reference'))]:
            comparison, = [x for x in tables['contrasts'] if x['animal']==animal and
                           x['sites']==1 and x['model']==a and x['reference']==b]
            verdict = rb.verdict(comparison,intervals) if v=='v2' else decision(comparison)
            tables['decisions'].append(dict(version=v,primary=int(animal=='N2U' and v=='v2'),
                verdict=verdict,**comparison))


def decision(r):
    if any(r[k] is None for k in ('delta_ap','delta_sender_ap','delta_brier','delta_log_loss')):
        return 'Inconclusive'
    return ('Pass' if r['delta_ap']>0 and r['delta_sender_ap']>0 and
            r['delta_brier']<=0 and r['delta_log_loss']<=0 else 'Criterion unmet')


def report(tables,seal,status):
    lines = ['# CHARITH R005B v2 | Partner selection','',
             'N2U is the sole primary adult. JSH is a separate L4 transfer check.',
             'The combined model adds anatomy to contact, type and early wiring.',
             'Both AP gains must reach 0.010 with positive lower resampling bounds.',
             'Neither point estimate of probability error may increase. Decisions use unrounded values.','']
    for animal in ['N2U','JSH']:
        results = {r['version']:r for r in tables['decisions'] if r['animal']==animal}
        r = results['v2']
        lines.extend([f"## {animal} | {r['verdict']}",'',
            f"Reported chemical partners occur in {r['positive']} of {r['n']} eligible directions.",
            f"Original v1 comparison, reported separately, gave **{results['v1']['verdict']}**.",'',
            '| Combined minus network | Difference | 95% class resampling interval | Sign flips on class deletion |',
            '|---|---:|---:|---:|'])
        for s in tables['intervals']:
            if s['animal']==animal and (s['model'],s['reference'])==rb.PRIMARY:
                flips = 'NA' if s['sign_flips'] is None else f"{s['sign_flips']}/{s['deletions_valid']}"
                lines.append(f"| {s['metric']} | {fmt(r['delta_'+s['metric']])} | "
                             f"{fmt(s['low95'])} to {fmt(s['high95'])} | {flips} |")
        lines.extend(['','| Model | AP | Sender AP | Brier | Log loss | Predicted | Observed |',
                     '|---|---:|---:|---:|---:|---:|---:|'])
        for s in tables['metrics']:
            if s['animal']==animal and s['sites']==1:
                numbers = [fmt(s[k]) for k in ('ap','sender_ap','brier','log_loss','mean_score','observed')]
                lines.append('| '+' | '.join([s['model']]+numbers)+' |')
        lines.append('')
    lines.extend(['## Shared and variable annotations','',
        'Only directions observable in both specimens enter this table. D7 and D8 supplied training labels.',
        'The JSH and N2U comparison spans ages and animals. An annotation in just one does not establish a developmental change.','',
        '| Animals | Minimum sites | Common | Both | First only | Second only | Neither | Jaccard |',
        '|---|---:|---:|---:|---:|---:|---:|---:|'])
    for g in tables['agreement']:
        lines.append('| '+g['first']+' / '+g['second']+' | '+
                     ' | '.join(str(g[k]) for k in ('sites','common','both','first_only','second_only','neither'))+
                     ' | '+fmt(g['jaccard'])+' |')
    lines.extend(['','## Scope','',f'Expression panel status is `{status}`.',
                  'Compare matched, with_expression and with_products only on their common subset.',
                  'Secondary outcomes cannot change the adult decision. Empty fields denote unavailable results.',
                  'Class resampling describes sensitivity within each animal with fixed fits.',
                  'It cannot estimate variation across animals. A zero means no annotation in the legacy file.',
                  'Trace boundaries can affect size, branching and proximity.',
                  'See coverage.csv, calibration.csv, intervals.csv and contrasts.csv before interpreting the ranking.','',
                  'Recorded manifest seal `'+seal+'`',''])
    return '\n'.join(lines)
