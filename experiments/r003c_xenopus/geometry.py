"""Trace geometry and early extraction. The cutoff is enforced before opening any tree."""
import math
from pathlib import Path
import sys
from source import GRID, load, save, sha, check


def tree(text):
    xyz, parent = {}, {}
    for line in text.splitlines():
        fields = line.split("#",1)[0].split()
        if not fields:
            continue
        check(len(fields)>=7,"short SWC record")
        node = int(fields[0])
        check(node>=0 and node not in xyz,"duplicate or invalid node")
        xyz[node] = tuple(map(float,fields[2:5]))
        check(all(math.isfinite(v) for v in xyz[node]),"nonfinite coordinates")
        parent[node] = int(fields[6])
    check(len(xyz)>1, "empty or one node")
    roots = {i for i,p in parent.items() if p==-1 or (p==0 and 0 not in parent)}
    check(roots, "no root")
    seen = set(roots)
    for i in xyz:
        path = set()
        while i not in seen:
            check(i in parent and i not in path,"cycle or missing parent")
            path.add(i)
            i = parent[i]
        seen.update(path)
    length = math.fsum(math.dist(xyz[i],xyz[p]) for i,p in parent.items() if i not in roots)
    return dict(length=length,tips=len(set(xyz)-set(parent.values())),roots=len(roots))


def extract(work, spec, r, future=False):
    out = []
    for t in GRID[r["kind"]][int(future)]:
        i = str(r["frames"][str(t)])
        p = work/"files"/i
        check(sha(p)==spec["sources"][i]["sha256"], "Changed source "+i)
        try:
            m = tree(p.read_text(encoding="utf-8-sig"))
        except ValueError as err:
            return {"excluded":str(err),"file":i}
        if r["kind"]=="fast":
            m.pop("length")
        out.append(m)
    return out


def early(work):
    spec = load(work/"source.json")
    data = dict(source_sha256=sha(work/"source.json"),rows=[],excluded=[])
    for r in spec["records"]:
        v = extract(work,spec,r)
        if isinstance(v,dict):
            data["excluded"].append([r["id"],v])
            continue
        data["rows"].append(dict(id=r["id"],group=r["group"],kind=r["kind"],values=v))
    save(work/"early.json",data)
    print("Usable early series",len(data["rows"]),"invalid",len(data["excluded"]))


if __name__=="__main__":
    early(Path(sys.argv[1]))
