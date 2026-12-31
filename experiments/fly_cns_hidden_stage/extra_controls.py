"""Three extra controls for the M2 forecast, frozen before the lock. Exploratory. Never part of the 13 registered contrasts.

C_linear    One uniform stretch or shear rate for the whole CNS, learned from the same pairs as M2.
C_position  M2 without the neighbour features. M2 minus this is the gain from local geometry.
C_still     M2 fitted on two separate draws of the SAME embryo. It contains no development at all, so whatever it
            gains over a copied embryo is smoothing of sampling noise. M2 has to beat it to show learned change.

  python extra_controls.py --branch B predict --train DIR --mode rna|geometry --out DIR
  python extra_controls.py --branch B score --pred DIR --lock locks/A.json --controls DIR --controls-lock locks/B.json \
         --target DIR --out DIR
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

import metrics
import models
import run

NAMES = ("C_linear", "C_position", "C_still")
CONTRASTS = (("M2", "C_still"), ("M2", "C_position"), ("M2", "C_linear"), ("C_linear", "M1"), ("C_linear", "M0"),
             ("C_still", "M0"))


def stream(key):
    return np.random.default_rng(int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], "little"))


def twin(stores, name, seed):
    """N further bins of the same embryo, none of them in the registered draw. Fails if too few are left."""
    x, order, _ = stores[name]
    used = stream(f"{name}|{seed}").choice(len(order), size=run.N, replace=False)
    rest = np.setdiff1d(np.arange(len(order)), used)
    return x[order[stream(f"{name}|{seed}|twin").choice(rest, size=run.N, replace=False)]]


def fit(samples, twins):
    geom = [models.local_features(s, models.neighbors(s.xyz)) for s in samples]
    rows = models.transitions(samples)
    same = [(i, dt, (models.match(samples[i].xyz, twins[i])[0] - samples[i].xyz) / dt) for i, dt, _ in rows]
    return {"C_linear": models.drift(samples, rows, [g[:, 1:4] for g in geom]),        # x, y, z
            "C_position": models.drift(samples, rows, [g[:, :10] for g in geom]),      # age, x, y, z and their squares
            "C_still": models.drift(samples, same, geom)}


def predict(args, head):
    spec = run.panel("early", "anchor")
    stores, hashes = run.read_panel(args.train, spec, args.mode == "rna")
    args.out.mkdir(parents=True, exist_ok=False)
    lock = {"note": "Exploratory controls outside the registered contrasts", "code_sha": head,
            "split_sha256": run.digest(run.SPLIT), "train_sha256": hashes, "seeds": list(models.SEEDS),
            "points": run.N, "prediction_sha256": {}}
    for seed in models.SEEDS:
        samples = [run.sample(stores, name, age, seed) for name, age in spec]
        for name, pts in fit(samples, [twin(stores, n, seed) for n, _ in spec]).items():
            if pts.shape != (run.N, 3) or not np.isfinite(pts).all():
                raise ValueError("Invalid control")
            p = args.out / f"{name}_{seed}.npy"
            np.save(p, pts, allow_pickle=False)
            lock["prediction_sha256"][p.name] = run.digest(p)
    run.write_json(args.out / "controls-lock.json", lock)


def score(args, head):
    seals = [p.resolve().relative_to(run.HERE) for p in (args.lock, args.controls_lock)]
    main_lock, extra = (json.loads((run.HERE / p).read_text(encoding="utf-8")) for p in seals)
    if any(p.parent != Path("locks") for p in seals) or extra["code_sha"] != main_lock["code_sha"] or head == extra["code_sha"]:
        raise ValueError("Both locks must be published and come from one revision")
    for p in seals:
        run.git("ls-files", "--error-unmatch", "--", p.as_posix())
    run.git("merge-base", "--is-ancestor", extra["code_sha"], head)
    if run.git("diff", "--name-only", extra["code_sha"], head, "--", ".", ":(exclude)locks/**"):
        raise RuntimeError("Protocol or implementation changed after prediction")
    run.check_lock(main_lock, args.pred)
    if (extra["train_sha256"] != main_lock["train_sha256"] or
            set(extra["prediction_sha256"]) != {f"{m}_{s}.npy" for m in NAMES for s in models.SEEDS}):
        raise ValueError("Control lock does not belong to this run")
    for name, checksum in extra["prediction_sha256"].items():
        if run.digest(args.controls / name) != checksum:
            raise ValueError(f"Control hash mismatch for {name}")
    # No target is opened above this line.
    spec = run.panel("target")
    stores, _ = run.read_panel(args.target, spec, False)
    folder = {**{m: args.pred for m in ("M0", "M1", "M2")}, **{m: args.controls for m in NAMES}}
    rows = []
    for seed in models.SEEDS:
        for name, _ in spec:
            truth = run.sample(stores, name, None, seed).xyz
            for m, d in folder.items():
                rows.append({"id": name, "method": m, "seed": seed,
                             **metrics.measures(np.load(d / f"{m}_{seed}.npy", allow_pickle=False), truth)})
    look = {(r["id"], r["method"], r["seed"]): r["rigid_um"] for r in rows}
    table = {m: np.array([[look[n, m, s] for s in models.SEEDS] for n, _ in spec]) for m in folder}
    out = {"note": "Exploratory, unadjusted", "score_commit": head, "target_order": [n for n, _ in spec],
           "scores": {m: {"mean_um": float(v.mean(1).mean()), "median_um": float(np.median(v.mean(1))),
                          "target_means_um": v.mean(1).tolist()} for m, v in table.items()},
           "contrasts": {f"{a} vs {b}": {**metrics.paired(table[a].mean(1), table[b].mean(1)),
                                         "seed_deltas_um": (table[a] - table[b]).mean(0).tolist()} for a, b in CONTRASTS}}
    args.out.mkdir(parents=True, exist_ok=False)
    with (args.out / "controls-scores.csv").open("x", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    run.write_json(args.out / "controls-summary.json", out)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--branch", required=True)
    subs = parser.add_subparsers(dest="command", required=True)
    a = subs.add_parser("predict")
    a.add_argument("--train", type=Path, required=True)
    a.add_argument("--mode", choices=("rna", "geometry"), required=True)
    b = subs.add_parser("score")
    for key in ("pred", "lock", "controls", "controls-lock", "target"):
        b.add_argument("--" + key, type=Path, required=True)
    for s in (a, b):
        s.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    head = run.check_remote(args.branch)
    (predict if args.command == "predict" else score)(args, head)


if __name__ == "__main__":
    main()
