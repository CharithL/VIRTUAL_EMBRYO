"""The population clock uses 6-hour steps. The mechanical clock uses days."""
import numpy as np
from scipy.optimize import least_squares
from scipy.spatial.distance import cdist

END = 105
FOUNDERS = 24000
TARGET_UNITS = 240
KEYS = ('loss','birth','commitment','exit','radius_scale','crowding_millions')


def rates(day,total,t):
    loss,birth,c,e,_,k = t
    if day < 3:
        return loss,0.,0.,0.,0.
    if day < 11:
        return 0.,birth,0.,0.,0.
    # A phenomenological brake on division. No discontinuity on day 42.
    space = 1/(1+(total/(1e6*k))**2)
    return 0., .5*c*space, c, .24*space, e


def mean_path(t):
    s,a,n = float(FOUNDERS),0.,0.
    history = [(s,a,n)]
    for step in range(END*4):
        l,b,c,o,e = rates(step/4,s+a+n,t)
        s,a,n = s*(1-l+b-c), a*(1-e)+s*c, n+(o+e)*a
        if (step+1)%4==0:
            history.append((s,a,n))
    return np.array(history)


def radii(t, path):
    return np.cbrt(path.sum(axis=1))*t[4]


def fit(counts, sizes):
    if not counts or not sizes or max(counts)>21 or max(sizes)>42:
        raise ValueError('Fit H9 data only through days 21 (counts) and 42 (radii)')
    loss = 1-(counts[3]/FOUNDERS)**(1/12)
    def error(v):
        t = (loss,*v)
        p = mean_path(t)
        r = radii(t,p)
        return [np.log(p[d].sum()/counts[d]) for d in sorted(counts) if d>3]+[
                3*np.log(r[d]/sizes[d]) for d in sorted(sizes)]
    res = least_squares(error,[.11,.04,.02,9.,5.],
            bounds=([.001,.001,.002,.5,.25],[.45,.4,.12,50,25]),max_nfev=1500,
            ftol=1e-10,xtol=1e-10,gtol=1e-10)
    if not res.success:
        raise RuntimeError(res.message)
    return np.r_[loss,res.x], [k for k,b in zip(KEYS[1:],res.active_mask) if b]


def lineage(t,seed):
    """Counts per founder. Neural groups are a persistent sample of terminal births."""
    rng = np.random.default_rng([seed,1])
    geom = np.random.default_rng([seed,2])
    prob = min(1.,TARGET_UNITS/mean_path(t)[42,2])
    s = np.ones(FOUNDERS,dtype=np.int64)
    a,n = np.zeros_like(s),np.zeros_like(s)
    born,origin,history = [],[],[]
    divisions,lost = 0,0
    def save(day):
        total = int(s.sum()+a.sum()+n.sum())
        if total!=FOUNDERS+divisions-lost:
            raise ArithmeticError('Lineage accounting')
        history.append(dict(day=day,total=total,S=int(s.sum()),A=int(a.sum()),N=int(n.sum()),
            founders_alive=int(np.count_nonzero(s+a+n)),divisions=divisions,lost=lost,
            radius_um=float(t[4]*np.cbrt(total))))
    save(0)
    for i in range(END*4):
        l,b,c,o,e = rates(i/4,int(s.sum()+a.sum()+n.sum()),t)
        died = rng.binomial(s,l)
        split = rng.binomial(s-died,b/(1-l))
        commit = rng.binomial(s-died-split,c/(1-l-b))
        emit = rng.binomial(a,o)
        mature = rng.binomial(a-emit,e/(1-o))
        s += split-commit-died
        a += commit-mature
        new = emit+mature
        n += new
        divisions += int(split.sum()+emit.sum())
        lost += int(died.sum())
        # Thin each family's births without replacement.
        if new.any():
            ix = np.flatnonzero(new)
            picks = np.repeat(ix,geom.binomial(new[ix],prob))
            origin.extend(picks.tolist())
            born.extend([(i+1)/4]*len(picks))
        if (i+1)%4==0:
            save((i+1)//4)
    loc = geom.normal(size=(FOUNDERS,3))
    loc *= (geom.random(FOUNDERS)**(1/3)/np.linalg.norm(loc,axis=1))[:,None]
    xyz = loc[origin] + geom.normal(0,.06,size=(len(origin),3))
    xyz /= np.maximum(1,np.linalg.norm(xyz,axis=1))[:,None]
    return history,dict(born=np.array(born),inhibitory=geom.random(len(born))<.2,
                        founder=np.array(origin,dtype=int),start=xyz)


def relax(xyz,radius):
    """One overdamped relaxation step for soft groups inside a growing sphere."""
    n = len(xyz)
    if n<2:
        return xyz.copy(),0,0.
    # Nominal contact distance in micrometres. Equal and opposite pair forces.
    width = 1.2*radius/np.cbrt(n)
    distances = cdist(xyz,xyz)
    i,j = np.where(np.triu(distances<width,1))
    delta = xyz[i]-xyz[j]
    gap = distances[i,j]
    unit = delta/np.maximum(gap,1e-10)[:,None]
    unit[gap==0] = [1,0,0]
    push = .16*(width-gap)[:,None]*unit
    dx = np.zeros_like(xyz)
    np.add.at(dx,i,push)
    np.add.at(dx,j,-push)
    dx /= np.maximum(1,np.linalg.norm(dx,axis=1)/12.)[:,None]
    new = xyz+dx
    new /= np.maximum(1,np.linalg.norm(new,axis=1)/radius)[:,None]
    return new,len(i),float(np.mean(np.linalg.norm(new-xyz,axis=1)))


def positions(p,h):
    path = []
    xyz = np.empty((0,3))
    old_radius = h[0]['radius_um']
    for r in h:
        day,rad = r['day'],r['radius_um']
        n = int((p['born']<=day).sum())
        xyz = np.vstack((xyz*(rad/old_radius),rad*p['start'][len(xyz):n]))
        xyz,pairs,shift = relax(xyz,rad)
        path.append((xyz,pairs,shift))
        old_radius = rad
    return path
