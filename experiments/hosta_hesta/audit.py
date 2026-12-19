"""Independent row-wise verification of detection percentages for the primary sections."""
import argparse
import csv
from pathlib import Path
import h5py
import numpy as np

def verify(inputs,results):
    with (results/'genes.csv').open() as f:
        rows=list(csv.DictReader(f))
    for embryo in ('E1','E2'):
        with h5py.File(inputs/f'CS12-13_{embryo}S3_HESTA.h5ad','r') as f:
            ann=f['obs/celltype']
            labels=ann['categories'].asstr()[:][ann['codes'][:]]
            cols=f['var/_index'].asstr()[:].tolist()
            genes=[r['gene'] for r in rows if r['mode']=='primary' and r['embryo']==embryo]
            assert len(genes)==len(set(genes))==28
            # Read only positive calls, row by row, without the scoring function or SciPy.
            section=f['layers/counts']
            breaks=section['indptr'][:]
            data=section['data'][:]
            ix=section['indices'][:]
            slot=np.full(len(cols),-1,dtype=int)
            for j,g in enumerate(genes):
                slot[cols.index(g)]=j
            present=np.zeros((len(labels),len(genes)),bool)
            for i in range(len(labels)):
                s=slice(breaks[i],breaks[i+1])
                pos=slot[ix[s][data[s]>0]]
                present[i,pos[pos>=0]]=True
            cord=labels=='Spinal Cord'
            nonneural=np.array([l not in ('Spinal Cord','Brain','Meninges','Ganglion','Neural Crest',
                                         'Eye','Inner Ear','Cavity') for l in labels])
            for row in rows:
                if row['embryo']!=embryo:continue
                j=genes.index(row['gene'])
                rest=nonneural if row['mode']=='primary' else ~cord
                for mask,col in [(cord,'spinal_pct'),(rest,'other_pct')]:
                    v=100*int(present[mask,j].sum())/int(mask.sum())
                    assert abs(v-float(row[col]))<1e-8
            print(embryo, 'verified',len(genes),'genes, both contrasts, all',len(cord),'bins')
    with (results/'hosta_fields.csv').open() as f:
        fields=list(csv.DictReader(f))
    assert len(fields)==112 and len({(r['gene'],r['stage'],r['field']) for r in fields})==112
    assert all(float(r['pct_rgb20'])>=float(r['pct_rgb35'])>=float(r['pct_rgb50']) for r in fields)
    print('Verified 112 distinct image fields and threshold monotonicity.')

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('data',type=Path)
    cli.add_argument('--out',type=Path,default=Path(__file__).resolve().parent/'results')
    args=cli.parse_args()
    verify(args.data,args.out)
