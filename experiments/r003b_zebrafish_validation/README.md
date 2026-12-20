# CHARITH R003B | Independent zebrafish validation

This folder is separate from R003A and fly R7. [Protocol](PROTOCOL.md) · [Source decisions](inventory.csv) · [Manifest](manifest.json). The approved list starts empty. A verified audit examining all workbook sheets must precede any conclusion. No new fish means no forecast lock, no score and no independent validation. A software test is never a biological replicate.

## Reproduce the eligibility check

Only execute after comparing the code push to the remote files. Use CPython 3.12.16 on CPU and the pinned packages. From this directory in a clean checkout:

```sh
python -m pip install -r requirements.txt
mkdir -p private
curl --fail --location https://pmc-oa-opendata.s3.amazonaws.com/PMC10238477.1/41467_2023_38973_MOESM3_ESM.xlsx -o private/du.xlsx
python -m unittest -v
python audit.py private/du.xlsx private/audit.json
```

The audit prints no measurements. It reproduces the two CSV hashes using [R003A serialization](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/0a8194a55f387f8797b18d7953fe2801b9f68d5e/experiments/r003a_zebrafish/data.py) and checks against [LOCK.md](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/0a8194a55f387f8797b18d7953fe2801b9f68d5e/experiments/r003a_zebrafish/results/LOCK.md) and [scores.json](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/0a8194a55f387f8797b18d7953fe2801b9f68d5e/experiments/r003a_zebrafish/results/scores.json). Compare the report with the committed audit using cmp. Hash and eligibility failures must be resolved before proceeding. Never export working data or subject identifiers. The workbook belongs to Du et al., [2023](https://doi.org/10.1038/s41467-023-38973-w), CC BY 4.0.

## If a new cohort becomes available

Have a custodian create a lossless CSV export under the specification in PROTOCOL.md. Add each approved entry and its evidence in a new, independently verified **pre-execution** code commit. Commit any required extractor changes and verify them before tests. Re-run the audit for all candidates together. Use a fresh output directory, without the old report. Example commands from this folder, setting environment variables to the actual SHA, cohort ID, forecast SHA-256 and verified prediction commit. Run one forecast and evaluation per eligible cohort.

```sh
CODE=$(git rev-parse HEAD)
python -m unittest -v
python audit.py private/du.xlsx private/eligibility.json --sources private/incoming --out private/split
python forecast.py "private/split/$COHORT/early.json" --code "$CODE" --out "locks/$COHORT"
```

Push only the two files in locks/COHORT for each approved cohort. Verify SHA, parent, forecast and lock on GitHub. Fetch the verified branch. Before scoring, work in a clean repository with the verified upstream ref (default origin/main). Verification checks Git objects without executing code from them. Do not substitute a local unpushed commit. Use the recorded hash from the remote copy.

```sh
git fetch origin main
python score.py "$COHORT" "$LOCK_COMMIT" "$FORECAST_SHA256" "private/split/$COHORT" "private/scores/$COHORT" --remote-ref origin/main
python verify.py "$COHORT" "$LOCK_COMMIT" "$FORECAST_SHA256" "private/split/$COHORT" "private/scores/$COHORT" --remote-ref origin/main
```

Publish permitted results only, together with the audit, checksums, lock links, exact commands and scope. The verification command recomputes metrics from locked forecasts without fitting. Never upload restricted observations, per-arbor residuals or plots unless redistribution is permitted. Restricted predictions require an authorized custodian and separate rights review before enrollment.
