"""Pin and inventory datasets. Coordinates from outside Wang controls never enter a model."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import numpy as np
import pandas as pd

WANG = '03e73e0a9eca20261e37a1126a4d90c309e196a0'
LI = 'f3e2a244d2e5641a32044cb5f3907be404805970'
EMB = '486eb71936ca0f71fb53796d842ff10fb1d39720'
SOURCES = {
    'wang': ('Jianguo-Wang/canalizationENV', WANG, 'Data/Raw_data_Control/spatial',
             [f'ctr_emb{i}_raw_data.txt' for i in range(1, 106)]),
    'li': ('paulvill/cell_lineage', LI, 'data/Galaxy35-Cell-lineage-and-position-WT-compressed',
           [f'WT-EMB{i:02}.txt' for i in range(1, 29)]),
    'emb': ('mtran3357/EmbAlign', EMB, 'notebooks_final/data',
            ['final_registered_all_pts.csv', 'oos_registered_pts.csv'])
}
EMB_BLOBS = {'final_registered_all_pts.csv': 'c960147a1ef6c8de10ae08c4409f967fb506ead1',
             'oos_registered_pts.csv': 'c471045f425daa8cb01f56cea0da8ae3830f8065'}
XYZ = ['X', 'Y', 'Z']
KEY = ['time', 'cell_name']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write(path, value):
    Path(path).write_text(json.dumps(value, sort_keys=True, indent=2, allow_nan=False) + '\n')


def extract(root, clones):
    """Read raw blobs at exact revisions, independent of checkout line endings."""
    for group, (repo, ref, folder, names) in SOURCES.items():
        folder_out = root / group
        folder_out.mkdir(parents=True, exist_ok=True)
        git = ['git', '-C', str(clones / repo.split('/')[1])]
        for name in names:
            dst = folder_out / name
            key = f'{ref}:{folder}/{name}'
            blob = subprocess.check_output(git + ['rev-parse', key], text=True).strip()
            dst.write_bytes(subprocess.check_output(git + ['cat-file', 'blob', blob]))
            Path(str(dst) + '.gitid').write_text(blob + '\n')


def check_blob(path):
    b = path.read_bytes()
    gitid = hashlib.sha1(f'blob {len(b)}\0'.encode() + b).hexdigest()
    expected = Path(str(path) + '.gitid').read_text().strip()
    require(gitid == expected == EMB_BLOBS.get(path.name, expected), f'Bad git blob {path}')
    return gitid


def tracks(path, group='wang'):
    if group == 'emb':
        # Exclude canonical times and supplied alignments even from coordinate hashes.
        fields = ['embryo_id', 'source_file', 'time_idx', 'cell_name', 'x_um', 'y_um', 'z_um', 'valid']
        df = pd.read_csv(path, usecols=fields, keep_default_na=False)
        return df.rename(columns=dict(zip(fields[2:7], KEY + XYZ)))
    fields = KEY + XYZ + (['size'] if group == 'wang' else [])
    return pd.read_csv(path, sep='\t', usecols=fields, keep_default_na=False)


def describe(a):
    d = a[KEY + XYZ].copy()
    numbers = d[['time'] + XYZ].apply(pd.to_numeric, errors='coerce')
    good = np.isfinite(numbers).all(axis=1) & (d.cell_name.astype(str).str.strip() != '')
    numbers = numbers.loc[good]
    d = d.loc[good].copy()
    d[['time'] + XYZ] = numbers
    d = d.sort_values(KEY).reset_index(drop=True)
    frames = np.sort(d.time.unique())
    gaps = d.groupby('cell_name').time.diff().gt(1).sum()
    # Shape fingerprint catches identical named tracks with translation and time-origin changes.
    if len(d):
        d[XYZ] = (d[XYZ] - d[XYZ].iloc[0]).astype(float).round(5) + 0.
        d['time'] -= d.time.min()
    h = hashlib.sha256(pd.util.hash_pandas_object(d, index=False).values.tobytes()).hexdigest()
    return dict(rows=len(a), frames=len(frames), bad_rows=int((~good).sum()),
                duplicate_keys=int(d.duplicated(KEY).sum()), track_gaps=int(gaps),
                missing_frames=int((np.diff(frames) > 1).sum()),
                noninteger_times=int((d.time % 1 != 0).sum()), shape_hash=h)


def audit(root, out):
    files, records = [], []
    signatures = {}
    for group, (repo, ref, folder, names) in SOURCES.items():
        for name in names:
            path = root / group / name
            gitid = check_blob(path)
            a = tracks(path, group)
            files.append(dict(group=group, name=name, blob=gitid, sha256=digest(path),
                              revision=ref, rows=len(a), bytes=path.stat().st_size))
            if group == 'emb':
                subsets = (((key,''),t) for key,t in a.groupby('embryo_id',dropna=False))
            else:
                subsets = [((name.split('_raw')[0].split('.')[0], ''), a)]
            for (embryo, source), table in subsets:
                if group in ('li','wang'):
                    # Detect excerpts with shifted origin/cadence indices and identical named geometry.
                    ordered = table.sort_values(KEY)
                    pos = ordered[XYZ].astype(float)
                    z = pos - pos.groupby(ordered.time).transform('first')
                    z['cell_name'] = ordered.cell_name
                    h = pd.util.hash_pandas_object(z,index=False)
                    g = h.groupby(ordered.time)
                    signatures[embryo] = set(g.sum()[g.size()>=16])
                records.append(dict(group=group, name=name, embryo=embryo,
                                    source_labels=table.source_file.nunique() if group=='emb' else 1,
                                    flagged=int((table.valid.astype(str)!='1').sum()) if group=='emb' else 0,
                                    movie_label=Path(str(source).replace('\\','/')).name,
                                    session='unknown', role='development' if group=='wang' else 'audit_only',
                                    **describe(table)))
    f, r = pd.DataFrame(files), pd.DataFrame(records)
    out.mkdir(parents=True, exist_ok=True)
    overlaps = []
    for a, x in signatures.items():
        for b, y in signatures.items():
            if a < b and x.intersection(y):
                overlaps.append([a,b,len(x.intersection(y))])
    pd.DataFrame(overlaps, columns=['a','b','shared_geometries']).to_csv(out/'overlap.csv',index=False)
    require(not any(a.startswith('ctr') and b.startswith('ctr') and n>=2 for a,b,n in overlaps),
            'Repeated control geometry, review grouping')
    f.to_csv(out/'files.csv',index=False)
    r['same_tracks'] = r.duplicated('shape_hash', keep=False)
    r.to_csv(out/'inventory.csv',index=False)
    print(r.groupby('group')[['rows','frames','bad_rows','duplicate_keys','track_gaps',
                              'missing_frames','noninteger_times','same_tracks']].sum().to_string())
    d = r[r.group=='wang']
    require(len(d)==105 and not d.same_tracks.any(), 'Incomplete or duplicate development movies')
    require(not d[['bad_rows','duplicate_keys','noninteger_times']].values.any(), 'Invalid control keys')
    # Deterministic, whole-movie development split. Session independence is unknown.
    order = sorted(d.embryo, key=lambda x: hashlib.sha256(('R004B|'+x).encode()).hexdigest())
    write(out/'split.json', dict(fit=order[:84], evaluation=order[84:], independent=False))


def verify(root, out):
    f = pd.read_csv(out/'files.csv')
    sub = f[f.group=='wang']
    require(list(sub.name)==SOURCES['wang'][3], 'Control roster changed')
    for row in sub.itertuples():
        path = root/'wang'/row.name
        require(check_blob(path)==row.blob and digest(path)==row.sha256, 'Changed source '+row.name)
    split = json.loads((out/'split.json').read_text())
    ids = [n.split('_raw')[0] for n in sub.name]
    order = sorted(ids, key=lambda x: hashlib.sha256(('R004B|'+x).encode()).hexdigest())
    require(split==dict(fit=order[:84], evaluation=order[84:], independent=False), 'Split changed')
    return split


if __name__=='__main__':
    p = argparse.ArgumentParser()
    p.add_argument('root', type=Path)
    p.add_argument('--clones', type=Path)
    p.add_argument('--out', type=Path, default=Path('audit'))
    args = p.parse_args()
    if args.clones:
        extract(args.root, args.clones)
    audit(args.root, args.out)
