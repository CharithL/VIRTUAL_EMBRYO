"""No fitting. Require verified Git lock before opening late counts."""
import argparse
from collections import Counter
from pathlib import Path
import re
import subprocess
import numpy as np
from common import (ROOT, SPEC, EARLY, LATE, MODELS, array_ok, check_keys, cohort,
                    digest, load, require, save, slug)


def verified(name, revision, expected, split, remote):
    c = cohort(name)
    require(re.fullmatch("[0-9a-f]{40}", revision) and re.fullmatch("[0-9a-f]{64}", expected),
            "Full verified lock commit and SHA-256 required")
    require(re.fullmatch(r"origin/[a-zA-Z0-9_./-]+", remote), "Need remote tracking branch")
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT)
    prefix = git("rev-parse", "--show-prefix").decode().strip()
    ref = "refs/remotes/" + remote
    git("merge-base", "--is-ancestor", revision, ref)
    folder = ROOT / "locks" / slug(name)
    for f in ("lock.json", "forecast.json"):
        require(git("show", revision+":"+prefix+"locks/"+name+"/"+f) ==
                (folder/f).read_bytes(), "Lock differs from committed file")
    lock = load(folder/"lock.json")
    require(lock["cohort"] == name and lock["sha256"] == expected ==
            digest(folder/"forecast.json"), "Lock mismatch")
    code = lock["code"]
    require(re.fullmatch("[a-f0-9]{40}", code) and code != revision, "Bad source revision")
    git("merge-base", "--is-ancestor", code, revision)
    for f in ("common.py","audit.py","forecast.py","score.py","verify.py","manifest.json",
              "test_validation.py","requirements.txt","PROTOCOL.md"):
        require(git("show", code+":"+prefix+f) == (ROOT/f).read_bytes(), "Code mismatch")
    record = load(folder/"forecast.json")
    early = load(split/"early.json")
    keys = record["keys"]
    check_keys(keys)
    require(record["time_unit"] == "elapsed hours" and record["cutoff"] == 24
            and record["hours"] == LATE and early["hours"] == EARLY
            and record["cohort"] == name == early["cohort"] and early["keys"] == keys
            and record["code"] == code and record["early_sha256"] == digest(split/"early.json")
            and record["export_sha256"] == early["export"] == c["csv_sha256"]
            and record["raw_sha256"] == early["source"] == c["raw_sha256"]
            and record["late_sha256"] == early["late_sha256"]
            and set(record["models"]) == set(MODELS), "Input changed")
    pred = np.array([record["models"][m] for m in MODELS], dtype=float)
    require(pred.shape == (3,len(keys),4) and np.isfinite(pred).all()
            and (pred >= 0).all(), "Bad predictions")
    require(digest(split/"late.json") == record["late_sha256"], "Late hash mismatch")
    late = load(split/"late.json")
    require(late["keys"] == keys and late["hours"] == LATE and late["cohort"] == name
            and len(late["counts"]) == len(keys) and array_ok(late["counts"],4),
            "Misaligned or incomplete targets")
    return c, record, pred, np.asarray(late["counts"]), early["counts"]


def fish_means(err, keys):
    # err dimensions are arbor, model, time.
    check_keys(keys)
    groups = {}
    for i,(block, fish, _) in enumerate(keys):
        groups.setdefault((block, fish), []).append(i)
    return np.stack([err[idx].mean(axis=0) for idx in groups.values()]), [k[0] for k in groups]


def paired(fish, blocks):
    ids = sorted(set(blocks))
    if len(ids) < SPEC["minimum_clusters"]:
        return None
    sizes = np.array([Counter(blocks)[b] for b in ids])
    totals = np.stack([fish[np.array(blocks)==b].sum(axis=0) for b in ids])
    rng = np.random.Generator(np.random.PCG64(SPEC["seed"]))
    # Rows are a multinomial draw of whole clusters, with the same draw for all endpoints.
    w = rng.multinomial(len(ids), np.full(len(ids),1/len(ids)), size=SPEC["draws"])
    values = (w @ totals.reshape(len(ids), -1))/(w @ sizes)[:,None]
    return values.reshape(len(w), *fish.shape[1:])


def measures(arr, bootstrap=None, primary=False):
    p = arr.mean(axis=0)
    result = {"mae":dict(zip(MODELS, p.tolist()))}
    for j in (1,0):
        key = "M2_minus_"+MODELS[j]
        d = p[2]-p[j]
        r = dict(delta=float(d), improvement_pct=None if p[j] == 0 else float(-100*d/p[j]),
                 ci95=None, decision="descriptive")
        if bootstrap is not None:
            diff = bootstrap[:,2]-bootstrap[:,j]
            lo, hi = np.percentile(diff,[2.5,97.5],method="linear")
            r["ci95"] = [float(lo),float(hi)]
            if primary:
                if np.ptp(diff) <= 1e-12:
                    r["decision"] = "inconclusive"
                elif hi < 0:
                    r["decision"] = "supports slowing"
                elif lo > 0:
                    r["decision"] = "worse"
                else:
                    r["decision"] = "inconclusive"
        result[key] = r
    return result


def evaluate(pred, y, keys, tier):
    errors = np.abs(pred.transpose(1,0,2)-y[:,None,:])
    fish, blocks = fish_means(errors, keys)
    boot = paired(fish,blocks)
    result = dict(arbors=len(keys), fish=len(fish), clusters=len(set(blocks)), tier=tier,
                  seed=SPEC["seed"], draws=0 if boot is None else len(boot),
                  units="puncta per arbor", fish_weighted={}, arbor_weighted={})
    for j,k in enumerate(["all"] + [str(t) for t in LATE]):
        def select(a):
            return a.mean(axis=-1) if j == 0 else a[...,j-1]
        result["fish_weighted"][k] = measures(select(fish), None if boot is None else select(boot),
                                               j == 0 and tier != "transfer")
        result["arbor_weighted"][k] = measures(select(errors))
    primary = result["fish_weighted"]["all"]
    result["supports_both"] = all(primary["M2_minus_"+m]["decision"] == "supports slowing"
                                   for m in ("M1","M0"))
    return result


def plot(path, early, truth, pred):
    # One panel per arbor. Shares elapsed time and count scales.
    from xml.etree.ElementTree import Element, SubElement, ElementTree
    root = Element("svg", xmlns="http://www.w3.org/2000/svg", width="660",
                   height=str(60+210*len(truth)))
    SubElement(root,"rect",width="100%",height="100%",fill="white")
    colors = ["#111827","#777777","#215bbb","#be4618"]
    top = max(1, float(pred.max()), float(truth.max()), float(np.max(early)))
    for j,m in enumerate(["Observed"]+MODELS):
        SubElement(root,"text",x=str(50+j*145),y="25",fill=colors[j]).text=m
    for i,obs in enumerate(truth):
        panel = SubElement(root,"g",transform=f"translate(60 {65+210*i})")
        SubElement(panel,"text",x="0",y="-10").text=f"Arbor {i+1}   |   0 to {top:.2f} puncta"
        SubElement(panel,"path",d="M0,0 V150 H560 M280,0 V150",stroke="#94a3b8",fill="none")
        for t in EARLY+LATE:
            SubElement(panel,"text",x=str(t*560/48-6),y="170").text=str(t)+"h"
        for j,vals in enumerate([early[i]+obs.tolist()]+[[early[i][-1]]+m[i].tolist() for m in pred]):
            hours = EARLY+LATE if not j else [24]+LATE
            pts = " ".join(f"{t*560/48:.2f},{150-v*150/top:.2f}" for t,v in zip(hours,vals))
            SubElement(panel,"polyline",points=pts,stroke=colors[j],fill="none",
                       **{"stroke-width":"2","stroke-dasharray":"none" if not j else "6 3"})
    ElementTree(root).write(path, encoding="utf-8")


def arguments():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("name")
    p.add_argument("revision")
    p.add_argument("expected")
    p.add_argument("split", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--remote-ref", default="origin/main")
    return p.parse_args()


def run(a, folder):
    c, record, pred, y, early = verified(a.name,a.revision,a.expected,a.split,a.remote_ref)
    summary = evaluate(pred,y,record["keys"],c["tier"])
    summary.update(code=record["code"], cohort=a.name, lock_commit=a.revision,
                   forecast_sha256=a.expected, late_sha256=record["late_sha256"])
    folder.mkdir(parents=True)
    save(folder/"scores.json",summary)
    if c["observations_public"]:
        save(folder/"arbors.json",dict(keys=record["keys"], early=early, observations=y.tolist(),
             hours=LATE, predictions=record["models"], absolute_errors={
             m:np.abs(pred[j]-y).tolist() for j,m in enumerate(MODELS)}))
        plot(folder/"trajectories.svg",early,y,pred)
    save(folder/"hashes.json",{f.name:digest(f) for f in folder.iterdir()})


if __name__ == "__main__":
    args = arguments()
    run(args, args.out)
