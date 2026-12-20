"""Resolve article metadata and file hashes. Do not read SWC coordinates here."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import time
from io import BytesIO

import openpyxl

ROOT = Path(__file__).resolve().parent
GRID = {"daily": ([1,2,3],[4]), "fast": ([1,4,7,10,13],[16,19,22,25])}
UNITS = {"daily": "nominal day", "fast": "frame (10 min, starting at 1)"}


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load(path):
    return json.loads(Path(path).read_text())


def save(path, obj):
    with Path(path).open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, sort_keys=True, indent=1, allow_nan=False)
        f.write("\n")


def get(url, dest):
    if dest.exists():
        return
    tmp = dest.with_suffix(".part")
    for i in range(4):
        p = subprocess.run(["curl","-fsSL","--max-time","50",url,"-o",str(tmp)],
                           capture_output=True)
        if p.returncode == 0:
            tmp.replace(dest)
            return
        time.sleep(1+i)
    raise OSError("Cannot retrieve " + url + " " + p.stderr.decode()[:150])


def catalog(work):
    (work/"catalog").mkdir(parents=True,exist_ok=True)
    (work/"files").mkdir(exist_ok=True)
    files = {}
    for article, pin in load(ROOT/"catalog.json").items():
        p = work/"catalog"/(article+".json")
        get("https://api.figshare.com/v2/articles/"+article+"/versions/1", p)
        d = load(p)
        triples = sorted((r["id"],r["name"],r["computed_md5"]) for r in d["files"])
        actual = hashlib.sha256(json.dumps(triples,separators=(",",":")).encode()).hexdigest()
        check(actual == pin["sha256"], "Article file list mismatch: "+article)
        for i,n,h in triples:
            files[i] = dict(article=article, name=n, md5=h)
    return files


def fetch(work, i, entry):
    p = work/"files"/str(i)
    get("https://ndownloader.figshare.com/files/"+str(i),p)
    check(hashlib.md5(p.read_bytes(), usedforsecurity=False).hexdigest()==entry["md5"],
          "Provider checksum mismatch for "+str(i))
    return sha(p)


def book(work, files, i):
    fetch(work,i,files[i])
    b = openpyxl.load_workbook(BytesIO((work/"files"/str(i)).read_bytes()),
                               read_only=True, data_only=True)
    rows = list(b.active.values)
    b.close()
    return [r for r in rows[1:] if r[0] and str(r[0]).strip()]


def norm(name):
    return re.sub("[^a-z0-9]","",name.lower().replace("coorum.swc",".swc"))


def dailykey(name):
    s = re.sub(r"^\d{8}_*(?:(?:Nifty|Tubular)_+)?","",name.strip(),flags=re.I)
    key = re.split("_days?[1-4]",s,flags=re.I)[0].strip().lower()
    return {"hli-yuan":"li-yuan","nunavute":"nunavut"}.get(key,key)


def plan(work, files):
    byname, fast = {}, {}
    for i,e in files.items():
        if not e["name"].lower().endswith(".swc"):
            continue
        if e["article"]=="22184155":
            byname.setdefault(norm(e["name"]),[]).append(i)
        else:
            m = re.fullmatch(r"(.+)_timepoint(\d+)\.swc",e["name"],re.I)
            if m:
                fast.setdefault(m[1],{}).setdefault(int(m[2]),[]).append(i)
    daily = {}
    used = set()
    skip = []
    chosen = []
    for row in book(work,files,39421615):
        name = row[0].strip()
        key = dailykey(name)
        item = daily.setdefault(key,dict(group=row[5],frames={},issues=[]))
        day = int(row[4])
        ids = byname.get(norm(name),[])
        if len(ids)!=1 or day in item["frames"] or row[5]!=item["group"]:
            item["issues"].append("ambiguous "+name)
            continue
        item["frames"][day] = ids[0]
        used.add(ids[0])
    unmatched = [i for ids in byname.values() for i in ids if i not in used]
    for key,d in sorted(daily.items()):
        if d["issues"] or sorted(d["frames"])!=[1,2,3,4]:
            skip.append([key,"incomplete or ambiguous daily",d["issues"]])
            continue
        chosen.append(dict(key=key, group=d["group"], kind="daily",frames=d["frames"],
                           batch=files[d["frames"][1]]["name"][:8],
                           flag=key in ("li-yuan","nunavut","marina")))
    a,b = [{r[0].strip():r for r in book(work,files,i)} for i in (39423733,39423730)]
    for key in sorted(set(a)|set(b)|set(fast)):
        if key not in a or key not in b or a[key][1]!=b[key][1]:
            skip.append([key,"unmatched master sheet identity"])
            continue
        if any(x not in (None,"",0) for x in a[key][2:6]+b[key][2:9]):
            skip.append([key,"removal, missing frame or stitching flag"])
            continue
        frames = fast.get(key,{})
        if not all(len(frames.get(i,[]))==1 for i in range(1,26)):
            skip.append([key,"non-continuous frames 01-25"])
            continue
        chosen.append(dict(key=key, group=a[key][1], kind="fast",batch=None,flag=False,
                           frames={i:frames[i][0] for i in range(1,26,3)}))
    records = []
    hashes = {}
    for j,item in enumerate(chosen):
        for i in item["frames"].values():
            hashes.setdefault(files[i]["md5"],[]).append(j)
    for j,item in enumerate(chosen):
        if any(len(hashes[files[i]["md5"]])>1 for i in item["frames"].values()):
            skip.append([item["key"],"repeated SWC hash"])
        else:
            item["id"] = ("D" if item["kind"]=="daily" else "F")+f"{j+1:03d}"
            records.append(item)
    return dict(records=records, excluded=skip, unmatched_daily=unmatched)


def main(work):
    files = catalog(work)
    spec = plan(work,files)
    jobs = sorted({i for r in spec["records"] for i in r["frames"].values()} |
                  {39421615,39423733,39423730})
    print("Selected",len(spec["records"]),"series and",len(jobs),"files",flush=True)
    failed = []
    def one(i):
        try:
            return i, fetch(work,i,files[i])
        except (ValueError,OSError) as err:
            print(str(err),flush=True)
            return i, None
    with ThreadPoolExecutor(max_workers=8) as pool:
        for j,(i,h) in enumerate(pool.map(one,jobs),1):
            if not h:
                failed.append(i)
            files[i]["sha256"] = h
            if j%50==0:
                print(j, "files processed", flush=True)
    check(not failed, "Unverified files "+str(failed))
    spec["sources"] = {i:files[i] for i in jobs}
    spec["unmatched_daily"] = [files[i]["name"] for i in spec["unmatched_daily"]]
    save(work/"source.json",spec)


if __name__=="__main__":
    main(Path(sys.argv[1]))
