"""Fixed prediction recipe for R005A. This module cannot load later observations."""
from dataclasses import dataclass
from itertools import permutations
import hashlib
import numpy as np
from scipy.optimize import minimize
from scipy.special import expit
from anatomy import KINDS,TIMES,EARLY,require

FOLDS = 5
RIDGE = 0.001
PANELS = ('touching','all_pairs')
SPECS = {
    'prevalence':'', 'distance':'D', 'position':'P', 'growth':'G',
    'contact_now':'A', 'contact':'C', 'no_contact':'PLG',
    'no_position':'LGC', 'no_growth':'PLC', 'full':'PLGC',
    'contact_type':'CT', 'full_type':'PLGCT'
}
WIDTH = {'P':6,'L':2,'G':4,'C':4,'T':8,'A':1,'D':1}


@dataclass
class Batch:
    pairs: list
    folds: np.ndarray
    features: dict
    nuclei: np.ndarray
    cut: np.ndarray
    audit: dict


def fold(a,b,roster):
    # Treat both directions and all members of the same two neuron classes together.
    group = '|'.join(sorted([roster[a][0],roster[b][0]]))
    return int(hashlib.sha256(('R005A|'+group).encode()).hexdigest(),16)%FOLDS


def eligible(history):
    return sorted(set.intersection(*(set(x.shapes)&x.contacts for x in history)))


def batch(history,roster,panel):
    stage = history[-1].stage
    require(stage in (2,3,4) and tuple(x.stage for x in history)==EARLY[:stage],'Wrong prefix')
    require(panel in PANELS,'Unknown panel')
    ids = eligible(history)
    n = len(ids)
    require(n>=2,'No shared traceable neurons')
    now = history[-1]
    age = TIMES[stage]
    interval = age-TIMES[stage-1]
    coords = []
    lengths = []
    areas = []
    for x in history:
        centers = np.array([x.shapes[k].center for k in ids])
        centered = centers - centers.mean(axis=0)
        radii = np.linalg.norm(centered,axis=1)
        scale = np.median(radii)
        require(scale>0,'Degenerate cloud')
        coords.append(centered/scale)
        lengths.append(np.log([x.shapes[k].length for k in ids]))
        area = np.array([[x.area.get((a,b),0.) for b in ids] for a in ids])
        require((area>0).any(),'No contacts in roster')
        areas.append(np.log1p(area/np.median(area[area>0])))
    first,last = coords[0],coords[-1]
    area = np.stack(areas)
    growth = (lengths[-1]-lengths[0])/age
    recent = (lengths[-1]-lengths[-2])/interval
    prev = set().union(*(x.counts.keys() for x in history))
    candidates = [(i,j) for i,j in permutations(range(n),2) if (ids[i],ids[j]) not in prev]
    ix = [(i,j) for i,j in candidates if panel=='all_pairs' or area[-1,i,j]>0]
    require(ix,'No candidate pairs')
    i,j = np.array(ix).T
    pairs = [(ids[u],ids[v]) for u,v in ix]
    types = np.array([[int(roster[k][1]==t) for t in KINDS] for k in ids])
    geom = []
    for xyz in (first,last):
        radii = np.linalg.norm(xyz,axis=1)
        geom.extend([np.linalg.norm(xyz[i]-xyz[j],axis=1),radii[i],radii[j]])
    prior = area[:-1,i,j]
    f = dict(P=np.column_stack(geom),L=np.column_stack([lengths[-1][i],lengths[-1][j]]),
             G=np.column_stack([growth[i],growth[j],recent[i],recent[j]]),
             C=np.column_stack([area[-1,i,j],area[0,i,j],prior.max(axis=0),(prior>0).mean(axis=0)]),
             T=np.column_stack([types[i],types[j]]),A=area[-1,i,j,None],D=geom[3][:,None])
    require(all(z.shape==(len(pairs),WIDTH[k]) and np.isfinite(z).all() for k,z in f.items()),
            'Invalid predictor matrix')
    nuclei = np.full(len(pairs),np.nan)
    for m,(a,b) in enumerate(pairs):
        left,right = now.shapes[a].nucleus,now.shapes[b].nucleus
        if left is not None and right is not None:
            nuclei[m] = np.linalg.norm(left-right)
    cut = np.array([any(x.shapes[a].cut or x.shapes[b].cut for x in history) for a,b in pairs])
    audit = dict(stage=stage,panel=panel,common_neurons=n,ordered_nonself=n*(n-1),
                 previously_reported=n*(n-1)-len(candidates),excluded_no_contact=len(candidates)-len(pairs),
                 candidates=len(pairs),nuclear_pairs=int(np.isfinite(nuclei).sum()),open_pairs=int(cut.sum()))
    return Batch(pairs,np.array([fold(a,b,roster) for a,b in pairs]),f,nuclei,cut,audit)


def labels(data,available,counts):
    known = np.array([a in available and b in available for a,b in data.pairs])
    return np.array([counts.get(p,0) for p in data.pairs],int),known


def loss(theta,x,y):
    w = theta[1:]
    z = x@w+theta[0]
    value = np.mean(np.logaddexp(0.,z)-y*z)+.5*RIDGE*(w@w)
    d = (expit(z)-y)/len(y)
    return value,np.r_[d.sum(),x.T@d+RIDGE*w]


def estimate(x,y,test):
    require(len(y)>0 and 0<y.sum()<len(y),'Training requires both outcomes')
    if x.shape[1]==0:
        return np.full(len(test),y.mean()),dict(prevalence=float(y.mean()))
    mu,sd = x.mean(0),x.std(0)
    sd[sd<1e-10] = 1.
    z = (x-mu)/sd
    start = np.zeros(x.shape[1]+1)
    start[0] = np.log(y.mean()/(1-y.mean()))
    opt = minimize(loss,start,args=(z,y),jac=True,method='L-BFGS-B',
                   options={'maxiter':500,'gtol':1e-8,'ftol':1e-12})
    require(opt.success and np.isfinite(opt.x).all(),'Logistic fit failed: '+str(opt.message))
    p = expit((test-mu)/sd@opt.x[1:]+opt.x[0])
    require(np.isfinite(p).all(),'Nonfinite predictions')
    return p,dict(mean=mu.tolist(),scale=sd.tolist(),coef=opt.x.tolist())


def forecast(history,roster,panel):
    require(tuple(x.stage for x in history)==EARLY,'Use only the first four snapshots')
    batches = [batch(history[:d],roster,panel) for d in (2,3,4)]
    training = batches[:2]
    target = batches[2]
    outcomes,available = [],[]
    for case,after in zip(training,history[2:]):
        count,known = labels(case,set(after.shapes),after.counts)
        case.audit.update(outcome_stage=after.stage,untraceable=int((~known).sum()),
                          positives=int((count[known]>0).sum()))
        outcomes.append((count>0).astype(float))
        available.append(known)
    y = np.concatenate(outcomes)
    seen = np.concatenate(available)
    groups = np.concatenate([x.folds for x in training])
    data = {k:np.concatenate([x.features[k] for x in training]) for k in WIDTH}
    fits = {}
    predictions = {}
    for name,spec in SPECS.items():
        x = np.column_stack([data[k] for k in spec]) if spec else np.empty((len(y),0))
        test = np.column_stack([target.features[k] for k in spec]) if spec else np.empty((len(target.pairs),0))
        values = np.full(len(test),np.nan)
        fits[name] = []
        for f in range(FOLDS):
            train = seen & (groups!=f)
            hold = target.folds==f
            require(hold.any(),'Empty forecast fold')
            values[hold],params = estimate(x[train],y[train],test[hold])
            fits[name].append(dict(fold=f,training=int(train.sum()),positive=int(y[train].sum()),
                                   forecasts=int(hold.sum()),parameters=params))
        require(np.isfinite(values).all(),'Unscored prediction')
        predictions[name] = values
    rows = []
    for j,(a,b) in enumerate(target.pairs):
        rows.append(dict(panel=panel,pre=a,post=b,fold=int(target.folds[j]),
                         open_ends=int(target.cut[j]),nucleus_distance=(
                             float(target.nuclei[j]) if np.isfinite(target.nuclei[j]) else ''),
                         **{k:float(v[j]) for k,v in predictions.items()}))
    return rows,fits,[b.audit for b in batches]
