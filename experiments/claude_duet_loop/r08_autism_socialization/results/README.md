# R08 | Fail: the line forecast age-13 socialization best; the slowing rule was worst

Round 8 (7 earlier rounds). For 41 children with autism and complete scores at ages 3, 5, 9 and 13, the slowing rule (half-life one year) erred more than both baselines, and both intervals favour the comparators. The pass rule was **not met**.

| Rule | MAE (Vineland socialization age-equivalent) | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold age 9 | 22.10 | +3.04 | [+0.77, +5.27] (favours hold) |
| M1 line | 15.51 | +9.63 | [+2.86, +16.72] (favours line) |
| M2 slowing | 25.14 | — | — |
| M6 adaptive | 17.81 | | |
| M7 combination | 19.80 | | |

The line was best in every language group (high 19.4, medium 16.0, low 9.2). The secondary window (ages 2, 3, 5 → 9; 63 children) gave the same ordering: line 15.87, combination 16.87, adaptive 17.28, slowing 18.41, hold 18.94; only M2 − M0 resolved in M2's favour ([−0.94, −0.13]).

## Reading

Socialization scores keep rising through childhood, faster in children with better early language, so a rule that assumes slowing undershoots. This matches R05–R07: outside saturating quantities, the line is the hard baseline.

## Limits

A behavioural age-equivalent score, not a direct measure of neural structure. Retrospective textbook dataset; group-level trends were published.

## Evidence

[Protocol](../PROTOCOL.md) and [code](../run.py) locked at 9a35fbbaafc0fc35a43322905f81c3b5d31deaea and read back before download; [scores](scores.json) (with source SHA-256), [observations](observations.csv), [run log](tests.log).
