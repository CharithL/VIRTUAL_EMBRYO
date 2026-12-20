"""Separate post-upload Xenopus extension. No cross-modality pairing by row."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile

import numpy as np
import openpyxl

SEED = 30306
CODE = ['li.py','test_li.py','README.md']
TARGETS = {'length_um':['F0','F1','F2_length','F2_geometry'],
           'RF_match':['F0','F1','F3_match']}
LOCK = Path('lock')
OUT = Path('results')


def need(s, msg):
    if not s:
        raise ValueError(msg)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, rows):
    with path.open('w',newline='') as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def named(rows):
    result = {}
    for r in rows:
        if not r or not r[0].strip():
            continue
        key = r[0].strip().rstrip('*').strip().casefold()
        if not re.fullmatch('[a-z]+',key):
            continue
        need(key not in result,'duplicate ID '+key)
        result[key]=r[1:]
    return result


def table_title(x):
    return x if isinstance(x,str) else x.get('string','')


def sources(folder):
    paths = [next(folder.glob('Data Appendix.docx')),next(folder.glob('Data1_*.xlsx'))]
    for i in range(2,8):
        candidates=list(folder.glob(f'Data{i}_*.prism'))
        need(len(candidates)==1,'expected one Prism file per number')
        paths.append(candidates[0])
    return {p.name:sha(p) for p in paths}


def extract(folder):
    inventory, tables = [], {}
    ids = {i:set() for i in range(2,8)}
    for i in ids:
        p=next(folder.glob(f'Data{i}_*.prism'))
        with ZipFile(p) as z:
            for path in sorted(z.namelist()):
                if not path.startswith('data/sheets/') or not path.endswith('sheet.json'):
                    continue
                sheet=json.loads(z.read(path))
                t=sheet['table']
                if t['format']=='view':
                    continue
                uid=t['uid']
                prefix=uid[:8]
                title=table_title(sheet['title'])
                data_path='data/tables/'+uid+'/data.csv'
                raw=list(csv.reader(io.StringIO(z.read(data_path).decode('utf-8-sig'))))
                keys=named(raw) if t['format']=='grouped' else {}
                stages=[table_title(json.loads(z.read('data/sets/'+d+'.json')).get('title','')) for d in t['dataSets']]
                if prefix in ('C2ECD4C6','D650077E','E11C4B4B','C4368AD0'):
                    need(stages==['Stage 45','Stage 48'],'unexpected stages')
                ids[i].update(keys)
                tables[prefix]=keys
                inventory.append(dict(file=p.name,sheet=title,path=data_path,format=t['format'],
                                      columns='|'.join(stages),named_rows=len(keys),
                                      row_labels=' '.join(sorted(keys))))
    a=tables['C2ECD4C6']
    tips,span=tables['D650077E'],tables['E11C4B4B']
    h=tables['C4368AD0']
    need(len(a)==10 and set(a)==set(tips)==set(span) and len(h)==9,'unexpected specimens')
    need(not (ids[2]|ids[3]) & (ids[4]|ids[5]|ids[7]),'possible crosswalk needs a new design')
    need(not ids[6],'SNR keys require further review')
    book=openpyxl.load_workbook(next(folder.glob('Data1_*.xlsx')),read_only=True,data_only=True)
    try:
        for s,start,block in [('Figure 1',17,a),('Figure 3e',3,h)]:
            # Compare unordered pairs to check provenance, never to assign IDs.
            observed=list(book[s].iter_rows(min_row=start,max_row=start+len(block)-1,
                                           min_col=1,max_col=2,values_only=True))
            ref=sorted((float(v[0]),float(v[1])) for v in block.values())
            need(np.allclose(sorted(observed),ref,rtol=1e-5,atol=1e-7),s+' Excel disagreement')
    finally:
        book.close()
    records=[]
    for k,v in sorted(a.items()):
        records.append(dict(id=k,target='length_um',start=float(v[0]),tips=float(tips[k][0]),
                            span_root=float(span[k][0])**(1/3),end=float(v[1])))
    for k,v in sorted(h.items()):
        records.append(dict(id=k,target='RF_match',start=float(v[0]),tips='',span_root='',end=float(v[1])))
    for target in TARGETS:
        sub=[r for r in records if r['target']==target]
        need(len(set((r['start'],r['end']) for r in sub))==len(sub),'duplicate paired trajectory')
        for r in sub:
            for c in ('start','end','tips','span_root'):
                if r[c]!='':
                    need(np.isfinite(r[c]) and r[c]>=0,'invalid observation')
            if target=='RF_match':
                need(max(r['start'],r['end'])<=1,'invalid fraction')
    return records,inventory


def predict(sub):
    target=sub[0]['target']
    need(len(set(r['id'] for r in sub))==len(sub) and len(sub)>=8,'unique animals required')
    output=[]
    for r in sub:
        tr=[q for q in sub if q['id']!=r['id']]
        y=np.array([q['end'] for q in tr])
        p=dict(target=target,id=r['id'],F0=r['start'],F1=float(y.mean()))
        for name in TARGETS[target][2:]:
            cols=['start','tips','span_root'] if name=='F2_geometry' else ['start']
            x=np.array([[q[c] for c in cols] for q in tr],float)
            m=x.mean(0)
            sd=x.std(0)
            scale=np.where(sd>1e-12,sd,1.)
            z=(x-m)/scale
            b=np.linalg.solve(z.T@z+np.eye(len(cols)),z.T@(y-y.mean()))
            result=y.mean()+(([r[c] for c in cols]-m)/scale)@b
            p[name]=float(np.clip(result,0,1 if target=='RF_match' else np.inf))
        output.append(p)
    return output


def freeze(folder,commit):
    need(re.fullmatch('[0-9a-f]{40}',commit),'code SHA')
    need(not LOCK.exists(),'existing lock')
    files=sources(folder)
    data,inventory=extract(folder)
    LOCK.mkdir()
    for target in TARGETS:
        sub=[r for r in data if r['target']==target]
        save(LOCK/(target+'.csv'),predict(sub))
    save(LOCK/'inventory.csv',inventory)
    save(LOCK/'early.csv',[{k:v for k,v in r.items() if k!='end'} for r in data])
    info=dict(commit=commit,seed=SEED,sources=files,code={f:sha(Path(f)) for f in CODE},
              files={f.name:sha(f) for f in sorted(LOCK.glob('*.csv'))})
    (LOCK/'manifest.json').write_text(json.dumps(info,indent=2,sort_keys=True)+'\n')
    print('Freeze',len(data),'separate paired records. No shared structural and functional key.')
    print(sha(LOCK/'manifest.json'))


def verify(digest):
    p=LOCK/'manifest.json'
    need(sha(p)==digest,'manifest changed')
    obj=json.loads(p.read_text())
    need(obj['code']=={f:sha(Path(f)) for f in CODE},'code changed')
    for f,h in obj['files'].items():
        need(sha(LOCK/f)==h,'modified lock')
    return obj


def metrics(sub,forecasts):
    target=sub[0]['target']
    need([r['id'] for r in sub]==[r['id'] for r in forecasts],'order mismatch')
    need(all(r['target']==target for r in forecasts),'target mismatch')
    n=len(sub)
    idx=np.random.default_rng(SEED).integers(n,size=(10000,n))
    y=np.array([r['end'] for r in sub])
    errs={m:np.array([float(r[m]) for r in forecasts])-y for m in TARGETS[target]}
    scores,paired=[],[]
    for m,e in errs.items():
        scores.append(dict(target=target,model=m,n=n,mae=np.abs(e).mean(),rmse=np.sqrt(np.mean(e*e)),bias=e.mean()))
        for b,eb in errs.items():
            if m==b:
                continue
            diff=abs(e)-abs(eb)
            ref=abs(eb).mean()
            lo,hi,adjlo,adjhi=np.quantile(diff[idx].mean(1),[.025,.975,.0125,.9875])
            primary=(m,b) in [('F2_geometry','F2_length'),('F3_match','F1')]
            decision='descriptive'
            if primary:
                decision='supported' if adjhi<0 else ('unsupported' if adjlo>0 else 'inconclusive')
            paired.append(dict(target=target,model=m,base=b,delta=diff.mean(),
                               gain_pct=-100*diff.mean()/ref if ref else '',
                               lo95=lo,hi95=hi,lo97_5=adjlo,hi97_5=adjhi,decision=decision))
    return scores,paired


def render(sub,pred):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    target=sub[0]['target']
    fig,axes=plt.subplots(2,5,figsize=(13,5.8),sharey=True)
    for ax,r,p in zip(axes.flat,sub,pred):
        ax.plot([0,1],[r['start'],r['end']],'-o',color='#153349',label='Observed')
        for i,m in enumerate(TARGETS[target][1:]):
            ax.scatter([.93+i*.07],[float(p[m])],color=['#df8126','#4777cd','#068578'][i],
                       marker=['s','v','D'][i],s=32,label=m)
        ax.set_xticks([0,1],['Early','Late'])
        ax.set_xlim(-.13,1.23)
        ax.set_title(r['id'].title(),fontsize=10)
        ax.grid(alpha=.2)
    for ax in list(axes.flat)[len(sub):]:
        ax.axis('off')
    title='Dendrite length (µm)' if target=='length_um' else 'Receptive-field histogram match (fraction)'
    fig.suptitle('Li et al.   /   '+title+'   /   paired visits within a single modality')
    fig.legend(*axes[0,0].get_legend_handles_labels(),loc='lower center',ncol=4,frameon=False)
    fig.tight_layout(rect=(0,.08,1,.93))
    fig.savefig(OUT/(target+'.png'),dpi=130)
    plt.close(fig)


def run(folder,digest,replay):
    obj=verify(digest)
    if replay:
        data=read(OUT/'observations.csv')
        for r in data:
            for c in ['start','tips','span_root','end']:
                if r[c]!='':
                    r[c]=float(r[c])
    else:
        need(obj['sources']==sources(folder),'source drift')
        data,_=extract(folder)
        OUT.mkdir(exist_ok=False)
        save(OUT/'observations.csv',data)
    scores,paired=[],[]
    for t in TARGETS:
        sub=[r for r in data if r['target']==t]
        p=read(LOCK/(t+'.csv'))
        if replay:
            for r,q in zip(p,predict(sub)):
                need(r['id']==q['id'] and all(np.isclose(float(r[c]),q[c],rtol=1e-10,atol=1e-10)
                                               for c in TARGETS[t]),'forecast drift')
        a,b=metrics(sub,p)
        scores.extend(a)
        paired.extend(b)
        if not replay:
            render(sub,p)
    for name,rows in [('metrics',scores),('paired',paired)]:
        path=OUT/(name+'.csv')
        if replay:
            old=read(path)
            need(len(old)==len(rows),'missing rows')
            for a,b in zip(old,rows):
                for k in b:
                    if a[k]!=str(b[k]):
                        need(np.isclose(float(a[k]),float(b[k]),rtol=1e-10,atol=1e-10),'metric drift')
        else:
            save(path,rows)
    print('Replay OK' if replay else 'Scored both separate cohorts')


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('command',choices=['predict','score','replay'])
    parser.add_argument('verified_sha')
    parser.add_argument('--folder',type=Path)
    a=parser.parse_args()
    if a.command=='predict':
        freeze(a.folder,a.verified_sha)
    else:
        run(a.folder,a.verified_sha,a.command=='replay')
