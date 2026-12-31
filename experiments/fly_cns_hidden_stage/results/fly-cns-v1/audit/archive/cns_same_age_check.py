"""Do same-age fly embryos have more similar CNS shapes than embryos 1-2 h apart?

Settings below were fixed BEFORE any real Flysta3D embryo was opened.
Each choice is marked: [source: ...] or [my choice].
"""
import numpy as np
from itertools import permutations, product
from scipy.optimize import linear_sum_assignment
from scipy.spatial import cKDTree

N_PTS = 1000            # cells drawn per embryo per comparison            [my choice]
SAME_H = 0.3            # "same age" = at most 0.3 h apart                 [my choice; ages: Flysta3D preprint]
GAP_H = (1.0, 2.0)      # gap that a "copy the nearest embryo" guess spans [my choice]
WINDOWS = ((7.0, 10.5), (12.9, 20.6))  # stretches where embryos are dense [ages: Flysta3D preprint]
GO_HEADROOM, STOP_HEADROOM, ALPHA = 0.30, 0.10, 0.05                     # [my choice]

ROTS = []
for p in permutations(range(3)):
    for s in product((1, -1), repeat=3):
        M = np.zeros((3, 3)); M[range(3), p] = s
        if np.linalg.det(M) > 0: ROTS.append(M)
FLIP = np.diag([1.0, 1.0, -1.0])

def kabsch(P, Q, w=None):
    w = np.ones(len(P)) if w is None else w; w = w / w.sum()
    a, b = w @ P, w @ Q
    U, _, Vt = np.linalg.svd((P - a).T @ ((Q - b) * w[:, None]))
    D = np.diag([1, 1, np.sign(np.linalg.det(Vt.T @ U.T))])
    R = Vt.T @ D @ U.T
    return R, b - R @ a

def _frame(X):
    c = X.mean(0); _, _, Vt = np.linalg.svd(X - c, full_matrices=False)
    if np.linalg.det(Vt) < 0: Vt[2] *= -1
    return c, Vt

def _icp(A, B, R, t, iters, trim=0.9):
    tA, tB = cKDTree(A), cKDTree(B)
    for k in range(iters + 1):
        d1, i = tB.query(A @ R.T + t); d2, j = tA.query((B - t) @ R)
        cost = (np.sort(d1)[: int(trim * len(d1))] ** 2).mean() + (np.sort(d2)[: int(trim * len(d2))] ** 2).mean()
        if k == iters: return R, t, cost
        P, Q, d = np.vstack([A, A[j]]), np.vstack([B[i], B]), np.r_[d1, d2]
        keep = d <= np.quantile(d, trim); R, t = kabsch(P[keep], Q[keep])

def w2_rigid(A, B, R, t, rounds=4):
    """Turn/shift A onto B while matching cells one-to-one (the idea of stVCR eqs 8-10). Returns RMS gap in um."""
    for _ in range(rounds):
        P = A @ R.T + t
        C = ((P[:, None] - B[None]) ** 2).sum(-1); r, c = linear_sum_assignment(C)
        R, t = kabsch(A[r], B[c])
    P = A @ R.T + t; C = ((P[:, None] - B[None]) ** 2).sum(-1); r, c = linear_sum_assignment(C)
    return float(np.sqrt(C[r, c].mean())), R, t

def shape_distance(XA, XB, rng, n=N_PTS, start=None, full=False):
    """Best rigid fit (rotation, shift, optional left-right mirror; never stretched), then RMS matched distance in um."""
    A = XA[rng.choice(len(XA), min(n, len(XA)), False)]; B = XB[rng.choice(len(XB), min(n, len(XB)), False)]
    m = min(len(A), len(B)); A, B = A[:m], B[:m]
    if start is None:
        cb, Fb = _frame(B); cands = []
        for flip in (np.eye(3), FLIP):
            Af = A @ flip; ca, Fa = _frame(Af)
            for M in ROTS:
                R = Fb.T @ M @ Fa
                R, t, cost = _icp(Af[:150], B[:150], R, cb - R @ ca, 10); cands.append((cost, flip, R, t))
        cands.sort(key=lambda q: q[0]); fin = []
        for _, flip, R, t in cands[:4]:
            R, t, cost = _icp((A @ flip)[:500], B[:500], R, t, 25); fin.append((cost, flip, R, t))
        fin.sort(key=lambda q: q[0]); best = fin[:2]
    else:
        best = [(0, start[0], start[1], start[2])]
    out = min((w2_rigid(A @ f, B, R, t) + (f,) for _, f, R, t in best), key=lambda q: q[0])
    return out if full else out[0]

def split_half(X, rng, n=N_PTS):
    """Two separate handfuls of cells from ONE embryo: the smallest distance this method can show."""
    k = min(n, len(X) // 2); p = rng.permutation(len(X)); A, B = X[p[:k]], X[p[k:2 * k]]
    return w2_rigid(A, B, np.eye(3), np.zeros(3), 2)[0]

def window_of(age):
    for w, (a, b) in enumerate(WINDOWS):
        if a <= age <= b: return w
    return -1

def judge(ages, D, rng, n_perm=5000, n_boot=2000):
    """ages: hours; D: symmetric matrix of shape distances (nan where not computed)."""
    ages = np.asarray(ages, float); win = np.array([window_of(a) for a in ages]); n = len(ages)
    iu = np.triu_indices(n, 1); ok = (win[iu[0]] == win[iu[1]]) & (win[iu[0]] >= 0) & np.isfinite(D[iu])
    I, J, d = iu[0][ok], iu[1][ok], D[iu][ok]
    def stat(ag):
        g = np.abs(ag[I] - ag[J]); s = g <= SAME_H; r = (g >= GAP_H[0]) & (g <= GAP_H[1])
        return (np.log(d[r]).mean() - np.log(d[s]).mean()) if s.any() and r.any() else np.nan, s, r
    obs, s, r = stat(ages); perm = np.empty(n_perm)
    for k in range(n_perm):
        ag = ages.copy()
        for w in set(win[win >= 0]): q = np.where(win == w)[0]; ag[q] = ages[rng.permutation(q)]
        perm[k] = stat(ag)[0]
    p = (1 + np.nansum(perm >= obs)) / (1 + np.isfinite(perm).sum())
    H = {}
    for k in range(n):
        a = d[s & ((I == k) | (J == k))]; b = d[r & ((I == k) | (J == k))]
        if len(a) and len(b): H[k] = 1 - np.median(a) / np.median(b)
    h = np.array(list(H.values())); head = float(np.median(h)) if len(h) else np.nan
    boot = [np.median(rng.choice(h, len(h))) for _ in range(n_boot)] if len(h) else [np.nan]
    verdict = 'STOP' if (p >= ALPHA or head < STOP_HEADROOM) else ('GO' if head >= GO_HEADROOM else 'BORDERLINE')
    return dict(p=float(p), headroom=head, lo=float(np.quantile(boot, .025)), hi=float(np.quantile(boot, .975)),
                same_um=float(np.median(d[s])), gap_um=float(np.median(d[r])), n_same=int(s.sum()), n_gap=int(r.sum()),
                n_embryos=len(h), verdict=verdict)


# ---------------------------------------------------------------------------------------------------------------
# RULE 2. Written after rule 1 (judge) failed on made-up embryos (it said STOP in 11 of 15 runs with a clear clock)
# and BEFORE any real distance was looked at. It uses all pairs instead of only the 10 same-age pairs.
def fit_speed(D, g, w=None):
    """distance^2 = same^2 + (speed * gap)^2.  same: difference of two same-age embryos (um); speed: um of shape change per hour"""
    w = np.ones(len(D)) if w is None else w; y, x = D ** 2, g ** 2; pred = np.full(len(y), np.average(y, weights=w))
    for _ in range(12):
        q = w / pred; X = np.c_[np.ones(len(x)), x]; b = np.linalg.solve(X.T @ (X * q[:, None]) + 1e-12 * np.eye(2), X.T @ (y * q))
        if b[1] < 0: b = np.array([np.average(y, weights=q), 0.])
        if b[0] < 1e-6: b = np.array([1e-6, (q * x * y).sum() / (q * x * x).sum()])
        pred = np.maximum(X @ b, 1e-6)
    return np.sqrt(b[0]), np.sqrt(b[1])

def judge2(ages, D, rng, step=1.5, n_perm=2000, n_boot=400, fit_win=1):
    ages = np.asarray(ages, float); win = np.array([window_of(a) for a in ages]); iu = np.triu_indices(len(ages), 1)
    ok = (win[iu[0]] == win[iu[1]]) & (win[iu[0]] >= 0) & np.isfinite(D[iu]); I, J, d = iu[0][ok], iu[1][ok], D[iu][ok]; W = win[I]
    rk = np.empty(len(d)); groups = [np.where(W == w)[0] for w in np.unique(W) if (W == w).sum() >= 6]
    for q in groups: r = d[q].argsort().argsort().astype(float); rk[q] = (r - r.mean()) / r.std()
    def stat(ag):
        s = 0.
        for q in groups:
            g = np.abs(ag[I[q]] - ag[J[q]]); r = g.argsort().argsort().astype(float); s += (rk[q] * (r - r.mean()) / r.std()).sum()
        return s / sum(map(len, groups))
    obs = stat(ages); perm = np.empty(n_perm)
    for k in range(n_perm):
        ag = ages.copy()
        for w in np.unique(win[win >= 0]): q = np.where(win == w)[0]; ag[q] = ages[rng.permutation(q)]
        perm[k] = stat(ag)
    p = (1 + (perm >= obs).sum()) / (1 + n_perm); f = W == fit_win; g = np.abs(ages[I] - ages[J]); same, speed = fit_speed(d[f], g[f])
    head = lambda s, v, h: 1 - s / np.sqrt(s ** 2 + (v * h) ** 2); B = []; ids = np.where(win == fit_win)[0]
    for _ in range(n_boot):
        m = np.bincount(rng.choice(ids, len(ids)), minlength=len(ages)); w = (m[I[f]] * m[J[f]]).astype(float)
        if (w > 0).sum() > 5: B.append(fit_speed(d[f][w > 0], g[f][w > 0], w[w > 0]))
    B = np.array(B); hs = np.where(B[:, 1] > 1e-9, B[:, 0] / np.maximum(B[:, 1], 1e-9), np.inf); H = head(B[:, 0], B[:, 1], step); h0 = float(head(same, speed, step))
    verdict = 'NO SIGNAL' if p >= ALPHA else ('GO' if h0 >= GO_HEADROOM else 'SIGNAL, BUT STEP TOO SMALL')
    return dict(p=float(p), rho=float(obs), same=float(same), speed=float(speed), hours=float(same / speed) if speed > 0 else np.inf, hours_lo=float(np.quantile(hs, .025)), hours_hi=float(np.quantile(hs, .975)),
                head=h0, head_lo=float(np.quantile(H, .025)), head_hi=float(np.quantile(H, .975)), verdict=verdict)
