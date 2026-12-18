"""Forecast four later radii using only six earlier radius measurements per test organoid."""
import argparse
import csv
from pathlib import Path
from collections import defaultdict
from run_v02 import ROOT, measurements, np, ml, save
from sklearn.ensemble import GradientBoostingRegressor, RandomForestRegressor

INPUT=(2,5,8,10,12,16)
TARGET=(19,22,25,30)


def histories():
    path=measurements.ROOT/'inputs'/'tracks.csv'
    ml.load_tracks(path.parent)
    samples=defaultdict(lambda:defaultdict(list))
    with path.open() as stream:
        for row in csv.DictReader(stream):
            if 'before_embedding' not in row['img_id']:
                key=(row['Clone'],int(row['org_id']))
                samples[key][int(row['Day'])].append(float(row['org_size_mikrometer2']))
    return {k:{d:float(np.sqrt(np.mean(v)/np.pi)) for d,v in r.items()} for k,r in samples.items()}


def predict(data,held):
    train=[v for k,v in data.items() if k[0]!=held]
    test={k[1]:{d:v[d] for d in INPUT} for k,v in data.items() if k[0]==held}
    def x(r):
        return [r[d] for d in INPUT]
    predictions=[]
    for d in TARGET:
        f=RandomForestRegressor(n_estimators=200,max_features=.8,min_samples_leaf=4,random_state=422)
        g=GradientBoostingRegressor(n_estimators=60,max_depth=2,learning_rate=.05,
                                   min_samples_leaf=5,loss='huber',random_state=422)
        # Direct target. Later stages of test individuals never enter predictors.
        for model in (f,g):
            model.fit([x(r) for r in train],[r[d]-r[16] for r in train])
        z=[x(r) for r in test.values()]
        for (ident,r),rf,gb in zip(test.items(),f.predict(z),g.predict(z)):
            # Use days 10,12,16 for a local straight-line baseline after early contraction.
            line=np.polyfit(INPUT[-3:],x(r)[-3:],1)
            predictions.append(dict(clone=held,organoid=ident,day=d,constant=r[16],
                linear=float(np.polyval(line,d)),forest=float(r[16]+rf),boost=float(r[16]+gb)))
    return predictions


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--out',type=Path,default=ROOT/'results')
    out=p.parse_args().out
    out.mkdir(exist_ok=True,parents=True)
    data=histories()
    rows=[]
    for clone in sorted(set(c for c,_ in data)):
        rows.extend(predict(data,clone))
    for r in rows:
        r['observed']=data[(r['clone'],r['organoid'])][r['day']]
    if len(rows)!=256:
        raise RuntimeError('Expected 64 trajectories and four horizons')
    save(out/'four_future.csv',rows)
    methods=['constant','linear','forest','boost']
    summary=[dict(day=day,**ml.mae([r for r in rows if day=='all' or day==r['day']],methods))
             for day in (*TARGET,'all')]
    save(out/'four_future_mae.csv',summary)
    print(summary)

if __name__=='__main__':
    main()
