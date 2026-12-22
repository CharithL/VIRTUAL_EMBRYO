"""Pinned data for R005B. No downloaded program is executed."""
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
from collections import Counter
from dataclasses import dataclass

for env in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS','OMP_NUM_THREADS',
            'NUMEXPR_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[env] = '1'

HERE = Path(__file__).resolve().parent
OLD = HERE.parent/'r005a_wiring'
sys.path.insert(0,str(OLD))
from anatomy import cells, shape, contact_matrix, sites, TIMES, require, sha
import numpy as np

PINS = json.loads((HERE/'sources.json').read_bytes())
ATLAS = next(k for k,v in PINS['files'].items() if v['source']=='expression')
GENES = ('syg-1','syg-2','nrx-1','nlg-1')
WORMS = {'N2U':180, 'JSH':178}
PHASES = {'check':{'early','expression'},'predict':{'early','expression','training'},'score':{'white'}}


def phase_of(key):
    source = PINS['files'][key]['source']
    if source!='witvliet':
        return source
    return 'training' if ('Dataset7_' in key or 'Dataset8_' in key) else 'early'


def verify(p,key):
    s = PINS['files'][key]
    b = p.read_bytes()
    h = hashlib.sha1(b'blob '+str(len(b)).encode()+b'\x00'+b).hexdigest()
    require(len(b)==s['bytes'] and h==s['git_blob'],'Wrong pinned bytes for '+key)
    return b


def reader(work,source,phase):
    def read(key):
        require(key in PINS['files'] and phase_of(key) in PHASES[phase],
                'Forbidden input in '+phase+' phase: '+key)
        p = (work/'cache' if source is None else source)/key
        if source is not None or p.exists():
            return verify(p,key)
        repo,rev = PINS['pins'][PINS['files'][key]['source']]
        url = 'https://raw.githubusercontent.com/'+repo+'/'+rev+'/'+key
        p.parent.mkdir(parents=True,exist_ok=True)
        print('Fetching',key,flush=True)
        for attempt in range(3):
            try:
                with tempfile.TemporaryDirectory(dir=p.parent) as td:
                    tmp = Path(td)/'part'
                    with urllib.request.urlopen(url,timeout=150) as stream, tmp.open('wb') as f:
                        shutil.copyfileobj(stream,f)
                    data = verify(tmp,key)
                    tmp.replace(p)
                    return data
            except OSError:
                if attempt==2:
                    raise
                time.sleep(2**attempt)
    return read


@dataclass
class Trace:
    center: np.ndarray
    length: float
    cut: bool
    branches: int
    points: np.ndarray
    weights: np.ndarray


@dataclass
class Age:
    stage: int
    traces: dict
    area: dict
    counts: Counter


def trace(s,d):
    x = shape(s)
    if x is None:
        return None
    factor = 1.1 if d==6 else 1.
    c = s['coords']
    edges = np.asarray([[c[str(i)],c[str(j)]] for i,j in s['arbor'].items()],float)*factor
    length = np.linalg.norm(edges[:,0]-edges[:,1],axis=1)
    degree = Counter(str(v) for v in s['arbor'].values())
    branches = sum(k>=2 for k in degree.values())
    return Trace(x.center*factor,x.length*factor,x.cut,branches,edges.mean(axis=1),length/length.sum())


def history(roster,read):
    data = []
    for d in range(1,7):
        sk = json.loads(read(f'data/skeletons/Dataset{d}_skeletons.json'))
        area,ids = contact_matrix(read(f'data/physical_contact/Dataset{d}_adjacency.csv'))
        traces = {k:t for k in sorted(set(roster)&ids&set(sk)) if (t:=trace(sk[k],d)) is not None}
        counts = sites(json.loads(read(f'data/synapses/Dataset{d}_synapses.json')),roster)
        data.append(Age(d,traces,area,counts))
    return data


def adult(d,roster,read):
    require(d in (7,8),'Wrong training animal')
    sk = json.loads(read(f'data/skeletons/Dataset{d}_skeletons.json'))
    ids = {n for n in roster if n in sk and sk[n].get('length',0)>0 and sk[n].get('arbor')
           and sk[n].get('coords')}
    counts = sites(json.loads(read(f'data/synapses/Dataset{d}_synapses.json')),roster)
    return ids,counts


def white(name,roster,read):
    require(name in WORMS,'Unknown animal')
    raw = read(f'data/zhen_data/white_1986_{name.lower()}.csv')
    table = csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),delimiter='\t')
    require(table.fieldnames==['pre','post','type','synapses'],'Expected White tab-separated schema')
    present = set()
    counts = Counter()
    for r in table:
        a,b,kind,n = r['pre'],r['post'],r['type'],int(r['synapses'])
        require(a and b and kind in ('chemical','electrical') and n>0,'Invalid White record')
        present.update((a,b))
        if kind=='chemical' and a!=b and a in roster and b in roster:
            require((a,b) not in counts,'Duplicate directed chemical record')
            counts[a,b] = n
    available = present & set(roster)
    require(len(available)==WORMS[name],'Unexpected number of roster matches in '+name)
    return available,counts


def gene_table(path,roster):
    with path.open(encoding='utf8',newline='') as f:
        data = {}
        for row in csv.DictReader(f):
            key = row['cell_type']
            require(key not in data and key,'Duplicated or empty expression class')
            x = np.array([float(row[g]) for g in GENES])
            require(np.isfinite(x).all() and (x>=0).all(),'Bad TPM')
            data[key] = np.log1p(x)
    return {n:data[n if n in data else group] for n,(group,_) in roster.items()
            if n in data or group in data}


def expression(roster,read,mode):
    if mode=='off':
        return {},'declined_before_scoring'
    if not shutil.which('Rscript'):
        require(mode!='required','Rscript unavailable')
        return {},'no_Rscript'
    try:
        data = read(ATLAS)
    except OSError:
        if mode=='required':
            raise
        return {},'atlas_unavailable'
    with tempfile.TemporaryDirectory() as tmp:
        src,out = Path(tmp)/'L1.rds',Path(tmp)/'panel.csv'
        src.write_bytes(data)
        p = subprocess.run(['Rscript','--vanilla',str(HERE/'panel.R'),str(src),str(out)],
                           timeout=300,capture_output=True,text=True)
        if p.returncode:
            print(p.stderr[-600:],file=sys.stderr)
            require(mode!='required','Expression schema or conversion failed')
            return {},'atlas_conversion_failed'
        return gene_table(out,roster),'extracted'
