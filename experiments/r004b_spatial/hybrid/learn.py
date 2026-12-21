"""Training-only calibration of graph corrections to the adjusted atlas."""
import numpy as np
from scipy.optimize import minimize
from atlas import Atlas, template_for, infer, named_pose
from exchange.methods import network, tokens, pairing
from models import targets, decode
from movies import neighbors
from sources import require

ARMS = ('atlas','graph','timing','hybrid','no_motion','half','blend','ridge','atlas_graph')


def inner_parts(keys):
    require(len(keys) == len(set(keys)) == 56, 'Expected 56 unique training movies')
    for i in range(0, 56, 14):
        yield keys[:i]+keys[i+14:], keys[i:i+14]


def movement(cases, k):
    s, (hist, mask) = cases[k]
    idx = neighbors(s.x)
    columns = []
    for j in (1,2,4,8):
        v = (s.x-hist[:,-1-j])*(mask[:,-1-j,None] == 1)
        columns.extend([v, v[idx].mean(1)])
    return np.stack(columns, axis=-1)


def centers(sets):
    return np.stack([g.mean(0) if g is not None else np.full(3,np.nan) for g in sets])


def base_models(cases, train, held):
    require(set(train).isdisjoint(held), 'Held-out movie in fit')
    data = [(cases[k][0], y) for k,y in train.items()]
    template = template_for(data)
    atlas = Atlas(data, template)
    poses = {k:infer(cases[k][0],template) for k in [*train,*held]}
    labels = {k:targets(cases[k][0],poses[k][0],y) for k,y in train.items()}
    result = {}
    for k in held:
        s = cases[k][0]
        r,ids = poses[k]
        sets = atlas.predict(s,r,ids,atlas.rho)
        result[k] = dict(atlas=sets, pose=named_pose(s,template), A=centers(sets))
    for timing, label in ((False,'G'),(True,'T')):
        def features(k):
            s,h = cases[k]
            return tokens(s,poses[k][0],h,9,timing)
        samples = [(features(k),*labels[k]) for k in train]
        net = network('M6',9).fit(samples)
        for k in held:
            s = cases[k][0]
            r = poses[k][0]
            out,_ = net.forward(features(k))
            result[k][label] = s.x + out[:,:3] @ r.T
            result[k][label+'_sets'] = decode(s,r,out)
    return result,set(atlas.pools)


def bounded_fit(x,y,w):
    """One distance per nucleus, with total weight 1 per movie before normalization."""
    def fn(coef):
        diff = x @ coef - y
        norm = np.sqrt((diff*diff).sum(1) + 1e-16)
        return w @ norm, np.einsum('i,ij,ijk->k',w/norm,diff,x)
    opt = minimize(fn,np.full(x.shape[-1],.5),method='L-BFGS-B',jac=True,
                   bounds=[(0.,1.)]*x.shape[-1],options={'ftol':1e-13,'gtol':1e-9,'maxls':60})
    require(opt.success, 'Fit failed: '+str(opt.message))
    return opt.x


def calibrate(cases, training):
    keys = list(training)
    held_preds = {}
    for fit, held in inner_parts(keys):
        pred,_ = base_models(cases,{k:training[k] for k in fit},held)
        require(set(held_preds).isdisjoint(pred), 'Duplicate prediction')
        held_preds.update(pred)
    require(set(held_preds)==set(keys), 'Incomplete inner forecasts')
    xx,yy,ww,vv = [],[],[],[]
    for k in keys:
        m = held_preds[k]
        y = centers(training[k])
        valid = np.isfinite(y).all(1)
        require(valid.any(),'No targets for calibration')
        xx.append(np.stack([m['T']-m['A'],m['G']-m['T']],axis=-1)[valid])
        yy.append((y-m['A'])[valid])
        ww.append(np.full(valid.sum(), 1./(len(keys)*valid.sum())))
        vv.append(movement(cases,k)[valid])
    x,y,w,v = map(np.concatenate,(xx,yy,ww,vv))
    a,b = bounded_fit(x,y,w)
    a0, = bounded_fit(x[:,:,:1],y,w)
    blend, = bounded_fit(x.sum(2,keepdims=True),y,w)
    gram = np.einsum('i,ijk,ijl->kl',w,v,v)
    rhs = np.einsum('i,ijk,ij->k',w,v,y)
    ridge = np.linalg.solve(gram+.01*np.eye(8),rhs)
    return dict(a=float(a),b=float(b),timing=float(a0),blend=float(blend),ridge=ridge)


def combine(p,fit,v):
    a,t,g = p['A'],p['T'],p['G']
    anchor = a+fit['a']*(t-a)
    correction = fit['b']*(g-t)
    return dict(atlas=a, graph=g, timing=t, hybrid=anchor+correction,
                no_motion=a+fit['timing']*(t-a), half=.5*(a+g),
                blend=a+fit['blend']*(g-a), ridge=a+v@fit['ridge'],
                atlas_graph=a), anchor, correction


def recenter(sets, points):
    require(len(sets)==len(points),'Wrong founder count')
    return [p+(g-g.mean(0)) for g,p in zip(sets,points)]


def swap(anchor,donor,home_pose,donor_pose):
    return anchor + donor @ donor_pose @ home_pose.T


def make_pairs(cases, train, held, support, aux):
    limit = float(.25*np.std([cases[k][0].pace for k in train],ddof=1))
    records = {k:(len(cases[k][0].names),cases[k][0].pace) for k in held}
    result = []
    for k,l in pairing(records,limit):
        left,right = cases[k][0].names,cases[l][0].names
        common = sorted(set(left)&set(right)&support)
        require(bool(common), 'No shared identities')
        ia,ib = [left.index(n) for n in common],[right.index(n) for n in common]
        a,b = aux[k],aux[l]
        x = swap(a['anchor'][ia], b['motion'][ib], a['pose'], b['pose'])
        y = swap(b['anchor'][ib], a['motion'][ia], b['pose'], a['pose'])
        result.append(dict(keys=[k,l],idx=[ia,ib],swapped=[x,y]))
    return result


def fit_fold(cases,training,held):
    require(not set(training)&set(held), 'Outer overlap')
    weights = calibrate(cases,training)
    pred,support = base_models(cases,training,held)
    movies,aux = {},{}
    for k in held:
        p = pred[k]
        s = cases[k][0]
        pts,anchor,delta = combine(p,weights,movement(cases,k))
        require(set(pts)==set(ARMS) and all(np.isfinite(x).all() for x in pts.values()),
                'Invalid forecasts')
        aux[k] = dict(anchor=anchor,motion=delta,pose=p['pose'])
        movies[k] = dict(t=s.t,names=s.names,points=pts,atlas_sets=p['atlas'],
                         graph_sets=p['G_sets'],timing_sets=p['T_sets'])
    return dict(train=list(training),held=held,weights=weights,movies=movies,
                pairs=make_pairs(cases,training,held,support,aux))
