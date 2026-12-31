"""Made-up fly CNS point clouds with a KNOWN answer, cut and sampled like the real Flysta3D embryos."""
import numpy as np
A0, B0, C0 = 233.0, 90.0, 90.0     # half length / height / width in um (real embryos here: about 466 um long, 7 um slices)
T  = np.array([7.3, 9.5, 13.0, 20.6])
END= np.array([1.45, 1.00, .95, .55])*np.pi  # how far the nerve cord reaches round the embryo (tail retracts, then cord shortens)
WID= np.array([40, 38, 35, 25.]); THK=np.array([15, 18, 20, 30.]); DEP=np.array([5, 6, 10, 20.]); BRN=np.array([.30,.32,.35,.40])

def clean_cns(t, n, rng, size=1., asp=(1.,1.), brain=1.):
    f=lambda v: np.interp(t,T,v); nb=int(n*f(BRN)); nv=n-nb; a,b=A0*asp[0],B0*asp[1]
    phi=rng.uniform(.22*np.pi,f(END),nv); d=f(DEP)+rng.uniform(0,f(THK),nv)
    V=np.c_[-(a-d)*np.cos(phi),-(b-d)*np.sin(phi),rng.uniform(-1,1,nv)*f(WID)]
    u=rng.normal(size=(nb,3)); u/=np.linalg.norm(u,axis=1)[:,None]; u*=rng.uniform(0,1,nb)[:,None]**(1/3)
    side=rng.choice([-1,1],nb); Br=np.c_[-(a-65)+u[:,0]*40*brain, 22+u[:,1]*36*brain, side*32+u[:,2]*28*brain]
    return np.vstack([V,Br])*size

def warp(X, amp, rng, k=6):
    U=np.zeros_like(X)
    for _ in range(k):
        L=rng.uniform(200,500); w=rng.normal(size=3); w*=2*np.pi/L/np.linalg.norm(w); U+=np.sin(X@w+rng.uniform(0,2*np.pi))[:,None]*rng.normal(size=3)
    return X+U*(amp/np.sqrt((U**2).sum(1).mean()))

def embryo(t, rng, n=5000, slices=22, sig_t=.5, size_sd=.05, amp=10., jit=(2.,4.), junk=.04):
    """individual differences (timing, size, bending) + cutting errors (7 um slices, missing outer slices, slice jitter, wrong labels)"""
    X=clean_cns(np.clip(t+rng.normal(0,sig_t),7.3,20.6),n*2,rng,1+rng.normal(0,size_sd),(1+rng.normal(0,size_sd/2),1+rng.normal(0,size_sd/2)),1+rng.normal(0,.08))
    X=warp(X,amp,rng); m=int(junk*n*2); u=rng.normal(size=(m,3)); u/=np.linalg.norm(u,axis=1)[:,None]; X=np.vstack([X,u*rng.uniform(0,1,m)[:,None]**(1/3)*[A0,B0,C0]])
    z0=-slices*7/2+rng.normal(0,7); s=np.floor((X[:,2]-z0)/7).astype(int); keep=(s>=0)&(s<slices)
    for q in rng.choice(slices,rng.integers(0,3),False): keep&=s!=q
    X,s=X[keep],s[keep]; X[:,2]=(s+.5)*7+z0
    for q in np.unique(s):
        g=s==q; th=np.deg2rad(rng.normal(0,jit[0])); R=np.array([[np.cos(th),-np.sin(th)],[np.sin(th),np.cos(th)]]); X[g,:2]=X[g,:2]@R.T+rng.normal(0,jit[1],2)
    return X[rng.choice(len(X),min(n,len(X)),False)]

def random_pose(X, rng):
    q=rng.normal(size=4); w,x,y,z=q/np.linalg.norm(q)
    R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
    return (X*[1,1,rng.choice([-1,1])])@R.T+rng.normal(size=3)*200
