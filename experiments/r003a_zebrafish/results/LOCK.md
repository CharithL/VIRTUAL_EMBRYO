# R003A · Predictions committed before evaluation

The [nine implementation files](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/a69f533dbac78e15e95114c475189486d0386892) were pushed and verified on main before execution. All seven synthetic tests passed. The authors’ [source workbook](https://doi.org/10.1038/s41467-023-38973-w) matched the SHA-256 in the [manifest](../manifest.json).

Only [80 early counts](early.csv) up to hour 24 entered the forecasting program. The [prediction file](forecast.json) contains all 320 local forecasts, five models × 16 arbors × four horizons. The 1,920 secondary 36 h predictions cover 120 possible pairs × 16 arbors. The key 4+5, for example, treats workbook rows 4 and 5 as coming from one larva. No new subjects are created.

The primary evaluation is M3 minus M1 at hour 36. See the [pre-execution decision rule](../README.md). The future CSV is separate and has not been scored at this commit. The paper's group-level pattern was already public, so this remains a retrospective exercise.

| File | SHA-256 |
| --- | --- |
| early.csv | e36489356d4bce2bc2ea3681beee0405c8c3050cfbc3b2635b5857ba6a377228 |
| forecast.json | 37ed14fa013b62d7f45fe3c39ce33b827704266dc934288e0999191525af2584 |

Input attribution — Du et al. (2023), Fig. 1b, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The authors' table was split into time blocks with original worksheet row indices retained.
