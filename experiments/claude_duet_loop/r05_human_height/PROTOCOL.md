# Loop round R05 | Next-measurement child height, Berkeley Growth Study, all windows

Frozen 20 December 2026 (UTC) and pushed with its code before any height value was read. Round 5 (earlier: R01 pass, R02 partial, R03 fail, R04 fail). Retrospective; the general shape of human growth (fast in infancy, slower in childhood, a pubertal spurt, then a stop) is textbook knowledge, which is why no single window is chosen.

## Data

Berkeley Growth Study heights (Tuddenham and Snyder 1954) as distributed in the R package `fda`: GitHub mirror https://github.com/cran/fda, file `data/growth.rda` (raw URL on branch master), components `hgtm` (31 × 39 boys), `hgtf` (31 × 54 girls), `age` (31 ages, 1–18 years, unequally spaced). Read with `pyreadr`. File SHA-256 recorded at run time in `results/source.json`; the run stops on any missing or non-finite height.

## Rule adaptation (declared before reading data)

Time unit years. M0 last value; M1 a + b·t; M2 a + b(1 − 2^(−t)) (rate halves each year); per-window OLS on three consecutive measurements, forecast the next measured age, clip at zero, no tuning. This is the R003C rule with its half-life set to one year (the study's natural step) instead of 24 hours.

## Design and primary endpoint

For each child and each origin k = 3 … 30 (ages index from 1), fit ages k−2, k−1, k and forecast age k+1. A child's error is the mean absolute error (cm) over its 28 windows. Units: 93 children. Primary: mean over children. Pass = at least 12 children and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1, 10,000 paired bootstrap draws of children, PCG64 seed 20261224.

## Secondary (descriptive)

Boys and girls separately; MAE by target age band (≤3, 3.5–8, 8.5–13, 13.5–18 years).

## Lock

Because every window uses only earlier ages, the forecasts cannot see their targets, but the program reads the file once. The lock is therefore this protocol plus `run.py`, committed and read back from GitHub before the data are downloaded into the run; predictions and scores are written by that one run and never edited.
