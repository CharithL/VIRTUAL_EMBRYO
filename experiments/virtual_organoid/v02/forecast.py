"""Organism-level splits and transfer from image-derived growth to later ages."""
import csv
import hashlib
from pathlib import Path
from urllib.request import urlopen
import numpy as np
from scipy.optimize import nnls
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor

TRACKS='https://raw.githubusercontent.com/deiluca/robust_monitoring_organoid_growth/9334db92c59e381afd843fca0338ea78bffd14e2/df_pred.csv'
SHA='472a9da6e5d2eab5081690aab987b1c41847e16721d3f79b6fbec6144f5e33dd'
AGES=[10,12,16,19,22,25,30]
METHODS=['constant','linear','ridge','forest','boost']


def load_tracks(folder,fetch=False):
    path=Path(folder)/'tracks.csv'
    if fetch and not path.exists():
        with urlopen(TRACKS,timeout=120) as f:
            raw=f.read()
    else:
        raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SHA:
        raise ValueError('Wrong track file')
    if not path.exists():
        path.write_bytes(raw)
    records={}
    with path.open() as f:
        for row in csv.DictReader(f):
            d=int(row['Day'])
            if d not in AGES or 'before_embedding' in row['img_id']:
                continue
            key=(row['Clone'],int(row['org_id']))
            records.setdefault(key,{}).setdefault(d,[]).append(float(row['org_size_mikrometer2']))
    result={}
    for key,r in records.items():
        # Organoid 50 has only Lab B's post-embedding image at day 12.
        if sorted(r)!=AGES or any(len(v)!=(1 if key==('B2A-2',50) and d==12 else 2)
                                  for d,v in r.items()):
            raise ValueError(f'Incomplete trajectory {key}')
        result[key]={d:float(np.sqrt(np.mean(v)/np.pi)) for d,v in r.items()}
    if len(result)!=64:
        raise ValueError('Expected 64 organoids')
    return result


def features(age,r):
    dx=np.diff(age)
    return [age[-1],r[-1],*np.diff(r)/dx,*dx]


def learn(tracks):
    x,y=[],[]
    for traj in tracks.values():
        for end in range(4,len(AGES)):
            h=AGES[end-4:end]
            x.append(features(h,[traj[d] for d in h]))
            y.append((traj[AGES[end]]-traj[h[-1]])/(AGES[end]-h[-1]))
    models={'forest':RandomForestRegressor(n_estimators=200,min_samples_leaf=4,
                        max_features=.8,random_state=422,n_jobs=1),
            'boost':GradientBoostingRegressor(n_estimators=60,max_depth=2,min_samples_leaf=5,
                        learning_rate=.05,loss='huber',random_state=422)}
    return {k:v.fit(x,y) for k,v in models.items()}


def basis(days):
    # Nonnegative ridge on saturating basis functions, radius units in micrometres.
    days=np.asarray(days,dtype=float)
    return np.column_stack([np.ones(len(days))]+[1-np.exp(-days/k) for k in (7,14,28,56,112)])


def predict(train,cut,days,models):
    if max(train)!=cut or min(days)<=cut:
        raise ValueError('Only earlier observations are allowed')
    t=np.array(sorted(train))
    y=np.array([train[d] for d in t])
    slope,intercept=np.polyfit(t[-4:],y[-4:],1)
    coeff=nnls(np.vstack([basis(t),.04*np.diag([0,1,1,1,1,1])]),np.r_[y,np.zeros(6)])[0]
    out={d:dict(constant=float(y[-1]),linear=float(slope*d+intercept),
                ridge=float(basis([d])[0]@coeff)) for d in days}
    for name,model in models.items():
        tt,yy=list(t),list(y)
        # Recursive 5-day steps, from a single origin. Evaluation dates never feed back.
        for start in range(cut,max(days),5):
            rate=float(model.predict([features(tt[-4:],yy[-4:])])[0])
            for d in days:
                if start<d<=start+5:
                    out[d][name]=float(max(1.,yy[-1]+rate*(d-start)))
            tt.append(start+5)
            yy.append(max(1.,yy[-1]+5*rate))
    return out


def validation(tracks):
    rows=[]
    for clone in sorted({key[0] for key in tracks}):
        train={k:v for k,v in tracks.items() if k[0]!=clone}
        models=learn(train)
        for (c,identifier),r in tracks.items():
            if c==clone:
                p=predict({d:v for d,v in r.items() if d<=25},25,[30],models)[30]
                rows.append(dict(clone=c,organoid=identifier,observed=r[30],**p))
    return rows


def mae(rows,methods=METHODS):
    return {k:float(np.mean([abs(r[k]-r['observed']) for r in rows])) for k in methods}
