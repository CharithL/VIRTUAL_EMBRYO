# CHARITH · Forecasting fly CNS shape from earlier embryos

[Full assignment for Claude](CLAUDE_HANDOFF.md) · [Frozen protocol](PROTOCOL.md) · [Specimen split](split.csv) · [Earlier data-integrity audit](../../research/atlas-audit-2026-12-30/README.md)

This is a runnable reference implementation for an exploratory population forecast. It starts from standardized inputs. The mixed private NPZ, its schema, historical scripts, same-bin RNA and a verified export adapter are not part of this checkout. Do not point the runner at the original archive. The analyst with access must add the adapter and provenance before a real run.

| File | Purpose |
|---|---|
| models.py | M0–M5, age, geometry, RNA, neighbourhoods, spring simulation and controls |
| run.py | Separate predict and score commands with split, remote branch and forecast hash checks |
| metrics.py | Shape and placement scores, paired uncertainty and comparisons |
| audit.py | Historical distance diagnostics after primary scoring |
| test_synthetic.py | Synthetic QA, including a miniature pipeline with a simulated Git response |

## Execution

Use Python 3.12, Git, a clean working tree and an authenticated origin for CharithL/VIRTUAL_EMBRYO. Use the canonical GitHub HTTPS or SSH URL without embedded credentials. Keep the virtual environment, archives, mixed data, training inputs, outcome inputs, forecasts and temporary outputs outside the checkout. Run from this directory. The shell below is Bash. Set PRIVATE to an absolute protected directory outside the repository. Give the fitting process access to the training subset only. Use a new run name per lock.

### 1. Push before any tests

Start from the user-supplied revision. Read the current handoff. Before testing, add the actual archive adapter, its test fixtures using synthetic records, environment lock, QC policy and commands to the run branch. Review the staged diff for data and secrets. Stage explicit paths only. Never force-push or overwrite someone else's work.

~~~bash
set -euo pipefail
branch=charith/fly-cns-hidden-stage-v1
# Create this branch once, then resume it by name if it already exists.
git switch -c "$branch"
# Write, review and stage the adapter and run-specific documents here.
git diff --cached --stat
git commit -m "Freeze archive adapter and execution plan before tests"
git push -u origin "HEAD:refs/heads/$branch"
test "$(git rev-parse HEAD)" = "$(git ls-remote origin "refs/heads/$branch" | cut -f1)"
test -z "$(git status --porcelain)"
~~~

### 2. Verify the implementation and export the early inputs

~~~bash
python -m pip install -r requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -m unittest -v test_synthetic
~~~

Run the additional committed adapter tests. Verify the recorded units and original ID joins. Use the documented isolated exporter to create the exact eight files under the training directory. The input contract and failure policy are in section 2 of the protocol. For a real run confirm the code SHA is still the remote branch tip. Any implementation change requires another push and verification before use.

### 3. Generate forecasts and push the lock

Use exactly one of the following two predict commands. Prefer the first only when early RNA passes all checks.

~~~bash
python run.py --branch "$branch" predict --train "$PRIVATE/train" --mode rna --out "$PRIVATE/pred"
~~~

If early RNA is unavailable, use the geometry branch with an accurate, non-sensitive reason.

~~~bash
python run.py --branch "$branch" predict --train "$PRIVATE/train" --mode geometry \
  --rna-reason "No verified same-bin raw counts for every early specimen" --out "$PRIVATE/pred"
~~~

Publish the manifest. Review its contents first. The next commit should change only the locks directory. Do not commit the prediction arrays, which include copies of earlier measured positions.

~~~bash
mkdir -p locks
lock=locks/fly-cns-v1.json
test ! -e "$lock"
cp "$PRIVATE/pred/lock.json" "$lock"
git add -- "$lock"
git diff --cached --stat
git commit -m "Lock all CHARITH fly CNS forecast hashes before target access"
git push origin "HEAD:refs/heads/$branch"
test "$(git rev-parse HEAD)" = "$(git ls-remote origin "refs/heads/$branch" | cut -f1)"
cmp "$lock" "$PRIVATE/pred/lock.json"
~~~

### 4. Score, then audit

Use the separate evaluation environment with the same committed checkout, immutable predictions and verified remote lock. The outcome exporter may now open the nine target specimens. Produce their nine geometry-only inputs.

~~~bash
python run.py --branch "$branch" score --pred "$PRIVATE/pred" --lock "$lock" \
  --target "$PRIVATE/target" --out "$PRIVATE/scored"
~~~

The scorer writes scores.csv and summary.json to a new directory. Do not rerun adaptive variants on the same panel. For a separate historical audit, recover or explicitly reconstruct a complete 120-row CSV with columns id_a, id_b, distance_um using Table S1 IDs. Do not confuse this file with the new model scores.

~~~bash
python audit.py "$PRIVATE/original-pairs.csv" "$PRIVATE/diagnostics.json"
~~~

Report the original claims separately from new diagnostics. Review outputs for redistribution rights, then commit the allowable results and analysis log. The Git checks establish the published revision and file integrity. They cannot certify which data an operator saw. Record the actual separation of training and evaluation in the report.
