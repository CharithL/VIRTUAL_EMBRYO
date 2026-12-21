"""Small fully trainable CPU predictors with explicit gradients and a shared output contract."""
import numpy as np
from scipy.special import expit
from sources import require

ARMS = ('linear','gru','graph','stgraph','transformer','mechanical','world')
WIDTH = dict(linear=0,gru=26,graph=24,stgraph=24,transformer=20,mechanical=24,world=20)
SEED = 4005
EPOCHS = 4


def mean_message(x,edges):
    return x[edges].mean(axis=1)


def scatter(g,idx,n):
    # Sum edge gradients, including repeated destinations.
    channels = g.shape[-1]
    key = idx.reshape(-1,1)*channels + np.arange(channels)
    return np.bincount(key.ravel(),weights=g.ravel(),minlength=n*channels).reshape(
        n,channels).astype(g.dtype)


def recurrent(z,w):
    """Reset-after GRU. Final state plus reverse mode through all nine frames."""
    n,t,d = z.shape
    size = w['hidden'].shape[0]
    x = (z.reshape(-1,d)@w['input']).reshape(n,t,3*size).transpose(1,0,2).copy()
    h = np.zeros((n,size),dtype=z.dtype)
    tape = []
    for q in x:
        a = h@w['hidden']
        gates = expit(q[:,:2*size]+a[:,:2*size])
        r,u = gates[:,:size],gates[:,size:]
        v = np.tanh(q[:,2*size:]+r*a[:,2*size:])
        tape.append((h,r,u,v,a[:,2*size:]))
        h = u*h+(1-u)*v

    def backward(dh):
        du = np.zeros_like(w['hidden'])
        dx = np.empty_like(x)
        for j in reversed(range(t)):
            prev,r,u,v,b = tape[j]
            dv = dh*(1-u)*(1-v*v)
            dx[j,:,:size] = dv*b*r*(1-r)
            dx[j,:,size:2*size] = dh*(prev-v)*u*(1-u)
            dx[j,:,2*size:] = dv
            da = dx[j].copy()
            da[:,2*size:] *= r
            du += prev.T@da
            dh = dh*u+da@w['hidden'].T
        return dict(input=z.reshape(-1,d).T@dx.transpose(1,0,2).reshape(n*t,-1),hidden=du)
    return h,backward


def norm(x):
    d = x-x.mean(1,keepdims=True)
    inv = 1/np.sqrt((d*d).mean(1,keepdims=True)+1e-5)
    y = d*inv
    def backward(g):
        return inv*(g-g.mean(1,keepdims=True)-y*(y*g).mean(1,keepdims=True))
    return y,backward


def attention(x,w,key,idx=None):
    """Two heads, latest-frame query or a separate neighbourhood for each current node."""
    temporal = idx is None
    a = x[:,-1,:] if temporal else x
    n,width = a.shape
    h = width//2
    length = x.shape[1] if temporal else idx.shape[1]
    flat = x.reshape(-1,width)
    query = (a@w[key+'q']).reshape(n,2,h)
    keys = flat@w[key+'kv']
    bag = keys.reshape(n,length,2,2,h) if temporal else keys[idx].reshape(n,length,2,2,h)
    k,v = bag[:,:,0],bag[:,:,1]
    scale = h**-.5
    logits = np.einsum('nhd,nlhd->nlh',query,k)*scale
    p = np.exp(logits-logits.max(1,keepdims=True))
    p /= p.sum(1,keepdims=True)
    val = np.einsum('nlh,nlhd->nhd',p,v).reshape(n,width)
    y,bp = norm(a+val@w[key+'o'])

    def backward(g):
        dh = bp(g)
        grad = {key+'o':val.T@dh}
        dv = (dh@w[key+'o'].T).reshape(n,2,h)
        dp = np.einsum('nhd,nlhd->nlh',dv,v)
        dl = p*(dp-(dp*p).sum(1,keepdims=True))*scale
        dq = np.einsum('nlh,nlhd->nhd',dl,k).reshape(n,width)
        dkv = np.empty_like(bag)
        dkv[:,:,0] = dl[:,:,:,None]*query[:,None]
        dkv[:,:,1] = p[:,:,:,None]*dv[:,None]
        dkv = dkv.reshape(-1,2*width)
        if not temporal:
            dkv = scatter(dkv,idx,n)
        grad[key+'kv'] = flat.T@dkv
        grad[key+'q'] = a.T@dq
        res = dh+dq@w[key+'q'].T
        dx = (dkv@w[key+'kv'].T).reshape(x.shape)
        if temporal:
            dx[:,-1,:] += res
        else:
            dx += res
        return dx,grad
    return y,backward


class Net:
    def __init__(self,arm,dtype=np.float32):
        require(arm in ARMS,'Unknown model')
        self.arm = arm
        self.width = h = WIDTH[arm]
        rng = np.random.default_rng(SEED)
        shapes = {}
        if arm=='linear':
            shapes['out'] = (117,7)
        else:
            if arm in ('gru','stgraph'):
                shapes.update(input=(13,3*h),hidden=(h,3*h))
            elif arm=='transformer':
                shapes['input'] = (13,h)
                for tag in ('time','space'):
                    shapes[tag+'q'] = (h,h)
                    shapes[tag+'kv'] = (h,2*h)
                    shapes[tag+'o'] = (h,h)
            else:
                shapes['input'] = (117,h)
            if arm in ('graph','stgraph','mechanical','world'):
                shapes['msg'] = (h,h)
            if arm=='world':
                shapes['memory'] = (h+7,h)
            shapes.update(ff=(h,h),out=(h,7))
        self.w = {k:rng.normal(0,.65/np.sqrt(u),(u,v)).astype(dtype)
                  for k,(u,v) in shapes.items()}
        self.w['bias'] = np.zeros((1,7),dtype=dtype)
        self.w['bias'][0,6] = -3.5
        if arm=='linear':
            # Zero separation is a cusp of the unordered-pair loss.
            # Break that tie without biasing centre motion or split odds.
            self.w['out'][:,:3] = 0.
            self.w['out'][:,3:6] *= .1
            self.w['out'][:,6] = 0.

    def forward(self,z,edges,prior,memory=None):
        w,arm = self.w,self.arm
        n = len(z)
        flat = z.reshape(n,-1)
        if arm=='linear':
            out = flat@w['out']+w['bias']
            return out,None,lambda g,_:(dict(out=flat.T@g,bias=g.sum(0,keepdims=True)),None)
        if arm in ('gru','stgraph'):
            h,rback = recurrent(z,w)
        elif arm=='transformer':
            inp = z.reshape(-1,13)
            time,tback = attention((inp@w['input']).reshape(n,9,-1),w,'time')
            idx = np.column_stack((np.arange(n),edges))
            h,sback = attention(time,w,'space',idx)
        else:
            h = np.tanh(flat@w['input'])
        if 'msg' in w:
            msg = mean_message(h,edges)
            q = h+msg@w['msg']
            if arm=='world' and memory is not None:
                q += memory@w['memory']
            a = np.tanh(q)
        else:
            a = h
        b = np.tanh(a@w['ff'])
        out = (a+b)@w['out']+w['bias']
        if arm=='mechanical':
            out[:,:3] += prior
        state = None
        if arm=='world':
            state = np.column_stack((a,out[:,:6],expit(out[:,6])))

        def backward(d,extra=None):
            if extra is not None:
                d = d.copy()
                d[:,:6] += extra[:,self.width:-1]
                p = state[:,-1]
                d[:,6] += extra[:,-1]*p*(1-p)
            grad = dict(out=(a+b).T@d,bias=d.sum(0,keepdims=True))
            g = d@w['out'].T
            db = g*(1-b*b)
            grad['ff'] = a.T@db
            da = g+db@w['ff'].T
            if extra is not None:
                da += extra[:,:self.width]
            previous = None
            if 'msg' in w:
                dq = da*(1-a*a)
                grad['msg'] = msg.T@dq
                if arm=='world':
                    grad['memory'] = (memory.T@dq if memory is not None
                                      else np.zeros_like(w['memory']))
                    if memory is not None:
                        previous = dq@w['memory'].T
                dm = (dq@w['msg'].T)/edges.shape[1]
                dh = dq+scatter(np.repeat(dm,edges.shape[1],axis=0),edges,n)
            else:
                dh = da
            if arm in ('gru','stgraph'):
                grad.update(rback(dh))
            elif arm=='transformer':
                dt,sg = sback(dh)
                di,tg = tback(dt)
                grad.update(sg)
                grad.update(tg)
                grad['input'] = inp.T@di.reshape(-1,self.width)
            else:
                grad['input'] = flat.T@(dh*(1-h*h))
            return grad,previous
        return out,state,backward


def objective(y,target,valid):
    p = target[:,6]
    sign = np.where((y[:,3:6]*target[:,3:6]).sum(1)<0,-1.,1.).astype(y.dtype)
    g = y.copy()
    g[:,:3] -= target[:,:3]
    g[:,3:6] = (g[:,3:6]-target[:,3:6]*sign[:,None])*p[:,None]
    loss = .5*(g[:,:6]**2).sum(1)+np.logaddexp(0.,y[:,6])-p*y[:,6]
    g[:,6] = expit(y[:,6])-p
    weight = valid.astype(y.dtype)/max(1,int(valid.sum()))
    return loss@weight,g*weight[:,None]


def inherit(state,origin):
    if state is None:
        return None
    mem = state[np.maximum(origin,0)]
    mem[origin<0] = 0.
    return mem


def block_loss(net,frames):
    tape = []
    state,loss = None,0.
    for z,edges,prior,origin,target,valid in frames:
        y,state,back = net.forward(z,edges,prior,inherit(state,origin))
        cost,d = objective(y,target,valid)
        tape.append((back,d,origin,len(z)))
        loss += cost
    gradients = {}
    carry = None
    for j in reversed(range(len(tape))):
        back,d,ori,n = tape[j]
        dg,prev = back(d,carry)
        for k,v in dg.items():
            if k in gradients:
                gradients[k] += v
            else:
                gradients[k] = v
        if prev is not None:
            keep = ori>=0
            carry = scatter(prev[keep],ori[keep],tape[j-1][3])
        else:
            carry = None
    return loss/len(tape),{k:v/len(tape) for k,v in gradients.items()}


class Adam:
    def __init__(self,net):
        self.m = {k:np.zeros_like(w) for k,w in net.w.items()}
        self.v = {k:np.zeros_like(w) for k,w in net.w.items()}
        self.step = 0

    def apply(self,net,grad,lr):
        self.step += 1
        for k,w in net.w.items():
            g = np.clip(grad[k],-1.,1.)
            self.m[k] = .9*self.m[k]+.1*g
            self.v[k] = .999*self.v[k]+.001*g*g
            w -= (lr/(1-.9**self.step))*self.m[k]/(np.sqrt(self.v[k]/(1-.999**self.step))+1e-8)
