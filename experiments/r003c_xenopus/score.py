"""Evaluate only a prediction file read back from a verified remote lock."""
import csv
import re
import sys
from pathlib import Path
import numpy as np
from geometry import extract
from forecast import hours,MODELS
from source import load,save,sha,check

SEED = 20261219
DRAWS = 10000


def gate(folder, locksha, digest, code):
    for commit in [locksha,code]:
        check(re.fullmatch("[0-9a-f]{40}",commit),"full commit SHA required")
    check(locksha!=code and sha(folder/"predictions.json")==digest,"prediction lock mismatch")
    f = load(folder/"predictions.json")
    check(f["code"]==code and f["early_sha256"]==sha(folder/"early.json")
          and f["source_sha256"]==sha(folder/"source.json"),"source, early or code mismatch")
    e,s = load(folder/"early.json"),load(folder/"source.json")
    check(e["source_sha256"]==f["source_sha256"],"early input mismatch")
    rec = {r["id"]:r for r in s["records"]}
    wanted = {(r["id"],m) for r in e["rows"] for m in
              (["tips","length"] if r["kind"]=="daily" else ["tips"])}
    check(len(f["rows"])==len(wanted)==len({(r["id"],r["metric"]) for r in f["rows"]}),
          "duplicate or incomplete forecasts")
    for row in f["rows"]:
        r = rec[row["id"]]
        check((r["id"],row["metric"]) in wanted and row["kind"]==r["kind"]
              and row["group"]==r["group"] and row["forecast_hours"]==hours(r["kind"])[1],
              "forecast identity mismatch")
        p = row["predictions"]
        check(sorted(p)==MODELS and all(len(v)==len(row["forecast_hours"]) and
                                     np.isfinite(v).all() and min(v)>=0 for v in p.values()),
              "invalid predictions")
    return f,e,s


def summary(errors,primary=False):
    x = np.asarray(errors,dtype=float)
    avg = x.mean(axis=0)
    out = dict(n=len(x),mae=dict(zip(MODELS,avg.tolist())))
    if primary:
        idx = np.random.default_rng(SEED).integers(len(x),size=(DRAWS,len(x)))
    for j in (1,0):
        d = x[:,2]-x[:,j]
        r = dict(delta=float(d.mean()), improvement_pct=float(-100*d.mean()/avg[j])
                 if avg[j] else None, lower=None,upper=None,decision="descriptive")
        if primary:
            lo,hi = np.percentile(d[idx].mean(axis=1),[2.5,97.5],method="linear")
            r.update(lower=float(lo),upper=float(hi))
            if len(x)>=12:
                r["decision"] = "supports slowing" if hi<0 else "worse" if lo>0 else "inconclusive"
        out["M2_minus_"+MODELS[j]] = r
    return out


def results(rows):
    out = {}
    for kind,metric in [("daily","length"),("daily","tips"),("fast","tips")]:
        sample = [r for r in rows if (r["kind"],r["metric"])==(kind,metric)]
        if not sample:
            continue
        def aggregate(name,subset,primary=False):
            byid = {}
            for r in subset:
                byid.setdefault(r["id"],[]).append([r[m+"_ae"] for m in MODELS])
            if byid:
                out[kind+"_"+metric+"_"+name] = summary(
                    [np.mean(v,axis=0) for v in byid.values()],primary)
        aggregate("all",sample,kind=="daily" and metric=="length")
        for g in sorted({r["group"] for r in sample}):
            aggregate(g,[r for r in sample if r["group"]==g])
        aggregate("single_root",[r for r in sample if r["max_roots"]==1])
        if kind=="daily":
            aggregate("no_flags",[r for r in sample if not r["flag"]])
            for b in sorted({r["batch"] for r in sample}):
                aggregate("omit_"+b,[r for r in sample if r["batch"]!=b])
        else:
            for t in sorted({r["hour"] for r in sample}):
                aggregate(str(t)+"h",[r for r in sample if r["hour"]==t])
    return out


def score(work,folder,target,locksha,digest,code):
    f,e,s = gate(folder,locksha,digest,code)
    series = {r["id"]:r for r in s["records"]}
    early = {r["id"]:r["values"] for r in e["rows"]}
    late = {key:extract(work,s,series[key],future=True) for key in early}
    rows = []
    for r in f["rows"]:
        key,metric = r["id"],r["metric"]
        if isinstance(late[key],dict):
            continue
        for i,v in enumerate(late[key]):
            a = series[key]
            x = dict(id=key,kind=r["kind"],metric=metric,group=r["group"],
                     batch=a["batch"],flag=a["flag"],hour=r["forecast_hours"][i],
                     max_roots=max(t["roots"] for t in early[key]+late[key]),observed=v[metric])
            for m in MODELS:
                x[m] = r["predictions"][m][i]
                x[m+"_ae"] = abs(v[metric]-x[m])
            rows.append(x)
    stats = results(rows)
    check("daily_length_all" in stats,"No primary outcome")
    target.mkdir(parents=True)
    save(target/"scores.json",dict(seed=SEED,draws=DRAWS,code=code,lock=locksha,sha256=digest,
          invalid_late={k:v for k,v in late.items() if isinstance(v,dict)},metrics=stats))
    with (target/"observations.csv").open("x",newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(stats["daily_length_all"])


if __name__=="__main__":
    score(*(Path(x) for x in sys.argv[1:4]),*sys.argv[4:])
