"""Cell 16 of the earlier analysis, unchanged. It made hidden-stage-table.csv and the 46%. A record, not a standalone script."""
from scipy.optimize import linear_sum_assignment
G={'13-13.8 h':[q for q in range(nE) if 12.9<ages[q]<14],'15.8-17.6 h':[q for q in range(nE) if 15.7<ages[q]<17.7],'18.4-20.5 h':[q for q in range(nE) if ages[q]>18]}
print({k:len(v) for k,v in G.items()},'mean ages',{k:round(float(ages[v].mean()),2) for k,v in G.items()}); D=DM['main']
wi=lambda v: np.median([D[i,j] for i,j in itertools.combinations(v,2)]); be=lambda a,b: np.median([D[i,j] for i in a for j in b])
gk=list(G); print('one embryo vs one embryo (um): within',{k:round(float(wi(v)),1) for k,v in G.items()},'| between',{f'{a} -> {b}':round(float(be(G[a],G[b])),1) for a,b in ((gk[0],gk[1]),(gk[1],gk[2]),(gk[0],gk[2]))})
def fit(A,B):
    best=None
    for f_ in (np.eye(3),C.FLIP):
        R,t,_=C._icp((A@f_)[:500],B[:500],np.eye(3),B.mean(0)-(A@f_).mean(0),20); d,R,t=C.w2_rigid(A@f_,B,R,t,2)
        if best is None or d<best[0]: best=(d,f_,R,t)
    return best
rng=np.random.default_rng(21); dr=lambda X,n: X[rng.choice(len(X),n,len(X)<n)]
def pool(v,n=1000):
    ref=min(v,key=lambda q: np.nanmean([D[q,r] for r in v if r!=q]) if len(v)>1 else 0); B=dr(ST.ORI[KEYS[ref]],1000); out=[]
    for q in v:
        A=dr(ST.ORI[KEYS[q]],1000); _,f_,R,t=fit(A,B); out.append(((ST.ORI[KEYS[q]]@f_)@R.T+t)[rng.choice(len(ST.ORI[KEYS[q]]),1500,False)])
    return out
P0,P1,P2=(pool(G[k]) for k in gk); mix=lambda L_: dr(np.vstack(L_),1000)
m0,m2=mix(P0),mix(P2); _,f_,R,t=fit(m0,m2); m0a=(m0@f_)@R.T+t; r_,c_=linear_sum_assignment(((m0a[:,None]-m2[None])**2).sum(-1)); t0_,t2_=ages[G[gk[0]]].mean(),ages[G[gk[2]]].mean(); rows=[]
for n,q in enumerate(G[gk[1]]):
    E=dr(ST.ORI[KEYS[q]],1000); w_=(ages[q]-t0_)/(t2_-t0_); mid=(1-w_)*m0a[r_]+w_*m2[c_]
    rows.append(dict(age=ages[q],typical_same_stage=fit(E,mix([p for m,p in enumerate(P1) if m!=n]))[0],copy_earlier=fit(E,m0)[0],copy_later=fit(E,m2)[0],halfway=fit(E,mid)[0]))
T3=pd.DataFrame(rows); print('\nHIDDEN-STAGE FEASIBILITY: each of the 9 embryos against a GROUP shape (um)'); print(T3.round(1).to_string()); med=T3.median(); print('median',med.round(1).to_dict())
for c in ('copy_earlier','copy_later','halfway'):
    h=1-T3.typical_same_stage/T3[c]; print(f'   room to beat "{c}": {100*np.median(h):.0f}%  (9 embryos: {100*h.min():.0f}% to {100*h.max():.0f}%; better in {(h>0).sum()} of 9)')
pickle.dump((T3,G),open(CACHE+'hidden_stage.pkl','wb'))
