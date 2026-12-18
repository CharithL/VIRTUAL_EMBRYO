"""Daily structural plasticity with shorter adaptive spiking and synaptic kinetics."""
import numpy as np
from scipy.spatial.distance import cdist
import circuit
from anatomy import END

MODES=('joint','frozen','shifted')
SHOW=(0,3,6,9,11,13,14,21,28,35,42,49,56,63,70,77,84,91,98,100,105)
DT=.002
U=.22
RECOVER=np.exp(-DT/.45)
CLEAR=np.exp(-DT/.006)
ADAPT=np.exp(-DT/.16)
DRIVE=np.exp(-DT/.055)


def chemistry(pool,spikes):
    available=1-(1-pool)*RECOVER
    release=U*available*spikes
    return available-release,release


def epoch(nmax,age,inh,edges,aff,bias,seed,day,probe=0):
    """One second. Kinetics reset between epochs. Homeostatic bias persists by day."""
    n=len(age)
    fired=np.zeros((500,n),bool)
    if not n:
        return fired,1.,0.
    rng=np.random.default_rng([seed,91,day,probe])
    maturity=1-np.exp(-age/22)
    baseline=.12+.53*maturity+bias
    noise=rng.standard_normal((500,nmax))[:,:n]*(.055+.075*maturity)
    # Random shared drive, independent of recorded spikes and future growth.
    kicks=(rng.random(500)<.0024)*rng.uniform(.25,.7,500)
    pre,post=np.where(edges)
    gain=.18*np.where(inh[pre],-2.8,1.)*maturity[pre]*(1+.45*aff[pre,post])
    v=np.zeros(n)
    cooldown=np.zeros(n,int)
    pool=np.ones(n)
    current=np.zeros(n)
    adapt=np.zeros(n)
    shared=0.
    remaining=released=0.
    for i in range(500):
        shared=DRIVE*shared+kicks[i]
        v+=.17*(baseline+maturity*shared-adapt-v)+noise[i]+current
        v[cooldown>0]=0
        cooldown-=1
        sp=fired[i]
        sp[:]=v>=1
        v[sp]=0
        cooldown[sp]=2
        adapt=ADAPT*adapt+.048*sp
        pool,q=chemistry(pool,sp)
        remaining+=pool.sum()
        released+=q.sum()
        current=CLEAR*current+(1-CLEAR)*np.bincount(post,
                                    weights=gain*q[pre]/U,minlength=n)
    return fired,float(remaining/(500*n)),float(released/n)


def observe(fired,xyz,radius,side):
    # Project to a normalized planar grid. All detected events remain in their bin.
    cell=np.clip(((xyz[:,:2]/radius+1)*side/2).astype(int),0,side-1)
    channels=cell[:,0]+cell[:,1]*side
    bins,unit=np.nonzero(fired)
    return np.bincount((bins//25)*(side**2)+channels[unit],
                       minlength=20*side**2).reshape(20,side**2)


def develop(seed,mode,h,p,path,capture=False,calibrate=False):
    if mode not in MODES:
        raise ValueError(mode)
    nmax=len(p['born'])
    affinity=np.zeros((nmax,nmax))
    bias=np.zeros(nmax)
    rows,frames,probes=[],[],{}
    graphs={}
    prev=set()
    for d in range(0,(84 if calibrate else END)+1):
        day=min(d,42) if mode=='frozen' else d
        r=h[day]
        pos,pairs,shift=path[day]
        n=len(pos)
        ages=d-p['born'][:n]
        sub=affinity[:n,:n]
        inh=p['inhibitory'][:n]
        if d>=14:
            edges=circuit.contacts(cdist(pos,pos),ages,sub)
            fired,pool,release=epoch(nmax,ages,inh,edges,sub,bias[:n],seed,d)
        else:
            edges=np.zeros((n,n),bool)
            fired,pool,release=np.zeros((500,n),bool),1.,0.
        contacts=circuit.contacts_as_set(edges)
        if d in (42,49,84,100,105):
            graphs[d]=contacts
        rate=float(fired.sum()/max(n,1))
        rows.append(dict(seed=seed,mode=mode,**{**r,'day':d},units=n,
            nearby_pairs=pairs if d==day else 0,relax_um=shift if d==day else 0.,
            contacts=len(contacts),added=len(contacts-prev),removed=len(prev-contacts),
            proxy_hz=rate,mean_available=pool,release_per_unit=release,
            bias=float(bias[:n].mean()) if n else 0.))
        prev=contacts
        if capture and d in SHOW:
            frames.append(dict(day=d,n=n,rate=round(rate,4),
                pos=(pos/r['radius_um']).round(5).tolist(),edges=np.argwhere(edges).tolist(),
                events=[np.flatnonzero(x.any(axis=0)).tolist() for x in np.array_split(fired,50)]))
        if d==84 or (not calibrate and d in (49,105) and mode in ('joint','frozen')):
            side=4 if d==84 else 8
            seconds=30 if d==84 else 60
            blocks=[]
            for sec in range(1,seconds+1):
                spikes,_,_=epoch(nmax,ages,inh,edges,sub,bias[:n],seed,d,sec)
                blocks.append(observe(spikes,pos,r['radius_um'],side))
            probes[d]=np.vstack(blocks)
        if n and d>=14:
            rule='shifted' if mode=='shifted' else 'coupled'
            affinity[:n,:n]=circuit.update(sub,edges,fired,rule,seed,d)
            # Slow negative feedback on excitability, driven by spikes in the growth epoch only.
            bias[:n]=np.clip(.94*bias[:n]+.0025*(3*(1-np.exp(-ages/22))-fired.sum(0)),-.16,.10)
    return rows,graphs,probes,frames
