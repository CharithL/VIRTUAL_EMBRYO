"""Shape comparison of the REAL embryos. Main measure unchanged from cns_same_age_check.py; the others only test whether the answer depends on it."""
import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results'))
import cns_same_age_check as C
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree
CNS = {}; SCALE = {}          # filled by the caller: key -> CNS cells (um), key -> size factor

def draw(X, n, rng): return X[rng.choice(len(X), min(n, len(X)), False)]

def matched(P, B):
    c = ((P[:, None] - B[None]) ** 2).sum(-1); r, k = linear_sum_assignment(c); return np.sort(c[r, k])

def _kab2(P, Q):
    a, b = P.mean(0), Q.mean(0); U, _, Vt = np.linalg.svd((P - a).T @ (Q - b)); s = np.sign(np.linalg.det(Vt.T @ U.T))
    R = Vt.T @ np.diag([1, s]) @ U.T; return R, b - R @ a

def side_view(A, B):
    """same idea in the 2D side view (slices are sagittal), so missing outer slices matter less"""
    tB = cKDTree(B[:300]); cand = []
    for f in (1, -1):
        Af = A * [1, f]; a = Af[:300]; tA0 = cKDTree(a)
        for th in np.deg2rad(np.arange(0, 360, 30)):
            R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]); t = B.mean(0) - R @ Af.mean(0)
            for k in range(16):
                P = a @ R.T + t; d1, i = tB.query(P); d2, j = tA0.query((B[:300] - t) @ R); cost = np.sort(np.r_[d1, d2])[:540]
                if k < 15:
                    PP, QQ, d = np.vstack([a, a[j]]), np.vstack([B[i], B[:300]]), np.r_[d1, d2]; ok = d <= np.quantile(d, .9); R, t = _kab2(PP[ok], QQ[ok])
            cand.append(((cost ** 2).mean(), f, R, t))
    cand.sort(key=lambda q: q[0]); out = []
    for _, f, R, t in cand[:2]:
        Af = A * [1, f]
        for _ in range(3):
            P = Af @ R.T + t; c = ((P[:, None] - B[None]) ** 2).sum(-1); r, k = linear_sum_assignment(c); R, t = _kab2(Af[r], B[k])
        out.append(np.sqrt(matched(Af @ R.T + t, B).mean()))
    return float(min(out))

def pair(args):
    a, b, seed, full = args; rng = np.random.default_rng(seed); A, B = draw(CNS[a], C.N_PTS, rng), draw(CNS[b], C.N_PTS, rng); m = min(len(A), len(B)); A, B = A[:m], B[:m]
    d, R, t, f = C.shape_distance(A, B, rng, full=True); out = dict(a=a, b=b, seed=seed, main=d)
    if full:
        s = matched((A @ f) @ R.T + t, B); out['trimmed'] = float(np.sqrt(s[:int(.9 * len(s))].mean()))
        out['side'] = side_view(A[:, :2], B[:, :2]); out['sized'] = C.shape_distance(A * SCALE[a], B * SCALE[b], rng)
    return out

def distance_profile(X, rng, n=40000):
    i, j = rng.integers(0, len(X), (2, n)); return np.quantile(np.linalg.norm(X[i] - X[j], axis=1), np.linspace(.005, .995, 200))
