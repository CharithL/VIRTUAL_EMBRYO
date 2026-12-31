import numpy as np, itertools, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results'))
import cns_same_age_check as C, synthetic_embryos as S
AGES=NC=NS=WIN=PAIRS=None
def setup(ages,nc,ns):
    global AGES,NC,NS,WIN,PAIRS
    AGES,NC,NS=map(np.asarray,(ages,nc,ns)); WIN=np.array([C.window_of(a) for a in AGES]); PAIRS=[(i,j) for i,j in itertools.combinations(range(len(AGES)),2) if WIN[i]==WIN[j]]
SCEN={'clear clock (small individual differences)':dict(sig_t=.3,size_sd=.03,amp=6.),
      'middle case':dict(sig_t=.8,size_sd=.05,amp=12.),
      'individual differences drown the clock':dict(sig_t=2.5,size_sd=.08,amp=22.),
      'no clock at all (age labels are random)':dict(sig_t=.8,size_sd=.05,amp=12.)}
def cohort(a):
    name,seed,n=a; rng=np.random.default_rng(seed*7919+list(SCEN).index(name)); kw=SCEN[name]; t=AGES.copy()
    if 'random' in name:
        for w in (0,1): q=np.where(WIN==w)[0]; t[q]=t[rng.permutation(q)]
    X=[S.embryo(t[i],rng,int(NC[i]),int(NS[i]),**kw) for i in range(len(t))]; D=np.full((len(t),)*2,np.nan)
    for i,j in PAIRS:
        a_=X[i][rng.choice(len(X[i]),min(n,len(X[i])),False)]; b_=X[j][rng.choice(len(X[j]),min(n,len(X[j])),False)]; m=min(len(a_),len(b_)); D[i,j]=D[j,i]=C.w2_rigid(a_[:m],b_[:m],np.eye(3),np.zeros(3),2)[0]
    r=C.judge(AGES,D,rng,n_perm=1000,n_boot=200); r.update(scenario=name,seed=seed,n=n); return r
def posecheck(seed):
    rng=np.random.default_rng(50_000+seed); i,j=PAIRS[rng.integers(len(PAIRS))]
    a=S.embryo(AGES[i],rng,int(NC[i]),int(NS[i])); b=S.embryo(AGES[j],rng,int(NC[j]),int(NS[j])); m=min(1000,len(a),len(b)); a1=a[rng.choice(len(a),m,False)]; b1=b[rng.choice(len(b),m,False)]
    known=min(C.w2_rigid(a1@f,b1,np.eye(3),np.zeros(3),4)[0] for f in (np.eye(3),C.FLIP)); return known,C.shape_distance(a1,S.random_pose(b1,rng),rng)

def cohort2(a):
    name,seed,n=a; rng=np.random.default_rng(900_001+seed*7919+list(SCEN).index(name)); kw=SCEN[name]; t=AGES.copy()
    if 'random' in name:
        for w in (0,1): q=np.where(WIN==w)[0]; t[q]=t[rng.permutation(q)]
    X=[S.embryo(t[i],rng,int(NC[i]),int(NS[i]),**kw) for i in range(len(t))]; D=np.full((len(t),)*2,np.nan)
    for i,j in PAIRS:
        a_=X[i][rng.choice(len(X[i]),n,False)]; b_=X[j][rng.choice(len(X[j]),n,False)]; D[i,j]=D[j,i]=C.w2_rigid(a_,b_,np.eye(3),np.zeros(3),1)[0]
    return dict(scenario=name,seed=seed,D=D,**C.judge2(AGES,D,rng))
def truth(a):
    name,h,seed=a; rng=np.random.default_rng(77_000+seed+int(100*h)); t=rng.uniform(13.5,19); kw=SCEN[name]; i=rng.integers(5,21); j=rng.integers(5,21)
    x=S.embryo(t,rng,int(NC[i]),int(NS[i]),**kw); y=S.embryo(t+h,rng,int(NC[j]),int(NS[j]),**kw); return name,h,C.w2_rigid(x[:500],y[:500],np.eye(3),np.zeros(3),1)[0]
