"""Pinned public datasets. Only the four specific matrices below are supported."""
from collections import Counter
import csv
import gzip
import hashlib
import struct
from pathlib import Path
from urllib.request import urlopen

import numpy as np

HERE = Path(__file__).resolve().parent
SHENDURE = ('shendurelab/Human-RA-Gastruloid', '38a5023c2f172f06a184b6a847a5ae057c964fb3')
GORDON = ('dhglab/human_cortical_organoid_maturation', '7fa6969a473e123781bff44d0b182c75e396e36e')
P = 'Staging/pseudobulk_matrices/'
FILES = {
    'H': (SHENDURE, P+'human_embryo_cs12-16.RDS', 'f361e26a33e9f5b5b87046f2f41122734b253f37436e5e5f8535f296c42d7739'),
    'M': (SHENDURE, P+'MOCA_mtx_noExE_liftover.RDS', '0a403d001c8f14b6159ad644942ff29ae52b0e5b0907f7842d01f3fab9c81b57'),
    'G': (SHENDURE, P+'human_gastruloids_matrix.RDS', 'b13036850da8f0c4e425173bd3d0616f7c822db0ea7c096dcf4b9f07f8d2299f'),
    'O': (GORDON, 'data/raw_data.rdata', 'fc666dc472058d4ca54bc05ae117071f83ec42d1b524f0aa57cea806a7a774c8'),
    'map': (SHENDURE, 'Staging/mart_export_human_mouse.txt','8b4fc26b4ce604b826a21ae8ebef4c0d0affa3bf89db8345f69c90943f687076'),
}


def checked_files(folder, fetch=False):
    paths = {}
    for code, ((repo, rev), loc, digest) in FILES.items():
        path = folder / Path(loc).name
        new = not path.exists()
        if new and fetch:
            with urlopen(f'https://raw.githubusercontent.com/{repo}/{rev}/{loc}', timeout=90) as stream:
                content = stream.read()
        else:
            content = path.read_bytes()
        if hashlib.sha256(content).hexdigest() != digest:
            raise ValueError(f'Unexpected file content for {path}')
        if new:
            folder.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        paths[code] = path
    return paths


def strings(buf, pos):
    kind, count = struct.unpack_from('>II', buf, pos)
    if kind != 16:
        raise ValueError('Expected an R string vector')
    result = []
    pos += 8
    for _ in range(count):
        flags, size = struct.unpack_from('>Ii', buf, pos)
        if flags & 255 != 9 or size < 0:
            raise ValueError('Unexpected name in pinned data')
        pos += 8
        result.append(buf[pos:pos+size].decode())
        pos += size
    return result, pos


def cortical_days(buf, names):
    # datMeta in the pinned R workspace. Skip two factors, preserving the original day.
    p = buf.index(b'datMeta') + len('datMeta')
    if struct.unpack_from('>II', buf, p) != (787, 16):
        raise ValueError('Unexpected datMeta')
    ids, p = strings(buf, p + 8)
    for _ in range(2):
        _, p = strings(buf, p)
    for _ in range(2):
        kind, n = struct.unpack_from('>II', buf, p)
        if (kind, n) != (781, len(ids)):
            raise ValueError('Unexpected factor')
        p = buf.index(b'factor', p + 8 + 4*n) + 10
    if struct.unpack_from('>II', buf, p) != (14, len(ids)):
        raise ValueError('Expected differentiation day')
    values = np.frombuffer(buf, dtype='>f8', offset=p+8, count=len(ids))
    lookup = dict(zip(ids, values))
    if len(lookup) != len(names) or set(lookup) != set(names):
        raise ValueError('Cortical metadata and sample IDs disagree')
    return np.array([lookup[k] for k in names])


def matrix(path, code):
    # Read only the named, dense numeric matrix in each hash-checked R XDR file.
    # No R code or objects are evaluated. R matrices are stored column first.
    with gzip.open(path, 'rb') as f:
        b = f.read()
    if code == 'O':
        p = b.index(b'datExpr') + len('datExpr')
    elif code in ('M', 'H'):
        p = b.index(b'\x00\x00\x00\x01x') + 5
    else:
        p = 23
    kind, n = struct.unpack_from('>II', b, p)
    if (kind & 255) != 14:
        raise ValueError('Expected a double vector')
    end = p + 8 + 8*n
    attr = b.index(b'Dimnames' if code in ('M','H') else b'dimnames', end)
    if struct.unpack_from('>II', b, attr+8) != (19, 2):
        raise ValueError('Invalid dimnames')
    genes, q = strings(b, attr+16)
    names, _ = strings(b, q)
    shape = (len(genes),len(names))
    if shape != {'H':(1361,5), 'M':(20938,38), 'O':(57955,64), 'G':(21047,7)}[code]:
        raise ValueError(f'Unexpected {code} dimensions {shape}')
    if n != shape[0]*shape[1] or struct.unpack_from('>II', b, attr-24) != shape:
        raise ValueError('Invalid dimensions')
    values = np.frombuffer(b, dtype='>f8', offset=p+8, count=n).reshape(shape, order='F')
    if len(set(names)) != len(names) or len(set(genes)) != len(genes):
        raise ValueError('Duplicate names in ' + code)
    return genes, names, values, cortical_days(b, names) if code == 'O' else None


def panel(tables, mapping):
    with mapping.open(encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    keys = ('Human_ID', 'Mouse_ID', 'Human_name')
    freq = {k: Counter(r[k] for r in rows) for k in keys}
    indices = {k: {v:i for i,v in enumerate(t[0])} for k,t in tables.items()}
    pairs = []
    for r in rows:
        if not all(r[k] and freq[k][r[k]] == 1 for k in keys):
            continue
        h, m, g = (r[k] for k in keys)
        ids = dict(H=h, O=h, M=m+'-'+h, G=g)
        if all(v in indices[k] for k,v in ids.items()):
            pairs.append((h, g, {k:indices[k][v] for k,v in ids.items()}))
    pairs.sort()
    if len(pairs) < 100:
        raise ValueError('Insufficient unambiguous matched genes')
    return [p[0] for p in pairs], {k:[p[2][k] for p in pairs] for k in tables}


def transform(x):
    a = np.asarray(x, dtype=np.float64)
    totals = a.sum(axis=0)
    if not np.isfinite(a).all() or (a < 0).any() or (totals <= 0).any():
        raise ValueError('Invalid counts')
    return np.log2(1 + 1e6*a/totals)


def train_inputs(paths):
    tables = {k:matrix(paths[k], k) for k in 'HMOG'}
    genes, idx = panel(tables, paths['map'])
    _, hn, h, _ = tables['H']
    if hn != ['CS12_emb1', 'CS13_emb2', 'CS15-16_emb3', 'CS15-16_emb4', 'CS15-16_emb5']:
        raise ValueError('Unexpected human split')
    # No column-wise or row-wise fit uses the target. Only its gene IDs enter panel matching.
    train = transform(h[np.ix_(idx['H'], [0,2,3,4])])
    def held_out():
        return transform(h[idx['H'], 1])
    _, mn, m, _ = tables['M']
    _, gn, g, _ = tables['G']
    _, _, o, days = tables['O']
    groups = {
        'M': [[j for j,s in enumerate(mn) if s.startswith(tag)] for tag in ('E8.5_', 'E9.5_', 'E10.5_')],
        'O': [np.where(mask)[0].tolist() for mask in (days==25, (days>25)&(days<=55), (days>55)&(days<=80))],
        'G': [[gn.index('hG_'+s+'_rna')] for s in ['0h','24h','48h','72h','96h','RA_96h','RA_120h']]
    }
    blocks = {}
    for k, data in [('M',m),('G',g),('O',o)]:
        if not all(groups[k]):
            raise ValueError('Empty input group')
        blocks[k] = np.column_stack([transform(data[np.ix_(idx[k], cols)]).mean(axis=1)
                                     for cols in groups[k]])
    return genes, train, blocks, {k:list(map(len,v)) for k,v in groups.items()}, held_out
