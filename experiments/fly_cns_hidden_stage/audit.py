"""Post-score diagnostic on 120 distinct pairs. Never import in training."""
import argparse
import csv
import json
import re
from pathlib import Path

import numpy as np
from scipy.stats import rankdata

from run import panel, write_json


def matrix(path, names):
    a = np.full((len(names), len(names)), np.nan)
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            i, j = names.index(row["id_a"]), names.index(row["id_b"])
            val = float(row["distance_um"])
            if i == j or np.isfinite(a[i, j]) or not np.isfinite(val) or val < 0:
                raise ValueError("Repeated, self or invalid pair")
            a[i, j] = a[j, i] = val
    if not np.isfinite(a[np.triu_indices(len(a), 1)]).all():
        raise ValueError("Require the complete 16-embryo matrix")
    return a


def normalized_rank(x):
    z = rankdata(x)
    z -= z.mean()
    norm = np.linalg.norm(z)
    return z/norm if norm else None


def correlation(d, ages, repeats=9999):
    n = len(ages)
    i, j = np.triu_indices(n, 1)
    u = normalized_rank(d[i, j])
    v = normalized_rank(np.abs(ages[i]-ages[j]))
    if u is None or v is None:
        return {"rho": None, "permutation_p": None}
    r = float(u @ v)
    if repeats == 0:
        return r
    # Permuting age labels preserves the multiset of ranks on a complete graph.
    ranks = np.zeros_like(d, dtype=float)
    ranks[i, j] = ranks[j, i] = v
    rng = np.random.default_rng(3701)
    exceed = 0
    for _ in range(repeats):
        idx = rng.permutation(n)
        exceed += abs(u @ ranks[idx[i], idx[j]]) >= abs(r)-1e-12
    return {"rho": r, "permutation_p": float((exceed+1)/(repeats+1))}


def diagnostics(d, names, h):
    i, j = np.triu_indices(len(h), 1)
    gap = np.round(np.abs(h[i]-h[j]), 6)
    dist = d[i, j]
    rng = np.random.default_rng(293)
    # Every copy of an embryo contributes its other-embryo edges only.
    count = rng.multinomial(len(h), np.full(len(h), 1/len(h)), size=5000)
    weight = count[:, i]*count[:, j]
    result = {"n_embryos": len(h), "n_pairs": len(dist), "min_gap_h": float(gap.min()),
              "max_gap_h": float(gap.max()), **correlation(d, h), "loo_rho": {}, "bins": {}}
    for k, name in enumerate(names):
        keep = np.arange(len(names)) != k
        result["loo_rho"][name] = correlation(d[np.ix_(keep, keep)], h[keep], 0)
    for title, mask in {"near_lt_0.5h": gap < .5, "1_to_lt_2h": (gap >= 1) & (gap < 2),
                        "4_to_8h": (gap >= 4) & (gap <= 8), "ge_4.5h": gap >= 4.5}.items():
        sub = dist[mask]
        row = {"pairs": int(mask.sum()), "embryos": len(np.unique(np.r_[i[mask], j[mask]]))}
        result["bins"][title] = row
        if len(sub):
            order = np.argsort(sub)
            w = np.cumsum(weight[:, mask][:, order], axis=1)
            w = w[w[:, -1] > 0]
            n = w[:, -1]
            a = np.argmax(w > ((n-1)//2)[:, None], axis=1)
            b = np.argmax(w > (n//2)[:, None], axis=1)
            med = .5*(sub[order[a]] + sub[order[b]])
            row.update(median_um=float(np.median(sub)), valid_draws=len(med),
                       bootstrap95_um=np.quantile(med, [.025, .975]).tolist() if len(med) else None)
        else:
            row.update(median_um=None, valid_draws=0, bootstrap95_um=None)
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("pairs", type=Path)
    p.add_argument("out", type=Path)
    args = p.parse_args()
    spec = panel("anchor", "target", "audit_only")
    names = [s[0] for s in spec]
    h = np.array([s[1] for s in spec])
    lab = np.array([np.mean([float(v) for v in re.fullmatch(
        r"E([\d.]+)-([\d.]+)h_\w+", name).groups()]) for name in names])
    d = matrix(args.pairs, names)
    result = {"warning": "Descriptive only. Neither a crossover estimate nor a prediction bound."}
    for name, ix in {"all": slice(None), "drop_two_oldest": slice(None, -2),
                     "stage17": slice(3, None), "stage17_drop_two_oldest": slice(3, -2),
                     "collection_midpoints": slice(None)}.items():
        clock = lab if name == "collection_midpoints" else h
        result[name] = diagnostics(d[ix, ix], names[ix], clock[ix])
    write_json(args.out, result)
    print(json.dumps({key: result[key]["rho"] for key in result if key != "warning"}))


if __name__ == "__main__":
    main()
