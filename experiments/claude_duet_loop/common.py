"""Shared fixed rules and scoring for the Claude Duet forecast loop.

The rules are R003B/R003C's, unchanged: M0 repeats the last value, M1 is
a + b(t/24), M2 is a + b(1 - 2^(-t/24)), with t in hours, fitted by ordinary
least squares to the early points of one unit, predictions clipped at zero.
"""
import hashlib
import json
import subprocess
import urllib.request
from pathlib import Path

import numpy as np

RULES = ("M0", "M1", "M2")


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def save(path, obj):
    with Path(path).open("x", encoding="utf-8", newline="\n") as f:
        json.dump(obj, f, sort_keys=True, indent=1, allow_nan=False)
        f.write("\n")


def load(path):
    return json.loads(Path(path).read_text())


def basis(rule, t):
    t = np.asarray(t, dtype=float)
    if rule == "M1":
        return t / 24.0
    if rule == "M2":
        return 1.0 - 2.0 ** (-t / 24.0)
    raise ValueError(rule)


def forecast(t_in, y_in, t_out, rule):
    """Forecast one unit. t in hours (any origin), y observed early values."""
    t_in = np.asarray(t_in, float)
    y_in = np.asarray(y_in, float)
    if rule == "M0":
        return max(0.0, float(y_in[np.argmax(t_in)]))
    t0 = t_in.min()
    x = basis(rule, t_in - t0)
    X = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(X, y_in, rcond=None)
    xo = basis(rule, np.asarray([t_out - t0]))[0]
    return max(0.0, float(coef[0] + coef[1] * xo))


def paired_boot(err, clusters, seed, n=10000):
    """err: dict rule -> array of absolute errors per unit; clusters: array of
    cluster keys per unit (units resampled as whole clusters). Returns MAE and
    M2-minus-comparator differences with 95% percentile intervals."""
    keys = np.asarray(clusters)
    uniq = sorted(set(keys.tolist()))
    idx = [np.flatnonzero(keys == k) for k in uniq]
    rng = np.random.Generator(np.random.PCG64(seed))
    out = {"units": int(len(keys)), "clusters": len(uniq),
           "mae": {r: float(np.mean(err[r])) for r in RULES}}
    draws = {c: [] for c in ("M0", "M1")}
    for _ in range(n):
        pick = rng.integers(0, len(uniq), len(uniq))
        rows = np.concatenate([idx[p] for p in pick])
        m2 = err["M2"][rows].mean()
        for c in draws:
            draws[c].append(m2 - err[c][rows].mean())
    for c in draws:
        d = np.asarray(draws[c])
        lo, hi = np.percentile(d, [2.5, 97.5])
        diff = out["mae"]["M2"] - out["mae"][c]
        out["M2_minus_" + c] = {
            "diff": float(diff), "lo": float(lo), "hi": float(hi),
            "reduction_pct": (None if out["mae"][c] == 0 else float(-100 * diff / out["mae"][c])),
            "verdict": ("supports M2" if hi < 0 else "favors " + c if lo > 0 else "inconclusive")}
    out["pass"] = bool(len(uniq) >= 12 and out["M2_minus_M0"]["hi"] < 0
                       and out["M2_minus_M1"]["hi"] < 0)
    return out


def verify_remote(commit, relpaths, repo="CharithL/VIRTUAL_EMBRYO"):
    """Read each locked file back from GitHub at the pushed commit and compare bytes."""
    root = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                               text=True, check=True).stdout.strip())
    for rel in relpaths:
        url = "https://raw.githubusercontent.com/%s/%s/%s" % (repo, commit, rel)
        with urllib.request.urlopen(url, timeout=60) as r:
            remote = r.read()
        if remote != (root / rel).read_bytes():
            raise ValueError("Remote bytes differ: " + rel)
    return True
