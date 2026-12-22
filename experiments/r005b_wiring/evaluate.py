"""Evaluate directed partner choice on the sealed candidates. Export aggregates only."""
from sources import np, require
from forecast import SPECS, MOLECULAR
from metrics import ap, gap, fmt

MAIN = [*SPECS,'short','short_shifted']
COMPARISONS = [('expanded',k) for k in ('reference','contact','no_type','no_contact',
               'no_length','no_growth','no_branch','no_proximity','no_persistence','short','short_shifted')]
COMPARISONS += [('reference','contact'),('with_position','expanded'),('short_shifted','short')]
EXTRA = [('with_expression','matched'),('with_products','matched'),('with_products','with_expression')]


def sender_ap(y,p,pre):
    scores = [ap(y[pre==a],p[pre==a]) for a in np.unique(pre)]
    valid = [s for s in scores if s is not None]
    return (float(np.mean(valid)) if valid else None),len(valid)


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


def decision(r):
    if any(r[k] is None for k in ('delta_ap','delta_sender_ap','delta_brier','delta_log_loss')):
        return 'Inconclusive'
    return ('Pass' if r['delta_ap']>0 and r['delta_sender_ap']>0 and
            r['delta_brier']<=0 and r['delta_log_loss']<=0 else 'Criterion unmet')


def report(tables,seal,status):
    lines = ['# CHARITH R005B | Partner selection','',
             'N2U is the single primary adult. JSH is a separate L4 transfer check.',
             'The expanded model must improve overall and within-sender average precision (AP)',
             'without increasing either Brier score or log loss. Decisions use unrounded numbers.','']
    for animal in ['N2U','JSH']:
        r, = [x for x in tables['contrasts'] if x['animal']==animal and x['sites']==1
              and x['model']=='expanded' and x['reference']=='reference']
        lines.extend([f"## {animal} | {decision(r)}",'',
            f"Reported edges among eligible pairs total {r['positive']} of {r['n']}.",
            f"AP change {fmt(r['delta_ap'])}, within-sender AP change {fmt(r['delta_sender_ap'])},",
            f"Brier change {fmt(r['delta_brier'])}, log loss change {fmt(r['delta_log_loss'])}.",'',
            '| Model | AP | Sender AP | Brier | Log loss | Predicted | Observed |',
            '|---|---:|---:|---:|---:|---:|---:|'])
        for s in tables['metrics']:
            if s['animal']==animal and s['sites']==1:
                numbers = [fmt(s[k]) for k in ('ap','sender_ap','brier','log_loss','mean_score','observed')]
                lines.append('| '+' | '.join([s['model']]+numbers)+' |')
        lines.append('')
    lines.extend(['## Scope','',f'Expression panel status is `{status}`.',
                  'Compare matched, with_expression and with_products only with one another on their common subset.',
                  'Secondary outcomes cannot change the adult decision. Empty fields denote unavailable results.',
                  'One animal per stage limits replication. A zero means no annotation in the legacy file.',
                  'A stage difference across worms cannot date a synapse forming in one worm or establish causality.',
                  'See coverage.csv, calibration.csv and contrasts.csv before interpreting the ranking.','',
                  'Recorded manifest seal `'+seal+'`',''])
    return '\n'.join(lines)
