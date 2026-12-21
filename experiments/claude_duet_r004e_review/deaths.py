import json, pandas as pd, numpy as np, sys
from pathlib import Path
W=Path('/home/claude/r004e_work')
keys=[k for n in (1,2,3) for k in json.loads((W/'r004d/private'/f'fold{n}.json').read_text())['held']]
rows=[]
for k in keys:
    a=pd.read_table(W/'input/wang'/f'{k}_raw_data.txt',keep_default_na=False,dtype=str)
    a['time']=a.time.astype(int)
    n=a.groupby('time').size()
    t0=int(n[n>=50].index[0]); t1=t0+108; last=int(a.time.max())
    names=set(a.cell_name)
    end=a.groupby('cell_name').time.max()
    ends=end[(end<last)]
    nodaughter=[c for c in ends.index if not any((c+s) in names for s in 'aplrdv')]
    inwin=[c for c in nodaughter if t0<=end[c]<t1]
    late=[c for c in nodaughter if end[c]>=t1]
    rows.append(dict(movie=k,launch=t0,last=last,max_n=int(n.max()),n_at_end_window=int(n.get(min(t1,last),np.nan)),
                     frames_after_launch=last-t0,end_no_daughter_in_window=len(inwin),after_window=len(late)))
d=pd.DataFrame(rows); d.to_csv(W/'deaths.csv',index=False)
print(d.describe().T[['mean','min','50%','max']])
