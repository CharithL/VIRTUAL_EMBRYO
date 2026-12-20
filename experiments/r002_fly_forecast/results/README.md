# R002 results · The straight line had the lowest error at hour 96

**Decision** — Retain M1 as the simple reference. Do not advance M3. The lowest error was 17.52 µm³ for a straight line, followed closely by 17.77 µm³ for a common percentage rate. One forecast age and two group means cannot establish a general winner.

[Illustrated report](CHARITH-R002-results.pdf) · [Frozen forecasts](forecast.json) · [Scores and intervals](scores.json) · [Source audit](audit.json) · [Interpolation](interpolation.json)

## What the forecast missed

Dombrovski and colleagues measured the volume where axon terminals of LPLC2 visual neurons overlap the receiving branches of the giant fiber in fly brains. We extracted the authors' individual measurements from the source workbook for Fig. 3e. The measurements describe different animals at each age.

| Population | 48 h mean (n) | 72 h mean (n) | Reserved 96 h mean (n) |
| --- | ---: | ---: | ---: |
| Wild type | 131.63 (11) | 179.67 (10) | 214.71 (14) |
| DIP-ε null | 56.95 (11) | 57.37 (9) | 35.76 (13) |

Times are hours after puparium formation. Volumes and errors are in µm³. In flies without DIP-ε, the mean was nearly unchanged between the two training ages. The 96 h mean was 21.61 µm³ lower than the 72 h mean. Every rule predicted a flat or increasing mean for this group. This finding does not establish a time of onset or a pruning mechanism.

| Rule | WT forecast | WT error | Null forecast | Null error | Mean absolute error | Error in WT–null difference |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| M0 · Hold | 179.67 | −35.04 | 57.37 | +21.61 | 28.32 | 56.64 |
| **M1 · Straight line** | **227.72** | **+13.01** | **57.79** | **+22.03** | **17.52** | **9.02** |
| M2 · Shared percentage | 210.69 | −4.02 | 67.27 | +31.51 | 17.77 | 35.53 |
| M3 · Separate percentages | 245.26 | +30.55 | 57.79 | +22.03 | 26.29 | 8.52 |

Signed error is predicted minus observed. The primary score is the equally weighted average of the absolute errors in the two means. The final column is a secondary absolute error. M2 came closest for wild type and missed the null mean by the most. M3's small error in the difference reflects two overestimates that partly cancel.

## The predeclared decision

Positive differences favor M3. The primary simple comparator uses the minimum M0 or M1 error again in every bootstrap draw. That is why the interval differs from the fixed M1 comparison even though both have the same observed estimate.

| Difference in mean absolute error | Estimate | Paired percentile 95% interval |
| --- | ---: | ---: |
| Best simple minus M3 | −8.77 | [−72.75, +6.06] |
| M2 minus M3 | −8.52 | [−42.77, +27.00] |
| M0 minus M3 | +2.03 | [−72.75, +26.38] |
| M1 minus M3 | −8.77 | [−34.96, +6.18] |
| M0 minus M1 | +10.80 | [−42.08, +26.11] |

The two required lower bounds were below zero. M3 also failed to beat M1 within both groups. We used 5,000 paired draws, random seed 20261219, with zero invalid draws. Within each age and genotype we resampled whole brains, refit the rules and evaluated them on the same resampled 96 h groups. The intervals reflect animal sampling under an independence assumption. The workbook omits collection batches, so shared batch effects cannot be modeled. There is no interval here for performance on a different study or forecast age.

## Independent questions about time

**Interpolation.** After saving the primary score, we hid 72 h and used the early and late endpoints. The arithmetic midpoint predicted 173.17 and 46.35 µm³ (MAE 8.76). The geometric midpoint predicted 168.11 and 45.13 µm³ (MAE 11.90). This easier task has access to the future. It cannot validate the hourly path or supply another forecast.

**Next measurement.** An independent 84 h measurement in both genotypes under the same assay could test when the group means begin to diverge from the forecast. Keep the current 96 h results fixed. A new rule allowing later decline needs fresh observations. The separate [McFarland et al. Fig. 2G](https://elifesciences.org/reviewed-preprints/96223v1) check remains conditional. We found a membrane-pixel plot but could not verify an animal-level table for it. We did not infer data points from images or combine the two assays.

**Scope.** The study is a retrospective forecast of group anatomy. The paper already reports the broad pattern. Group labels do not supply measured gene expression per neuron. We did not predict individual synapse counts, neural activity or human embryonic growth.

## Reproducibility

1. [Implementation on main](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/6ced9935b11dfcb1507bcd20c6181e8bee3ee186) was pushed and verified before executing the checks or model. Four synthetic unit tests passed.
2. [Training rows](train.csv) and [hourly predictions](forecast.json) were [pushed and verified](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/d7b24c5b6c3510f24dbff415a44b2e18036ace82) before scoring the [reserved rows](holdout.csv). The scoring program verified both hashes. Only 96 h was scored for the primary forecast.
3. Two workbook versions agreed within the extractor tolerance. The six counts matched the caption. No observation was excluded or imputed. As a transcription check, two-sided Welch p-values by age were 0.000323567, 0.0000213806 and 3.34356 × 10⁻¹¹. The first differs slightly in its last displayed digit from 0.000323 in the paper. The other two agree at published precision. These compare groups within ages and are unrelated to the model decision.

For a fresh reproduction, follow the [execution instructions](../README.md) with these values.

```sh
CODE_SHA=6ced9935b11dfcb1507bcd20c6181e8bee3ee186
LOCK_COMMIT=d7b24c5b6c3510f24dbff415a44b2e18036ace82
LOCK_HASH=89448ed09b5d76728b19017d99ed9934904264a64b47c7d7684869c6f1452d60
```

Data attribution — Dombrovski et al. (2025), [Molecular gradients shape synaptic specificity of a visuomotor transformation](https://doi.org/10.1038/s41586-025-09037-4), Nature, Fig. 3d–e, [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC12350164.1/41586_2025_9037_MOESM4_ESM.zip), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). CHARITH converted columns to rows, labeled groups and ages, retained cell addresses, split by age and computed the summaries and forecasts.
