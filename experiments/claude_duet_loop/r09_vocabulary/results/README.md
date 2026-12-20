# R09 | Partial: the slowing rule beat the line for grade-11 vocabulary but tied holding the grade-10 score

Round 9 (8 earlier rounds). For 64 pupils, the slowing rule (half-life one year) had the lowest error for the grade-11 vocabulary score and clearly beat the line, but its edge over persistence was not resolved. The pass rule was **not met**.

| Rule | MAE (scale units) | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold grade 10 | 1.058 | −0.043 | [−0.193, +0.101] |
| M1 line | 1.362 | −0.347 | [−0.526, −0.173] |
| M2 slowing | 1.015 | — | — |
| M6 adaptive | 1.260 | | |
| M7 combination | 1.074 | | |

## Reading

Vocabulary gains slowed between grades 10 and 11 enough that the line overshot, which answers the dataset's own question (deceleration resembling physical growth) in the direction of slowing. As in R01, R02 and R003C, slowing beats the line when growth is levelling off, but here persistence was almost as good, so the rule's advantage over doing nothing was not shown.

## Limits

Cognitive test scores on an arbitrary scale, one cohort from 1975; behavioural, not neural structure. Retrospective. `scores.json` contains an unused placeholder key (`mean_increments`) left in the locked code; it carries no data.

## Evidence

[Protocol](../PROTOCOL.md) and [code](../run.py) locked at 7c24ca42df74e99e5b02ee3d7903ce19d2a115ff and read back before download; [scores](scores.json) (with source SHA-256), [observations](observations.csv), [run log](tests.log).
