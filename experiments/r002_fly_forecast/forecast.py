"""Run on the training CSV only. Constrain the input to columns A through D."""
import argparse
import csv
import hashlib
import json
from math import exp, isfinite, log
from pathlib import Path
from statistics import fmean

SPEC = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))
GROUPS = ("WT", "null")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_split(path, split):
    expected = {f"{col}{i}": (age, group)
                for col, _, age, group, n, role in SPEC["columns"] if role == split
                for i in range(2, n + 2)}
    data = {}
    with path.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            key = int(row["h_apf"]), row["group"]
            value = float(row["volume_um3"])
            if expected.pop(row["cell"], None) != key or value < 0 or not isfinite(value):
                raise ValueError("Unexpected, duplicate or invalid observation")
            data.setdefault(key, []).append(value)
    if expected:
        raise ValueError("Incomplete split")
    return data


def predict(a, b, hour):
    """a and b are the 48 and 72 h means, each ordered WT then null."""
    if not 72 <= hour <= 96:
        raise ValueError("Hour outside protocol")
    u = (hour - 72) / 24
    predictions = {"M0": list(b), "M1": [max(0, y + u*(y-x)) for x, y in zip(a, b)]}
    if min(*a, *b) > 0:
        rates = [log(y/x)/24 for x, y in zip(a, b)]
        predictions["M2"] = [y * exp(fmean(rates)*(hour-72)) for y in b]
        predictions["M3"] = [y * exp(r*(hour-72)) for y, r in zip(b, rates)]
    return predictions


def means(data, hour):
    return [fmean(data[hour, g]) for g in GROUPS]


def lock(train, out, commit):
    data = read_split(train, "train")
    a, b = means(data, 48), means(data, 72)
    record = {"code_commit": commit, "train_sha256": digest(train), "group_order": GROUPS,
              "units": "um3", "means_48": a, "means_72": b,
              "forecasts": {h: predict(a, b, h) for h in range(72, 97)}}
    with out.open("x", encoding="utf-8") as f:
        json.dump(record, f, indent=2, allow_nan=False)
        f.write("\n")
    print("Forecast SHA256", digest(out))
    print("Forecasts at 96 h, WT then null", record["forecasts"][96])


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("train", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--commit", required=True)
    args = p.parse_args()
    lock(args.train, args.out, args.commit)
