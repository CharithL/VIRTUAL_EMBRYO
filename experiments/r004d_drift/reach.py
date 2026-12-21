"""Coverage audit before model design. Uses only the development roster and time column."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sources import verify
from movies import LANDMARK
B = Path('../r004b_spatial')

if __name__=='__main__':
    root = Path(sys.argv[1])
    split = verify(root,B/'audit')
    records = []
    for k in split['fit']:
        series = pd.read_csv(root/'wang'/(k+'_raw_data.txt'),sep='\\t',usecols=['time']).time
        n = series.value_counts().sort_index()
        t = n[n>=LANDMARK].index[0]
        row = dict(followup=n.index.max()-t,maximum=n.max(),end=n.iloc[-1])
        for mark in (100,150,200,250,300,325,340,350,360,400):
            row[str(mark)] = n[n>=mark].index.min()-t
        records.append(row)
    d = pd.DataFrame(records)
    print(d.describe().T.to_string())
    for step in range(60,157,8):
        print('interval',step,'available',int((d.followup>=step).sum()),
              '350 reached by step',int((d['350']<=step).sum()))
