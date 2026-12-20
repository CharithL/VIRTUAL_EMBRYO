"""Forecast from early.json alone. All input clocks here are elapsed hours."""
import re
import sys
from pathlib import Path
import numpy as np
from source import GRID, load, save, sha, check

MODELS = ["M0","M1","M2"]


def hours(kind):
    scale = 24 if kind=="daily" else 1/6
    return [[(i-1)*scale for i in group] for group in GRID[kind]]


def predict(y,kind):
    train,test = hours(kind)
    check(len(train)==len(y) and np.isfinite(y).all() and min(y)>=0,"bad early observations")
    result = {"M0":[y[-1]]*len(test)}
    for m in MODELS[1:]:
        def design(t):
            x = np.array(t)/24
            return np.column_stack([np.ones(len(x)),x if m=="M1" else 1-np.exp2(-x)])
        beta = np.linalg.lstsq(design(train),y,rcond=None)[0]
        result[m] = np.maximum(0,design(test)@beta).tolist()
    return result


def freeze(path, target, code):
    check(re.fullmatch("[0-9a-f]{40}",code),"full code SHA required")
    e = load(path)
    rows = []
    for r in e["rows"]:
        kind = r["kind"]
        for metric in (["length","tips"] if kind=="daily" else ["tips"]):
            pred = predict([v[metric] for v in r["values"]],kind)
            rows.append(dict(id=r["id"],kind=kind,group=r["group"],metric=metric,
                             forecast_hours=hours(kind)[1],predictions=pred))
    check(len({r["id"] for r in rows if r["kind"]=="daily"})>0,"no daily arbors")
    save(target,dict(code=code,early_sha256=sha(path),source_sha256=e["source_sha256"],
                     cutoff_hours={"daily":48,"fast":2},half_life_hours=24,rows=rows))
    print("Locked rows",len(rows),"SHA256",sha(target))


if __name__=="__main__":
    freeze(Path(sys.argv[1]),Path(sys.argv[2]),sys.argv[3])
