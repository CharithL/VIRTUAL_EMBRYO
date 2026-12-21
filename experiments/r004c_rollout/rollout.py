"""Closed-loop forecasts. This module receives an initial case and fitted parameters."""
from types import SimpleNamespace
import numpy as np
from atlas import Atlas, infer
from exchange.methods import network, tokens
from hybrid.learn import calibrate, centers
from models import targets
from sources import require
from transition import STEPS, LIMIT, advance, branch, start, next_step

ARMS = ('hybrid','atlas','graph','timing','repeat','static')


def fit_legacy(cases,train,template):
    weights = calibrate(cases,train)
    models = []
    atlas = Atlas([(cases[k][0],y) for k,y in train.items()],template)
    poses = {k:infer(cases[k][0],template)[0] for k in train}
    for timing in (False,True):
        data = []
        for k,y in train.items():
            s,h = cases[k]
            z = tokens(s,poses[k],h,9,timing)
            data.append((z,*targets(s,poses[k],y)))
        models.append(network('M6',9).fit(data))
    return weights,atlas,models


def legacy_step(state,legacy):
    weights,atlas,nets = legacy
    mask = state.mask[:,-5:]
    s = SimpleNamespace(x=state.x,age=state.age,pace=state.pace,history=state.history,
                        hist=state.history[:,-5:],same=mask,size=state.size,
                        speed=(state.x-state.history[:,-2])*(mask[:,-2:-1]==1))
    r,ids = infer(s,atlas.template)
    a = centers(atlas.predict(s,r,ids,atlas.rho))
    y = [net.forward(tokens(s,r,(state.history,state.mask),9,bool(i)))[0]
         for i,net in enumerate(nets)]
    g,t = [s.x+v[:,:3]@r.T for v in y]
    return a+weights['a']*(t-a)+weights['b']*(g-t),y[0][:,6]>=0,y[0][:,3:6]@r.T


def pack(steps):
    """Column 0 points to the preceding predicted frame or to the launch snapshot."""
    return np.vstack([np.column_stack([np.full(len(x),j),idx,x])
                      for j,(idx,x) in enumerate(steps,1)])


def rollout(case,model,legacy,template,arm):
    state = start(case)
    s = case[0]
    r,ids = infer(s,template)
    ids = model[0].ids(ids)
    survival = np.ones(len(ids))
    center = s.x.mean(0)
    steps = []
    failed = 0
    for j in range(STEPS):
        idx = np.arange(len(state.x))
        if failed or arm=='static':
            steps.append((idx,state.x))
            continue
        if arm=='repeat':
            if j%4==0:
                anchor = state.x.copy()
                dest,split,half = legacy_step(state,legacy)
            if j%4 < 3:
                x = anchor + ((j%4+1)/4.)*(dest-anchor)
                born = np.zeros(len(x),bool)
            else:
                idx,x,born = branch(dest,split,half)
            candidate = advance(state,idx,x,born)
        else:
            candidate,ids,survival,idx = next_step(state,ids,survival,r,center,model,arm)
        if len(candidate.x)>LIMIT:
            failed = j+1
            idx = np.arange(len(state.x))
        else:
            state = candidate
        steps.append((idx,state.x))
    return pack(steps),failed


def unpack(arr,initial):
    require(np.isfinite(arr).all() and arr.shape[1]==5, 'Invalid forecast')
    require(np.array_equal(np.unique(arr[:,0]),np.arange(1,STEPS+1)), 'Frame gap')
    root = np.arange(initial)
    result = []
    for j in range(1,STEPS+1):
        block = arr[arr[:,0]==j]
        idx = block[:,1].astype(int)
        require(np.array_equal(idx,block[:,1]) and idx.min()>=0 and idx.max()<len(root),
                'Invalid parent')
        require(np.isin(np.bincount(idx,minlength=len(root)),[1,2]).all(),'Invalid branching')
        root = root[idx]
        result.append((block[:,2:],root))
    return result
