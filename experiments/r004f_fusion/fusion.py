"""A common state for the learned atlas, nine-frame GRU and dynamic GNN."""
from dataclasses import dataclass
from itertools import product
import numpy as np
from scipy.special import expit
from sources import require
import drift as d
import study_d
import study_e
import trajectories as neural
from drift import tr,STEPS,LIMIT

GRID = tuple(product((0.,.05,.15,.35,.50),(0.,.10,.30,.50,1.)))
REFS = ('gru','graph','joint')
MIXES = ('fusion','atlas','no_gru','no_gnn','best_gru','best_gnn','free','equal')
ARMS = MIXES+REFS


def choose(loss):
    require(set(loss)==set(GRID) and np.isfinite(list(loss.values())).all(),'Incomplete calibration')
    def best(test):
        return min((w for w in GRID if test(*w)),key=lambda w:(loss[w],sum(w),*w))
    a,b = best(lambda x,y:x>0 and y>0)
    return dict(fusion=(a,b),atlas=(0.,0.),no_gru=(0.,b),no_gnn=(a,0.),
                best_gru=best(lambda x,y:x>0 and y==0),
                best_gnn=best(lambda x,y:x==0 and y>0),
                free=best(lambda x,y:True),equal=(.5,.5))


@dataclass
class Model:
    atlas: tuple
    heads: dict
    ref: np.ndarray
    gru: tuple
    graph: tuple


def load(old,new,num):
    atlas,heads = study_d.load(old/f'fold{num}.npz')
    reference = np.load(new/f'reference{num}.npy',allow_pickle=False)
    return Model(atlas,heads,reference,study_e.read_model(new,num,'gru'),
                 study_e.read_model(new,num,'graph'))


def setup(case,model):
    t = d.launch(case,model.atlas)
    _,r,_ = neural.initial(case,model.ref)
    return t,r


def step(track,rotation,model,a,b):
    state = track.state
    ids = track.ids
    table = model.atlas[1]
    risk = table.hazard[ids,state.age.astype(int).clip(0,80)]
    if a or b:
        z,edges,prior = neural.inputs(state,rotation,track.center,b>0)
    if b:
        graph,shift = model.graph
        logit = graph.forward(z,edges,prior)[0][:,6].astype(float)
        risk = (1.-b)*risk+b*expit(logit+shift)
    survival = track.survival*np.power(1.-risk,1.)
    split = survival<=.5
    delta,offset = table.propose(state,ids,split,track.pose,track.center)
    if a:
        gru,_ = model.gru
        movement = gru.forward(z,None,None)[0][:,:3]@rotation.T
        delta = (1.-a)*delta+a*movement
    idx,x,born = tr.branch(state.x+delta,split,offset)
    nxt = ids[idx].copy()
    nxt[born] = table.child[ids[split]].ravel()
    return idx,x,born,nxt,np.where(born,1.,survival[idx])


def simulate(start,model,weights):
    # Each call evolves a fresh state. No observation argument exists after launch.
    a,b = weights
    require((a,b) in GRID,'Unexpected weights')
    track,r = start
    frames = []
    fail = 0
    for j in range(1,STEPS+1):
        if not fail:
            proposal = step(track,r,model,a,b)
            idx,x = proposal[:2]
            if len(x)>LIMIT:
                fail = j
            else:
                track = d.evolve(track,proposal,x)
        if fail:
            idx = np.arange(len(track.state.x))
        frames.append((idx,track.state.x))
    return frames,fail


def mixes(case,model,choices):
    start = setup(case,model)
    saved = {}
    pred,fail = {},{}
    for label in MIXES:
        weights = tuple(choices[label])
        if weights not in saved:
            frames,stop = simulate(start,model,weights)
            saved[weights] = d.pack(frames),stop
        pred[label],fail[label] = saved[weights]
    return pred,fail


def references(case,model):
    result = {}
    for k in ('gru','graph'):
        result[k] = neural.forecast(case,model.ref,*getattr(model,k))[0]
    result['joint'] = d.predict(case,model.atlas,model.heads,'joint')[0]
    return result
