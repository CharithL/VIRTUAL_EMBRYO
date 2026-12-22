"""R006A independent operator CLI. Work in a new private directory outside the checkout."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import re
import subprocess
import sys
import urllib.request
import zipfile
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np
import scipy
import py7zr
from inputs import CASES, PIN, WT, MUTANTS, audit, digest, encode, fetch, fingerprint, parse, require, unpack
from simulator import predict
from metrics import score


def git(*args):
    return subprocess.check_output(["git", "-C", str(HERE), *args], text=True).strip()


def archive_check(commit):
    url = "https://api.github.com/repos/CharithL/VIRTUAL_EMBRYO/git/trees/" + commit + "?recursive=1"
    with urllib.request.urlopen(url, timeout=60) as response:
        tree = json.load(response)
    prefix = "experiments/r006a_one_cell/"
    locked = {obj["path"][len(prefix):]: obj["sha"] for obj in tree["tree"]
              if obj["path"].startswith(prefix) and obj["type"] == "blob"}
    require(not tree["truncated"] and len(locked) == 10, "Incomplete GitHub tree")
    local = {}
    for file in HERE.iterdir():
        require(file.is_file() and not file.is_symlink(), "Unexpected directory or link")
        data = file.read_bytes()
        local[file.name] = hashlib.sha1(f"blob {len(data)}\0".encode()+data).hexdigest()
    require(local == locked, "Checkout differs from GitHub commit")


def source_root(commit):
    require(re.fullmatch("[0-9a-f]{40}", commit), "Need full Git SHA")
    if (HERE.parents[1] / ".git").exists():
        require(git("rev-parse", "HEAD") == commit, "Wrong commit")
    else:
        archive_check(commit)
        return HERE.parents[1]
    require(not git("status", "--porcelain", "--untracked-files=all", "--", "."),
            "Use a clean checkout and a work directory outside git. Set PYTHONDONTWRITEBYTECODE=1.")
    return Path(git("rev-parse", "--show-toplevel"))


def runtime():
    version = dict(python=platform.python_version(), numpy=np.__version__,
                   scipy=scipy.__version__, py7zr=py7zr.__version__)
    require(sys.version_info[:2] == (3, 12) and
            (np.__version__, scipy.__version__, py7zr.__version__) == ("2.3.5", "1.17.0", "1.1.0"),
            "Install requirements.txt with Python 3.12")
    return version


def utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def put(path, data):
    with path.open("xb") as f:
        f.write(data)


def wt_data(root):
    movies = {n: parse(b) for n, b in unpack(root, WT).items()}
    require(len(set(map(fingerprint, movies.values()))) == 28, "Duplicate WT movie")
    return movies


def train_predictions(root):
    return encode(predict(wt_data(root)))


def freeze(work, commit, env, prior):
    root = work / "input"
    require(not (work/"seal.json").exists(), "Already sealed")
    require(not root.exists() or {f.name for f in root.iterdir()} <= {WT+".7z"},
            "Pre-seal input must contain only the compressed WT archive")
    fetch(root, [WT])
    data = train_predictions(root)
    record = dict(study="CHARITH R006A", commit=commit, utc=utc(), runtime=env,
                  operator_prior_mutant_access=prior, prediction_sha256=digest(data),
                  pin_sha256=digest(encode(PIN)), cohort=CASES, exposure="designer audited coverage",
                  design="WT leave-one-out and a single shared WT-only forecast for all mutants")
    put(work/"private_predictions.json", data)
    put(work/"seal.json", encode(record))
    print((work/"seal.json").read_text().strip())
    print("External seal SHA-256", digest(encode(record)))
    print("Post both lines outside this workspace before scoring.")


def verify(work, commit, env, external):
    raw = (work/"seal.json").read_bytes()
    require(external and digest(raw) == external, "Use the previously posted seal SHA-256")
    record = json.loads(raw)
    require(record["commit"] == commit and record["runtime"] == env and
            record["pin_sha256"] == digest(encode(PIN)), "Revision, platform or inputs changed")
    data = (work/"private_predictions.json").read_bytes()
    require(digest(data) == record["prediction_sha256"], "Predictions changed")
    require(data == train_predictions(work/"input"), "WT replay mismatch")
    return json.loads(data)


def export(work, files):
    output = work/"share.zip"
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for n, content in sorted(files.items()):
            z.writestr(n, content)
    with zipfile.ZipFile(output) as z:
        require(set(z.namelist()) == set(files) and z.testzip() is None, "Bad result archive")
    print("share.zip SHA-256", digest(output.read_bytes()))


def evaluate(work, commit, env, external):
    marker = work/"score.started"
    require(not marker.exists(), "Scoring already started. Retain the log and report any failure.")
    predictions = verify(work, commit, env, external)
    root = work/"input"
    # Archive acquisition is retryable. The first unpack of mutant outcomes follows the marker.
    fetch(root, PIN)
    put(marker, encode(dict(utc=utc(), seal_sha256=external)))
    inventory = audit(root, PIN)
    tests = {}
    for group, cases in CASES.items():
        raw = unpack(root, group)
        for n in cases:
            tests[n] = parse(raw[n])
    aggregates, private = score(predictions, tests)
    put(work/"private_scores.json", encode(private))
    public = dict(commit=commit, seal_sha256=external, exact_replay=True, utc=utc(),
                  started=json.loads(marker.read_bytes()), prediction_model="WT only",
                  note="Exploratory. Timing in frame intervals. Spacing in convention-dependent units.")
    export(work, {"seal.json": (work/"seal.json").read_bytes(), "audit.json": encode(inventory),
                  "results.json": encode(aggregates), "execution.json": encode(public),
                  "sources.json": encode(PIN)})
    for k, group in aggregates["groups"].items():
        print(k, "n", group["n"], "descriptive screen", group["screen"])
        for m, scores in group["means"].items():
            print(m, scores["early"], "T50 MAE", scores["crossings"]["50"]["timing_ae"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=["freeze", "score", "audit-only"])
    parser.add_argument("work", type=Path)
    parser.add_argument("--commit", required=True)
    parser.add_argument("--prior", choices=["none", "coverage-only", "outcomes-seen"])
    parser.add_argument("--seal")
    args = parser.parse_args()
    repo_root = source_root(args.commit)
    env = runtime()
    work = args.work.resolve()
    require(not work.is_relative_to(repo_root), "Keep outputs outside the experiment checkout")
    work.mkdir(mode=0o700, parents=True, exist_ok=True)
    if args.stage == "freeze":
        require(args.prior is not None and args.seal is None, "Declare operator exposure with --prior")
        freeze(work, args.commit, env, args.prior)
    elif args.stage == "score":
        require(args.seal is not None, "Supply the external --seal")
        evaluate(work, args.commit, env, args.seal)
    else:
        require(not (work/"seal.json").exists(), "Use a separate audit directory")
        fetch(work/"input", PIN)
        print(json.dumps(audit(work/"input", PIN), indent=2))


if __name__ == "__main__":
    main()
