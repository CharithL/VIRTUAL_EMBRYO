"""Paired analyses with real organoid measurements. Each dataset retains its own clock."""
import hashlib
from urllib.request import urlopen
import numpy as np
from scipy.io import loadmat
from scipy.spatial.distance import cdist

BASE=('https://raw.githubusercontent.com/TatsuyaOsaki/network-analysis-organoid-imaging/'
      '67ec054d6a0552e28a74e9c3323590a91b5515ec/Matlab/example_data/CO_calcium_activity/suite2p/')
FILES={
 'osaki.mat':('Processed_Data.mat','2e5a38e0f6d289dc52ffeff59e650a5edfb960c930b69f0c6ace6b33cec7c64f'),
 'osaki-fall.mat':('plane0/Fall.mat','562a7b4da9294266eb0a025b423262587f17ae7f545ec9709b82adc4d40ef607')}


def calcium(folder,fetch=False):
    for name,(suffix,sha) in FILES.items():
        p=folder/name
        if fetch and not p.exists():
            with urlopen(BASE+suffix,timeout=120) as f:
                data=f.read()
        else:
            data=p.read_bytes()
        if hashlib.sha256(data).hexdigest()!=sha:
            raise ValueError('Bad input hash '+name)
        if not p.exists():
            p.write_bytes(data)
    rec=loadmat(folder/'osaki.mat',simplify_cells=True)['Processed_Data']
    info=loadmat(folder/'osaki-fall.mat',simplify_cells=True,variable_names=['F','stat'])
    raw=np.asarray(rec['F'],float)
    if raw.shape!=(120,25) or rec['Samling_frequency']!=5 or not np.array_equal(raw,info['F'].T):
        raise ValueError('Fluorescence rows are not paired')
    masks=info['stat']
    # Use pixel locations only. No outcome-based tags, confidence scores or spike labels.
    coords=np.array([[np.median(s['xpix']),np.median(s['ypix'])] for s in masks])
    area=np.array([len(s['xpix']) for s in masks])
    return raw,coords,area


def ridge(train,y,test,penalty=10.):
    mu=train.mean(0)
    scale=train.std(0)
    scale[scale<1e-9]=1
    x=(train-mu)/scale
    beta=np.linalg.solve(x.T@x+penalty*np.eye(x.shape[1]),x.T@(y-y.mean()))
    return (test-mu)/scale@beta+y.mean()


def anatomy(data):
    """Predict age-specific size increments both within and outside known clones."""
    clones=sorted(set(c for c,_ in data))
    keys=sorted(data)
    n=len(keys)
    early=np.array([[data[k][d] for d in (2,5,8,10,12,16)] for k in keys])
    labels=np.array([clones.index(c) for c,i in keys])
    design=np.column_stack([early,np.eye(len(clones))[labels]])
    fold=np.zeros(n,int)
    rng=np.random.default_rng(303)
    for i in range(len(clones)):
        ix=np.flatnonzero(labels==i)
        fold[rng.permutation(ix)]=np.arange(len(ix))%4
    rows=[]
    for task,split in [('known',fold),('unseen',labels)]:
        for k in sorted(set(split)):
            test=np.flatnonzero(split==k)
            train=np.flatnonzero(split!=k)
            for day in (19,22,25,30):
                y=np.array([data[ix][day] for ix in keys])-early[:,-1]
                plain=ridge(early[train],y[train],early[test])
                add=ridge(design[train],y[train],design[test])
                for j,ix in enumerate(test):
                    near=train[labels[train]==labels[ix]]
                    now=early[ix,-1]
                    typical=np.median(y[train])
                    local=np.median(y[near]) if len(near) else typical
                    rows.append(dict(task=task,fold=int(k),clone=keys[ix][0],organoid=keys[ix][1],
                        day=day,observed=float(y[ix]+now),shared=float(typical+now),
                        line_median=float(local+now),radii=float(plain[j]+now),
                        radii_line=float(add[j]+now) if task=='known' else None))
    def score(group):
        return {m:float(np.mean([abs(r[m]-r['observed']) for r in group]))
                for m in ('shared','line_median','radii','radii_line') if group[0][m] is not None}
    return rows,{k:score([r for r in rows if r['task']==k]) for k in ('known','unseen')}


def calcium_design(raw,xy,area):
    # Normalize to each region's first two seconds. Predict the next one-second mean.
    signal=(raw/np.median(raw[:10],axis=0)-1)*100
    distance=cdist(xy,xy)
    np.fill_diagonal(distance,np.inf)
    near=np.argsort(distance,axis=1)[:,:4]
    density=np.take_along_axis(distance,near,axis=1).mean(1)
    xx,yy,clock=[],[],[]
    for t in range(10,120,5):
        recent=signal[t-5:t]
        own=recent.mean(0)
        prior=signal[t-10:t-5].mean(0)
        pool=(own.sum()-own)/(len(own)-1)
        xx.append(np.column_stack([own,prior,recent[-1],recent.std(0),pool,
            own[near].mean(1),prior[near].mean(1),density,np.log(area)]))
        yy.append(signal[t:t+5].mean(0))
        clock.extend([t]*len(own))
    return np.vstack(xx),np.hstack(yy),np.array(clock)


def calcium_scores(raw,xy,area,repeats=199):
    def fit(x,y,time,n):
        train=time<75
        test=time>=80
        return ridge(x[train,:n],y[train],x[test,:n])
    x,y,t=calcium_design(raw,xy,area)
    test=t>=80
    actual=y[test]
    output={'persist':x[test,0],'own':fit(x,y,t,4),'population':fit(x,y,t,5),
            'spatial':fit(x,y,t,9)}
    loss=lambda v:float(np.abs(v-actual).mean())
    errors={k:loss(v) for k,v in output.items()}
    rng=np.random.default_rng(304)
    controls=[]
    for _ in range(repeats):
        ix=rng.permutation(len(area))
        sham,_,_=calcium_design(raw,xy[ix],area[ix])
        controls.append(loss(fit(sham,y,t,9)))
    rows=[dict(start_frame=int(d),**{k:float(abs(v[t[test]==d]-actual[t[test]==d]).mean())
            for k,v in output.items()}) for d in np.unique(t[test])]
    return rows,dict(mae=errors,median_shuffled=float(np.median(controls)),
         shuffled_as_good_or_better=int(np.sum(np.array(controls)<=errors['spatial'])),
         permutations=repeats)
