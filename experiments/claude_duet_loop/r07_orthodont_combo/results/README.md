# R07 | Fail: the combination rule beat persistence but tied the line for age-14 craniofacial growth

Round 7 (6 earlier rounds). For 27 children, the equal-weight mean of hold, line and slowing (M7) forecast the age-14 pituitary–pterygomaxillary distance better than holding the age-12 value, but not better than the line. The pass rule was **not met**.

| Rule | MAE (mm) | M7 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold age 12 | 1.85 | −0.25 | [−0.45, −0.07] |
| M1 line | 1.53 | +0.08 | [−0.26, +0.38] |
| M2 slowing (half-life 1 year) | 1.92 | −0.31 | [−0.58, +0.03] |
| M6 adaptive | 1.77 | −0.16 | [−0.38, +0.07] |
| M7 combination | 1.61 | — | — |

The line was nominally best overall and for boys; M7 was nominally best for girls (0.91 vs 0.92 mm). With 27 children and measurement noise of about 1–2 mm, only the hold comparison resolved.

## Limits

Craniofacial growth, not neural; small sample; retrospective teaching dataset.

## Evidence

[Protocol](../PROTOCOL.md) and [code](../run.py) locked at fcf918bcec02e48c6b0b75679898cef2a0d7b213, read back before download; [scores](scores.json) (with source SHA-256), [observations](observations.csv), [run log](tests.log).
