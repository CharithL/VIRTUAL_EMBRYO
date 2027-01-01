"""Audit Amat et al. Supplementary Data 1, from the publisher ZIP or extracted MAT.
Usage: python extract.py archive.zip output_directory
Dependencies: numpy, scipy. No training, interpolation, forecasting or imputation.
"""
from pathlib import Path
import sys, csv, io, zipfile, hashlib, collections
import numpy as np
from scipy.io import loadmat
path,out=Path(sys.argv[1]),Path(sys.argv[2])
out.mkdir(exist_ok=True,parents=True)
data=zipfile.ZipFile(path).read('NervousSystem.mat') if zipfile.is_zipfile(path) else path.read_bytes()
if hashlib.sha256(data).hexdigest()!='e280eb8437ac0a24ec0fa936257076b69a42504fae27694bb469b7b4927b3c22':
    raise ValueError('Source version differs from the archived audit. Inspect before comparing.')
m=loadmat(io.BytesIO(data),simplify_cells=True)
a=m['trackingNeuroblastCurated']
tag=m['tagcell']
assert np.isfinite(a).all() and (a[:,[0,4,5]]==np.floor(a[:,[0,4,5]])).all()
t={int(r[0]):int(r[5]) for r in a}
p={int(r[0]):int(r[4]) for r in a}
xyz={int(r[0]):tuple(round(float(x),7) for x in r[1:4]*m['stackResolution']) for r in a}
assert len(t)==len(a)
children={i:[] for i in t}
for i,j in p.items():
    if j!=-1:
        assert t[j]<t[i]
        children[j].append(i)
seq=sorted(t,key=lambda i:(t[i],i))
def save(name,cols,rows):
    with open(out/(name+'.csv'),'w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(cols.split())
        w.writerows(rows)
save('observations','node_id parent_node_id frame elapsed_s x_um y_um z_um',((i,p[i],t[i],30*t[i],*xyz[i]) for i in seq))
save('type_anchors_for_audit_only','node_id frame type_code label',((i,t[i],k,tag[k-1] if k in range(1,11) else 'unresolved') for i,k in m['mapLineageToNBType'].astype(int)))
save('branch_points','parent_node_id parent_frame daughter1_id daughter1_frame daughter2_id daughter2_frame',((i,t[i],j,t[j],k,t[k]) for i in seq if len(children[i])==2 for j,k in [sorted(children[i])]))
save('gaps','parent_node_id parent_frame node_id frame',((p[i],t[p[i]],i,t[i]) for i in seq if p[i]!=-1 and t[i]!=t[p[i]]+1))
def follow(i,goal):
    while t[i]<goal:
        if len(children[i])!=1:return ('branch' if children[i] else 'end'),None
        j=children[i][0]
        if t[j]!=t[i]+1:return 'gap',None
        i=j
    return 'continuous',i
def endpoints(i,goal):
    if t[i]>=goal:return [i] if t[i]==goal else []
    return [j for child in children[i] for j in endpoints(child,goal)]
frames=collections.defaultdict(list)
for i in seq:frames[t[i]].append(i)
cohorts=[]
for f in sorted(frames):
    for h in (2,10,30):
        if f+h>max(frames):continue
        counts=collections.Counter(follow(i,f+h)[0] for i in frames[f])
        cohorts.append([f,f+h,h*30,len(frames[f]),*[counts[c] for c in ('continuous','branch','end','gap')]])
save('coverage','start_frame target_frame horizon_s n_start n_continuous n_branch_first n_end_first n_gap_first',cohorts)
for f in (100,180):
    rows=[]
    for i in frames[f]:
        status,j=follow(i,f+30)
        ends=endpoints(i,f+30)
        rows.append([i,*xyz[i],status,j or '',*(xyz[j] if j else ('','','')),len(ends),'|'.join(map(str,sorted(ends)))])
    save(f'window_{f}_{f+30}','start_node x0_um y0_um z0_um first_status end_node_if_continuous x1_um y1_um z1_um n_descendant_nodes_at_target endpoint_ids',rows)
    print(f,len(rows),collections.Counter(r[4] for r in rows))
print(len(a),'observations',len(frames),'frames',sum(j==-1 for j in p.values()),'roots')
