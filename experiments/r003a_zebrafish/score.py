"""Compare a hash-locked forecast with late.csv. No model refits or tuning."""
import argparse
import csv
import json
from pathlib import Path
import re

import numpy as np
from data import SPEC, EARLY, LATE, ROWS, PRIMARY, digest, read_counts, write_json
from forecast import MODELS, PAIRS, groups

J = LATE.index(PRIMARY)
# Left minus right, negative means smaller absolute error for the left model.
CONTRASTS = (("M3","M1"),("M3","M0"),("M2","M1"),("M4","M1"),("M4","M2"),("M4","M3"))


def finite_array(x, shape):
    a = np.asarray(x,dtype=float)
    if a.shape != shape or not np.all(np.isfinite(a)) or np.any(a < 0):
        raise ValueError("Invalid forecast array")
    return a


def validate(folder, checksum):
    path = folder/"forecast.json"
    if digest(path) != checksum:
        raise ValueError("Forecast hash mismatch")
    d = json.loads(path.read_text())
    labels, _ = read_counts(folder/"early.csv", EARLY)
    if (d["input_sha256"] != digest(folder/"early.csv") or d["source_sha256"] != SPEC["sha256"]
            or d["hours"] != LATE or d["cutoff"] != EARLY[-1] or d["primary"] != PRIMARY
            or d["rows"] != ROWS or d["cells"] != labels or set(d["forecasts"]) != set(MODELS)):
        raise ValueError("Change in input, labels, clock or models")
    pred = np.stack([finite_array(d["forecasts"][key], (len(ROWS),len(LATE))) for key in MODELS])
    transfer = np.stack([finite_array(d["transferred_phase_36"][f"{ROWS[i]}+{ROWS[j]}"],
                                      (len(ROWS),)) for i,j in PAIRS])
    return d, pred, transfer


def by_fish(a, pair):
    """One row per fish. Average paired errors after taking absolute values."""
    return np.stack([a[list(ids)].mean(axis=0) for ids in groups(pair)])


def envelope(v):
    return [float(np.min(v)),float(np.max(v))]


def contrast_stats(diffs, sampled_indices):
    """Rows are whole fish. Use the same resamples for both models."""
    boot = diffs[sampled_indices].mean(axis=1)
    lo,hi = np.percentile(boot,[2.5,97.5],axis=0)
    return diffs.mean(axis=0), lo, hi


def sensitivity(abs_errors, transfer, y):
    # abs_errors is model by arbor by time. Primary bootstrap has one outcome per fish.
    seed = SPEC["bootstrap"]["seed"]
    n = SPEC["n_larvae"]
    rng = np.random.default_rng(seed)
    idx = rng.integers(n, size=(SPEC["bootstrap"]["draws"],n))
    results = []
    for k, pair in enumerate(PAIRS):
        fish = by_fish(abs_errors.transpose(1,0,2), pair)
        if len(fish) != n:
            raise ValueError("Unexpected number of fish")
        e = fish[:,:,J]
        delta = np.column_stack([e[:,MODELS.index(left)]-e[:,MODELS.index(right)]
                                 for left,right in CONTRASTS])
        point,lo,hi = contrast_stats(delta, idx)
        row = {"sheet_row_a":ROWS[pair[0]], "sheet_row_b":ROWS[pair[1]]}
        for m,name in enumerate(MODELS):
            for h,t in enumerate(LATE):
                row[f"{name}_mae_{t}"] = float(fish[:,m,h].mean())
        for c, (left,right) in enumerate(CONTRASTS):
            name = left+"_minus_"+right
            row[name] = float(point[c])
            row[name+"_lo"] = float(lo[c])
            row[name+"_hi"] = float(hi[c])
        other = by_fish(np.abs(transfer[k]-y[:,J]),pair)
        row["transfer_mae_36"] = float(other.mean())
        row["transfer_minus_M1"] = float((other-e[:,1]).mean())
        results.append(row)
    ranges = {k:envelope([r[k] for r in results]) for k in results[0] if not k.startswith("sheet_row")}
    wins = {k:sum(r[k] < 0 for r in results) for k in ranges
            if "_minus_" in k and not k.endswith(("_lo","_hi"))}
    return results, {"pairings":len(results), "ranges":ranges, "pairings_with_lower_mae":wins,
                     "primary_rule_met": bool(ranges["M3_minus_M1_hi"][1]<0
                                               and ranges["M3_minus_M0"][1]<0)}


def table(path, records):
    with path.open("x", encoding="utf-8", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(records[0]),lineterminator="\n")
        writer.writeheader()
        writer.writerows(records)


def score(folder, lock_hash, lock_commit):
    if not re.fullmatch(r"[0-9a-f]{40}", lock_commit):
        raise ValueError("Provide the full forecast commit")
    if any((folder/f).exists() for f in ("scores.json","pairings.csv","arbors.csv","metrics.csv")):
        raise FileExistsError("Use a clean folder for reproduction. Keep the previous results.")
    d,pred,other = validate(folder, lock_hash)
    labels, y = read_counts(folder/"late.csv", LATE)
    if labels != d["cells"]:
        raise ValueError("Future labels do not match")
    residual = pred-y[None,:,:]
    errors = np.abs(residual)
    pairs, info = sensitivity(errors,other,y)
    metrics, arbors = [], []
    for m, name in enumerate(MODELS):
        for j,hour in enumerate(LATE):
            metrics.append({"model":name, "hour":hour,
                "mae":float(errors[m,:,j].mean()),
                "bias_pred_minus_obs":float(residual[m,:,j].mean()),
                "rmse":float(np.sqrt((residual[m,:,j]**2).mean())),
                "median_abs_error":float(np.median(errors[m,:,j])),
                "better_than_M1":int((errors[m,:,j] < errors[1,:,j]-1e-10).sum()),
                "ties_with_M1":int((np.abs(errors[m,:,j]-errors[1,:,j])<=1e-10).sum())})
        for i, label in enumerate(labels):
            for j,hour in enumerate(LATE):
                arbors.append({"model":name, "sheet_row":ROWS[i], "cell":label, "hour":hour,
                               "actual":int(y[i,j]), "prediction":float(pred[m,i,j]),
                               "abs_error":float(errors[m,i,j])})
    summary = {"code_commit":d["code_commit"], "forecast_commit":lock_commit,
               "forecast_sha256":lock_hash,"late_sha256":digest(folder/"late.csv"),
               "primary_hour":PRIMARY, "hours":LATE, "units":"puncta per arbor",
               "mae_by_hour":{m:errors[i].mean(axis=0).tolist() for i,m in enumerate(MODELS)},
               "mae_all_hours_descriptive":{m:float(errors[i].mean()) for i,m in enumerate(MODELS)},
               "bootstrap":SPEC["bootstrap"],"fish_sensitivity":info}
    table(folder/"arbors.csv",arbors)
    table(folder/"metrics.csv",metrics)
    table(folder/"pairings.csv",pairs)
    write_json(folder/"scores.json",summary)
    print(json.dumps(summary,indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder",type=Path)
    p.add_argument("--lock-hash",required=True)
    p.add_argument("--lock-commit",required=True)
    a=p.parse_args()
    score(a.folder,a.lock_hash,a.lock_commit)
