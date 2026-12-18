"""Exploratory controls to separate cohort-level growth from individual forecasting."""
from four_future import histories, TARGET, ROOT, np, csv, save, Path, argparse


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT/'results')
    out=p.parse_args().out
    data=histories()
    with (out/'four_future.csv').open() as stream:
        original=list(csv.DictReader(stream))
    rows=[]
    for r in original:
        d=int(r['day'])
        c=r['clone']
        test=data[c,int(r['organoid'])]
        train=[s for (clone,_),s in data.items() if clone!=c]
        gain=float(np.median([x[d]-x[16] for x in train]))
        naive=test[16]+(test[16]-test[12])*(d-16)/4
        rows.append(dict(clone=c,organoid=r['organoid'],day=d,observed=float(r['observed']),
                         median_age=float(np.median([x[d] for x in train])),
                         median_growth=test[16]+gain,post_embedding_line=naive,
                         boost=float(r['boost']),forest=float(r['forest'])))
    scores=[]
    for c in ['all']+sorted(set(r['clone'] for r in rows)):
        group=[r for r in rows if c=='all' or r['clone']==c]
        scores.append(dict(clone=c,observations=len(group),**{k:float(np.mean([
            abs(r[k]-r['observed']) for r in group]))
            for k in ('median_age','median_growth','post_embedding_line','boost','forest')}))
    save(out/'control_errors.csv',scores)
    print(scores)

if __name__=='__main__':
    main()
