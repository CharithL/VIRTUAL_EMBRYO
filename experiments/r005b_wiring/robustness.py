"""Paired class resampling of frozen forecasts, conditional on each specimen."""
from sources import np,require

DRAWS = 2000
SEED = 5002
MIN_AP = 0.010
MIN_SENDER_AP = 0.010
PRIMARY = ('combined','network')
CONTRASTS = (PRIMARY,('expanded','reference'),('network','reference'))
METRICS = ('ap','sender_ap','brier','log_loss')


def ratio(x,y):
    return np.divide(x,y,out=np.full_like(x,np.nan,dtype=float),where=y>0)


def weighted_ap(y,p,w):
    """Rows of w are paired nonnegative multiplicities. Ties enter together."""
    order = np.argsort(-p,kind='stable')
    last = np.flatnonzero(np.r_[np.diff(p[order])!=0,True])
    wt = w[:,order]
    total = np.cumsum(wt,axis=1)[:,last]
    tp = np.cumsum(wt*y[order],axis=1)[:,last]
    precision = np.divide(tp,total,out=np.zeros_like(tp,dtype=float),where=total>0)
    gain = np.diff(tp,axis=1,prepend=0.)
    result = ratio((gain*precision).sum(axis=1),tp[:,-1])
    result[tp[:,-1]==total[:,-1]] = np.nan
    return result


def weights(m,i,j):
    """Resample each class once for both roles. A within-class edge gets one factor."""
    return m[:,i]*np.where(i==j,1,m[:,j])


def draws(k):
    rng = np.random.Generator(np.random.PCG64(SEED))
    return np.vstack([np.ones((1,k)),1-np.eye(k),
                      rng.multinomial(k,np.full(k,1/k),size=DRAWS)])


def score_draws(pairs,y,prob,roster):
    classes = sorted({roster[n][0] for pair in pairs for n in pair})
    k = len(classes)
    require(k>=1,'Cannot resample zero classes')
    ci = {c:i for i,c in enumerate(classes)}
    i,j = np.array([[ci[roster[n][0]] for n in pair] for pair in pairs]).T
    m = draws(k)
    pre = np.array([a for a,b in pairs])
    senders = [np.flatnonzero(pre==a) for a in np.unique(pre)]
    senders = [idx for idx in senders if 0<y[idx].sum()<len(idx)]
    result = {}
    for name,p in prob.items():
        stats = np.full((len(m),4),np.nan)
        q = np.clip(p,1e-12,1-1e-12)
        loss = np.column_stack(((p-y)**2,-(y*np.log(q)+(1-y)*np.log1p(-q))))
        for start in range(0,len(m),64):
            sl = slice(start,start+64)
            w = weights(m[sl],i,j)
            stats[sl,0] = weighted_ap(y,p,w)
            stats[sl,2:] = ratio(w@loss,w.sum(1)[:,None])
        numerator = np.zeros(len(m))
        denominator = np.zeros(len(m))
        for idx in senders:
            local = weighted_ap(y[idx],p[idx],weights(m,i[idx],j[idx]))
            copies = m[:,i[idx[0]]]
            good = np.isfinite(local)
            numerator[good] += local[good]*copies[good]
            denominator[good] += copies[good]
        stats[:,1] = ratio(numerator,denominator)
        stats[~np.isfinite(stats[:,0]),:] = np.nan
        result[name] = stats
    return k,result


def summarize(animal,pairs,y,prob,roster):
    needed = sorted({name for contrast in CONTRASTS for name in contrast})
    if len(y):
        k,scores = score_draws(pairs,y,{name:prob[name] for name in needed},roster)
    else:
        k = 0
        scores = {name:np.full((1+DRAWS,4),np.nan) for name in needed}
    out = []
    for a,b in CONTRASTS:
        diff = scores[a]-scores[b]
        for col,metric in enumerate(METRICS):
            point = diff[0,col]
            values = diff[k+1:,col]
            valid = values[np.isfinite(values)]
            deleted = diff[1:k+1,col]
            usable = deleted[np.isfinite(deleted)]
            lo,hi = [None,None]
            if len(valid)>=.95*DRAWS:
                lo,hi = map(float,np.quantile(valid,[.025,.975],method='linear'))
            out.append(dict(animal=animal,model=a,reference=b,metric=metric,
                delta=float(point) if np.isfinite(point) else None,low95=lo,high95=hi,
                draws=DRAWS,valid_draws=len(valid),seed=SEED,classes=k,
                deletions_valid=len(usable),deletions_min=float(usable.min()) if len(usable) else None,
                deletions_max=float(usable.max()) if len(usable) else None,
                sign_flips=int((point*usable<0).sum()) if np.isfinite(point) else None))
    return out


def verdict(contrast,intervals):
    """Use original, unrounded metric differences for point gates."""
    bounds = {x['metric']:x for x in intervals if x['animal']==contrast['animal'] and
              (x['model'],x['reference'])==PRIMARY}
    if any(contrast['delta_'+k] is None or k not in bounds or bounds[k]['low95'] is None
           for k in METRICS):
        return 'Inconclusive'
    for key,row in bounds.items():
        require(np.isclose(contrast['delta_'+key],row['delta'],atol=1e-10,rtol=0),
                'Resampling point mismatch for '+key)
    if (contrast['delta_ap']>=MIN_AP and contrast['delta_sender_ap']>=MIN_SENDER_AP and
        bounds['ap']['low95']>0 and bounds['sender_ap']['low95']>0 and
        contrast['delta_brier']<=0 and contrast['delta_log_loss']<=0):
        return 'Pass'
    return 'Criterion unmet'
