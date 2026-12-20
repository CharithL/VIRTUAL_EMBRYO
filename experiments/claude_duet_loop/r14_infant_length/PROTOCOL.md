# R14 | Infant length 3, 6, 9 → 12 months: replication of R05's infancy result (frozen before any length is read)

Frozen 20 December 2026. Only column names, the number of children (200) and visit-age counts were inspected; no length value was read.

## Source
`smocc_200` from the brokenstick R package, GitHub stefvanbuuren/brokenstick at commit 008044f6226be6a1712cea07dffac59f54b1c4b0, `data/smocc_200.rda`. SMOCC cohort (Herngreen et al. 1994), 200 Dutch children, length (`hgt`, cm). SHA-256 in `lock/source.json`.

## Visits
For each child and each nominal age a in {3, 6, 9, 12} months, use the measurement whose age is closest to a, if within ±1 month; if none, the child is excluded (listed). Time is actual decimal age in years. Missing length at a chosen visit excludes the child.

## Rules
- Primary candidate M2 exactly as R05: OLS on a + b(1 − 2^(−t)), t in years from the first input, clipped at 0.
- M0 (last value) and M1 (OLS line), as in all rounds.
- Secondary: M2 with half-life 3 months (a + b(1 − 2^(−t/0.25))); M9 (new in R13) generalised to unequal spacing with rates: v1 = Δ1/dt1, v2 = Δ2/dt2, r = v2/v1 clipped to [0, 1] (0 if v1 ≤ 0), forecast y3 + r·v2·(t_target − t3).
- Secondary window: 6, 9, 12 → 15 months, same rules.

## Test
Primary: M2 vs M0 and M1 at 12 months, per-child absolute error, MAE over children. Paired percentile bootstrap over children, 10,000 draws, PCG64 seed 20261220. Pass: at least 12 children and strictly negative upper 95% endpoint for M2 − M0 and M2 − M1. Sex reported separately as description. Not neural; a replication of a subgroup result from R05.

## Integrity
`source.py` writes `lock/early.json` with input-visit ages and lengths only plus chosen target ages; `forecast.py` writes `lock/predictions.json`. Pushed and read back before `score.py` reads target lengths.
