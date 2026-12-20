# Loop round R09 | Grade-11 vocabulary from grades 8, 9, 10 (64 pupils)

Frozen 20 December 2026 (UTC) and pushed with its code before the data were downloaded. Round 9 (earlier: R01 pass, R02 partial, R03–R08 fail). Retrospective classic dataset; I have not seen its values.

## Data

`heplots::VocabGrowth` (Bock 1975) as CSV from https://github.com/vincentarelbundock/Rdatasets, `csv/heplots/VocabGrowth.csv`, branch master: grade8, grade9, grade10, grade11 for 64 pupils. SHA-256 recorded in `results/scores.json`.

## Rules

Time in years (one grade = one year). M0, M1 = a + b·t, M2 = a + b(1 − 2^(−t)); secondary M6 and M7 as in R06–R08. Scores are on an arbitrary scale that can be negative, so predictions are **not** clipped at zero in this round (stated before reading data).

## Pass rule

Units: pupils with all four grades. Fit 8, 9, 10; forecast 11. Pass = at least 12 pupils and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1; 10,000 paired bootstrap draws of pupils, PCG64 seed 20261229.
