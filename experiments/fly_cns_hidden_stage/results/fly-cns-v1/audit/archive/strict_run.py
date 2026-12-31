"""Strict version: every embryo is first turned head-left, belly-down (from its own organs), then only small turns/shifts are allowed to improve the fit."""
import numpy as np, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results'))
import cns_same_age_check as C
ORI = {}
def pair_anat(args):
    a, b, seed = args; rng = np.random.default_rng(seed); A = ORI[a][rng.choice(len(ORI[a]), min(C.N_PTS, len(ORI[a])), False)]; B = ORI[b][rng.choice(len(ORI[b]), min(C.N_PTS, len(ORI[b])), False)]
    m = min(len(A), len(B)); A, B = A[:m], B[:m]; best = None
    for f in (np.eye(3), C.FLIP):
        R, t, _ = C._icp((A @ f)[:500], B[:500], np.eye(3), B.mean(0) - (A @ f).mean(0), 25); d, R, t = C.w2_rigid(A @ f, B, R, t)
        if best is None or d < best[0]: best = (d, R)
    ang = np.degrees(np.arccos(np.clip((np.trace(best[1]) - 1) / 2, -1, 1))); return a, b, best[0], ang
