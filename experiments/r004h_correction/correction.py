"""Supervised output-layer correction on observed or autonomous 12-step histories."""
from types import SimpleNamespace
import numpy as np
from scipy.special import expit
from base_h import g,require
from drift import tr,STEPS
import networks as nn
import trajectories as data

WINDOW = 12
OFFSETS = (0.,-.15,.15,-.30,.30)
VARIANTS = ('base','observed','control','self','move','split','joint')


def windows(table,blocks):
    """Use launch flags, never combine two fitting movies into one sequence."""
    seq = []
    for block in blocks:
        for lo,hi in block:
            if seq and (len(seq)==WINDOW or table['z'][lo,-1,9]==0):
                yield seq
                seq = []
            seq.append((lo,hi))
    if seq:
        yield seq


def restart(z):
    # Working in training axes means identity rotation and a centre of zero.
    return tr.State(z[:,:,:3].astype(float)*12,z[:,:,6].astype(float),
                    np.rint(25*z[:,-1,7]).astype(int),np.ones(len(z)),
                    round(20.*float(z[0,-1,10])),round(STEPS*float(z[0,-1,9])))


def features(net,z,edges):
    """Exact original penultimate features. No change to the architecture."""
    w = net.w
    if net.arm=='gru':
        a = nn.recurrent(z,w)[0]
    else:
        require(net.arm=='graph','Unexpected network')
        h = np.tanh(z.reshape(len(z),-1)@w['input'])
        a = np.tanh(h+nn.mean_message(h,edges)@w['msg'])
    return a+np.tanh(a@w['ff'])


def slots(ids,n):
    # A dummy last slot handles untraceable births in observed training frames.
    first = np.full(n+1,len(ids),int)
    last = np.full(n+1,-1,int)
    j = np.arange(len(ids))
    np.minimum.at(first,ids,j)
    np.maximum.at(last,ids,j)
    return first,last,np.bincount(ids,minlength=n+1)


def supervise(x,pred,truth,obs,target,keep,live,own):
    """Targets only. Observations here never become inputs of a simulated step."""
    n = len(live)-1
    u,v,pn = slots(pred,n)
    a,b,tn = slots(truth,n)
    live &= (tn>0)&(tn<=2)
    live[truth[~keep]] = False
    ns = np.bincount(truth,weights=target[:,6],minlength=n+1)
    live &= tn+ns<=2
    good = live[pred] & (pn[pred]<=2)
    if not own:
        return target,good
    # Start with the translation of the family. For a pair on both sides,
    # align the unordered daughters using only the current training label.
    idx = np.flatnonzero(good)
    family = pred[idx]
    left,right = a[family],b[family]
    dx = .5*(obs[left]+obs[right]-x[u[family]]-x[v[family]])
    move = .5*(target[left,:3]+target[right,:3])
    pairs = np.flatnonzero((pn[family]==2)&(tn[family]==2))
    if len(pairs):
        key = family[pairs]
        i,j,k,l = u[key],v[key],a[key],b[key]
        dist = lambda old,new:np.linalg.norm(x[old]-obs[new],axis=1)
        cross = dist(i,l)+dist(j,k)<dist(i,k)+dist(j,l)
        matched = np.where((idx[pairs]==i)^cross,k,l)
        dx[pairs] = obs[matched]-x[idx[pairs]]
        move[pairs] = target[matched,:3]
    correction = .25*dx
    correction /= np.maximum(1.,np.linalg.norm(correction,axis=1,keepdims=True)/.5)
    labels = np.zeros((len(pred),7),np.float32)
    labels[idx,:3] = move+correction
    labels[idx,6] = np.where(pn[family]==1,np.where(tn[family]==2,.25,ns[family]),0.)
    return labels,good


def advance(s,survival,y,shift):
    survival = survival*expit(-y[:,6].astype(float)-shift)
    idx,x,born = tr.branch(s.x+y[:,:3],survival<=.5,y[:,3:6])
    return tr.advance(s,idx,x,born),np.where(born,1.,survival[idx]),idx


def gradient(h,y,labels,valid):
    delta = y.copy()
    delta[:,:3] -= labels[:,:3]
    delta[:,3:6] = 0.
    loss = .5*(delta[:,:3]**2).sum(1)+np.logaddexp(0.,y[:,6])-labels[:,6]*y[:,6]
    delta[:,6] = expit(y[:,6])-labels[:,6]
    ws = valid.astype(y.dtype)/max(1,int(valid.sum()))
    d = delta*ws[:,None]
    return dict(out=h.T@d,bias=d.sum(0,keepdims=True)),float(loss@ws)


def update(net,shift,table,window,own,optimizer,params):
    n = window[0][1]-window[0][0]
    truth = pred = np.arange(n)
    live = np.arange(n+1)<n
    survival = np.ones(n)
    grad = {k:np.zeros_like(v) for k,v in params.w.items()}
    loss = used = rows = 0
    for j,(lo,hi) in enumerate(window):
        ref = table[lo:hi]
        if j:
            link = ref['origin']
            truth = np.where(link<0,n,truth[link.clip(min=0)])
        if own:
            if not j:
                s = restart(ref['z'])
            z,edge,_ = data.inputs(s,np.eye(3),np.zeros(3),net.arm=='graph')
            predicted = s.x
        else:
            pred = truth
            z = np.ascontiguousarray(ref['z'])
            edge = ref['edges']
            predicted = z[:,-1,:3]*12.
        h = features(net,z,edge)
        y = h@net.w['out']+net.w['bias']
        require(np.isfinite(y).all(),'Nonfinite output')
        obs = ref['z'][:,-1,:3]*12.
        label,valid = supervise(predicted,pred,truth,obs,ref['target'],ref['keep'],live,own)
        step,cost = gradient(h,y,label,valid)
        for k in grad:
            grad[k] += step[k]/len(window)
        used += int(valid.sum())
        rows += len(y)
        loss += cost
        if own:
            s,survival,idx = advance(s,survival,y,shift)
            pred = pred[idx]
    optimizer.apply(params,grad,.0005)
    return loss/len(window),used,rows


def refine(net,shift,table,blocks,seed,own):
    params = SimpleNamespace(w={k:net.w[k] for k in ('out','bias')})
    optimizer = nn.Adam(params)
    batches = list(windows(table,blocks['fit']))
    require(sum(map(len,batches))==sum(map(len,blocks['fit'])),'Windows incomplete')
    order = np.random.default_rng(seed+10000).permutation(len(batches))
    stats = np.array([update(net,shift,table,batches[i],own,optimizer,params) for i in order])
    require(np.isfinite(stats).all(),'Invalid continuation')
    return dict(windows=len(batches),steps=sum(map(len,batches)),loss=stats[:,0].mean(),
                used=int(stats[:,1].sum()),rows=int(stats[:,2].sum()))


def mix(motion,division):
    net = nn.Net(motion.arm)
    net.w = {k:v.copy() for k,v in motion.w.items()}
    for k in ('out','bias'):
        net.w[k][:,6] = division.w[k][:,6]
    return net
