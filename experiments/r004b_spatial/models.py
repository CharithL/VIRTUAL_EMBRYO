"""Small CPU-only, fully trainable set predictors using NumPy and explicit gradients."""
import numpy as np
from scipy.special import expit, softmax
from movies import neighbors
from atlas import mechanics


def features(s, r, current=False):
    # Each token is one frame on a prefix track. The graph uses no names or row indices.
    x = (s.x-s.x.mean(0)) @ r
    d = (s.hist-s.x[:,None]) @ r
    age = (s.age[:,None]-np.arange(4,-1,-1))/10
    mask = s.same
    if current:
        d = np.zeros_like(d)
        mask = np.ones_like(mask)
        age = np.zeros_like(age)
    def repeat(a):
        return np.broadcast_to(a,(len(x),5))
    fields = [(x[:,None]+d)/12., d/3., np.stack([
        mask, age, repeat(np.arange(-4,1)/4),repeat(s.size[:,None]/5),
        repeat(0. if current else s.pace/20),repeat(len(x)/50.),repeat(1.)
    ],axis=2)]
    z = np.concatenate(fields,axis=2)
    j = neighbors(x)
    adj = np.zeros((len(x),len(x)))
    adj[np.arange(len(x))[:,None],j] = 1/j.shape[1]
    return z,adj,mechanics(s)@r


def targets(s,r,y):
    t = np.zeros((len(y),7))
    keep = np.zeros(len(y),bool)
    for i,g in enumerate(y):
        if g is None:
            continue
        keep[i] = True
        t[i,:3] = (g.mean(0)-s.x[i])@r
        if len(g)==2:
            t[i,3:6] = (g[0]-g[1])@r/2
            t[i,6] = 1
    return t,keep


def decode(s,r,out):
    c = s.x + out[:,:3]@r.T
    v = out[:,3:6]@r.T
    return [np.stack([p-d,p+d]) if logit>=0 else p[None]
            for p,d,logit in zip(c,v,out[:,6])]


def objective(out,t,keep):
    # Permutation-invariant paired offsets. BCE for division, squared nominal µm for motion.
    z = out[:,3:6]
    sign = np.where((z*t[:,3:6]).sum(1)<0,-1.,1.)
    diff = np.c_[out[:,:3]-t[:,:3],(z-sign[:,None]*t[:,3:6])*t[:,6:7]]
    loss = .5*(diff*diff).sum(1)+np.logaddexp(0.,out[:,6])-out[:,6]*t[:,6]
    w = keep/max(1,keep.sum())
    return w@loss, np.c_[diff,expit(out[:,6])-t[:,6]]*w[:,None]


def attention(h,w):
    """Single-head scaled self-attention, residual connection and bounded output."""
    kdim = h.shape[-1]**-.5
    q,k,v = np.split(h@w,3,axis=-1)
    a = softmax((q@k.swapaxes(-1,-2))*kdim,axis=-1)
    z = np.tanh(h+a@v)
    def backward(g):
        dy = g*(1-z*z)
        da = dy@v.swapaxes(-1,-2)
        ds = (da-(da*a).sum(-1,keepdims=True))*a*kdim
        all_grad = np.concatenate([ds@k,ds.swapaxes(-1,-2)@q,a.swapaxes(-1,-2)@dy],axis=-1)
        gw = h.reshape(-1,h.shape[-1]).T@all_grad.reshape(-1,w.shape[-1])
        return dy+all_grad@w.T,gw
    return z,backward


class Network:
    def __init__(self, family, n=13, width=24):
        self.family = family
        self.rng = np.random.default_rng(4004)
        shapes = dict(inp=(n,width),ff=(width,width),out=(width,7),bias=(1,7))
        if family=='M6':
            shapes.update(msg=(width,width),inp=(n*5,width))
        else:
            shapes.update(time=(width,width*3),space=(width,width*3))
        self.w = {k:self.rng.normal(0,.65/np.sqrt(a),(a,b)) for k,(a,b) in shapes.items()}
        self.w['bias'][:]=0
        self.w['bias'][0,6]=-2.

    def forward(self, data):
        z,adj,mech = data
        w = self.w
        if self.family=='M6':
            flat = z.reshape(len(z),-1)
            h = np.tanh(flat@w['inp'])
            a = np.tanh(h + adj@h@w['msg'])
        else:
            h = np.tanh(z@w['inp'])
            tok,bt = attention(h,w['time'])
            a,bs = attention(tok[:,-1],w['space'])
        b = np.tanh(a@w['ff'])
        out = (a+b)@w['out']+w['bias']
        if self.family=='M8':
            out[:,:3] += mech

        def backward(d):
            grad = dict(out=(a+b).T@d,bias=d.sum(0,keepdims=True))
            db = d@w['out'].T
            g = db*(1-b*b)
            grad['ff'] = a.T@g
            da = db+g@w['ff'].T
            if self.family=='M6':
                dp = da*(1-a*a)
                grad['msg'] = (adj@h).T@dp
                dh = dp+adj.T@dp@w['msg'].T
                grad['inp'] = flat.T@(dh*(1-h*h))
            else:
                dt,grad['space'] = bs(da)
                dg = np.zeros_like(tok)
                dg[:,-1] = dt
                dh,grad['time'] = bt(dg)
                grad['inp'] = z.reshape(-1,z.shape[-1]).T@(dh*(1-h*h)).reshape(-1,h.shape[-1])
            return grad
        return out,backward

    def fit(self, train, epochs=24):
        m = {k:np.zeros_like(v) for k,v in self.w.items()}
        v = {k:np.zeros_like(g) for k,g in m.items()}
        step = 0
        for _ in range(epochs):
            for i in self.rng.permutation(len(train)):
                x,t,keep = train[i]
                y,bp = self.forward(x)
                _,d = objective(y,t,keep)
                step += 1
                for k,g in bp(d).items():
                    m[k] = .9*m[k]+.1*g
                    v[k] = .999*v[k]+.001*g*g
                    self.w[k] -= .002*(m[k]/(1-.9**step))/(np.sqrt(v[k]/(1-.999**step))+1e-8)
        return self
