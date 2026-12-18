"""Spatial synapse competition and short, age-dependent spiking epochs."""
import numpy as np
from scipy.spatial.distance import cdist

MODES = ('coupled','shifted','geometry')
DAYS = [*range(14,43,2),49,56,63,70,77,84]
DT_MS = 2
PROBE_STEPS = 5000
K = 8


def contacts(distance_um, age, affinity):
    """Up to K incoming connections, with finite presynaptic reach."""
    n = len(age)
    if n == 0:
        return np.empty((0,0),bool)
    reach = np.minimum(1050., 75+age*53)
    ok = (distance_um<=reach[:,None]) & (age[:,None]>=2) & (age[None,:]>=1)
    np.fill_diagonal(ok,False)
    scores = np.where(ok, -distance_um/650 + .55*affinity, -np.inf)
    take = min(n,K)
    best = np.argpartition(-scores,take-1,axis=0)[:take]
    chosen = np.zeros_like(ok)
    np.put_along_axis(chosen,best,True,axis=0)
    return chosen & ok


def window(edges, affinity, age, inhibitory, seed, day, probe=False, block=False):
    """2 ms leaky integrate-and-fire steps. Each epoch resets the fast state."""
    n = len(age)
    steps = PROBE_STEPS if probe else 500
    fired = np.zeros((steps,n), dtype=bool)
    if not n:
        return fired
    rng = np.random.default_rng([seed, 23 if probe else 11, day])
    maturity = 1-np.exp(-age/17)
    resting = .11+.61*maturity
    noise = rng.standard_normal((steps,n))*(.065+.083*maturity)
    v = np.zeros(n)
    cooldown = np.zeros(n,dtype=int)
    pre, post = np.where(edges)
    efficacy = .155*np.where(inhibitory[pre],-3.,1.)*maturity[pre]*(1+.5*affinity[pre,post])
    current = np.zeros(n)
    for i in range(steps):
        v += .17*(resting-v)+noise[i]+current
        v[cooldown>0] = 0.
        cooldown -= 1
        fired[i] = v>=1.
        v[fired[i]] = 0.
        cooldown[fired[i]] = 2
        if not block:
            current = np.bincount(post,weights=efficacy*fired[i,pre],minlength=n)
    return fired


def update(aff, edges, fired, mode, seed, day):
    """Estimate excess pre-before-post coincidences at a 2–10 ms lag."""
    if mode == 'geometry' or not fired.size:
        return np.zeros_like(aff)
    if mode not in MODES:
        raise ValueError(mode)
    f = fired.astype(float)
    if mode=='shifted':
        offsets = np.random.default_rng([seed,39,day]).integers(0,len(f),f.shape[1])
        f = np.take_along_axis(f,(np.arange(len(f))[:,None]+offsets)%len(f),axis=0)
    pre, post = np.where(edges)
    # Compute lagged presynaptic counts, only on existing contacts.
    sums = np.vstack([np.zeros((1,f.shape[1])),np.cumsum(f,axis=0)])
    lag = sums[5:-1]-sums[:-6]
    hits = np.einsum('ij,ij->j',lag[:,pre],f[5:,post])
    expected = lag[:,pre].mean(axis=0)*f[5:,post].sum(axis=0)
    excess = np.clip((hits-expected)/np.sqrt(1+expected),-2,2)
    new = .75*aff
    new[pre,post] += .25*excess
    return new


def contacts_as_set(edges):
    return set(zip(*np.where(edges)))


def distance(a,b):
    return 1-len(a & b)/len(a | b) if a or b else 0.


def summary(bins):
    """Dimensionless activity descriptors for 200 bins of 50 ms by 16 channels."""
    total = bins.sum(axis=1)
    active = bins.std(axis=0)>0
    k = int(active.sum())
    corr = None
    if k>=2:
        r = np.corrcoef(bins[:,active].T)
        corr = float(r[np.triu_indices(k,1)].mean())
    return dict(nonconstant_channels=k,mean_pair_corr=corr,
                population_cv=float(total.std()/total.mean()) if total.sum() else None,
                fraction_bins_active=float(np.mean(total>0)))


def virtual_grid(fired,pos):
    # Project network activity onto a fixed 4 by 4 grid. This is a coarse readout.
    cells = np.clip(((pos[:,:2]+1)*2).astype(int),0,3)
    ids = cells[:,0]+4*cells[:,1]
    grid = np.eye(16,dtype=int)[ids]
    return fired.reshape(200,25,len(pos)).sum(axis=1) @ grid


def run(seed, mode, history, proxies, capture=False):
    xyz, birth = proxies['pos'], proxies['born']
    d = cdist(xyz,xyz)
    aff = np.zeros_like(d)
    probes, graphs, frames = [],{},[]
    for day in DAYS:
        n = int((birth<=day).sum())
        age = day-birth[:n]
        pos = xyz[:n]
        inh = proxies['inhibitory'][:n]
        radius = history[min(day,42)]['radius_um']
        a = aff[:n,:n]
        edges = contacts(radius*d[:n,:n],age,a)
        fired = window(edges,a,age,inh,seed,day)
        graphs[day] = contacts_as_set(edges)
        if day in (28,42,84):
            # The probe cannot modify any state. Same drive with and without recurrent input.
            p = window(edges,a,age,inh,seed,day,probe=True)
            off = window(edges,a,age,inh,seed,day,probe=True,block=True)
            probes.append(dict(seed=seed, mode=mode, day=day, proxies=n,
                    synapses=int(edges.sum()),rate_hz=float(p.sum()/max(1,n)/10),
                    blocked_hz=float(off.sum()/max(1,n)/10),
                    **summary(virtual_grid(p,pos))))
        if capture:
            frames.append(dict(day=day, n=n, edges=np.argwhere(edges).tolist(),
                    rate=round(float(fired.sum()/max(1,n)),4),
                    events=[np.flatnonzero(bin_.any(axis=0)).tolist()
                            for bin_ in np.array_split(fired,50)]))
        aff[:n,:n] = update(a,edges,fired,mode,seed,day)
    return probes,graphs,frames
