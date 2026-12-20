# R11 | Zebrafish oligodendrocyte sheath number, time-lapse (frozen before any held-out value is read)

Frozen 20 December 2026 before reading any per-frame value. Only the sheet layout was inspected: which rows hold cells, each cell's first and last observed frame, and the row converting frames to hours (one frame = 5 minutes).

## Source
Almeida AR, Macklin WB (2023) eLife 12:e82111, doi 10.7554/eLife.82111. Source data copied in the PMC open-access bucket (PMC10198724.1):
- `elife-82111-fig5-data1.xlsx`, sheet `Fig 5B`: 19 dorsal and 18 ventral control oligodendrocytes, zebrafish spinal cord, "Average number of ensheathments" per 5-minute frame.
- `elife-82111-fig9-figsupp1-data1.xlsx`, sheet `Fig 9.1B`: Rab5WT ventral (18 cells) and rab5DN ventral (18 cells). Its control ventral block repeats the Fig 5B ventral cells and is not used again.
SHA-256 of each file is recorded in `lock/source.json`.

## Units and split
One unit is one cell row. For each cell, s is its first and e its last observed frame. k = floor((e − s)/3). Inputs are the frames s, s + k, s + 2k; the target is frame s + 3k. Time in hours is (frame − s)/12. If any of the four frames has no value, the cell is excluded and listed. No interpolation.

## Rules (fixed, from R003B/R003C)
M0 repeats the value at s + 2k. M1 = a + b(t/24). M2 = a + b(1 − 2^(−t/24)), t in hours. Per-cell OLS on the three inputs, prediction clipped at 0, no rounding. Nothing is tuned.

## Primary test
All 37 control cells (dorsal and ventral). MAE over cells. Paired percentile bootstrap over cells, 10,000 draws, PCG64 seed 20261220. Pass: at least 12 complete cells and a strictly negative upper 95% endpoint for M2 − M0 and for M2 − M1. Cells are the resampling unit because the source gives no larva identity; cells from the same larva may be correlated, which is a disclosed limitation.

## Secondary (reported, never used to claim a pass)
1. Dorsal and ventral control separately.
2. Rab5WT and rab5DN groups, each scored by the same rule (perturbed groups).
3. M6 (adaptive) and M7 (mean of M0, M1, M2) from R06 and R07, as exploratory comparisons.

## Integrity
`source.py` downloads both files, records hashes and writes `lock/early.json` holding only the three input values per cell plus frame indices. `forecast.py` writes `lock/predictions.json` from `early.json` alone. Both are committed, pushed and read back from GitHub before `score.py` opens the target frames. Any later correction is disclosed and the original predictions are kept.
