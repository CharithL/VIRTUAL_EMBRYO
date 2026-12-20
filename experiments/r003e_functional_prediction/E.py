"""CHARITH R003E. Run prediction and scoring as separate, remotely verified steps."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
from urllib.request import urlopen

import numpy as np
import openpyxl

ROOT = Path(__file__).resolve().parent
CACHE = Path(os.environ.get('R003E_CACHE', ROOT.parents[1] / 'workE'))
SOURCE = CACHE / 'mouse.xlsx'
LOCK = ROOT / 'lock'
OUT = ROOT / 'results'
URL = ('https://pmc-oa-opendata.s3.amazonaws.com/PMC12217950.1/'
       '41467_2025_60825_MOESM4_ESM.xlsx')
CODE = ['E.py', 'test_E.py', 'README.md', 'sources.csv', 'requirements.txt']
AGE, ANAT, FUNC = range(3)
TARGETS = {ANAT: 'spines_per_um', FUNC: 'ISI_Hz'}
FEATURES = {'F1': [AGE], 'F2': [ANAT], 'F3': [FUNC], 'F4': [ANAT, AGE],
            'F3_age': [FUNC, AGE], 'F5': [ANAT, AGE, FUNC]}
MODELS = ['F0', *FEATURES]
TIMES = ['D1', 'D5', 'D10']
SEED = 30305
MIN_MICE = 6
PRIMARY = {ANAT: 'F4', FUNC: 'F3_age'}


def must(test, reason):
    if not test:
        raise ValueError(reason)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_csv(path, items):
    with path.open('w', newline='') as f:
        table = csv.DictWriter(f, fieldnames=items[0].keys())
        table.writeheader()
        table.writerows(items)


def source():
    if not SOURCE.exists():
        CACHE.mkdir(exist_ok=True, parents=True)
        with urlopen(URL, timeout=100) as r:
            b = r.read()
        must(b.startswith(b'PK'), 'Missing Excel download')
        SOURCE.write_bytes(b)
    return sha(SOURCE)


def number(value):
    """Never interpret a missing record as zero."""
    if value is None:
        return np.nan
    if isinstance(value, str):
        value = value.strip().strip("'")
        if value.lower() in ('', 'n/a', 'nan', 'na', '-', '#n/a', 'null', '[]'):
            return np.nan
    v = float(value)
    must(np.isnan(v) or (np.isfinite(v) and v >= 0), 'Bad sign or magnitude')
    return v


def panel(ws, header):
    rows = list(ws.iter_rows(min_row=header, max_col=4, values_only=True))
    must([str(x).strip() for x in rows[0][1:]] == TIMES, 'Visit labels changed')
    result = {}
    for key, *vals in rows[1:]:
        if key is None:
            continue
        cell = str(key).strip().strip("'")
        must(re.fullmatch(r'BM\d+-Cell\d+', cell), 'Unexpected ID in ' + ws.title)
        must(cell not in result, 'Duplicated neuron ID')
        result[cell] = [number(x) for x in vals]
    return result


def records():
    book = openpyxl.load_workbook(SOURCE, read_only=True, data_only=True)
    try:
        a = panel(book['Fig S3A-C'], 3)
        f = panel(book['Fig S11B-D'], 2)
    finally:
        book.close()
    audit, rows = [], []
    seen = set()
    for cell in sorted(set(a) | set(f)):
        mouse = cell.split('-')[0]
        av, fv = (d.get(cell, [np.nan] * 3) for d in (a, f))
        missing = [tag + '_' + t for tag, seq in [('A', av), ('F', fv)]
                   for t, x in zip(TIMES, seq) if not np.isfinite(x)]
        count = 0
        for k in (0, 1):
            if np.isfinite([av[k], av[k+1], fv[k], fv[k+1]]).all():
                rows.append((mouse, cell, k, av[k], fv[k], av[k+1], fv[k+1]))
                count += 1
        if count:
            signature = tuple(str(x) for x in av + fv)
            must(signature not in seen, 'Duplicate paired trajectory requires review')
            seen.add(signature)
        audit.append(dict(mouse=mouse, cell=cell, in_A=int(cell in a),
                          in_F=int(cell in f), missing='|'.join(missing), pairs=count))
    must(len(set(r[0] for r in rows)) >= MIN_MICE, 'Insufficient matched mice')
    return rows, audit


def weights(groups):
    _, idx, counts = np.unique(groups, return_inverse=True, return_counts=True)
    return 1 / counts[idx]


def ridge(x_train, y_train, x_test, mouse_train):
    # Weight each training mouse equally. Do not penalize the intercept.
    w = weights(mouse_train)
    xbar = np.average(x_train, axis=0, weights=w)
    ybar = np.average(y_train, weights=w)
    sd = np.sqrt(np.average((x_train - xbar)**2, weights=w, axis=0))
    scale = np.where(sd > 1e-12, sd, 1.)
    z = (x_train - xbar) / scale
    b = np.linalg.solve((z.T * w) @ z + np.eye(z.shape[1]),
                        (z.T * w) @ (y_train - ybar))
    return np.maximum(0, ybar + ((x_test - xbar) / scale) @ b)


def arrays(rows):
    mouse = np.array([r[0] for r in rows])
    x = np.array([r[2:5] for r in rows], float)
    y = np.array([r[5:] for r in rows], float)
    return mouse, x, y


def predict_target(mouse, x, y, target):
    p = {'F0': x[:, target].copy(), **{m: np.full(len(y), np.nan) for m in FEATURES}}
    for test_mouse in np.unique(mouse):
        test = mouse == test_mouse
        train = ~test
        for model, cols in FEATURES.items():
            p[model][test] = ridge(x[train][:, cols], y[train],
                                   x[test][:, cols], mouse[train])
    must(all(np.isfinite(col).all() for col in p.values()), 'Incomplete predictions')
    return p


def key(row, target):
    return dict(mouse=row[0], cell=row[1], start=TIMES[row[2]],
                end=TIMES[row[2]+1], target=TARGETS[target])


def predict(commit):
    must(re.fullmatch('[0-9a-f]{40}', commit), 'Full verified GitHub code SHA needed')
    must(not LOCK.exists(), 'Existing lock is immutable. Use a fresh checkout to rerun')
    source_hash = source()
    rows, audit = records()
    mouse, x, y = arrays(rows)
    forecasts = []
    for target in TARGETS:
        p = predict_target(mouse, x, y[:, target-1], target)
        for i, r in enumerate(rows):
            forecasts.append({**key(r, target), **{m: float(p[m][i]) for m in MODELS}})
    LOCK.mkdir()
    write_csv(LOCK / 'eligibility.csv', audit)
    write_csv(LOCK / 'predictions.csv', forecasts)
    manifest = dict(code_commit=commit, source_url=URL, source_sha256=source_hash,
                    code={f: sha(ROOT / f) for f in CODE},
                    mice=len(set(mouse)), cells=len(set(r[1] for r in rows)),
                    transitions=len(rows), seed=SEED,
                    files={p.name: sha(p) for p in sorted(LOCK.glob('*.csv'))})
    (LOCK / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print('Locked', manifest['mice'], 'mice,', manifest['cells'], 'cells,',
          len(rows), 'transitions. STOP for remote verification.')


def verify(digest):
    path = LOCK / 'manifest.json'
    must(sha(path) == digest, 'Remote manifest digest mismatch')
    info = json.loads(path.read_text())
    must(info['code'] == {f: sha(ROOT / f) for f in CODE}, 'Code/protocol changed')
    for f, digest in info['files'].items():
        must(sha(LOCK / f) == digest, 'Lock changed')
    must(source() == info['source_sha256'], 'Source changed')


def metrics(error, mouse):
    groups = np.unique(mouse)
    per = np.array([[np.mean(abs(error[mouse == g])), np.mean(error[mouse == g]**2),
                     np.mean(error[mouse == g])] for g in groups])
    mae, mse, bias = per.mean(axis=0)
    return np.array([mae, np.sqrt(mse), bias]), per


def pct(v, base):
    return 100 * (1 - v/base) if base > 0 else ''


def analyze(rows, preds):
    mouse, x, y = arrays(rows)
    estimates, deltas, linked = [], [], []
    for target in TARGETS:
        pred = [r for r in preds if r['target'] == TARGETS[target]]
        must(len(pred) == len(rows), 'Missing predictions')
        for i, r in enumerate(rows):
            must(all(pred[i][k] == v for k, v in key(r, target).items()), 'Key mismatch')
            linked.append({**pred[i], 'observed': y[i, target-1], 'prior': x[i, target]})
        for window, keep in [('pooled', x[:, AGE] >= 0), ('D1_D5', x[:, AGE] == 0),
                             ('D5_D10', x[:, AGE] == 1)]:
            if not keep.any():
                continue
            groups = mouse[keep]
            n = len(set(groups))
            summary = dict(target=TARGETS[target], window=window, mice=n, pairs=len(groups))
            by_model = {}
            for m in MODELS:
                err = np.array([float(r[m]) for r in pred]) - y[:, target-1]
                by_model[m] = metrics(err[keep], groups)
            idx = np.random.default_rng(SEED).integers(n, size=(10000, n))
            for m, (v, p) in by_model.items():
                estimates.append({**summary, 'model': m, 'MAE': v[0], 'RMSE': v[1],
                                  'bias': v[2], 'MAE_gain_pct_F0': pct(v[0], by_model['F0'][0][0]),
                                  'RMSE_gain_pct_F0': pct(v[1], by_model['F0'][0][1])})
                for b in MODELS:
                    if b == m or (m != 'F5' and b not in ['F0', 'F1', 'F2', 'F3']):
                        continue
                    u, q = by_model[b]
                    primary = window == 'pooled' and m == 'F5' and b == PRIMARY[target]
                    d = p[:, 0] - q[:, 0]
                    bounds = np.quantile(d[idx].mean(1), [.025, .975, .0125, .9875])
                    decision = 'descriptive'
                    if primary:
                        decision = ('supported' if bounds[3] < 0 else
                                    'unsupported' if bounds[2] > 0 else 'inconclusive')
                    deltas.append({**summary, 'model': m, 'baseline': b, 'MAE_diff': v[0]-u[0],
                                   'MAE_gain_pct': pct(v[0], u[0]), 'RMSE_diff': v[1]-u[1],
                                   'RMSE_gain_pct': pct(v[1], u[1]), 'bias_diff': v[2]-u[2],
                                   'lo95': bounds[0], 'hi95': bounds[1],
                                   'lo97_5': bounds[2] if primary else '',
                                   'hi97_5': bounds[3] if primary else '',
                                   'mice_lower_MAE': int(sum(d < 0)), 'decision': decision})
    return estimates, deltas, linked


def plot(linked):
    import matplotlib
    matplotlib.use('Agg')
    from matplotlib import pyplot as plt
    cells = sorted(set(r['cell'] for r in linked))
    for target in TARGETS.values():
        fig, axes = plt.subplots((len(cells)+3)//4, 4, figsize=(12, 2.3*((len(cells)+3)//4)),
                                 sharey=True, squeeze=False)
        for i, ax in enumerate(axes.flat):
            if i >= len(cells):
                ax.axis('off')
                continue
            subset = [r for r in linked if r['cell'] == cells[i] and r['target'] == target]
            base = 'F4' if target == TARGETS[ANAT] else 'F3_age'
            observed = {r['start']: r['prior'] for r in subset}
            observed.update({r['end']: r['observed'] for r in subset})
            ax.plot(range(3), [observed.get(t, np.nan) for t in TIMES], 'o-',
                    color='#17283F', label='Observed')
            for m, style, color in [(base, 's', '#BC5D24'), ('F5', '^', '#007F78')]:
                ax.plot([TIMES.index(r['end']) for r in subset], [float(r[m]) for r in subset],
                        style, color=color, label=m)
            ax.set_xticks(range(3), TIMES)
            ax.set_title(cells[i], fontsize=10)
            ax.grid(alpha=.18)
        fig.suptitle('Mouse V1  |  ' + target.replace('_', ' ') + '  |  One visit ahead')
        fig.legend(*axes[0,0].get_legend_handles_labels(), loc='lower center', ncol=3)
        fig.tight_layout(rect=(0,.05,1,.96))
        fig.savefig(OUT / (target + '.png'), dpi=170)
        plt.close(fig)


def score(digest):
    verify(digest)
    rows, _ = records()
    with (LOCK / 'predictions.csv').open() as data:
        preds = list(csv.DictReader(data))
    estimates, deltas, linked = analyze(rows, preds)
    OUT.mkdir(exist_ok=True)
    write_csv(OUT / 'metrics.csv', estimates)
    write_csv(OUT / 'contrasts.csv', deltas)
    write_csv(OUT / 'neurons.csv', linked)
    plot(linked)
    for r in deltas:
        if r['decision'] != 'descriptive':
            print(r)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('predict', 'score'))
    parser.add_argument('verified_hash', help='code commit (predict) or remote manifest SHA256 (score)')
    args = parser.parse_args()
    (predict if args.command == 'predict' else score)(args.verified_hash)
