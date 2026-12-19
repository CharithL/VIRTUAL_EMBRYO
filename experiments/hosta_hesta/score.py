"""CHARITH spatial overlap. See README for the pre-scoring protocol."""
import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import h5py
import numpy as np
from PIL import Image
from scipy import sparse, stats

BASE = Path(__file__).resolve().parent
CHECKSUMS = {
    'HOSTA':'7c7f852afbcde146d6d5664e370484e943f54131a47466d2475157c1b6b644cf',
    'E1':'800665cf6f1c145b7c3f3ed06dea9829801c5d6cee41c8d41ac29dcc2311e579',
    'E2':'30aa637d8e1dbb9554defa1d1eaa1c024b84c82858ed5e7321f03dd73de36051',
    '3D':'1df31411539f835667f22ab4d59dfaac1c477a94fb9e3381cf25283de64b7913'}
# Absolute JPEG pixel coordinates. Rows are CS12 / CS13, columns are field pairs.
PANELS = [
    ('PAX3 PAX6 SHH WNT3A DBX1', (616,872), [293,917,1549,2188,2825]),
    ('PAX7 FOXA2 NKX2-2 NKX6-1 OLIG2', (1744,1998), [289,914,1545,2185,2821]),
    ('IGFBP5 PTN NEUROG1 NOTCH1 OTP', (2886,3141), [291,922,1552,2183,2824]),
    ('SFRP2 SFRP1 STMN2 ISL2 ISL1', (4035,4313), [295,926,1556,2187,2828]),
    ('NEUROD4 PTPRZ1 LHX5 PHOX2A PTCH1', (5196,5476), [295,925,1556,2187,2827]),
    ('ZIC1 MNX1 ZIC2', (6366,6645), [287,918,1548])]
GENES = [g for names,_,_ in PANELS for g in names.split()]
EXCLUDED = {'Brain','Neural Crest','Ganglion','Meninges','Eye','Inner Ear','Cavity','Spinal Cord'}
CUTS = (35,20,50)
SEED, N = 5613, 5000

def sources(folder):
    with (BASE/'sources.tsv').open() as f:
        paths = {r['id']:folder/r['file'] for r in csv.DictReader(f,delimiter='\t')}
    for key,p in paths.items():
        with p.open('rb') as f:
            if hashlib.file_digest(f,'sha256').hexdigest()!=CHECKSUMS[key]:
                raise ValueError(f'Unexpected version of {p.name}')
    return paths

def save(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def colors(field,cut):
    return 100*float(np.mean(np.ptp(field,axis=2)>=cut))

def hosta(file):
    a=np.asarray(Image.open(file).convert('RGB'))
    assert a.shape==(6901,3244,3) and len(set(GENES))==28
    rows=[]
    for i,(names,ys,xs) in enumerate(PANELS):
        for name,x in zip(names.split(),xs,strict=True):
            for stage,y in zip(('CS12','CS13'),ys):
                for j in (0,1):
                    left=x+10+211*j
                    top=y+10
                    field=a[top:top+(216 if i<3 else 228),left:left+177]
                    rows.append(dict(gene=name,stage=stage,field=j+1,x0=left,y0=top,
                         width=field.shape[1],height=field.shape[0],
                         **{f'pct_rgb{t}':round(colors(field,t),7) for t in CUTS}))
    return rows

def strings(col):
    if isinstance(col,h5py.Dataset):
        return col.asstr()[:]
    code=col['codes'][:]
    assert code.min()>=0
    return col['categories'].asstr()[:][code]

def read(file,three=False):
    with h5py.File(file,'r') as h:
        names=list(h['var'][h['var'].attrs['_index']].asstr()[:])
        assert len(set(names))==len(names)
        labels=strings(h['obs/celltype'])
        if three:
            X=h['X'][:]
            z=h['obsm/spatial'][:,2]
            assert np.isfinite(X).all() and X.min()>=0
            return names,labels,sparse.csr_matrix(X>0),z
        assert set(strings(h['obs/stage']))=={'CS12-13'}
        q=h['layers/counts']
        assert q.attrs['encoding-type']=='csr_matrix'
        X=sparse.csr_matrix((q['data'][:],q['indices'][:],q['indptr'][:]),shape=q.attrs['shape'])
        assert np.isfinite(X.data).all() and X.data.min()>=0
        X.sum_duplicates()
        X.eliminate_zeros()
        assert X.shape==(len(labels),len(names))
        X.data=np.ones(len(X.data),dtype=np.int8)
        return names,labels,X,None

def fractions(X,labels,mode):
    target=labels=='Spinal Cord'
    back=~target if mode=='all_others' else ~np.isin(labels,list(EXCLUDED))
    assert mode in ('primary','all_others') and target.any() and back.any()
    return (100*np.asarray(X[target].mean(axis=0)).ravel(),
            100*np.asarray(X[back].mean(axis=0)).ravel(),
            int(target.sum()),int(back.sum()))

def panels(prevalence,ids,exclude,reps=N):
    # Break ties in original column order and sample without replacement within each draw.
    order=np.argsort(prevalence,kind='stable')
    strata=np.empty(len(order),dtype=int)
    strata[order]=np.arange(len(order))*20//len(order)
    allowed=np.ones(len(order),dtype=bool)
    allowed[exclude]=False
    rng=np.random.default_rng(SEED)
    out=np.empty((reps,len(ids)),int)
    for s in np.unique(strata[ids]):
        slots=np.flatnonzero(strata[ids]==s)
        pool=np.flatnonzero(allowed & (strata==s))
        assert len(pool)>=len(slots)
        for i in range(reps):
            out[i,slots]=rng.choice(pool,len(slots),replace=False)
    return out

def evaluate(delta,ids,draws):
    observed=float(np.median(delta[ids]))
    null=np.median(delta[draws],axis=1)
    cut=float(np.quantile(null,.95))
    hits=int((null>=observed).sum())
    return dict(median_pp=observed,null_median_pp=float(np.median(null)),null95_pp=cut,
                panels_at_least_observed=hits,tail_fraction=(1+hits)/(1+len(null)),
                positive_genes=int((delta[ids]>0).sum()),passes=bool(observed>0 and observed>cut))

def rho(a,b):
    if len(a)<3 or not np.ptp(a) or not np.ptp(b): return None
    return float(stats.spearmanr(a,b).statistic)

def run(folder,out):
    files=sources(folder)
    out.mkdir(exist_ok=True,parents=True)
    rows=hosta(files['HOSTA'])
    save(out/'hosta_fields.csv',rows)
    primary={k:read(files[k]) for k in ('E1','E2')}
    genes=[g for g in GENES if all(g in data[0] for data in primary.values())]
    if len(genes)<20: raise ValueError('Insufficient common panel')
    scores=[]; detail=[]; corr=[]; contrasts={}
    report=dict(seed=SEED,draws=N,sha256=CHECKSUMS,common_genes=genes,sections={})
    for k,(names,labels,X,_) in primary.items():
        ids=[names.index(g) for g in genes]
        prev=np.asarray(X.mean(axis=0)).ravel()
        draws=panels(prev,ids,[names.index(g) for g in GENES if g in names])
        report['sections'][k]=dict(shape=list(X.shape),labels=dict(Counter(labels.tolist())),
            missing=[g for g in GENES if g not in names],source='layers/counts')
        for mode in ('primary','all_others'):
            spinal,other,n,m=fractions(X,labels,mode)
            delta=spinal-other
            scores.append(dict(embryo=k,mode=mode,spinal_bins=n,other_bins=m,
                        genes=len(ids),**evaluate(delta,ids,draws)))
            contrasts[k,mode]=delta[ids]
            for g,j in zip(genes,ids):
                detail.append(dict(embryo=k,mode=mode,gene=g,spinal_pct=spinal[j],
                                   other_pct=other[j],difference_pp=delta[j],whole_pct=100*prev[j]))
            for stage in ('CS12','CS13'):
                for cut in CUTS:
                    area=[np.mean([r[f'pct_rgb{cut}'] for r in rows
                        if r['gene']==g and r['stage']==stage]) for g in genes]
                    corr.append(dict(embryo=k,mode=mode,hosta=stage,threshold=cut,
                                     spearman=rho(area,delta[ids])))
    report['joint_criterion']=all(r['passes'] for r in scores if r['mode']=='primary')
    report['between_embryos']={m:rho(contrasts['E1',m],contrasts['E2',m])
                                for m in ('primary','all_others')}
    save(out/'enrichment.csv',scores)
    save(out/'genes.csv',detail)
    save(out/'image_correlations.csv',corr)
    names,labels,X,z=read(files['3D'],True)
    view=[]
    for level in [None,*np.unique(z)]:
        use=(z==level) if level is not None else np.ones(len(z),bool)
        spinal,other,n,m=fractions(X[use],labels[use],'primary')
        for g in ('PAX6','OLIG2'):
            j=names.index(g)
            view.append(dict(depth='all' if level is None else int(level),gene=g,
                        spinal_bins=n,other_bins=m,spinal_pct=spinal[j],
                        other_pct=other[j],difference_pp=spinal[j]-other[j]))
    save(out/'reconstruction.csv',view)
    (out/'summary.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print(json.dumps(scores,indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data',type=Path)
    parser.add_argument('--out',type=Path,default=BASE/'results')
    args=parser.parse_args()
    run(args.data,args.out)
