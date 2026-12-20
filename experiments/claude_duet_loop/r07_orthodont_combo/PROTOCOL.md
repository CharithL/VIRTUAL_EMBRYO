# Loop round R07 | Combination rule (M7) for age-14 craniofacial distance in 27 children

Frozen 20 December 2026 (UTC) and pushed with its code before the data were downloaded. Round 7 (earlier: R01 pass, R02 partial, R03–R06 fail). Retrospective teaching dataset; values not seen.

## Data

`nlme::Orthodont` as CSV from https://github.com/vincentarelbundock/Rdatasets, `csv/nlme/Orthodont.csv`, branch master: distance (mm), age (8, 10, 12, 14 years), Subject, Sex. SHA-256 recorded in `results/scores.json`.

## Rules and candidate

Time unit years, half-life one year for M2 (as R05). M0, M1 = a + b·t, M2 = a + b(1 − 2^(−t)); candidate **M7** = (M0 + M1 + M2) / 3. Inputs ages 8, 10, 12; forecast age 14, once per child; clip at zero; no tuning.

## Pass rule

Units 27 children (complete four ages required). Pass = at least 12 complete children and strictly negative upper 95% endpoints for M7 − M0 and M7 − M1; 10,000 paired bootstrap draws of children, PCG64 seed 20261226. M2 and M6 contrasts reported as secondary. Boys and girls described separately.
