"""Read the early file alone. Never read or import the outcome extractor."""
import argparse
from pathlib import Path
import re
import numpy as np
from common import EARLY, LATE, MODELS, array_ok, check_keys, cohort, digest, load, require, save


def predict(counts):
    require(len(counts) and array_ok(counts, 5), "Need exactly five early counts per arbor")
    y = np.array(counts, dtype=float)
    out = {MODELS[0]: np.repeat(y[:, -1:], len(LATE), axis=1)}
    for name in MODELS[1:]:
        def design(hours):
            x = np.asarray(hours, dtype=float)/24
            return np.column_stack((np.ones(len(hours)), x if name == "M1" else 1-np.exp2(-x)))
        beta, _, rank, _ = np.linalg.lstsq(design(EARLY), y.T, rcond=None)
        require(rank == 2, "Rank deficient")
        out[name] = np.maximum(0, (design(LATE) @ beta).T)
    return {m:v.tolist() for m,v in out.items()}


def freeze(early, code, out):
    require(re.fullmatch("[a-f0-9]{40}", code), "Need full implementation commit")
    d = load(early)
    c = cohort(d["cohort"])
    check_keys(d["keys"])
    require(c["forecasts_public"] is True and d["hours"] == EARLY and
            len(d["keys"]) == len(d["counts"]) and d["source"] == c["raw_sha256"]
            and d["export"] == c["csv_sha256"], "Invalid input metadata")
    record = dict(code=code, cohort=c["id"], keys=d["keys"], cutoff=24,
                  time_unit="elapsed hours", hours=LATE, early_sha256=digest(early),
                  late_sha256=d["late_sha256"], raw_sha256=d["source"],
                  export_sha256=d["export"], models=predict(d["counts"]))
    out.mkdir(parents=True)
    save(out/"forecast.json", record)
    checksum = digest(out/"forecast.json")
    save(out/"lock.json", dict(sha256=checksum, code=code, cohort=c["id"]))
    print(checksum)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("early", type=Path)
    p.add_argument("--code", required=True)
    p.add_argument("--out", required=True, type=Path)
    a = p.parse_args()
    freeze(a.early, a.code, a.out)
