# R11 results: zebrafish oligodendrocyte sheath number (fail)

**Result: fail.** Holding the last value (M0) beat both fitted rules by a wide margin for every group. The slowing rule (M2) did beat the straight line (M1), but it was far worse than persistence.

| Group | Cells | MAE M0 | MAE M1 | MAE M2 | M2 − M0 [95% CI] | M2 − M1 [95% CI] |
|---|---:|---:|---:|---:|---|---|
| Control, all (primary) | 37 | 2.49 | 12.23 | 10.93 | +8.44 [+7.07, +9.77] | −1.31 [−1.60, −1.05] |
| Control dorsal | 19 | 3.00 | 13.47 | 12.05 | +9.05 [+6.68, +11.17] | −1.42 [−1.96, −0.96] |
| Control ventral | 18 | 1.94 | 10.93 | 9.74 | +7.80 [+6.55, +9.10] | −1.19 [−1.37, −1.02] |
| Rab5WT ventral | 18 | 2.50 | 11.19 | 9.92 | +7.42 [+6.31, +8.62] | −1.27 [−1.56, −1.03] |
| rab5DN ventral | 18 | 2.89 | 10.67 | 9.61 | +6.72 [+4.69, +8.56] | −1.05 [−1.28, −0.83] |

Exploratory, primary group: M6 (adaptive) MAE 6.74, M7 (mean of three) 8.55.

**Why.** Each cell's ensheathment count rises fast in the first hours, peaks, and then stays level or falls as sheaths are pruned. Both fitted rules extend the early rise, while the count at the target frame was usually close to or below the third input. The 24-hour half-life of M2 is far too slow for a process that peaks within a few hours, so on this time scale M2 is almost a line.

**Method.** Protocol frozen and forecasts locked at commit 8a520b1 before any per-frame value was read; the lock was read back from GitHub before scoring, and the source files' SHA-256 and the three input values per cell were checked again at scoring. No cell was excluded. Bootstrap over cells (10,000 draws, PCG64 seed 20261220). The source gives no larva identity, so cells from one larva may be correlated. Values are the "Average number of ensheathments" column as published.

Source: Almeida and Macklin 2023, eLife 12:e82111, doi 10.7554/eLife.82111, figure source data via the PMC open-access copy.
