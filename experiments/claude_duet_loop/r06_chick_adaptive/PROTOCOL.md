# Loop round R06 | Trend-adaptive rule (M6) for chick weight, all windows, four diets

Frozen 20 December 2026 (UTC) and pushed with its code before the data file was downloaded. Round 6 (earlier: R01 pass, R02 partial, R03–R05 fail). Retrospective, classic teaching dataset; I know it shows early growth and diet differences, not individual values.

## Data

`datasets::ChickWeight` (Crowder and Hand 1990) as CSV from https://github.com/vincentarelbundock/Rdatasets, path `csv/datasets/ChickWeight.csv` on branch master. Columns weight (g), Time (days), Chick, Diet. SHA-256 recorded in `results/scores.json`.

## Rules

Time in hours (days × 24). M0, M1 = a + b(t/24), M2 = a + b(1 − 2^(−t/24)) exactly as R003C (half-life 24 h). New candidate **M6**: with early points (t1,y1),(t2,y2),(t3,y3), r1 = (y2−y1)/(t2−t1), r2 = (y3−y2)/(t3−t2); if r1·r2 > 0 and |r2| < |r1| use M2; if r1·r2 > 0 and |r2| ≥ |r1| use M1; otherwise M0. Defined in `run.py`; no tuning, no pooling.

## Design and pass rule

For each chick, every run of four consecutive measured days in that chick's own record (no gaps skipped over: windows use consecutive available rows; a chick that died early contributes fewer windows) gives one forecast of the fourth from the first three. A chick's error is its mean absolute error over its windows; chicks with no window are excluded. Primary candidate M6: pass = at least 12 chicks and strictly negative upper 95% endpoints for M6 − M0 and M6 − M1, 10,000 paired bootstrap draws of chicks, PCG64 seed 20261225. M2's contrasts are reported as secondary, as are diets and target-day bands.

## Lock

Protocol and `run.py` committed and read back from GitHub before the CSV is downloaded; one run writes scores, never edited.
