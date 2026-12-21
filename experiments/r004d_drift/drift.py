"""R004D training and autonomous transitions. Evaluation receives no future records."""
from dataclasses import dataclass
from collections import Counter
import numpy as np
from scipy.ndimage import convolve1d
from scipy.sparse import csr_matrix
from scipy.special import expit
from scipy.spatial import cKDTree
import transition as tr
from atlas import template_for,infer
from exchange.methods import network
from sources import require
from rollout import pack

STEPS = 108
LIMIT = 640
ARMS = ('base','teacher','rollout','joint','atlas')
# Reuse R004C functions at the extended horizon, in this process only.
tr.STEPS = STEPS


def partitions(train,held):
    fit,cal = train[:42],train[42:]
    require((len(fit),len(cal),len(held))==(42,14,28) and
            len(set(fit+cal+held))==84,'Fold leakage')
    return fit,cal


def fit_base(cases,data):
    template = template_for([(cases[k][0],None) for k in data])
    records = tr.Records()
    batch = []
    for key,a in data.items():
        for state,r,target,valid in tr.samples(a,cases[key],template,records):
            z,adj,_ = tr.encode(state,r,False)
            batch.append(((z.astype('float32'),csr_matrix(adj),None),target,valid))
    net = network('M6',9).fit(batch,epochs=12)
    return (template,tr.Schedule(records),net),len(batch)


@dataclass
class Track:
    state: tr.State
    ids: np.ndarray
    survival: np.ndarray
    pose: np.ndarray
    center: np.ndarray


def launch(case,model):
    s,_ = case
    r,names = infer(s,model[0])
    return Track(tr.start(case),model[1].ids(names),np.ones(len(s.x)),r,s.x.mean(0))


def propose(track,model,arm,scale):
    s,ids,r = track.state,track.ids,track.pose
    _,table,net = model
    p = table.hazard[ids,s.age.astype(int).clip(0,80)]
    if arm!='atlas':
        z,adj,_ = tr.encode(s,r,False)
        y,_ = net.forward((z.astype('float32'),adj,None))
        p = .5*(p+expit(y[:,6]))
    remaining = track.survival*np.power(1.-p,scale)
    split = remaining<=.5
    delta,half = table.propose(s,ids,split,r,track.center)
    if arm!='atlas':
        delta = .5*(delta+y[:,:3]@r.T)
        offset = y[:,3:6]@r.T
        offset[(offset*half).sum(1)<0] *= -1.
        half = .5*(half+offset)
    idx,x,born = tr.branch(s.x+delta,split,half)
    nxt = ids[idx].copy()
    nxt[born] = table.child[ids[split]].ravel()
    return idx,x,born,nxt,np.where(born,1.,remaining[idx])


def design(track,table,idx,x,born,ids):
    # All features are computed on the proposed state or the preceding simulated one.
    r = track.pose
    t = min(track.state.step+1,STEPS-1)
    code = ids.clip(max=table.unknown-1)
    slot = (~table.present[code,0,t]).astype(int)
    valid = (ids!=table.unknown)&table.present[code,slot,t]
    expected = table.means[code,slot,t,:3]@r.T+track.center
    dev = np.where(valid[:,None],expected-x,0.)
    delta = x-track.state.x[idx]
    dist,nn = cKDTree(x).query(x,k=7)
    nn,dist = nn[:,1:],dist[:,1:]
    local = (x[:,None]-x[nn]).mean(1)
    mean_vel = np.where(born[:,None],0.,delta)[nn].mean(1)
    tight = ((x[:,None]-x[nn])*np.maximum(0.,3.-dist)[:,:,None]/
             np.maximum(dist[:,:,None],1e-6)).mean(1)
    return np.stack([dev,delta,delta*born[:,None],mean_vel,(x-x.mean(0))/10.,
                     local,tight,dev[nn].mean(1)],axis=2)


class Errors:
    def __init__(self):
        self.gram = np.zeros((4,8,8))
        self.b = np.zeros((4,8))
        self.rows = np.zeros(4,int)
        self.support = np.zeros(4,int)
        self.bias = np.zeros(STEPS)
        self.counts = np.zeros(STEPS,int)

    def add(self,j,x,ids,f,obs,lookup):
        self.bias[j] += (len(obs)-len(x))/max(len(x),1)
        self.counts[j] += 1
        freq = Counter(ids)
        mask = np.array([k in lookup and freq[k]==1 for k in ids])
        if not mask.any():
            return
        residual = np.array([obs[lookup[k]] for k in ids[mask]])-x[mask]
        features = f[mask].reshape(-1,8)
        g = j//27
        self.gram[g] += features.T@features/len(residual)
        self.b[g] += features.T@residual.ravel()/len(residual)
        self.rows[g] += 1
        self.support[g] += len(residual)

    def fit(self):
        require((self.rows>0).all(),'No support for a calibration window')
        def solve(gram,b,n):
            return np.linalg.solve(gram+.1*n*np.eye(8),b)
        global_coef = solve(self.gram.sum(0),self.b.sum(0),self.rows.sum())
        coef = np.array([.5*(global_coef+solve(a,b,n))
                         for a,b,n in zip(self.gram,self.b,self.rows)])
        kernel = np.array([1.,2.,3.,2.,1.])
        bias = convolve1d(self.bias,kernel,mode='constant')/np.maximum(
            1.,convolve1d(self.counts.astype(float),kernel,mode='constant'))
        return dict(coef=coef,scale=np.exp(np.clip(5*bias,-.5,.5)),
                    matched=self.support,rows=self.rows)


def correction(f,coef):
    delta = .2*(f@coef)
    return delta/np.maximum(1.,np.linalg.norm(delta,axis=1,keepdims=True)/.5)


def evolve(prev,proposal,coords):
    idx,_,born,ids,surv = proposal
    return Track(tr.advance(prev.state,idx,coords,born),ids,surv,prev.pose,prev.center)


def restore(prev,old,names,observed,table):
    # Teacher training only. Never called from the autonomous predictor.
    idx,born,_ = tr.links(old,names)
    s = tr.advance(prev.state,idx.clip(min=0),observed,born)
    miss = idx<0
    s.history[miss] = observed[miss,None,:]
    s.mask[miss,:-1] = -1.
    s.age[miss] = 0
    ids = table.ids(names)
    return Track(s,ids,np.ones(len(ids)),prev.pose,prev.center)


def collect(model,case,frames,errors,teacher):
    """Only calibration trajectories are scored here. The rollout is never reset."""
    trk = launch(case,model)
    old = case[0].names
    table = model[1]
    for j in range(STEPS):
        if j+1 not in frames:
            break
        # For single-step training reset observed states and retain the cumulative
        # survival of continuing nuclei implied by prior predicted hazards.
        prop = propose(trk,model,'base',1.)
        idx,x,born,ids,survival = prop
        if len(x)>LIMIT:
            break
        f = design(trk,table,idx,x,born,ids)
        names,obs = frames[j+1]
        lookup = {table.index[n]:i for i,n in enumerate(names) if n in table.index}
        errors.add(j,x,ids,f,obs,lookup)
        if teacher:
            updated = restore(trk,old,names,obs,table)
            nxt = {int(k):i for i,k in enumerate(ids) if k!=table.unknown}
            for u,k in enumerate(updated.ids):
                if not updated.state.age[u]:
                    continue
                if k in nxt:
                    updated.survival[u] = survival[nxt[k]]
            trk,old = updated,names
        else:
            trk = evolve(trk,prop,x)


def calibrate(model,cases,data):
    accum = {label:Errors() for label in ('rollout','teacher')}
    for k,a in data.items():
        case = cases[k]
        frames = tr.frame_map(a,case[0].t)
        for name,err in accum.items():
            collect(model,case,frames,err,name=='teacher')
    return {name:err.fit() for name,err in accum.items()}


def predict(case,model,heads,arm):
    require(arm in ARMS,'Unrecognized arm')
    trk = launch(case,model)
    last = None
    frames = []
    head = heads.get('rollout' if arm=='joint' else arm)
    for j in range(STEPS):
        if last is None:
            scale = head['scale'][j] if arm=='joint' else 1.
            prop = propose(trk,model,arm,scale)
            idx,x,born,ids,_ = prop
            if len(x)>LIMIT:
                last = j+1
            else:
                if head is not None:
                    f = design(trk,model[1],idx,x,born,ids)
                    x = x+correction(f,head['coef'][j//27])
                trk = evolve(trk,prop,x)
        if last is not None:
            idx = np.arange(len(trk.state.x))
        frames.append((idx,trk.state.x))
    return pack(frames),last or 0
