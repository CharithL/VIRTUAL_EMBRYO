"""Only early.csv is read. One fixed cutoff for all four future times."""
import argparse
from itertools import combinations
from pathlib import Path
import re
import numpy as np

from data import SPEC, EARLY, LATE, PRIMARY, ROWS, read_counts, digest, write_json

MODELS = ("M0","M1","M2","M3","M4")
PAIRS = tuple(combinations(range(len(ROWS)), 2))


def groups(pair):
    i,j = pair
    return [(i,j)] + [(k,) for k in range(len(ROWS)) if k not in (i,j)]


def design(hours, damped=False, daily=False):
    t = np.asarray(hours, dtype=float)
    trend = 1.0 - np.exp2(-t/SPEC["rate_half_life_hours"]) if damped else t/24
    cols = [np.ones_like(t), trend]
    if daily:
        phase = 2*np.pi*t/SPEC["phase_period_hours"]
        cols += [np.sin(phase), np.cos(phase)]
    return np.column_stack(cols)


def fit(y, damped=False, daily=False):
    if y.ndim != 2 or y.shape[1] != len(EARLY):
        raise ValueError("Use exactly the five early counts per arbor")
    x = design(EARLY, damped, daily)
    coefs, _, rank, _ = np.linalg.lstsq(x, y.T, rcond=None)
    if rank != x.shape[1]:
        raise ValueError("Rank deficient design")
    return coefs.T


def models(y):
    out = {"M0": np.repeat(y[:, -1:], len(LATE), axis=1)}
    for name in MODELS[1:]:
        damped, daily = name in ("M2","M4"), name in ("M3","M4")
        beta = fit(y, damped, daily)
        out[name] = np.maximum(0, beta @ design(LATE, damped, daily).T)
    return out


def transferred_phase(y, pair):
    """Secondary check. Learn phase only from the OTHER 14 fish under this assignment."""
    parts = groups(pair)
    coeff = fit(y, daily=True)[:,2:]
    means = np.array([coeff[list(ids)].mean(axis=0) for ids in parts])
    shared = np.empty_like(coeff)
    for k, ids in enumerate(parts):
        shared[list(ids)] = np.delete(means, k, axis=0).mean(axis=0)
    early_wave = shared @ design(EARLY, daily=True)[:, 2:].T
    trend = fit(y - early_wave) @ design([PRIMARY]).T
    wave = shared @ design([PRIMARY], daily=True)[:, 2:].T
    return np.maximum(0, (trend+wave)[:,0])


def freeze(early, target, code):
    if not re.fullmatch(r"[0-9a-f]{40}", code):
        raise ValueError("Provide the full implementation commit")
    labels, y = read_counts(early, EARLY)
    record = {"code_commit":code, "source_sha256":SPEC["sha256"],
              "input_sha256":digest(early), "rows":ROWS, "cells":labels,
              "cutoff":EARLY[-1], "hours":LATE, "primary":PRIMARY,
              "forecasts":{k:v.tolist() for k,v in models(y).items()},
              "transferred_phase_36":{f"{ROWS[i]}+{ROWS[j]}":transferred_phase(y,(i,j)).tolist()
                                      for i,j in PAIRS}}
    write_json(target, record)
    print("Frozen 5 x 16 x 4 predictions and 120 conditional sensitivity runs.")
    print("Forecast SHA-256", digest(target))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("early", type=Path)
    p.add_argument("target", type=Path)
    p.add_argument("--code", required=True)
    a = p.parse_args()
    freeze(a.early, a.target, a.code)
