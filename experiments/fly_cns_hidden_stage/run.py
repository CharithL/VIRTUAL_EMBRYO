"""Separate training and scoring processes with a GitHub prediction lock."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess

import numpy as np

from models import BASE, RNA, FORECAST_H, N, SEEDS, Sample, forecasts

HERE = Path(__file__).resolve().parent
SPLIT = HERE / "split.csv"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, data):
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, sort_keys=True, indent=2, allow_nan=False)
        f.write("\n")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=HERE, text=True).strip()


def check_remote(branch):
    url = git("remote", "get-url", "origin")
    if not re.fullmatch(r"(?:https://github\.com/|git@github\.com:|ssh://git@github\.com/)"
                        r"CharithL/VIRTUAL_EMBRYO(?:\.git)?/?", url, re.I):
        raise RuntimeError("Verify origin is the CHARITH GitHub repository")
    head = git("rev-parse", "HEAD")
    if git("status", "--porcelain", "--untracked-files=all"):
        raise RuntimeError("Use a clean checkout. Store inputs and outputs outside the repository")
    remote = git("ls-remote", "--exit-code", "origin", "refs/heads/"+branch)
    if remote.split()[0] != head:
        raise RuntimeError("Push and verify this exact checkout first")
    for name in ("run.py", "models.py", "metrics.py", "split.csv", "PROTOCOL.md"):
        git("ls-files", "--error-unmatch", "--", name)
    return head


def panel(*roles):
    with SPLIT.open(encoding="utf-8", newline="") as f:
        return [(row["id"], float(row["age_h"])) for row in csv.DictReader(f)
                if row["role"] in roles]


def read_panel(root, spec, use_rna):
    """Only a flat, role-specific directory is permitted. No pickle or general metadata."""
    if root.is_symlink() or {p.name for p in root.iterdir()} != {i+".npz" for i, _ in spec}:
        raise ValueError("Directory must contain exactly the named specimens for one split")
    stores, hashes, schema = {}, {}, None
    for name, _ in spec:
        path = root / (name + ".npz")
        if not path.is_file() or path.is_symlink():
            raise ValueError("Require regular files")
        hashes[name] = digest(path)
        wanted = {"id", "xyz", "bin_id"} | ({"counts", "genes"} if use_rna else set())
        with np.load(path, allow_pickle=False) as z:
            if set(z.files) != wanted or z["id"].shape or str(z["id"].item()) != name:
                raise ValueError(f"{name} unexpected keys or specimen ID")
            x, ids = np.asarray(z["xyz"], dtype=float), z["bin_id"]
            if (x.ndim != 2 or x.shape[1] != 3 or len(x) < N or
                    not np.isfinite(x).all() or np.linalg.matrix_rank(x-x.mean(0)) < 3):
                raise ValueError(f"{name} invalid 3D CNS panel or below {N} bins")
            if (ids.shape != (len(x),) or ids.dtype.kind != "U" or
                    len(np.unique(ids)) != len(ids) or np.any(ids == "")):
                raise ValueError(f"{name} non-unique or missing bin IDs")
            order = ids.argsort(kind="stable")
            counts = None
            if use_rna:
                genes, counts = z["genes"], z["counts"]
                if (genes.ndim != 1 or genes.dtype.kind != "U" or len(genes) < 6 or
                        len(np.unique(genes)) != len(genes) or np.any(genes == "") or
                        (schema is not None and not np.array_equal(genes, schema))):
                    raise ValueError("Unverified or inconsistent gene order")
                schema = genes
                if (counts.shape != (len(x), len(genes)) or counts.dtype.kind not in "ui"
                        or np.any(counts < 0)):
                    raise ValueError("Require raw nonnegative integer counts")
            stores[name] = (x, order, counts)
    return stores, hashes


def sample(stores, name, age, seed):
    x, order, counts = stores[name]
    token = hashlib.sha256(f"{name}|{seed}".encode()).digest()[:8]
    rng = np.random.default_rng(int.from_bytes(token, "little"))
    idx = order[rng.choice(len(order), size=N, replace=False)]
    return Sample(age, x[idx], counts[idx] if counts is not None else None)


def predict(args, head):
    spec = panel("early", "anchor")
    if len(spec) != 8 or spec[-1][1] != 13.79:
        raise ValueError("Unexpected training panel")
    molecular = args.mode == "rna"
    if not molecular and not args.rna_reason:
        raise ValueError("Record the reason the RNA branch is unavailable")
    stores, hashes = read_panel(args.train, spec, molecular)
    args.out.mkdir(parents=True, exist_ok=False)
    lock = {"code_sha": head, "split_sha256": digest(SPLIT), "train_sha256": hashes,
            "forecast_h": FORECAST_H, "seeds": list(SEEDS), "points": N,
            "mode": args.mode, "blocked_rna_reason": None if molecular else args.rna_reason,
            "prediction_sha256": {}}
    for seed in SEEDS:
        data = [sample(stores, name, age, seed) for name, age in spec]
        outputs = forecasts(data, seed)
        if set(outputs) != set(BASE + (RNA if molecular else ())):
            raise ValueError("Incomplete predictions")
        for model, pts in outputs.items():
            if pts.shape != (N, 3) or not np.isfinite(pts).all():
                raise ValueError("Invalid forecast")
            p = args.out / f"{model}_{seed}.npy"
            np.save(p, pts, allow_pickle=False)
            lock["prediction_sha256"][p.name] = digest(p)
    write_json(args.out / "lock.json", lock)
    print("Publish only the prediction lock and approved metadata. Keep arrays private.")


def check_lock(lock, pred):
    if (lock["split_sha256"] != digest(SPLIT) or lock["seeds"] != list(SEEDS)
            or lock["points"] != N or lock["forecast_h"] != FORECAST_H
            or lock["mode"] not in ("rna", "geometry")
            or set(lock["train_sha256"]) != {i for i, _ in panel("early", "anchor")}):
        raise ValueError("Invalid prediction lock")
    methods = BASE + (RNA if lock["mode"] == "rna" else ())
    expected = {f"{m}_{s}.npy" for m in methods for s in SEEDS}
    if set(lock["prediction_sha256"]) != expected:
        raise ValueError("Incomplete prediction lock")
    for name, checksum in lock["prediction_sha256"].items():
        if (pred/name).is_symlink() or digest(pred/name) != checksum:
            raise ValueError(f"Forecast hash mismatch for {name}")
    return methods


def score(args, head):
    from metrics import measures, summary
    seal = args.lock.resolve().relative_to(HERE)
    if seal.parent != Path("locks") or seal.suffix != ".json":
        raise ValueError("Supply the already published locks/<run>.json")
    git("ls-files", "--error-unmatch", "--", seal.as_posix())
    lock = json.loads((HERE/seal).read_text(encoding="utf-8"))
    source = lock["code_sha"]
    if not re.fullmatch("[a-f0-9]{40}", source) or source == head:
        raise ValueError("Expected an earlier committed model")
    git("merge-base", "--is-ancestor", source, head)
    changes = git("diff", "--name-only", source, head, "--", ".", ":(exclude)locks/**")
    if changes:
        raise RuntimeError("Protocol or implementation changed after prediction")
    methods = check_lock(lock, args.pred)
    spec = panel("target")
    if len(spec) != 9:
        raise ValueError("Expected nine targets")
    # No target is opened above this line.
    stores, hashes = read_panel(args.target, spec, False)
    args.out.mkdir(parents=True, exist_ok=False)
    rows = []
    for seed in SEEDS:
        forecasts_by_method = {m: np.load(args.pred/f"{m}_{seed}.npy", allow_pickle=False)
                               for m in methods}
        for name, _ in spec:
            truth = sample(stores, name, None, seed).xyz
            for m, pred in forecasts_by_method.items():
                rows.append({"id": name, "method": m, "seed": seed, **measures(pred, truth)})
    with (args.out/"scores.csv").open("x", newline="", encoding="utf-8") as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]))
        out.writeheader()
        out.writerows(rows)
    write_json(args.out/"summary.json", {"score_commit": head, "lock_sha256": digest(HERE/seal),
               "target_sha256": hashes, **summary(rows)})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--branch", default="main")
    subs = parser.add_subparsers(dest="command", required=True)
    train = subs.add_parser("predict")
    train.add_argument("--train", type=Path, required=True)
    train.add_argument("--mode", choices=("rna", "geometry"), required=True)
    train.add_argument("--rna-reason")
    ev = subs.add_parser("score")
    for key in ("pred", "target", "lock"):
        ev.add_argument("--"+key, type=Path, required=True)
    for sub in (train, ev):
        sub.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    head = check_remote(args.branch)
    (predict if args.command == "predict" else score)(args, head)


if __name__ == "__main__":
    main()
