import pandas as pd,glob,numpy as np
arms=['linear','gru','graph','stgraph','transformer','mechanical','world']
rows=[]
for p in sorted(glob.glob('seeds/s*/results/summary.csv')):
  d=pd.read_csv(p); d['seed']=int(p.split('/')[1][1:]); rows.append(d)
d=pd.concat(rows); d=d[d.model.isin(arms)]
d['rank']=d.groupby('seed').late.rank()
g=d.groupby('model').agg(late_mean=('late','mean'),late_sd=('late','std'),late_min=('late','min'),late_max=('late','max'),
  rank_mean=('rank','mean'),first=('rank',lambda r:(r==1).sum()),rank_min=('rank','min'),rank_max=('rank','max'),
  count_mae=('late_count','mean'),hit350_mean=('hit350','mean'),hit350_min=('hit350','min'),hit350_max=('hit350','max'),
  early=('early','mean'),drift=('drift','mean'))
print(g.sort_values('late_mean').round(3).to_string())
g.sort_values('late_mean').round(4).to_csv('seed_summary.csv')
# per-movie seed-averaged paired comparison GRU vs others
ms=[]
for p in sorted(glob.glob('seeds/s*/results/movies.csv')):
  m=pd.read_csv(p); m['seed']=p.split('/')[1]; ms.append(m)
m=pd.concat(ms); m=m[m.model.isin(arms)]
pm=m.groupby(['movie','model']).late.mean().unstack()
rng=np.random.default_rng(1)
for a in arms:
  if a=='gru': continue
  x=(pm.gru-pm[a]).values; bs=[rng.choice(x,len(x)).mean() for _ in range(5000)]
  print(f'{a:12s} {x.mean():+.3f} [{np.percentile(bs,2.5):+.3f},{np.percentile(bs,97.5):+.3f}] gru better in {(x<0).sum()}/84 movies')
# seed-level paired: gru - second best each seed
w=d.pivot(index='seed',columns='model',values='late')
print('gru minus best other per seed:',(w.gru-w.drop(columns='gru').min(1)).round(3).tolist())
print(w.round(3).to_string())
