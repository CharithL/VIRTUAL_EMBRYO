"""Score a previously recorded forecast, then perform the separate interpolation check."""
import argparse
from collections import defaultdict
import json
from math import sqrt
from pathlib import Path
from statistics import fmean, stdev

import numpy as np
from scipy.stats import ttest_ind

from forecast import GROUPS, SPEC, digest, means, predict, read_split


def errors(pred, target):
    answer = {}
    for name, values in pred.items():
        residual = [p-y for p, y in zip(values, target)]
        answer[name] = {"predictions": values, "signed_errors": residual,
                        "mae": fmean(map(abs, residual)),
                        "contrast_error": abs(residual[0]-residual[1])}
    return answer


def contrasts(scores):
    e = {k: v["mae"] for k, v in scores.items()}
    delta = {"M0_minus_M1": e["M0"] - e["M1"]}
    if "M3" in e:
        delta["best_simple_minus_M3"] = min(e["M0"], e["M1"]) - e["M3"]
        for i in ("M0", "M1", "M2"):
            delta[i + "_minus_M3"] = e[i] - e["M3"]
    return delta


def bootstrap(data):
    n = SPEC["bootstrap"]["draws"]
    rng = np.random.default_rng(SPEC["bootstrap"]["seed"])
    draws = {}
    for h in (48, 72, 96):
        for g in GROUPS:
            v = data[h, g]
            draws[h, g] = rng.choice(v, size=(n, len(v)), replace=True).mean(axis=1)
    by_name = defaultdict(list)
    invalid = 0
    for i in range(n):
        a, b, y = ([float(draws[h, g][i]) for g in GROUPS] for h in (48, 72, 96))
        stats = errors(predict(a, b, 96), y)
        if "M3" not in stats:
            invalid += 1
        for key, val in contrasts(stats).items():
            by_name[key].append(val)
    ci = {k: np.percentile(v, [2.5, 97.5], method="linear").tolist()
          for k, v in by_name.items() if len(v) == n}
    return {"draws": n, "invalid_rate_draws": invalid, "paired_percentile_95": ci}


def decision(scores, boot):
    best = min(("M0", "M1"), key=lambda k: scores[k]["mae"])
    ci = boot["paired_percentile_95"]
    positive = all(k in ci and ci[k][0] > 0 for k in ("best_simple_minus_M3", "M2_minus_M3"))
    per_group = ("M3" in scores and all(abs(a) < abs(b) for a, b in zip(
        scores["M3"]["signed_errors"], scores[best]["signed_errors"])))
    return {"simple_reference": best, "both_lower_bounds_positive": positive,
            "M3_better_in_both_groups": per_group, "advance_M3": positive and per_group}


def write(path, obj):
    with path.open("x", encoding="utf-8") as f:
        json.dump(obj, f, indent=2, allow_nan=False)
        f.write("\n")


def score(folder, lock_hash, lock_commit):
    path = folder/"forecast.json"
    if digest(path) != lock_hash:
        raise ValueError("Forecast differs from the committed prediction file")
    frozen = json.loads(path.read_text())
    if frozen["group_order"] != list(GROUPS) or frozen["train_sha256"] != digest(folder/"train.csv"):
        raise ValueError("Group labels or training input changed")
    train = read_split(folder/"train.csv", "train")
    a, b = means(train, 48), means(train, 72)
    pred = frozen["forecasts"]["96"]
    if pred != predict(a, b, 96):
        raise ValueError("Unable to reproduce locked predictions")
    if (folder/"scores.json").exists():
        raise FileExistsError("Preserve previous results and use a fresh directory for replication")
    data = train | read_split(folder/"holdout.csv", "holdout")
    y = means(data, 96)
    stats = errors(pred, y)
    boot = bootstrap(data)
    report = {"code_commit": frozen["code_commit"], "forecast_commit": lock_commit,
              "forecast_sha256": lock_hash, "holdout_sha256": digest(folder/"holdout.csv"),
              "group_order": GROUPS, "units": "um3", "means_96": y, "scores": stats,
              "mae_differences": contrasts(stats), "bootstrap": boot, "decision": decision(stats, boot)}
    write(folder/"scores.json", report)

    # Descriptive diagnostics only. This does not modify the frozen predictions.
    audit = {}
    for h in (48, 72, 96):
        wt, null = (data[h, g] for g in GROUPS)
        audit[h] = {"n": [len(wt), len(null)], "means": means(data, h),
                    "sample_sd": [stdev(wt), stdev(null)],
                    "welch_p": float(ttest_ind(wt, null, equal_var=False).pvalue)}
    write(folder/"audit.json", audit)
    middle = {"arithmetic": [(x+z)/2 for x, z in zip(a, y)]}
    if min(*a, *y) > 0:
        middle["geometric"] = [sqrt(x*z) for x, z in zip(a, y)]
    write(folder/"interpolation.json", {"inputs_h": [48, 96], "target_h": 72,
          "group_order": GROUPS, "observed": b, "scores": errors(middle, b)})
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("folder", type=Path)
    p.add_argument("--lock-hash", required=True)
    p.add_argument("--lock-commit", required=True)
    args = p.parse_args()
    score(args.folder, args.lock_hash, args.lock_commit)
