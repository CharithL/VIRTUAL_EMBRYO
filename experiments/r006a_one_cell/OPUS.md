# Independent run for Opus | CHARITH R006A

Run this version once as an independent operator. Your task is to compare forecasts of dividing *C. elegans* nuclei against real trajectories from the same individual. The only observed launch is the first single P0 nucleus. Read [README.md](README.md), [DATA.md](DATA.md) and [PROTOCOL.md](PROTOCOL.md) before execution. No chat history is needed.

## 1. Pin the study

Use Linux, Git, Bash, Python 3.12 with venv and ordinary public HTTPS access to GitHub, PyPI and EMBL-EBI. Use a fresh directory. Replace the value of REV with the full 40-character commit from the supplied GitHub permalink. Keep this shell open. An existing checkout, cached data or a branch tip is unnecessary.

```bash
set -euo pipefail
umask 077
REV='PASTE_THE_40_CHARACTER_COMMIT_HERE'
[[ "$REV" =~ ^[0-9a-f]{40}$ ]]
BASE=$(mktemp -d)
if git clone --single-branch --branch r006a-one-cell --no-checkout \
  https://github.com/CharithL/VIRTUAL_EMBRYO.git "$BASE/repo"
then
  git -C "$BASE/repo" checkout --detach "$REV"
  test "$(git -C "$BASE/repo" rev-parse HEAD)" = "$REV"
  cd "$BASE/repo/experiments/r006a_one_cell"
else
  curl -fsSL --retry 3 "https://codeload.github.com/CharithL/VIRTUAL_EMBRYO/zip/$REV" -o "$BASE/source.zip"
  python3.12 -m zipfile -e "$BASE/source.zip" "$BASE/expanded"
  cd "$BASE/expanded/VIRTUAL_EMBRYO-$REV/experiments/r006a_one_cell"
fi
python3.12 -m venv "$BASE/venv"
source "$BASE/venv/bin/activate"
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export PYTHONPATH="$PWD"
python -m pip install -r requirements.txt
python -m pip check
python -B test_r006a.py 2>&1 | tee "$BASE/software.log"
W="$BASE/private"
echo "Private work directory is $W"
```

All 13 offline tests must pass. The ZIP fallback requires curl, codeload.github.com and api.github.com. For that path each run checks all ten study files against GitHub's tree at REV. Keep TLS verification enabled. If a software, version, cohort, checksum or replay check fails, preserve the log and report the blocker. Do not edit the study.

## 2. Make the forecasts

**Do not use `audit-only`, inspect the BioStudies mutant files or start any scoring before the external commitment.** The designer has already inspected coverage. Indicate your own prior exposure. Use `none` if you have never accessed the mutant files, `coverage-only` for prior direct eligibility inspection or `outcomes-seen` if you saw detailed outcomes. Report exposure honestly, including prior study discussions. Prior access precludes claiming blindness.

```bash
PRIOR=none  # adjust to your actual history before running
python -B run.py freeze "$W" --commit "$REV" --prior "$PRIOR" | tee "$BASE/freeze.log"
sha256sum "$W/seal.json"
```

Only the compressed WT source should be downloaded here. The fixed software makes three WT leave-one-out predictions plus one common transfer forecast for all mutant cases. No external data or manual choices are needed. Do not print or upload the large private prediction file.

**Pause and post the full seal JSON and its external SHA-256 in a timestamped chat message to the requester before continuing.** Confirm the commit, your access declaration and that mutant archives have not yet been accessed in this run. The hash of `seal.json` is different from the prediction hash inside it. A local file alone gives no independent timestamp. If posting is unavailable, stop here until an external record is possible.

## 3. Score exactly once

Copy the posted seal hash into the same shell. The program verifies the checkout and exact replay before downloading the remaining six archives. Decompression and evaluation of the mutants begin after a one-use marker is created.

```bash
SEAL='PASTE_THE_POSTED_SEAL_SHA256_HERE'
[[ "$SEAL" =~ ^[0-9a-f]{64}$ ]]
python -B run.py score "$W" --commit "$REV" --seal "$SEAL" | tee "$BASE/score.log"
sha256sum "$W/share.zip"
python -m zipfile -t "$W/share.zip"
python -m zipfile -l "$W/share.zip"
```

The downloader checks exact SHA-256s and tries both public mirrors. On transient network failure only, before `score.started` exists, retry with the same work directory, commit and external seal. If needed, download the same file from the [official folder](https://ftp.ebi.ac.uk/biostudies/fire/S-BIAD/169/S-BIAD169/Files/Cell_lineage_and_positions/), removing the prefix `Cell_lineage_and_position_` from its filename under `$W/input/`. Observe the same WT-only restriction before sealing. Never change a digest, add double mutants, drop a case, delete a marker or recreate a scored workspace. If a failure follows the marker, report it with the original seal.

## 4. Return the evidence

Return **share.zip**, its SHA-256, the public commitment and its time, commit, prior access, test count, score attempts, any failures and a short assessment. The ZIP contains precisely `seal.json`, `audit.json`, `results.json`, `execution.json` and `sources.json`. No raw tracks, predictions, individual scores or private directories should be posted or committed.

- Check 96 audited movies, 95 reaching 350, and 3 WT plus 3 mutant eligible P0 starts. Nine other double mutants remain unresolved.
- In `results.json` show `wt_loo` and `mutant_transfer` side by side. For every model report count MAE, spacing MAE, signed count bias, timing MAE to 50 and 350, failures and late drift. Give the recursive minus atlas differences, win counts, and both early screens. Lower absolute errors are better.
- Explain how the local-clock control partitions error. Discuss what a common transfer forecast can and cannot show. Preserve a null or adverse result.
- No biological replication or mutation-specific prediction can be inferred. A timestamp and one-use marker document procedure within this run. They cannot independently prove a public dataset was never viewed elsewhere.

## Separate audit role

A data auditor who will **not** serve as the blinded operator can independently reproduce coverage without fitting or scoring with `python -B run.py audit-only "$BASE/eligibility" --commit "$REV"`. This opens all seven pinned archives. Never run this command as a preflight for the independent operator.
