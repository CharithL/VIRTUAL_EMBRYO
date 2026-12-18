"""One withheld human stage, with source ablations and shuffled gene controls."""
import argparse
import hashlib
import json
from pathlib import Path
import platform

import numpy as np
from inputs import HERE, checked_files, train_inputs

SEED = 20261218
DRAWS = 500
T = 2/7
MIX = 0.2
LAMBDA = 0.1
ARMS = ['M','MO','MG','MOG']


def standardize(x):
    return (x - x.mean(axis=0)) / x.std(axis=0)


def ridge_loo(x, y):
    """Leave each gene out of the regression predicting its endpoint value.

    Exact ridge leave-one-out formula with fixed design and penalty. Only
    auxiliary features are scaled. The intercept has zero penalty.
    """
    n, p = x.shape
    a = np.column_stack((np.ones(n), x))
    gram = a.T @ a + np.diag([0.] + [n*LAMBDA]*p)
    z = np.linalg.solve(gram, a.T).T
    leverage = np.sum(z*a, axis=1)
    return (z @ (a.T @ y) - leverage*y) / (1 - leverage)


def predict(train, blocks, t=T, mix=MIX):
    y = (1-t)*train[:, 0] + t*train[:, 1:].mean(axis=1)
    plain = (y.sum()-y)/(len(y)-1)
    out = {'H':y, 'H_mean':(1-mix)*y+mix*plain}
    for arm in ARMS:
        x = np.column_stack([blocks[k] for k in arm])
        out['H'+arm] = (1-mix)*y + mix*ridge_loo(x, y)
    return out


def score(y, pred):
    e = pred - y
    return {'mae': float(np.abs(e).mean()), 'rmse': float(np.sqrt(np.mean(e*e))),
            'pearson': float(np.corrcoef(y,pred)[0,1])}


def contrast(metrics):
    a = metrics['HM']['mae']
    b = metrics['HMOG']['mae']
    return {'mae_reduction': a-b, 'relative_reduction_pct': 100*(a-b)/a}


def freeze(train, blocks):
    x = {k:standardize(b) for k,b in blocks.items()}
    pred = predict(train, x)
    checks = {f't={t:.4f},mix={m:.2f}': predict(train,x,t,m)
              for t,m in ((0.25,MIX), (1/3,MIX), (0.5,MIX), (T,0.1), (T,0.4))}
    for i in range(1,4):
        checks[f'omit_late_{i}'] = predict(np.delete(train,i,axis=1),x)
    rng = np.random.default_rng(SEED)
    shuffles = []
    for _ in range(DRAWS):
        # Keep the mouse and human data fixed. Keep O and G paired to each
        # other while breaking their alignment to the human gene identities.
        order = rng.permutation(len(train))
        features = np.column_stack([x['M'],x['O'][order],x['G'][order]])
        shuffles.append((1-MIX)*pred['H'] + MIX*ridge_loo(features,pred['H']))
    return pred, checks, np.array(shuffles)


def run(paths):
    genes, train, blocks, group_sizes, held_out = train_inputs(paths)
    pred, checks, null = freeze(train, blocks)
    # Fingerprint the ordered predictions before scoring. Never export sample counts.
    fingerprint = hashlib.sha256()
    for name, vals in pred.items():
        fingerprint.update((name + '\n').encode())
        for gene, val in zip(genes, vals):
            fingerprint.update(f'{gene}\t{val:.8f}\n'.encode())
    y = held_out()
    stats = {name:score(y,v) for name,v in pred.items()}
    sensitivities = {key:contrast({name:score(y,v) for name,v in test.items()})
                     for key,test in checks.items()}
    null_mae = np.abs(null - y).mean(axis=1)
    gains = stats['HM']['mae'] - null_mae
    paired = np.abs(y-pred['HM']) - np.abs(y-pred['HMOG'])
    return {
        'python':platform.python_version(), 'numpy':np.__version__,
        'target':'CS13_emb2', 'independent_target_embryos':1,
        'gene_count':len(genes), 'aggregate_group_sizes':group_sizes,
        'prediction_digest_8dp':fingerprint.hexdigest(),
        'metrics':stats, 'primary':contrast(stats), 'genes_lower_error':int((paired>0).sum()),
        'genes_higher_error':int((paired<0).sum()),
        'shuffled_added_sources': {
            'draws': DRAWS, 'seed': SEED, 'median_reduction':float(np.median(gains)),
            'reduction_q025_q975':np.quantile(gains,[0.025,0.975]).tolist(),
            'as_good_or_better':int((null_mae <= stats['HMOG']['mae']).sum())
        },
        'sensitivities':sensitivities
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, default=HERE/'inputs')
    parser.add_argument('--fetch',action='store_true',help='Download missing public files at pinned revisions')
    parser.add_argument('--out', type=Path, help='Write aggregate results to JSON')
    args = parser.parse_args()
    report = json.dumps(run(checked_files(args.data,args.fetch)), indent=2, allow_nan=False)
    if args.out:
        args.out.write_text(report + '\n', encoding='utf8')
    print(report)
