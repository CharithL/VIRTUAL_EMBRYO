"""Offline scoring. Authenticate the lock in GitHub separately before use."""
import argparse
import itertools
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from d import (NAMES, GROUPS, NREP, SEED, PAIRS, C, extract, save, read, verify,
               need, dump, sha)


def paired(diff, clusters):
    """Paired cluster draws, ratio of sums. No refit. Sign flip is diagnostic."""
    _, index = np.unique(clusters,return_inverse=True)
    sums = np.bincount(index,weights=diff)
    sizes = np.bincount(index)
    n = len(sums)
    rng = np.random.default_rng(SEED)
    draws = rng.integers(n,size=(NREP,n))
    z = sums[draws].sum(1)/sizes[draws].sum(1)
    lo, hi, lo99, hi99 = np.quantile(z,[.025,.975,.005,.995])
    drop = (sums.sum()-sums)/(sizes.sum()-sizes)
    p = ''
    if n<=10:
        flips = np.asarray(list(itertools.product([-1,1],repeat=n)))@sums
        p = np.mean(np.abs(flips)>=abs(sums.sum())-1e-9)
    return dict(units=n,lo95=lo,hi95=hi,lo99=lo99,hi99=hi99,
                omit_min=drop.min(),omit_max=drop.max(),signflip_two_sided=p)


def pct(a,b):
    return 100*(1-a/b) if b else ''


def summarize(rows):
    y = np.array([float(r['observed']) for r in rows])
    errors = {m:np.array([float(r[m]) for r in rows])-y for m in NAMES}
    mae = {m:np.abs(x).mean() for m,x in errors.items()}
    return [dict(n=len(y),model=m,mae=mae[m],rmse=np.sqrt(np.mean(x*x)),bias=x.mean(),
                 **{'pct_vs_'+b:pct(mae[m],mae[b]) for b in NAMES})
            for m,x in errors.items()]


def contrast(rows, m, b, unit):
    ae = lambda name: np.array([abs(float(r[name])-float(r['observed'])) for r in rows])
    x,z = ae(m),ae(b)
    return dict(model=m,base=b,n=len(rows),unit=unit,delta=(x-z).mean(),
                pct=pct(x.mean(),z.mean()),**paired(x-z,[r[unit] for r in rows]))


def draw(rows, comparisons, out):
    plt.rcParams.update({'font.size':9,'axes.spines.top':False,'axes.spines.right':False,
                         'axes.edgecolor':'#b3c1cb','text.color':'#173148','axes.titleweight':'bold'})
    for g in GROUPS:
        subset = sorted((r for r in rows if r['group']==g),key=lambda r:r['id'])
        fig,axs=plt.subplots(3,5,figsize=(14,8),sharex=True)
        for ax,r in zip(axs.flat,subset):
            ax.set_title(r['id']+'   /   '+r['date'],loc='left',fontsize=9)
            ax.axvspan(3,4.32,color='#eef4f8')
            ax.plot([1,2,3,4],[float(r['L'+d]) for d in '123']+[r['observed']],
                    '-o',c='#173148',ms=4,lw=1.5,label='Observed')
            for m,c,mark,dx in [('LB','#d27619','s',-.16),('M3','#874aaf','^',-.055),
                                 ('M4','#3974bd','v',.055),('M5','#00877b','D',.16)]:
                ax.plot(4+dx,float(r[m]),marker=mark,ms=5,color=c,ls='none',label=m)
            ax.set_xticks([1,2,3,4])
            ax.grid(axis='y',alpha=.2)
        for ax in list(axs.flat)[len(subset):]:
            ax.axis('off')
        fig.suptitle('R003D    /    '+g+'     •     Total axon length (µm) by imaging day',x=.05,ha='left',fontsize=16)
        fig.legend(*axs[0,0].get_legend_handles_labels(),ncol=5,frameon=False,loc='upper right',bbox_to_anchor=(.98,.98))
        fig.text(.05,.015,'Shading starts at the forecast cutoff. Day 4 predictions are offset horizontally for visibility. Independent y scales.')
        fig.tight_layout(rect=[.03,.04,.99,.93])
        fig.savefig(out/(g+'.png'),dpi=130)
        plt.close(fig)
    fig,ax=plt.subplots(figsize=(8.6,3.6))
    ax.axvline(0,color='#647889',ls='--')
    for i,r in enumerate(comparisons):
        ax.plot([r['lo99'],r['hi99']],[i,i],lw=2,color='#92afbf')
        ax.plot([r['lo95'],r['hi95']],[i,i],lw=6,color='#285b75')
        ax.plot(r['delta'],i,'o',color='#ffb044',mec='#243b53',ms=8)
    ax.set_yticks(range(len(comparisons)),[r['model']+' − '+r['base'] for r in comparisons])
    ax.invert_yaxis()
    ax.set_xlabel('Change in mean absolute error (µm)     /     negative favors the added information')
    ax.set_title('Held-out dates    •    paired 95% (thick) and 99% (thin) intervals',loc='left')
    ax.margins(y=.17)
    fig.tight_layout()
    fig.savefig(out/'differences.png',dpi=155)
    plt.close(fig)


def main(args):
    lock,out = args.lock,args.out
    manifest = verify(lock,args.digest)
    a,y,_ = extract(args.archive/'source.json',args.files,False)
    inputs = {r['id']:r for r in a}
    preds = read(lock/'predictions.csv')
    obs,metrics,contrasts,bydate = [],[],[],[]
    for split in ['date','year']:
        rows = [dict(r,observed=y[r['id']],**{k:inputs[r['id']][k] for k in ['L1','L2','L3']})
                for r in preds if r['split']==split]
        need(len(rows)==len(y) and {r['id'] for r in rows}==set(y),'incomplete forecasts')
        obs.extend(rows)
        strata = {'all':rows,'unflagged':[r for r in rows if r['flag']=='0']}
        for k in ('group','year','date'):
            for v in sorted({r[k] for r in rows}):
                strata[k+'='+v] = [r for r in rows if r[k]==v]
        for s,sub in strata.items():
            metrics.extend(dict(split=split,stratum=s,**r) for r in summarize(sub))
        if split=='date':
            bydate=rows
            for m,b in PAIRS + [('M3_year','LB_year')] + [(m,b) for m in ['LB','M3','M4','M5'] for b in ['M0','M1','M2']]:
                for unit in ['date','id']:
                    contrasts.append(dict(planned=int((m,b) in PAIRS and unit=='date'),**contrast(rows,m,b,unit)))
    out.mkdir(parents=True,exist_ok=False)
    save(out/'observations.csv',obs)
    save(out/'metrics.csv',metrics)
    save(out/'paired.csv',contrasts)
    summary = []
    for v in sorted({r['date'] for r in bydate}):
        sub = [r for r in bydate if r['date']==v]
        summary.append(dict(date=v,year=v[:4],n=len(sub),**{g:sum(r['group']==g for r in sub) for g in GROUPS}))
    save(out/'composition.csv',summary)
    draw(bydate,[r for r in contrasts if r['planned']],out)
    dump(out/'run.json',dict(code=manifest['code'],lock_sha256=args.digest,files={p.name:sha(p) for p in sorted(out.iterdir())}))
    for r in contrasts:
        if r['planned']:
            print(r['model'],r['base'],*[round(r[k],3) for k in ('delta','lo99','hi99','pct')])


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('digest')
    parser.add_argument('--archive',type=Path,default=C)
    parser.add_argument('--files',type=Path,default=Path('work/files'))
    parser.add_argument('--lock',type=Path,default=Path('lock'))
    parser.add_argument('--out',type=Path,default=Path('results'))
    main(parser.parse_args())
