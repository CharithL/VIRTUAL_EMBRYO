# R06 | Fail: the straight line beat the new adaptive rule for chick weight

Round 6 (5 earlier rounds). Over all rolling four-measurement windows for 49 chicks (one chick had fewer than four weighings), the new trend-adaptive rule M6 beat persistence and the fixed slowing rule but lost clearly to the line. The pass rule was **not met**.

| Rule | MAE per chick (g) | M6 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold | 17.08 | −6.23 | [−7.33, −5.12] |
| M1 line | 6.70 | +4.16 | [+3.26, +5.14] (favours line) |
| M2 slowing (24 h half-life) | 20.58 | −9.73 | [−11.30, −8.15] |
| M6 adaptive | 10.86 | — | — |

M2 was worst of all (worse than holding the last value): chick weight speeds up over these three weeks, so a rule that assumes slowing undershoots badly. The line won on every diet and in every age band. M6 lost to the line because it switched to M2 or M0 whenever two noisy weighings suggested slowing or a reversal.

## Limits

Post-hatch body growth, not neural. Classic teaching dataset; retrospective.

## Evidence

[Protocol](../PROTOCOL.md) and [code](../run.py) locked at f96eb68907bb285454224e0eb44c9550e047d978 and read back before the CSV was downloaded; [scores](scores.json) (with source SHA-256), [windows](windows.csv), [run log](tests.log).
