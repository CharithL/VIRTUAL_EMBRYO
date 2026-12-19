"""Post-primary check of section dependence. Compare like-labelled tissues only."""
import argparse
import hashlib
from pathlib import Path
import numpy as np
from score import GENES, BASE, read, fractions, evaluate, panels, save

# Reference observation numbers from the early window metadata audit.
BINS={'E1S3':6824, **{f'E2S{i+1}':n for i,n in enumerate(
    [12138,11123,13257,12865,11259,14843,9603,8906])}}

def files():
    for sec,n in BINS.items():
        gsm='GSM'+str(9629292 if sec=='E1S3' else 9629293+int(sec[-1]))
        file=f'CS12-13_{sec}_HESTA.h5ad'
        src=f'https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9629nnn/{gsm}/suppl/{gsm}_{file}'
        yield sec,n,gsm,file,src

def run(root,out):
    out.mkdir(exist_ok=True,parents=True)
    results=[]; markers=[]; provenance=[]
    for sec,n,gsm,file,src in files():
        path=root/file
        with path.open('rb') as f:
            sha=hashlib.file_digest(f,'sha256').hexdigest()
        names,labels,X,_=read(path)
        assert len(labels)==n
        genes=[g for g in GENES if g in names]
        ids=[names.index(g) for g in genes]
        assert len(genes)>=20
        prev=np.asarray(X.mean(axis=0)).ravel()
        ids0=panels(prev,ids,ids)
        meta=dict(section=sec,accession=gsm,bins=n,sha256=sha,url=src,
                  absent='|'.join(g for g in GENES if g not in genes))
        provenance.append(meta)
        a,b,na,nb=fractions(X,labels,'primary')
        delta=a-b
        res=dict(section=sec,spinal_bins=na,other_bins=nb,genes=len(ids),
                 **evaluate(delta,ids,ids0))
        print(res,flush=True)
        results.append(res)
        for g,j in zip(genes,ids):
            markers.append(dict(section=sec,gene=g,spinal_pct=a[j],other_pct=b[j],
                                difference_pp=delta[j]))
        del X
    save(out/'sections.csv',results)
    save(out/'section_genes.csv',markers)
    save(out/'section_sources.csv',provenance)

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('data',type=Path)
    ap.add_argument('--urls',action='store_true')
    ap.add_argument('--out',type=Path,default=BASE/'results')
    args=ap.parse_args()
    if args.urls:
        for sec,_,__,file,src in files():
            if sec not in ('E1S3','E2S3'):print(file,src)
    else:run(args.data,args.out)
