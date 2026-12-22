"""Outcome-only evaluation. No target alignment or time shift."""
import numpy as np
from inputs import SCALE, CASES, WT, MUTANTS, hit, require
from simulator import MODELS, HORIZON, geometry

LANDMARKS = (2, 4, 8, 16, 32, 50, 100, 200, 350)
WINDOWS = ("early", "late", "fixed60", "fixed150")


def truth(movie):
    end = hit(movie, 350)
    require(end is not None and 150 <= end <= HORIZON, "Unscorable follow-up")
    return [[sorted(row), np.asarray([row[n] for n in sorted(row)])*SCALE]
            for row in movie[:end+1]]


def summarize(sequence):
    return (np.array([len(labels) for labels, _ in sequence]),
            np.array([geometry(np.asarray(x)) for _, x in sequence]))


def passage(counts, n):
    idx = np.flatnonzero(np.asarray(counts) >= n)
    return int(idx[0]) if idx.size else HORIZON+1


def compare(actual, predicted, snapshots, ref, est):
    true_n, true_q = ref
    pred_n, pred_q = est
    n = len(true_n)
    require(len(pred_n) == HORIZON+1 and n <= len(pred_n), "Truncated forecast")
    diff = pred_n[:n] - true_n
    shape = np.mean(np.abs(pred_q[:n] - true_q), axis=1)
    coverage = []
    for (a, _), (b, _) in zip(actual, predicted):
        coverage.append(len(set(a) & set(b)) / len(set(a) | set(b)))
    result = {}
    for label, sl in snapshots.items():
        result[label] = dict(count_mae=float(np.abs(diff[sl]).mean()),
                             count_bias=float(diff[sl].mean()),
                             spacing_mae=float(shape[sl].mean()),
                             identity_jaccard=float(np.mean(coverage[sl])))
    result["crossings"] = {}
    for k in LANDMARKS:
        t = passage(true_n, k)
        p = passage(pred_n, k)
        result["crossings"][str(k)] = dict(t=t, predicted=p, missed=int(p > HORIZON),
                                             timing_ae=abs(p-t), timing_error=p-t,
                                             at_crossing_count_ae=int(abs(diff[t])),
                                             at_crossing_spacing_ae=float(shape[t]))
    return result


def pool(rows):
    require(len(rows) > 0, "Empty evaluation")
    if isinstance(rows[0], dict):
        return {k: pool([r[k] for r in rows]) for k in rows[0]}
    return float(np.mean(rows))


def decision(rows):
    """Strict descriptive screen, never a significance test."""
    avg = pool(rows)
    a, b = avg["atlas"], avg["recursive"]
    wins = {}
    for key in ("count_mae", "spacing_mae"):
        wins[key] = sum(r["recursive"]["early"][key] < r["atlas"]["early"][key] for r in rows)
    screen = all(a["early"][k] > 0 and b["early"][k] <= .95*a["early"][k]
                 and wins[k] > len(rows)/2 for k in wins)
    screen &= (b["crossings"]["50"]["timing_ae"] <= a["crossings"]["50"]["timing_ae"]
               and b["crossings"]["50"]["missed"] == 0)
    return {"n": len(rows), "strict_wins": wins, "screen": bool(screen), "means": avg}


def score(bundle, outcomes):
    require(set(outcomes) == set(CASES[WT]) | set(MUTANTS), "Wrong outcomes")
    reduced = {}
    details = {}
    for name, movie in sorted(outcomes.items()):
        key = "transfer" if name in MUTANTS else name
        entry = bundle[key]
        require(name not in entry["training"], "Train/test overlap")
        models = entry["models"]
        if key not in reduced:
            reduced[key] = {m: summarize(models[m]) for m in MODELS}
        observed = truth(movie)
        ref = summarize(observed)
        t = passage(ref[0], 50)
        snapshots = dict(early=slice(1, t+1), late=slice(t+1, len(observed)),
                         fixed60=slice(60, 61), fixed150=slice(150, 151))
        details[name] = {m: compare(observed, models[m], snapshots, ref, reduced[key][m])
                         for m in MODELS}
    groups = {"wt_loo": decision([details[n] for n in CASES[WT]]),
              "mutant_transfer": decision([details[n] for n in MUTANTS])}
    return {"both_screens": all(x["screen"] for x in groups.values()), "groups": groups}, details
