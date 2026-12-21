"""Train one-interval motion and lineage transitions on the fitting movies only."""
from collections import Counter, defaultdict
from dataclasses import dataclass
import numpy as np
from scipy.ndimage import convolve1d
from scipy.special import expit
from atlas import named_pose, infer
from movies import parent, XYZ, neighbors
from exchange.methods import network
from sources import require

STEPS = 40
LIMIT = 320


@dataclass
class State:
    history: np.ndarray
    mask: np.ndarray
    age: np.ndarray
    size: np.ndarray
    pace: float
    step: int = 0

    @property
    def x(self):
        return self.history[:, -1]


def start(case):
    s,(h,m) = case
    return State(h.copy(),m.copy(),s.age.copy(),s.size.copy(),s.pace)


def advance(state, indices, coords, born):
    require(np.isfinite(coords).all() and (indices>=0).all(), 'Invalid generated state')
    h = np.concatenate((state.history[indices,1:], coords[:,None,:]),axis=1)
    prior = state.mask[indices,1:].copy()
    prior[born] = np.minimum(prior[born],0.)
    m = np.column_stack([prior, np.ones(len(coords))])
    age = np.where(born,0,state.age[indices]+1)
    size = state.size[indices]*np.where(born,2**(-1/3),1.)
    return State(h,m,age,size,state.pace,state.step+1)


def encode(s, r, timing):
    x = (s.x-s.x.mean(0)) @ r
    d = np.zeros_like(s.history) if timing else (s.history-s.x[:,None])@r
    time = np.arange(-8,1)
    def repeat(z):
        return np.broadcast_to(z, s.mask.shape)
    scalars = np.stack([s.mask,(s.age[:,None]+time)/10,repeat(time/4),
                        repeat(s.step/STEPS),repeat(s.pace/20.),
                        repeat(len(x)/100.),repeat(1.)],axis=2)
    z = np.concatenate([(x[:,None]+d)/12.,d/3.,scalars],axis=2)
    idx = neighbors(x)
    adj = np.zeros((len(x),len(x)))
    adj[np.arange(len(x))[:,None],idx] = 1./idx.shape[1]
    return z,adj,None


def links(old,new):
    """One identical track or exactly two newly observed children. -1 is unresolved."""
    pos = {name:i for i,name in enumerate(old)}
    lookup = {name:i for i,name in enumerate(new)}
    children = defaultdict(list)
    for i,name in enumerate(new):
        if name not in pos:
            children[parent(name)].append(i)
    origin = np.full(len(new),-1,int)
    valid = np.zeros(len(old),bool)
    birth = np.zeros(len(new),bool)
    for name,i in pos.items():
        kids = children[name]
        if name in lookup and not kids:
            origin[lookup[name]] = i
            valid[i] = True
        if name not in lookup and len(kids)==2:
            origin[kids] = i
            birth[kids] = True
            valid[i] = True
    return origin,birth,valid


def frame_map(a,t):
    block = a[(a.time>t)&(a.time<=t+STEPS)].sort_values(['time','cell_name'])
    return {int(j-t):(list(f.cell_name),f[XYZ].to_numpy(float))
            for j,f in block.groupby('time',sort=True)}


def samples(a,case,template,records):
    s,_ = case
    r,_ = infer(s,template)
    nr = named_pose(s,template)
    center = s.x.mean(0)
    state,names = start(case),s.names
    frames = frame_map(a,s.t)
    for j in range(STEPS):
        if j+1 not in frames:
            break
        new,x = frames[j+1]
        origin,birth,valid = links(names,new)
        groups = [[] for _ in names]
        for i,p in enumerate(origin):
            if p>=0:
                groups[p].append(i)
        target = np.zeros((len(names),7))
        now = (state.x-center)@nr
        for i,name in enumerate(names):
            if not valid[i]:
                continue
            kids = groups[i]
            pair = len(kids)==2
            delta = (x[kids[0]]+x[kids[-1]])*.5-state.x[i]
            half = (x[kids[-1]]-x[kids[0]])*.5
            target[i,:3] = delta@r
            target[i,3:6] = half@r
            target[i,6] = float(pair)
            records.add(name,j,int(state.age[i]),pair,now[i],delta@nr,half@nr,
                        tuple(new[k] for k in kids) if pair else ())
        yield state,r,target,valid
        state = advance(state,origin.clip(min=0),x,birth)
        missing = origin<0
        state.history[missing] = x[missing,None,:]
        state.mask[missing,:-1] = -1
        state.age[missing] = 0
        names = new


class Records:
    """Sufficient statistics in the training landmark's fixed anatomical axes."""
    def __init__(self):
        self.sums = defaultdict(lambda:np.zeros((2,STEPS,10)))
        self.events = defaultdict(lambda:np.zeros((2,81)))
        self.kids = defaultdict(Counter)

    def add(self,name,t,age,split,x,d,h,kids):
        row = self.sums[name][int(split),t]
        row[0] += 1
        row[1:4] += x
        row[4:7] += d
        row[7:] += h
        self.events[name][int(split),min(age,80)] += 1
        if split:
            self.kids[name][kids] += 1


class Schedule:
    """Estimate next-step risks from training ages, never assign observed event times."""
    def __init__(self,records):
        names = sorted(records.sums)
        self.index = {n:i for i,n in enumerate(names)}
        self.unknown = len(names)
        self.child = np.full((len(names)+1,2),self.unknown,int)
        for n,c in records.kids.items():
            self.child[self.index[n]] = self.ids(c.most_common(1)[0][0])
        events = np.stack([records.events[n] for n in names])
        events = np.concatenate([events,events.sum(0,keepdims=True)])
        counts = convolve1d(events,[.25,1.,.25],axis=2,mode='constant')
        risk = counts.sum(1)
        self.hazard = counts[:,1]/np.maximum(1e-12,risk)
        for i,row in enumerate(risk):
            observed = np.flatnonzero(row)
            if len(observed):
                last = observed[-1]
                self.hazard[i,last+1:] = self.hazard[i,last]
        sums = np.stack([records.sums[n] for n in names])
        local = convolve1d(sums,[1.,2.,3.,2.,1.],axis=2,mode='constant')
        pool = sums.sum(2,keepdims=True)
        local = np.where(local[:,:,:,:1]>0,local,pool)
        self.present = local[:,:,:,0]>0
        self.means = local[:,:,:,1:]/np.maximum(1,local[:,:,:,:1])
        self.sep = np.zeros((len(names)+1,3))
        split = pool[:,1,0]
        mean_length = np.linalg.norm(split[:,7:10],axis=1).sum()/max(1,split[:,0].sum())
        self.sep[:,0] = mean_length
        good = np.flatnonzero(split[:,0])
        self.sep[good] = split[good,7:10]/split[good,:1]

    def ids(self,names):
        return np.array([self.index.get(n,self.unknown) for n in names],int)

    def propose(self,s,ids,split,r,center):
        code = ids.clip(max=self.unknown-1)
        b = split.astype(int)
        exists = (ids!=self.unknown)&self.present[code,b,s.step]
        row = self.means[code,b,s.step]
        diff = row[:,:3]-(s.x-center)@r
        delta = np.where(exists[:,None],row[:,3:6]+.08*diff,0.)
        half = np.where((exists&split)[:,None],row[:,6:9],self.sep[ids])
        return delta@r.T,half@r.T


def fit(cases,train_movies,template):
    records = Records()
    pool = [rec for key,a in train_movies.items() for rec in samples(a,cases[key],template,records)]
    nets = {}
    for timing in (False,True):
        batch = [(encode(s,r,timing),t,mask) for s,r,t,mask in pool]
        nets[timing] = network('M6',9).fit(batch,epochs=12)
        del batch
    return Schedule(records),nets,len(pool)


def branch(x,split,half):
    idx = np.repeat(np.arange(len(x)),1+split.astype(int))
    born = split[idx]
    new = x[idx].copy()
    new[born] += np.repeat(half[split],2,axis=0)*np.tile([[-1.],[1.]],(split.sum(),1))
    return idx,new,born


def next_step(state,ids,survival,pose,center,model,mode):
    schedule,nets = model
    w = {'hybrid':.5,'timing':.5,'graph':1.,'atlas':0.}[mode]
    risk = schedule.hazard[ids,state.age.clip(0,80).astype(int)]
    if w:
        timing = mode=='timing'
        y,_ = nets[timing].forward(encode(state,pose,timing))
        risk = (1-w)*risk+w*expit(y[:,6])
    remaining = survival*(1.-risk)
    split = remaining<=.5
    delta,half = schedule.propose(state,ids,split,pose,center)
    if w:
        delta = (1-w)*delta+w*y[:,:3]@pose.T
        v = y[:,3:6]@pose.T
        v[(v*half).sum(1)<0] *= -1.
        half = (1-w)*half+w*v
    idx,x,born = branch(state.x+delta,split,half)
    nxt = ids[idx].copy()
    nxt[born] = schedule.child[ids[split]].ravel()
    return advance(state,idx,x,born),nxt,np.where(born,1.,remaining[idx]),idx
