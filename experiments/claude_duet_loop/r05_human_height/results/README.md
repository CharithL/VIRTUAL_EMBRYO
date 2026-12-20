# R05 | Fail: a straight line forecast child height best overall; slowing won only in infancy and late adolescence

Round 5 (4 earlier rounds). Over all 28 rolling windows for each of 93 Berkeley Growth Study children, the line had the lowest error, and the interval favours the line over the slowing rule. The pass rule was **not met**.

| Rule | MAE per child (cm) | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold | 3.22 | −1.45 | [−1.49, −1.41] |
| M1 line | 0.84 | +0.93 | [+0.89, +0.97] (favours line) |
| M2 slowing (half-life 1 year) | 1.77 | — | — |

## By target age (descriptive)

| Target age band | Windows | M0 | M1 | M2 |
|---|---:|---:|---:|---:|
| up to 3 years | 279 | 4.73 | 1.88 | **1.33** |
| 3.5–8 years | 465 | 6.70 | **1.28** | 4.78 |
| 8.5–13 years | 930 | 3.01 | **0.51** | 1.67 |
| 13.5–18 years | 930 | 1.23 | 0.63 | **0.50** |

Boys and girls gave the same ordering (line best). The slowing rule was best only where growth itself slows (infancy, end of adolescence); in steady childhood growth the line won by a wide margin.

## What this adds

Across R01–R05 the slowing rule helps only when the measured quantity is genuinely levelling off over the forecast horizon; with steady growth the line wins and with small noisy counts persistence wins. A fixed half-life cannot fit both phases.

## Limits and disclosures

Human body growth, not neural development. The one-year half-life is an adaptation stated before the run. The data file was downloaded before the code lock but no value was read; the first run stopped at the file reader (R lists are not readable by pyreadr) before reading any height, and the reader fix was pushed and read back (commit b59beac) before the only scoring run. All windows were scored; no window was chosen after the fact.

## Evidence

[Protocol](../PROTOCOL.md) and [code](../run.py) locked at f17d6ab630947308173677a0f232cb2ff0052aa6, reader fix at b59beac15b87b146452f7dbb9da2ebe272ead3c8; [scores](scores.json) (includes source SHA-256), [all windows](windows.csv), [run log](tests.log).
