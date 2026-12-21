"""Keep the view up to the landmark separate from the future endpoint reader."""
from dataclasses import dataclass
import numpy as np
from scipy.spatial.distance import cdist
from sources import XYZ, require, tracks

DT = 1.25  # nominal minutes
H = 4
LANDMARK = 50
SPECIAL = {'P0': ('AB', 'P1'), 'AB': ('ABa','ABp'), 'P1': ('EMS','P2'),
           'EMS': ('MS','E'), 'P2': ('C','P3'), 'P3': ('D','P4'), 'P4': ('Z2','Z3')}
REVERSE = {child: p for p, pair in SPECIAL.items() for child in pair}


def parent(name):
    if name in REVERSE:
        return REVERSE[name]
    return name[:-1] if name and name[-1] in 'aplr dv'.replace(' ', '') else ''


def movie(root, key):
    a = tracks(root/'wang'/(key+'_raw_data.txt'))
    a[XYZ] = a[XYZ].astype(float) / np.array([4.5, 4.5, 1.])
    a['diam'] = a['size'].astype(float) / 4.5
    return a


def cutoff(a):
    for t, n in a.groupby('time', sort=True).size().items():
        if n >= LANDMARK:
            return int(t)
    raise ValueError('Movie never reaches landmark')


def cloud(a, t):
    return a.loc[a.time == t].set_index('cell_name').sort_index()


def neighbors(x, k=6):
    d = cdist(x,x)
    np.fill_diagonal(d, np.inf)
    return np.argsort(d,axis=1)[:,:k]


def prefix_frames(a, t):
    return {int(j): f.set_index('cell_name').sort_index()
            for j, f in a.loc[a.time <= t].groupby('time')}


@dataclass
class Snapshot:
    t: int
    names: list
    x: np.ndarray
    hist: np.ndarray
    age: np.ndarray
    pace: float
    speed: np.ndarray
    size: np.ndarray
    same: np.ndarray


def snapshot(prefix):
    """No future rows accepted. A missing location carries back the latest point with a mask."""
    t = cutoff(prefix)
    require(prefix.time.max()==t, 'Supply the prefix only')
    frames = prefix_frames(prefix, t)
    now = frames[t]
    names = list(now.index)
    x = now[XYZ].to_numpy(float)
    age = np.array([t-j for j in prefix.groupby('cell_name').time.min().reindex(names)])
    pace = t - min(j for j,f in frames.items() if len(f)>=24)
    hist = np.repeat(x[:,None,:],5,axis=1)
    same = np.ones((len(x),5),float)
    for i, name in enumerate(names):
        node = name
        for j in range(1,5):
            f = frames.get(t-j)
            link = node
            if f is not None and link not in f.index:
                link = parent(link)
            if f is None or link not in f.index:
                hist[i,:5-j] = hist[i,5-j]
                same[i,:5-j] = -1.
                break
            node = link
            hist[i,4-j] = f.loc[node,XYZ].to_numpy(float)
            same[i,4-j] = float(node==name)
    v = (x-hist[:,3]) * (same[:,3:4]==1)
    size = now.diam.to_numpy(float)
    require(np.isfinite(size).all() and (size>0).all(), 'Bad size in prefix')
    return Snapshot(t,names,x,hist,age,float(pace),v,size,same)


def children(old, new):
    """Two observed daughters required. A singleton loss stays unresolved."""
    groups = {}
    for n in new:
        if n not in old:
            groups.setdefault(parent(n), []).append(n)
    return groups


def advance(nodes, old, new, pairs):
    result = []
    for name in nodes:
        if name in new and name not in pairs:
            result.append(name)
        elif name not in new and len(pairs.get(name, []))==2:
            result.extend(sorted(pairs[name]))
        else:
            return []
    return result


def truth(a, s):
    """One set per founder. Missing branches invalidate their family, never imply death."""
    future = prefix_frames(a[(a.time >= s.t) & (a.time<=s.t+H)], s.t+H)
    links = [[n] for n in s.names]
    for t in range(s.t+1,s.t+H+1):
        if t not in future:
            return [None]*len(links), None
        old, new = future[t-1].index, future[t].index
        pairs = children(old,new)
        links = [advance(nodes,old,new,pairs) for nodes in links]
    target = future[s.t+H]
    y = [target.loc[nodes,XYZ].to_numpy(float) if nodes else None for nodes in links]
    # Complete-cloud OSPA needs a full partition of the endpoint, without extra tracks.
    flat = [n for group in links for n in group]
    complete = all(links) and sorted(flat)==sorted(target.index)
    return y, target[XYZ].to_numpy(float) if complete else None


def completed(a, n):
    """Velocity from last maternal frame to last frame of n. Require witnessed divisions."""
    d = a[a.cell_name==n].sort_values('time')
    if d.empty:
        return None
    b, e = int(d.time.min()), int(d.time.max())
    if len(d)!=e-b+1:
        return None
    for t, mother in ((b-1,parent(n)), (e,n)):
        old, new = cloud(a,t), cloud(a,t+1)
        if mother not in old.index or mother in new.index or len(children(old.index,new.index).get(mother,[]))!=2:
            return None
        if t==b-1:
            start = old.loc[mother,XYZ].to_numpy(float)
    return (d.iloc[-1][XYZ].to_numpy(float) - start) / ((e-b+1)*DT)
