# Loop round R08 | Age-13 socialization score in children with autism, from ages 3, 5 and 9

Frozen 20 December 2026 (UTC) and pushed with its code before the data were downloaded. Round 8 (earlier: R01 pass, R02 partial, R03–R07 fail). Retrospective textbook dataset; I know the published group-level finding that children with better early language gain more, not individual values.

## Data

`HLMdiag::autism` as CSV from https://github.com/vincentarelbundock/Rdatasets, `csv/HLMdiag/autism.csv`, branch master: childid, sicdegp (language group at age 2), age2 (age − 2), vsae (Vineland socialization age-equivalent), gender, race, bestest2. SHA-256 recorded in `results/scores.json`.

## Rules

Time in years; M0 last value; M1 a + b·t; M2 a + b(1 − 2^(−t)) (rate halves each year, as R05). Secondary M6 (R06 adaptive) and M7 (R07 mean of M0, M1, M2). Per-child OLS on three points; clip at zero; no tuning.

## Primary

Children with non-missing vsae at ages 3, 5, 9 and 13 (one record per age; a child with duplicate ages is excluded). Fit 3, 5, 9; forecast 13. Pass = at least 12 children and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1; 10,000 paired bootstrap draws of children, PCG64 seed 20261227.

## Secondary (descriptive)

Window ages 2, 3, 5 → 9 in children complete for those ages; results by language group (sicdegp); M6 and M7 contrasts.
