"""Can locally learned spike-count regimes preserve quiet periods and intense episodes?"""
import numpy as np
import circuit

CUTS=(1,2,5,20)
METRICS=('events_s','active','high','variation','correlation')


def state(grid):
    return np.searchsorted(CUTS,grid.sum(1),side='right')


def fit(grid):
    if grid.shape!=(6000,16):
        raise ValueError('Learn on exactly 300 s of 50 ms bins')
    s=state(grid)
    k=len(CUTS)+1
    counts=np.bincount(s,minlength=k)
    freq=counts/counts.sum()
    pairs=np.zeros((k,k),int)
    np.add.at(pairs,(s[:-1],s[1:]),1)
    # One pseudo-transition, distributed like the training marginal.
    trans=(pairs+freq[None,:])/(pairs.sum(1)[:,None]+1)
    return dict(freq=freq,trans=trans,bank=[grid[s==i] for i in range(k)],
                final=int(s[-1]),mean=grid.mean(0))


def synth(model,rng,method):
    if method=='poisson':
        return rng.poisson(model['mean'],size=(6000,16))
    if method=='independent':
        s=rng.choice(5,6000,p=model['freq'])
    elif method=='markov':
        s=np.empty(6000,dtype=int)
        c=model['trans'].cumsum(1)
        last=model['final']
        for i,u in enumerate(rng.random(6000)):
            last=min(4,int(np.searchsorted(c[last],u,side='right')))
            s[i]=last
    else:
        raise ValueError(method)
    grid=np.zeros((6000,16),dtype=int)
    for j,pool in enumerate(model['bank']):
        ix=np.flatnonzero(s==j)
        if len(ix):
            grid[ix]=pool[rng.integers(len(pool),size=len(ix))]
    return grid


def proper_score(model,test):
    # Preceding bin is observed for each rolling forecast. No model refit.
    s=state(test)
    prev=np.r_[model['final'],s[:-1]]
    base=np.repeat(model['freq'][None,:],len(s),axis=0)
    chain=model['trans'][prev]
    result={}
    for name,p in [('independent',base),('markov',chain)]:
        result[name+'_active']=float(np.mean((1-p[:,0]-(s>0))**2))
        result[name+'_high']=float(np.mean((p[:,-1]-(s==4))**2))
    return result


def describe(grid):
    totals=grid.sum(1)
    v=circuit.summary(grid)
    return dict(events_s=float(totals.sum()/10),active=float(np.mean(totals>0)),
                high=float(np.mean(totals>=20)),variation=v['population_cv'],
                correlation=v['mean_pair_corr'])


def experiments(records):
    windows,scores,parameters=[],[],{}
    methods=('poisson','independent','markov')
    for ix,corner in enumerate(('TL','TR','BL','BR')):
        times=sorted([(i,b) for q,i,b in records if q==corner],key=lambda x:x[0])
        if [t[0] for t in times]!=list(range(60)):
            raise ValueError('Recording clock')
        grid=np.vstack([b for _,b in times])
        model=fit(grid[:6000])
        parameters[corner]={k:model[k].tolist() for k in ('freq','trans','mean')}
        test=grid[6000:]
        scores.append(dict(quadrant=corner,**proper_score(model,test)))
        def add(name,seed,g):
            for w,b in enumerate(g.reshape(30,200,16)):
                windows.append(dict(quadrant=corner,model=name,draw=seed,window=w,**describe(b)))
        add('recorded',0,test)
        for seed in range(101,113):
            for j,name in enumerate(methods):
                add(name,seed,synth(model,np.random.default_rng([seed,ix,j,305]),name))
    out={}
    for name in ('recorded',*methods):
        group=[r for r in windows if r['model']==name]
        def values(k):
            return [r[k] for r in group if r[k] is not None]
        row={k:float(np.median(values(k))) if values(k) else None for k in METRICS}
        row['windows']=len(group)
        row['valid_corr']=len(values('correlation'))
        row['events_p90']=float(np.percentile(values('events_s'),90))
        row['mean_active']=float(np.mean(values('active')))
        row['mean_high']=float(np.mean(values('high')))
        out[name]=row
    # Save simulated-window diagnostics and aggregate reference values only.
    return [r for r in windows if r['model']!='recorded'],scores,parameters,dict(
        windows=out,brier={k:float(np.mean([r[k] for r in scores]))
                        for k in scores[0] if k!='quadrant'})
