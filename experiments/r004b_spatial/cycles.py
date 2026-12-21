"""Birth-time velocity task. This module never converts the law into fixed-horizon positions."""
import numpy as np
from scipy.optimize import minimize_scalar
from movies import completed, parent

PHI = (np.sqrt(5.)-1)/2


def observed(prefix,s,r):
    cache = {}
    rows = []
    for n,age in zip(s.names,s.age):
        if age!=0:
            continue
        p = parent(n)
        g = parent(p)
        for a in (g,p):
            if a not in cache:
                v = completed(prefix,a)
                cache[a] = None if v is None else v@r
        if cache[g] is not None and cache[p] is not None:
            rows.append((n,cache[g],cache[p]))
    return rows


def law(x,phi):
    return -(phi**3)*x[0]-(phi**2)*x[1]


class Cycles:
    def __init__(self,examples):
        # Each training example contains name, grandmother, mother, daughter.
        self.stats = {}
        for name in sorted({row[0] for row in examples}):
            a = np.array([row[1:] for row in examples if row[0]==name])
            if len(a)>=5 and (a.std(0,ddof=1)>1e-9).all():
                self.stats[name] = a.mean(0),a.std(0,ddof=1)
        self.phi, self.free = None,None
        if self.stats:
            z = np.array([(np.array(v)-self.stats[n][0])/self.stats[n][1]
                          for n,*v in examples if n in self.stats])
            a,b,y = z.transpose(1,0,2).reshape(3,-1)
            self.free = np.linalg.lstsq(np.stack([a,b],axis=1),y,rcond=None)[0]
            self.phi = minimize_scalar(lambda p:np.mean((law([a,b],p)-y)**2),
                                       bounds=(0.,1.),method='bounded').x

    def predict(self,rows):
        result = {}
        for n,g,p in rows:
            if n not in self.stats:
                continue
            m,sd = self.stats[n]
            x = (np.stack([g,p])-m[:2])/sd[:2]
            preds = dict(zero=np.zeros(3),M4=law(x,PHI),fitted=law(x,self.phi),free=self.free@x)
            result[n] = dict(mean=m[2].tolist(),sd=sd[2].tolist(),
                             forecasts={k:v.tolist() for k,v in preds.items()})
        return result
