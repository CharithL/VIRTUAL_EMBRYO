"""Stochastic cell lineages and deterministic first moments in culture days."""
import numpy as np
from scipy.optimize import least_squares

DT = 0.25
END = 42
FOUNDERS = 24000


def rates(day, theta):
    # Discrete event probabilities per six hours. S events are mutually exclusive.
    loss, birth, commitment, output, _ = theta
    if day < 3:
        return loss, 0., 0., 0., 0.
    if day < 11:
        return 0., birth, 0., 0., 0.
    return 0., 0.5*commitment, commitment, output, 0.025


def radius(total, theta):
    # Equivalent sphere. Combines packing, voids and cell size into a single fit.
    return theta[-1]*np.cbrt(total)


def expected(theta):
    x = np.zeros((END+1,3))
    s,a,n = float(FOUNDERS),0.,0.
    x[0] = (s,a,n)
    for j in range(END*4):
        l,b,c,o,e = rates(j*DT,theta)
        s,a,n = s*(1-l+b-c), a*(1-e)+s*c, n+(o+e)*a
        if (j+1)%4 == 0:
            x[(j+1)//4] = (s,a,n)
    return x


def fit(counts, radii):
    # Reject later observations at this API boundary.
    if max(radii)>25 or max(counts)>21:
        raise ValueError('Only training days are allowed')
    loss = 1-(counts[3]/FOUNDERS)**(1/12)
    def residual(v):
        theta = (loss,*v)
        total = expected(theta).sum(axis=1)
        c = [np.log(total[d]/counts[d]) for d in sorted(counts) if d>3]
        r = [3*np.log(radius(total[d],theta)/radii[d]) for d in sorted(radii)]
        return np.array(c+r)
    opt = least_squares(residual, x0=[.098,.15,.22,10.],
                        bounds=([.001,.001,.001,.1],[.50,.65,.96,100.]),
                        max_nfev=1500, ftol=1e-11, xtol=1e-11)
    if not opt.success:
        raise RuntimeError(opt.message)
    return np.r_[loss,opt.x], opt.active_mask.tolist()


def simulate(theta, seed):
    """Track counts for each founder. Sample persistent 3D neural proxies at birth."""
    rng = np.random.default_rng([seed,1])
    spatial = np.random.default_rng([seed,2])
    s = np.ones(FOUNDERS,dtype=np.int64)
    a, n = np.zeros_like(s), np.zeros_like(s)
    history = []
    births, origin = [], []
    extinct, divisions = 0,0
    def save(day):
        size = s+a+n
        total = int(size.sum())
        history.append(dict(day=day,S=int(s.sum()),A=int(a.sum()),N=int(n.sum()),
                            total=total, lost=extinct, divisions=divisions,
                            clones=int(np.count_nonzero(size)), largest_clone=int(size.max()),
                            radius_um=float(radius(total,theta))))
    save(0)
    for step in range(4*END):
        l,b,c,o,e = rates(step*DT,theta)
        died = rng.binomial(s,l)
        split = rng.binomial(s-died,b/(1-l))
        commit = rng.binomial(s-died-split,c/(1-l-b))
        emit = rng.binomial(a,o)
        finish = rng.binomial(a-emit,e/(1-o))
        s += split-died-commit
        a += commit-finish
        new = emit+finish
        n += new
        extinct += int(died.sum())
        divisions += int(split.sum()+emit.sum())
        # Count non-dividing cells separately from the illustrative circuit sample.
        k = spatial.binomial(int(new.sum()), 1/4000)
        if k:
            idx = np.searchsorted(np.cumsum(new), spatial.integers(new.sum(),size=k),side='right')
            origin.extend(idx.tolist())
            births.extend([(step+1)*DT]*k)
        if (step+1)%4 == 0:
            save((step+1)//4)
    xyz = spatial.normal(size=(FOUNDERS,3))
    xyz /= np.linalg.norm(xyz,axis=1)[:,None]
    xyz *= spatial.random(FOUNDERS)[:,None]**(1/3)
    pos = xyz[origin] + spatial.normal(0,.07,(len(births),3))
    pos /= np.maximum(1,np.linalg.norm(pos,axis=1))[:,None]
    proxies = dict(born=np.array(births), founder=np.array(origin,dtype=int), pos=pos,
                   inhibitory=spatial.random(len(births))<.20)
    return history, proxies
