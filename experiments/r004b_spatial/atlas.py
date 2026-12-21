"""Training-only stage atlas. Anonymous pose uses unlabeled point sets exclusively."""
from itertools import product
import numpy as np
from scipy.optimize import linear_sum_assignment
from scipy.spatial.distance import cdist
from movies import neighbors


def rotation(x,y):
    u, _, vt = np.linalg.svd(x.T @ y)
    return u @ np.diag([1,1,np.linalg.det(u @ vt)]) @ vt


def named_pose(s, template):
    pairs = [(x,template[n]) for n,x in zip(s.names,s.x-s.x.mean(0)) if n in template]
    if len(pairs)<4:
        raise ValueError('Too few named anchors')
    return rotation(*map(np.array,zip(*pairs)))


def register(x, ref):
    """EmbAlign-inspired multi-start soft correspondence and proper rigid registration."""
    x, ref = x-x.mean(0), ref-ref.mean(0)
    a = np.linalg.svd(x,full_matrices=False)[2]
    b = np.linalg.svd(ref,full_matrices=False)[2]
    best = np.inf
    for signs in product([-1,1], repeat=3):
        r = a.T @ np.diag(signs) @ b
        if np.linalg.det(r)<0:
            continue
        for scale in (4., 2.5, 1.6, 1., .7):
            d = cdist(x@r,ref,'sqeuclidean')
            p = np.exp(-np.minimum(d/(2*scale**2),80))
            for _ in range(15):
                p /= p.sum(axis=0,keepdims=True)
                p /= p.sum(axis=1,keepdims=True)
            r = rotation(x, p@ref)
        cost = cdist(x@r,ref,'sqeuclidean')
        i,j = linear_sum_assignment(cost)
        error = cost[i,j].mean()
        if error<best:
            best = error
            assignment = np.full(len(x),-1,dtype=int)
            assignment[i]=j
            answer = r, assignment
    return answer


def template_for(train):
    s = train[0][0]
    template = dict(zip(s.names,s.x-s.x.mean(0)))
    for _ in range(3):
        rows = {}
        for s,_ in train:
            x = (s.x-s.x.mean(0)) @ named_pose(s,template)
            for n,p in zip(s.names,x):
                rows.setdefault(n,[]).append(p)
        template = {n: np.mean(a,axis=0) for n,a in rows.items() if len(a)>=len(train)*.2}
    return template


def infer(s, template):
    # Select the most frequent names at the landmark using only the training set.
    keys = list(template)
    r,idx = register(s.x,np.array(list(template.values())))
    return r,[keys[j] if j>=0 else None for j in idx]


class Atlas:
    def __init__(self, train, template):
        self.pools = {}
        self.template = template
        for s,y in train:
            r = named_pose(s, template)
            c = s.x.mean(0)
            for i,(n,g) in enumerate(zip(s.names,y)):
                if g is None:
                    continue
                self.pools.setdefault(n,[]).append((s.age[i],s.pace,(s.x[i]-c)@r,(g-c)@r))
        # Residual retention learned on fit movies only.
        num,den = 0.,0.
        for pool in self.pools.values():
            x = np.stack([p[2] for p in pool])
            y = np.stack([p[3].mean(0) for p in pool])
            num += ((x-x.mean(0))*(y-y.mean(0))).sum()
            den += ((x-x.mean(0))**2).sum()
        self.rho = float(np.clip(num/max(den,1e-9),0,1))

    def predict(self,s,r,names,retain):
        c = s.x.mean(0)
        sets = []
        for i,n in enumerate(names):
            if n not in self.pools:
                sets.append(s.x[i:i+1])
                continue
            pool = self.pools[n]
            # Match prefix stage, age and observed tempo, never future clock time.
            w = np.array([np.exp(-.5*((a-s.age[i])/2.5)**2-.5*((p-s.pace)/4)**2)
                          for a,p,_,_ in pool])
            w = w + 1e-6
            counts = [len(g) for _,_,_,g in pool]
            k = np.bincount(counts,weights=w).argmax()
            sel = np.flatnonzero(np.array(counts)==k)
            x = np.average([pool[j][2] for j in sel], axis=0,weights=w[sel])
            y = np.average([pool[j][3] for j in sel], axis=0,weights=w[sel])
            sets.append((y+retain*((s.x[i]-c)@r-x))@r.T+c)
        return sets


def mechanics(s):
    """Damped local flow, soft repulsion and confinement. Nuclear radii are proxies."""
    x = s.x
    j = neighbors(x)
    diff = x[:,None]-x[j]
    d = np.maximum(np.linalg.norm(diff,axis=2),1e-6)
    contact = (s.size[:,None]+s.size[j])/2
    repulse = (diff * (np.maximum(contact-d,0)/d)[:,:,None]).sum(axis=1)
    return .7*s.speed[j].mean(1) + .2*s.speed + .25*repulse - .012*(x-x.mean(0))
