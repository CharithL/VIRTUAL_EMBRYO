"""Independently check the scored CSVs and sensitivity limits against the frozen run."""
import csv
from itertools import combinations
import json
from math import isclose
from pathlib import Path
from statistics import fmean
import sys

def check(out):
    def rows(file):
        with (out/file).open(newline="") as stream:
            return list(csv.DictReader(stream))
    def same(a,b):
        if not isclose(a,b,abs_tol=1e-9,rel_tol=1e-11):
            raise ValueError((a,b))
    raw=rows("early.csv")
    later=rows("late.csv")
    pred=json.loads((out/"forecast.json").read_text())
    scores=json.loads((out/"scores.json").read_text())
    pairs=rows("pairings.csv")
    metrics=rows("metrics.csv")
    assert len(raw)==len(later)==16 and len(pairs)==120 and len(metrics)==20
    assert len(rows("arbors.csv"))==320
    for i,row in enumerate(raw):
        assert row["cell"]==later[i]["cell"]==pred["cells"][i]
        v=[int(row[str(h)]) for h in [0,6,12,18,24]]
        slope=sum((k-2)*z for k,z in enumerate(v))/10
        for j in range(4):
            same(pred["forecasts"]["M0"][i][j],v[-1])
            same(pred["forecasts"]["M1"][i][j],max(0,fmean(v)+(3+j)*slope))
    for name,forecasts in pred["forecasts"].items():
        for j,h in enumerate([30,36,42,48]):
            ab=[abs(f[j]-int(r[str(h)])) for f,r in zip(forecasts,later)]
            same(fmean(ab),scores["mae_by_hour"][name][j])
            same(fmean(ab),float(next(r["mae"] for r in metrics if r["model"]==name and int(r["hour"])==h)))
            for (a,b),record in zip(combinations(range(16),2),pairs,strict=True):
                assert [a+4,b+4]==[int(record["sheet_row_a"]),int(record["sheet_row_b"])]
                same((sum(ab)-(ab[a]+ab[b])/2)/15,float(record[f"{name}_mae_{h}"]))
    print("Reconciled both baselines, 320 forecasts, all 20 MAEs and 2,400 conditional MAEs.")

if __name__=="__main__":
    check(Path(sys.argv[1]))
