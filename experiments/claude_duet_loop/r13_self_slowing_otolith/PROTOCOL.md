# R13 | New method M9 (slowing rate estimated per unit) on fish otolith growth (frozen before any value is read)

Frozen 20 December 2026. Only the layout was inspected: 48 fish, daily increment counts from day 1 to 274–446, no gaps. No radius value was read.

## Source
`fishdata::adult_growth` (adult Galaxias maculatus, New Zealand), CSV from the Rdatasets GitHub mirror (`csv/fishdata/adult_growth.csv`). Endpoint: `position`, otolith radius at the end of each daily increment (`period` = day of life). SHA-256 recorded in `lock/source.json`.

## Split
Spacing k = 60 days. Primary: inputs days 60, 120, 180, target day 240 (every fish has at least 274 days). Secondary: all windows with inputs s, s+60, s+120 and target s+180, for s = 30, 60, 90 (target within each fish's record), errors averaged within fish, then over fish.

## Rules
- M9 (new, primary candidate): r = (y3 − y2)/(y2 − y1), clipped to [0, 1]; r = 0 if y2 − y1 ≤ 0. Forecast y3 + r(y3 − y2).
- M0: y3. M1: OLS line through the three inputs, extrapolated. M2: OLS on a + b(1 − 2^(−t/60)), t in days from the first input (half-life one spacing, the analogue of R003C's 24 h for daily inputs). All clipped at 0.

## Test
Primary: M9 vs M0 and vs M1, per-fish absolute error at day 240, MAE over fish. Paired percentile bootstrap over fish, 10,000 draws, PCG64 seed 20261220. Pass: at least 12 fish and strictly negative upper 95% endpoint for both M9 − M0 and M9 − M1. Secondary: M2 against M0 and M1 with the same bootstrap; the rolling windows; per-site results (sites from `fishdata::adults`). This round tests a method, not a neural system; it does not count as a neural replication.

## Integrity
`source.py` writes `lock/early.json` holding only the input-day radii. `forecast.py` writes `lock/predictions.json`. Both are pushed and read back from GitHub before `score.py` reads target days.
