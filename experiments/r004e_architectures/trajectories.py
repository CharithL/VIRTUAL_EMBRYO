"""Anonymous inputs, supervised transitions, fitting and observation-free rollout."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.special import expit
from scipy.optimize import brentq
from atlas import register
import drift as d
from drift import tr,STEPS,LIMIT
from sources import require,write
from networks import Net,Adam,SEED,EPOCHS,block_loss,inherit

ROW = np.dtype([('z','f4',(9,13)),('edges','i4',(6,)),('prior','f4',(3,)),('origin','i4'),
                ('target','f4',(7,)),('keep','?'),('padding','u1',(3,))])
TIME = np.arange(-8,1)


def inputs(state,r,center,graph=True):
    n = len(state.x)
    rel = (state.history-state.x[:,None])@r
    x = (state.x-center)@r
    z = np.empty((n,9,13),np.float32)
    z[:,:,:3] = (x[:,None]+rel)/12.
    z[:,:,3:6] = rel/3.
    z[:,:,6] = state.mask
    z[:,:,7] = (state.age[:,None]+TIME)/25.
    z[:,:,8] = TIME/8.
    z[:,:,9] = state.step/STEPS
    z[:,:,10] = state.pace/20.
    z[:,:,11] = n/350.
    z[:,:,12] = 1.
    if not graph:
        return z,None,None
    dist,idx = cKDTree(x).query(x,k=7)
    # Explicitly discard self, even when several nuclei coincide.
    self_mask = idx==np.arange(n)[:,None]
    self_mask[~self_mask.any(1),-1] = True
    edges = idx[~self_mask].reshape(n,6).astype(np.int32)
    dist = dist[~self_mask].reshape(n,6,1)
    force = (x[:,None]-x[edges])*np.maximum(0.,3.-dist)/np.maximum(dist,1e-8)
    velocity = -rel[:,-2]*(state.mask[:,-2:-1]==1)
    prior = .15*velocity+.10*force.mean(1)
    return z,edges,prior.astype(np.float32)


def initial(case,reference):
    state = tr.start(case)
    r,_ = register(state.x,reference)
    return state,r,state.x.mean(0)


def stream(case,a,reference):
    """Construct labelled fitting frames. Names resolve track links only."""
    state,r,center = initial(case,reference)
    s = case[0]
    names,origin = s.names,np.full(len(s.x),-1,int)
    frames = tr.frame_map(a,s.t)
    for j in range(1,STEPS+1):
        if j not in frames:
            break
        new,x = frames[j]
        idx,born,valid = tr.links(names,new)
        rows = np.zeros(len(names),ROW)
        rows['z'],rows['edges'],rows['prior'] = inputs(state,r,center)
        rows['origin'],rows['keep'] = origin,valid
        first,last = np.full(len(names),len(x),int),np.full(len(names),-1,int)
        good = idx>=0
        np.minimum.at(first,idx[good],np.flatnonzero(good))
        np.maximum.at(last,idx[good],np.flatnonzero(good))
        p,q = x[first[valid]],x[last[valid]]
        rows['target'][valid,:3] = ((p+q)*.5-state.x[valid])@r
        rows['target'][valid,3:6] = ((q-p)*.5)@r
        rows['target'][valid,6] = first[valid]!=last[valid]
        yield rows
        state = tr.advance(state,idx.clip(min=0),x,born)
        state.history[~good] = x[~good,None,:]
        state.mask[~good,:-1] = -1.
        state.age[~good] = 0
        names,origin = new,idx


def cache(path,reference,cases,fit,cal,read_movie):
    blocks = dict(fit=[],cal=[])
    offset = 0
    with (path/'training.bin').open('xb') as handle:
        for label,keys in (('fit',fit),('cal',cal)):
            for k in keys:
                seq = []
                for rows in stream(cases[k],read_movie(k),reference):
                    rows.tofile(handle)
                    seq.append((offset,offset+len(rows)))
                    offset += len(rows)
                require(len(seq)>=100,'Missing training transitions')
                blocks[label].extend(seq[j:j+4] for j in range(0,len(seq),4))
    write(path/'blocks.json',blocks)
    return sum(len(b) for b in blocks['fit'])


def fetch(table,block):
    return [tuple(np.ascontiguousarray(table[lo:hi][k])
                  for k in ('z','edges','prior','origin','target','keep')) for lo,hi in block]


def calibrate(table,blocks,net):
    logits,labels = [],[]
    for block in blocks:
        state = None
        for z,edges,prior,origin,target,valid in fetch(table,block):
            y,state,_ = net.forward(z,edges,prior,inherit(state,origin))
            logits.append(y[valid,6])
            labels.append(target[valid,6])
    scores = np.concatenate(logits).astype(float)
    count = np.concatenate(labels).sum()
    gap = lambda b:expit(scores+b).sum()-count
    return float(-2 if gap(-2)>=0 else 2 if gap(2)<=0 else brentq(gap,-2,2))


def train(arm,path,blocks,num):
    table = np.memmap(path/'training.bin',mode='r',dtype=ROW)
    rng = np.random.default_rng(SEED)
    net = Net(arm)
    optim = Adam(net)
    losses = []
    for epoch in range(EPOCHS):
        loss = 0.
        for j in rng.permutation(len(blocks['fit'])):
            cost,grad = block_loss(net,fetch(table,blocks['fit'][j]))
            optim.apply(net,grad,(.002,.002,.001,.0005)[epoch])
            loss += float(cost)
        losses.append(loss/len(blocks['fit']))
        require(np.isfinite(losses[-1]),'Nonfinite training loss')
        print('epoch',epoch+1,'fold',num,arm,'training loss',round(losses[-1],5),flush=True)
    shift = calibrate(table,blocks['cal'],net)
    return net,shift,dict(epochs=EPOCHS,parameters=sum(w.size for w in net.w.values()),
                          losses=losses,updates=optim.step,shift=shift)


def forecast(case,reference,net,shift):
    """No held-out events, target times, names, future coordinates or score inputs."""
    state,r,center = initial(case,reference)
    memory = None
    survival = np.ones(len(state.x))
    frames = []
    fail = 0
    for step in range(1,STEPS+1):
        if not fail:
            obs = inputs(state,r,center,net.arm not in ('linear','gru'))
            y,latent,_ = net.forward(*obs,memory)
            require(np.isfinite(y).all(),'Nonfinite model output')
            survival *= expit(-y[:,6].astype(float)-shift)
            split = survival<=.5
            idx,x,born = tr.branch(state.x+y[:,:3]@r.T,split,y[:,3:6]@r.T)
            if len(x)>LIMIT:
                fail = step
            else:
                survival = np.where(born,1.,survival[idx])
                memory = inherit(latent,idx)
                state = tr.advance(state,idx,x,born)
        if fail:
            idx = np.arange(len(state.x))
        frames.append((idx,state.x))
    return d.pack(frames),fail
