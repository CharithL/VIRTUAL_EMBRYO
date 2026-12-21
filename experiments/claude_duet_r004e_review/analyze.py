import pandas as pd, numpy as np, sys
res=sys.argv[1]
f=pd.read_csv(f'{res}/frames.csv'); m=pd.read_csv(f'{res}/movies.csv')
late=f[(f.step>=81)&(f.step<=100)]
dec=late.groupby(['model','movie'])[['ospa','assignment_component','count_penalty','abs_count']].mean().groupby('model').mean()
dec['signed_count']=late.assign(s=late.predicted-late.observed).groupby(['model','movie']).s.mean().groupby('model').mean()
print(dec.sort_values('ospa').round(3))
arms=['linear','gru','graph','stgraph','transformer','mechanical','world']
p=m.pivot(index='movie',columns='model',values='late')
rng=np.random.default_rng(0)
print('\nGRU minus other, late OSPA, mean [95% bootstrap over movies], GRU wins')
for a in arms+['atlas']:
    if a=='gru': continue
    d=(p.gru-p[a]).values
    bs=[rng.choice(d,len(d)).mean() for _ in range(5000)]
    print(f'{a:12s} {d.mean():+.3f} [{np.percentile(bs,2.5):+.3f},{np.percentile(bs,97.5):+.3f}] wins {(d<0).sum()}/84')
fo=m[m.model.isin(arms)].groupby(['fold','model']).late.mean().unstack(0)
print('\nfold means'); print(fo.round(3)); print(fo.rank().astype(int))
