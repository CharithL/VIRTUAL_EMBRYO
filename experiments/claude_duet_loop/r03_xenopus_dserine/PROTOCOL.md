# Loop round R03 | Day-3 dendrite length of Xenopus tectal neurons, control and d-serine

Frozen 20 December 2026 (UTC) before reading any day-3 value. Round 3 of the loop (2 earlier rounds: R01 pass, R02 partial). Retrospective: the paper reports group-level results (d-serine reduced immature arbor length by days 2–3). I have read days 0–2 cell counts only to confirm the layout; no day-3 cell value has been read.

## Data

Chorghay et al., Sci Rep 13:13383 (2023), doi 10.1038/s41598-023-39951-4, PMC10435543 (CC BY). File `41598_2023_39951_MOESM1_ESM.xlsx` from the PMC open-access bucket, SHA-256 locked. Sheets `Fig 1C immature`, `Fig 1C mature` (total dendritic arbor length, µm) and `Fig 1D immature`, `Fig 1D mature` (branch-tip number). Rows Day 0–3; columns 1–16 Control, 17–32 d-serine; one cell per animal, imaged daily in vivo.

## Split and rules

Inputs Day 0, 1, 2 at t = 0, 24, 48 h; one forecast at 72 h (Day 3). Rules from `../common.py`, unchanged: M0, M1 = a + b(t/24), M2 = a + b(1 − 2^(−t/24)), per-cell OLS on the three early points, clip at zero, no tuning, no pooling.

## Primary endpoint and pass rule

Units: every cell with numeric Day 0–2 length in either length sheet (expected 23). Endpoint: Day 3 total dendritic length. Unit missing Day 3 is reported and excluded from complete-case scoring (no imputation). Pass = at least 12 complete cells and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1, 10,000 paired bootstrap draws of cells, PCG64 seed 20261222.

## Secondary (descriptive; cannot rescue the primary)

Branch-tip number on Day 3 with the same rules (where persistence won R003C and R02). Length MAE by group (control, d-serine) and by maturity (immature, mature). No inferential claims for subgroups.

## Blinding

`source.py` writes Day 0–2 values and the file hash; it does not read the Day 3 row. Lock committed, pushed and read back from GitHub before `score.py` reads Day 3.
