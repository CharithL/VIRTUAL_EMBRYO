"""R005A. Read only phase-allowed inputs. No research-repository code is executed."""
from dataclasses import dataclass
from collections import Counter
from pathlib import Path
import csv
import hashlib
import io
import json
import shutil
import tempfile
import time
import urllib.error
import urllib.request
import numpy as np

HERE = Path(__file__).resolve().parent
PIN = json.loads((HERE / 'inputs.json').read_text())
TIMES = {1:0, 2:5, 3:8, 4:16, 5:23, 6:27, 7:50, 8:50}
EARLY = (1, 2, 3, 4)
LATE = (5, 6, 7, 8)
KINDS = ('sensory', 'inter', 'motor', 'modulatory')


def require(value, message):
    if not value:
        raise ValueError(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cells():
    with (HERE / 'cells.csv').open(encoding='utf8', newline='') as f:
        roster = {r['cell']:(r['group'], r['type']) for r in csv.DictReader(f)}
    require(len(roster)==180 and all(v in KINDS for k,v in roster.values()), 'Check cells.csv')
    return roster


def paths(stage):
    result = dict(skeletons=f'data/skeletons/Dataset{stage}_skeletons.json',
                  synapses=f'data/synapses/Dataset{stage}_synapses.json')
    if stage in EARLY:
        result['areas'] = f'data/physical_contact/Dataset{stage}_adjacency.csv'
    return result


def verified(p, key):
    spec = PIN['files'][key]
    b = p.read_bytes()
    blob = hashlib.sha1(b'blob ' + str(len(b)).encode() + b'\0' + b).hexdigest()
    require(len(b)==spec['bytes'] and blob==spec['git_blob'],
            f'Input differs from pinned Git blob: {p}. Restore original bytes, including line endings.')
    return b


def read_input(key, cache, source):
    if source is not None:
        src = source / key
        require(src.is_file(), f'Offline source missing {src}. Point --source at the nature2021 root.')
        return verified(src,key)
    p = cache / key
    if not p.exists():
        p.parent.mkdir(parents=True,exist_ok=True)
        url = 'https://raw.githubusercontent.com/{}/{}/{}'.format(PIN['repository'],PIN['revision'],key)
        print('Fetching',key,flush=True)
        for attempt in range(3):
            try:
                with tempfile.TemporaryDirectory(dir=p.parent) as temp:
                    tmp = Path(temp)/'download'
                    with urllib.request.urlopen(url,timeout=120) as r, tmp.open('wb') as f:
                        shutil.copyfileobj(r,f)
                    verified(tmp,key)
                    tmp.replace(p)
                break
            except (urllib.error.URLError,TimeoutError,OSError) as e:
                if attempt==2:
                    raise RuntimeError(f'Failed to fetch {key}. See README offline instructions.') from e
                time.sleep(2**attempt)
    return verified(p,key)


@dataclass
class Shape:
    center: np.ndarray
    length: float
    nucleus: object
    cut: bool


@dataclass
class Snapshot:
    stage: int
    shapes: dict
    area: dict
    contacts: set
    counts: Counter
    audit: dict


@dataclass
class Endpoint:
    stage: int
    available: set
    counts: Counter
    audit: dict


def shape(s):
    """Midpoint quadrature of the first spatial moment of the traced cable."""
    if s.get('length',0)<=0 or not s.get('arbor') or not s.get('coords'):
        return None
    c = s['coords']
    edges = [(c[str(i)],c[str(j)]) for i,j in s['arbor'].items()
             if j is not None and str(i) in c and str(j) in c]
    if not edges or len(edges)!=len(s['arbor']):
        return None
    a = np.asarray(edges,dtype=float)
    require(a.shape[1:]==(2,3) and np.isfinite(a).all(),'Invalid skeleton coordinates')
    length = np.linalg.norm(a[:,0]-a[:,1],axis=1)
    if length.sum()<=0:
        return None
    center = np.average(a.mean(axis=1),axis=0,weights=length)
    nucleus = None
    marked = s.get('nuclei',[])
    if len(marked)==1 and str(marked[0][0]) in c:
        nucleus = np.asarray(c[str(marked[0][0])],dtype=float)
        require(nucleus.shape==(3,) and np.isfinite(nucleus).all(),'Invalid nucleus')
    require(np.isfinite(s['length']),'Nonfinite cable length')
    return Shape(center,float(s['length']),nucleus,bool(s.get('open_ends')))


def contact_matrix(raw):
    reader = csv.reader(io.StringIO(raw.decode('utf-8-sig')))
    header = next(reader)[1:]
    require(header and len(header)==len(set(header)), 'Duplicate contact columns')
    rows = list(reader)
    require(len(rows)==len(header) and set(r[0] for r in rows)==set(header),'Contact roster mismatch')
    by_name = {r[0]:r[1:] for r in rows}
    x = np.asarray([by_name[n] for n in header],float)
    require(x.shape==(len(header),len(header)) and np.isfinite(x).all()
            and (x>=0).all() and np.allclose(x,x.T,atol=1e-7,rtol=1e-10),
            'Expected a symmetric nonnegative contact matrix')
    return {(a,b):float(x[i,j]) for i,a in enumerate(header)
            for j,b in enumerate(header) if a!=b and x[i,j]>0},set(header)


def sites(records,roster):
    counts = Counter()
    for r in records:
        pre = r['pre']
        require(isinstance(r['post'],list),'Invalid postsynaptic list')
        if pre in roster:
            # Count at most once per partner per chemical site, including polyads.
            for post in set(r['post']):
                if post!=pre and post in roster:
                    counts[pre,post] += 1
    return counts


def snapshot(stage,roster,read):
    require(stage in EARLY,'Forecasting may read only D1–D4')
    names = paths(stage)
    skeletons = json.loads(read(names['skeletons']))
    shapes = {name:obj for name in roster if name in skeletons and
              (obj:=shape(skeletons[name])) is not None}
    area,contacts = contact_matrix(read(names['areas']))
    counts = sites(json.loads(read(names['synapses'])),roster)
    usable = sorted(contacts & shapes.keys())
    audit = dict(stage=stage,hours=TIMES[stage],usable=len(usable),
                 nucleus_marked=sum(shapes[n].nucleus is not None for n in usable),
                 open_ends=sum(shapes[n].cut for n in usable),
                 missing_shape=len(roster)-len(shapes),missing_contact_row=len(set(roster)-contacts),
                 directed_synaptic_pairs=len(counts))
    return Snapshot(stage,shapes,area,contacts,counts,audit)


def endpoint(stage,roster,read):
    """Only scoring calls this. Future coordinates, lengths and graph features never enter a model."""
    require(stage in LATE,'Invalid outcome stage')
    names = paths(stage)
    sk = json.loads(read(names['skeletons']))
    available = {n for n in roster if n in sk and sk[n].get('length',0)>0
                 and sk[n].get('coords') and sk[n].get('arbor')}
    counts = sites(json.loads(read(names['synapses'])),roster)
    return Endpoint(stage,available,counts,dict(stage=stage,hours=TIMES[stage],
                    traceable=len(available),directed_synaptic_pairs=len(counts)))


def reader(work,source,stages):
    allowed = {p for d in stages for p in paths(d).values()}
    def read(key):
        require(key in allowed,'Phase boundary violated: '+key)
        return read_input(key,work/'cache',source)
    return read
