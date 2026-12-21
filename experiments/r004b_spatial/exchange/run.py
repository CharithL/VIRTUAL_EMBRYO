"""Freeze every correction exchange, then score only against the published lock."""
import argparse
from pathlib import Path
import json
import platform
import numpy as np
import pandas as pd
import scipy
from movies import movie, truth
from sources import digest, write, require, verify
from study import CODE, view
from .methods import ARMS, assignments, folds, history, pairing, predict

EXTRA = ['exchange/'+f for f in ('README.md','__init__.py','methods.py','run.py','test_exchange.py')]
AUDIT = ['files.csv', 'inventory.csv', 'overlap.csv', 'split.json']
PARENT = '837d98921f3826ec5233ba4391670bc3051d7a1d8f88c97c58156374218acd04'


def commitment(private):
    code = {p:digest(p) for p in CODE+EXTRA}
    inputs = {p:digest(Path('audit')/p) for p in AUDIT}
    require(digest('LOCK.json') == PARENT, 'Parent study lock changed')
    original = json.loads(Path('LOCK.json').read_text())
    require(original['code'] == {p:code[p] for p in CODE} and inputs == original['inputs'],
            'Original study or audit changed')
    return dict(scope='exploratory development, original fitting movies only',
                code=code, inputs=inputs, forecasts_and_swaps=digest(private),
                runtime=dict(python=platform.python_version(), numpy=np.__version__,
                             scipy=scipy.__version__, pandas=pd.__version__))


def private_bytes(data):
    return (json.dumps(data, default=lambda a:a.tolist(), allow_nan=False,
                       sort_keys=True, separators=(',',':'))+'\n').encode()


def targets_for(root, key, s):
    y, _ = truth(movie(root, key), s)
    require(all(g is None or 1 <= len(g) <= 2 for g in y), 'Check recursive centre')
    return y


def freeze(root, work, split):
    require(not work.exists(), 'Fresh output directory required')
    cases = {}
    for key in split['fit']:
        prefix, s = view(movie(root, key))
        cases[key] = (s, history(prefix, s))
    runs = []
    for j, (train, held) in enumerate(folds(split)):
        limit = float(.25*np.std([cases[k][0].pace for k in train], ddof=1))
        records = {k:(len(cases[k][0].names), cases[k][0].pace) for k in held}
        pairs = pairing(records, limit)
        print(f'Fold {j+1}: {len(train)} fit, {len(held)} withheld, {len(pairs)} pairs', flush=True)
        training = {k:targets_for(root, k, cases[k][0]) for k in train}
        pred, support = predict(training, cases, held)
        swaps = [dict(keys=[a,b], **assignments(pred[a], pred[b], support)) for a,b in pairs]
        runs.append(dict(fold=j+1, train=train, held=held, movies=pred, limit=limit, pairs=swaps))
    private = work/'private'/'predictions.json'
    private.parent.mkdir(parents=True, exist_ok=False)
    private.write_bytes(private_bytes(runs))
    write(work/'LOCK.json', commitment(private))
    print('Frozen. Verify the remote lock before scoring.')


def locked_data(work, remote):
    private = work/'private'/'predictions.json'
    require(remote is not None and remote.resolve() != (work/'LOCK.json').resolve(),
            'Supply a separate GitHub copy of the lock')
    require(remote.read_bytes() == (work/'LOCK.json').read_bytes(), 'Remote lock differs')
    require(json.loads(remote.read_text()) == commitment(private), 'Changed experiment or forecasts')
    return json.loads(private.read_bytes())


def losses(pred, true):
    pred = np.asarray(pred)
    require(pred.shape == true.shape and np.isfinite(pred).all(), 'Forecast missing')
    return np.linalg.norm(pred-true, axis=1)


def score(root, work, split, remote):
    runs = locked_data(work, remote)
    require(len(runs) == 3, 'Unexpected fold count')
    results = work/'results'
    require(not results.exists(), 'Already scored')
    rows, swaps, coverage, matches = [], [], [], []
    for z,(train,held) in zip(runs, folds(split)):
        require(z['train'] == train and z['held'] == held and set(z['movies']) == set(held),
                'Fold roster mismatch')
        fold = z['fold']
        records = {k:(len(m['names']), m['pace']) for k,m in z['movies'].items()}
        require([tuple(p['keys']) for p in z['pairs']] == pairing(records, z['limit']),
                'Pair roster mismatch')
        outcomes = {}
        for key in held:
            m = z['movies'][key]
            _, s = view(movie(root,key))
            require((s.t,s.names,s.pace) == (m['t'],m['names'],m['pace']), 'Changed prefix')
            y = targets_for(root,key,s)
            valid = np.array([g is not None for g in y])
            require(valid.any(), 'Empty movie')
            split_true = np.array([g is not None and len(g)==2 for g in y])
            loc = np.array([g.mean(0) if g is not None else np.full(3,np.nan) for g in y])
            outcomes[key] = loc, valid
            coverage.append(dict(fold=fold, movie=key, founders=len(y), scored=int(valid.sum()),
                                 splits=int(split_true.sum())))
            for label, pred in m['pred'].items():
                row = dict(fold=fold, movie=key, model=label, error=losses(pred, loc)[valid].mean())
                if label in m['splits']:
                    p = np.array(m['splits'][label])
                    row.update(tp=int((p & split_true).sum()), fp=int((valid & p & ~split_true).sum()),
                               fn=int((~p & split_true).sum()))
                rows.append(row)
        for pair in z['pairs']:
            a,b = pair['keys']
            ma,mb = z['movies'][a],z['movies'][b]
            ia,ib = pair['indices']
            require([ma['names'][i] for i in ia] == [mb['names'][i] for i in ib],
                    'Pair correspondence changed')
            ya,va = outcomes[a]
            yb,vb = outcomes[b]
            mask = va[ia] & vb[ib]
            info = dict(fold=fold, movie_a=a, movie_b=b, matched=len(ia), scored=int(mask.sum()))
            matches.append(info)
            if not mask.any():
                continue
            for tag, xy in pair['swapped'].items():
                model, ref = tag.split('|')
                base = model+'_timing' if ref in ('timing','centered') else ref
                def error(x,y):
                    return .5*(losses(x,ya[ia])[mask].mean()+losses(y,yb[ib])[mask].mean())
                def actual(label):
                    return error(np.array(ma['pred'][label])[ia], np.array(mb['pred'][label])[ib])
                own, swap = actual(model), error(*xy)
                swaps.append(dict(**info, model=model, reference=ref, baseline=actual(base),
                                  own=own, exchanged=swap, own_minus_exchanged=own-swap))
    results.mkdir()
    c = pd.DataFrame(coverage)
    c.to_csv(results/'coverage.csv', index=False)
    df = pd.DataFrame(rows)
    df.to_csv(results/'movies.csv', index=False)
    total = df.groupby('model').error.agg(['count','mean'])
    total = total.join(df.groupby('model')[['tp','fp','fn']].sum(min_count=1))
    total.to_csv(results/'centres.csv')
    wide = df.pivot(index=['fold','movie'],columns='model',values='error')
    contrasts = []
    for arm in ARMS:
        for base in (arm+'_timing', 'M2_offset', 'M3_shrink'):
            d = wide[arm]-wide[base]
            contrasts.append(dict(model=arm, reference=base, movies=len(d), mean=d.mean(),
                                  better=(d<0).sum(), worse=(d>0).sum(), ties=(d==0).sum(),
                                  **{'fold_'+str(k):v for k,v in d.groupby(level=0).mean().items()}))
    pd.DataFrame(contrasts).to_csv(results/'contrasts.csv', index=False)
    report = dict(movies=len(c), founders=int(c.founders.sum()), resolved=int(c.scored.sum()),
                  splits=int(c.splits.sum()), independent_pairs_verified=0,
                  matched_pairs=len(matches), matched_founders=2*sum(p['matched'] for p in matches),
                  paired_founders_scored=2*sum(p['scored'] for p in matches))
    write(results/'summary.json', report)
    print(report)
    print(total)
    if swaps:
        d = pd.DataFrame(swaps)
        d.to_csv(results/'pairs.csv',index=False)
        d['better'] = (d.own_minus_exchanged<0).astype(int)
        d['worse'] = (d.own_minus_exchanged>0).astype(int)
        group = ['model','reference']
        avg = d.groupby(group)[['baseline','own','exchanged','own_minus_exchanged']].mean()
        count = d.groupby(group).agg(pairs=('fold','size'),better=('better','sum'),worse=('worse','sum'))
        byfold = d.groupby(group+['fold']).own_minus_exchanged.mean().unstack().add_prefix('fold_')
        summary = avg.join(count).join(byfold)
        summary.to_csv(results/'exchange.csv')
        print(summary.to_string())
    else:
        print('No scorable pairs. Exchange unavailable.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['freeze','score'])
    parser.add_argument('root', type=Path)
    parser.add_argument('work', type=Path)
    parser.add_argument('--remote', type=Path)
    args = parser.parse_args()
    split = verify(args.root, Path('audit'))
    if args.action == 'freeze':
        freeze(args.root, args.work, split)
    else:
        score(args.root, args.work, split, args.remote)
