"""Frozen partner selection design. This module receives no White reconstructions."""
from dataclasses import dataclass
from itertools import permutations
from sources import np, TIMES, require
from anatomy import KINDS
from models import estimate, fold, FOLDS
from scipy.spatial import cKDTree
from scipy.special import expit, logit

FULL = 'CTHLGBQ'
NETWORK = 'CTRID'
COMBINED = NETWORK+'HLGBQ'
SPECS = {
    'prevalence':'', 'contact':'C', 'type':'T', 'reference':'CT', 'expanded':FULL,
    'no_type':'CHLGBQ', 'no_contact':'TLGBQ','no_length':'CTHGBQ',
    'no_growth':'CTHLBQ','no_branch':'CTHLGQ','no_proximity':'CTHLGB',
    'no_persistence':'CTLGBQ','with_position':FULL+'P',
    'contact_length':'CL', 'reference_length':'CTL',
    'reverse':'CTR', 'mirror':'CTI', 'degree':'CTD',
    'network':NETWORK, 'network_length':NETWORK+'L', 'combined':COMBINED,
    **{'combined_no_'+name:COMBINED.replace(code,'') for name,code in [
        ('length','L'), ('growth','G'), ('persistence','H'), ('branch','B'),
        ('proximity','Q'), ('reverse','R'), ('mirror','I'), ('degree','D')]},
}
MOLECULAR = {'matched':FULL,'with_expression':FULL+'M','with_products':FULL+'MX'}


@dataclass
class Panel:
    pairs: list
    folds: np.ndarray
    blocks: dict
    mapped: np.ndarray
    audit: dict


def mirror_map(ids,roster):
    """Only literal same-class L/R pairs with both traces in the prefix."""
    known = set(ids)
    result = {}
    for name in sorted(known):
        if name.endswith(('L','R')):
            other = name[:-1]+('R' if name[-1]=='L' else 'L')
            if other in known and roster[name][0]==roster[other][0]:
                result[name] = other
    return result


def network_features(hist,ids,pairs,roster):
    """No target-stage data. Degrees exclude the entire focal dyad."""
    known = set(ids)
    mirrors = mirror_map(ids,roster)
    graphs = [{(a,b) for (a,b),n in h.counts.items()
               if n>0 and a in known and b in known and a!=b} for h in hist]
    unions = (set.union(*graphs),graphs[-1])
    degrees = []
    for edges in unions:
        incoming,outgoing = {k:set() for k in ids},{k:set() for k in ids}
        for a,b in edges:
            outgoing[a].add(b)
            incoming[b].add(a)
        degrees.append((incoming,outgoing))
    reverse,mirror,counts = [],[],[]
    for a,b in pairs:
        require((a,b) not in unions[0], 'Historical target in forecast set')
        reverse.append([int((b,a) in g) for g in unions])
        parallel = (mirrors.get(a),mirrors.get(b))
        ok = None not in parallel and parallel not in ((a,b),(b,a))
        mirror.append([int(ok),*[int(ok and parallel in g) for g in unions]])
        counts.append([len(adj[k]-{other}) for both in degrees
                       for k,other in ((a,b),(b,a)) for adj in both])
    blocks = dict(R=np.asarray(reverse,float),I=np.asarray(mirror,float),D=np.log1p(counts))
    summary = dict(mirrored_names=len(mirrors),
                   mirror_evaluable=int(blocks['I'][:,0].sum()),
                   mirror_ever=int(blocks['I'][:,1].sum()),
                   reverse_ever=int(blocks['R'][:,0].sum()))
    return blocks,summary


def panel(hist,roster,genes):
    d = len(hist)
    require(d in (4,6) and [x.stage for x in hist]==list(range(1,d+1)),'Wrong origin or missing stage')
    ids = sorted(set.intersection(*(set(h.traces) for h in hist)))
    n = len(ids)
    require(n>=2,'Too few shared neurons')
    now = hist[-1]
    prior = set().union(*(x.counts.keys() for x in hist))
    pool = [p for p in permutations(ids,2) if p not in prior]
    pairs = [p for p in pool if now.area.get(p,0)>0]
    require(pairs,'No eligible contacts')
    groups = np.asarray([fold(a,b,roster) for a,b in pairs])
    times = np.array([TIMES[x.stage] for x in hist],float)
    intervals = np.diff(times)
    by = {k:i for i,k in enumerate(ids)}
    i,j = np.array([(by[a],by[b]) for a,b in pairs]).T
    area,loglen,pos = [],[],[]
    for x in hist:
        mat = np.array([[x.area.get((a,b),0.) for b in ids] for a in ids])
        require((mat>0).any(),'Empty contact matrix')
        area.append(np.log1p(mat[i,j]/np.median(mat[mat>0])))
        loglen.append(np.log([x.traces[k].length for k in ids]))
        centers = np.array([x.traces[k].center for k in ids])
        offset = centers-centers.mean(0)
        scale = np.median(np.linalg.norm(offset,axis=1))
        require(scale>0,'Degenerate geometry')
        pos.append(offset/scale)
    A = np.array(area)
    hit = (A>0).astype(float)
    L = np.array(loglen)
    G = (L[-1]-L[0])/times[-1]
    recent = (L[-1]-L[-2])/intervals[-1]
    occupancy = ((hit[1:]+hit[:-1])/2).T@intervals/times[-1]
    burden = ((A[1:]+A[:-1])/2).T@intervals/times[-1]
    changes = np.abs(np.diff(hit,axis=0)).mean(0)
    age_first = times[np.argmax(hit,axis=0)]/times[-1]
    kind = np.array([[float(roster[k][1]==t) for t in KINDS] for k in ids])
    combos = (kind[i,:,None]*kind[j,None,:]).reshape(len(pairs),-1)
    branch = np.log1p([[x.traces[k].branches for k in ids] for x in hist])
    bchange = (branch[-1]-branch[0])/times[-1]
    # Directional proximity of one neuron's cable to another in the current image.
    trees = {k:cKDTree(now.traces[k].points) for k in ids}
    def close(a,b):
        tr = now.traces[a]
        distance = trees[b].query(tr.points,k=1,workers=1)[0]
        return float(tr.weights@(1./(1.+distance/(.05*scale))))
    q = np.array([[close(a,b),close(b,a)] for a,b in pairs])
    geo = []
    for c in (pos[0],pos[-1]):
        geo.extend((np.linalg.norm(c[i]-c[j],axis=1),np.linalg.norm(c[i],axis=1),
                    np.linalg.norm(c[j],axis=1)))
    blocks = dict(C=np.column_stack((A[-1],A[0],A[:-1].max(0),hit[:-1].mean(0))),
                  T=np.column_stack((kind[i],kind[j],combos)),
                  H=np.column_stack((occupancy,burden,changes,age_first)),
                  L=np.column_stack((L[-1,i],L[-1,j])),
                  G=np.column_stack((G[i],G[j],recent[i],recent[j])),
                  B=np.column_stack((branch[-1,i],branch[-1,j],bchange[i],bchange[j])),
                  Q=q,P=np.column_stack(geo))
    network,graph_audit = network_features(hist,ids,pairs,roster)
    blocks.update(network)
    require(all(np.isfinite(x).all() for x in blocks.values()),'Invalid feature value')
    mapped = np.array([a in genes and b in genes for a,b in pairs])
    if mapped.any():
        expr = np.full((len(pairs),8),np.nan)
        expr[mapped] = np.array([np.r_[genes[a],genes[b]] for a,b in pairs if a in genes and b in genes])
        blocks['M'] = expr
        blocks['X'] = expr[:,:4]*expr[:,[5,4,7,6]]
    summary = dict(origin=d,shared_neurons=n,network=graph_audit,ordered_nonself=n*(n-1),no_earlier_site=len(pool),
                   touching=len(pairs),class_folds=np.bincount(groups,minlength=FOLDS).tolist(),
                   mapped_pairs=int(mapped.sum()),mapped_neurons=len(set(ids)&set(genes)),
                   flagged_pairs=sum(any(x.traces[a].cut or x.traces[b].cut for x in hist) for a,b in pairs))
    require(min(summary['class_folds'])>0,'Empty held fold')
    return Panel(pairs,groups,blocks,mapped,summary)


def response(data,observations):
    all_y,seen = [],[]
    for ids,counts in observations:
        all_y.append([int(counts.get(p,0)>0) for p in data.pairs])
        seen.append([a in ids and b in ids for a,b in data.pairs])
    # Each donor contributes one binary label per traceable pair.
    return np.array(all_y,dtype=float),np.array(seen,dtype=bool)


def fit(train,test,obs,spec,restricted=False):
    y,seen = response(train,obs)
    def matrix(data):
        return np.column_stack([data.blocks[k] for k in spec]) if spec else np.empty((len(data.pairs),0))
    x,z = matrix(train),matrix(test)
    values = np.full(len(test.pairs),np.nan)
    logs = []
    subset = test.mapped if restricted else np.ones(len(test.pairs),bool)
    for f in range(FOLDS):
        hold = (test.folds==f)&subset
        keep = train.folds!=f
        if restricted:
            keep &= train.mapped
        donor,idx = np.nonzero(seen & keep[None,:])
        labels = y[donor,idx]
        require(hold.any() and np.isfinite(x[idx]).all() and np.isfinite(z[hold]).all(),
                'Invalid held or training subset')
        values[hold],params = estimate(x[idx],labels,z[hold])
        logs.append(dict(fold=f,training=len(labels),positives=int(labels.sum()),
                         predictions=int(hold.sum()),rate=float(labels.mean()),params=params))
    require(np.isfinite(values[subset]).all(),'Unscored candidate')
    return values,logs


def predict(p4,p6,history,adults,include_genes):
    require(len(adults)==2 and len(history)==6,'Development set changed')
    scores,log = {},{}
    for name,code in SPECS.items():
        scores[name],log[name] = fit(p6,p6,adults,code)
    soon = [(set(s.traces),s.counts) for s in history[4:]]
    scores['short'],log['short'] = fit(p4,p6,soon,FULL)
    offset = np.array([logit(x['rate'])-logit(y['rate'])
                       for x,y in zip(log['expanded'],log['short'])])
    scores['short_shifted'] = expit(logit(np.clip(scores['short'],1e-12,1-1e-12))+offset[p6.folds])
    log['short_shifted'] = dict(fold_offsets=offset.tolist())
    if include_genes:
        for name,code in MOLECULAR.items():
            scores[name],log[name] = fit(p6,p6,adults,code,True)
    rows = [dict(pre=a,post=b,fold=int(p6.folds[i]),
                 **{k:float(v[i]) if np.isfinite(v[i]) else '' for k,v in scores.items()})
            for i,(a,b) in enumerate(p6.pairs)]
    return rows,log
