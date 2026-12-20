# R003D | Treatment labels gave no reliable gain

**Exploratory retrospective validation.** All five planned comparisons are inconclusive. With 37 reused tadpole axon series across five start dates, the treatment label reduced MAE by 0.76 µm, or 0.63%, relative to an otherwise matched length-history model (LB). The direction changed with year adjustment. Geometry raised MAE by 5.89% and the joint model raised it by 5.82%. These tests address information available for forecasting. They cannot determine whether BDNF receptors affect development.

![Paired held-date error changes](differences.png)

## Day-four performance

Every model used the same 37 axons. Entries are µm. Bias is forecast minus observed. Group columns give MAE. See [all scores](metrics.csv) for percentages against each baseline, grouped RMSE, bias, years, dates and unflagged sensitivity. The date split is primary.

| Model | MAE | RMSE | Bias | Control (15) | TrkB-MO (12) | p75-MO (10) |
|---|---:|---:|---:|---:|---:|---:|
| M0 last value | 147.12 | 194.96 | −124.06 | 132.25 | 193.60 | 113.63 |
| M1 line | 129.11 | 167.62 | +66.10 | 149.23 | 140.18 | 85.64 |
| M2 slowing | 119.95 | 169.26 | −72.68 | 115.56 | 149.84 | 90.65 |
| LB length history | 120.43 | 158.07 | +1.36 | 140.21 | 120.41 | 90.78 |
| M3 LB + treatment | 119.67 | 158.43 | +1.57 | 138.66 | 124.27 | 85.67 |
| M4 LB + geometry | 127.52 | 165.51 | −1.30 | 151.09 | 124.02 | 96.38 |
| M5 LB + both | 127.44 | 167.07 | −2.21 | 150.12 | 127.69 | 93.11 |

M3's 7.31% lower MAE than a straight line includes the benefit of learning from other axons. Its advantage over M2 was 0.23%. M3 slightly increased RMSE vs LB. Direction varies by group. On controls, the unchanged M2 achieved the smallest MAE of the primary models. No model was selected for deployment.

## Incremental information

| Added feature | Contrast | ΔMAE | 95% interval | Adjusted 99% interval |
|---|---|---:|---:|---:|
| Treatment | M3 − LB | −0.76 | [−17.53, 24.47] | [−20.21, 34.34] |
| Geometry | M4 − LB | +7.09 | [−4.33, 22.09] | [−6.80, 26.89] |
| Both | M5 − LB | +7.01 | [−8.84, 29.52] | [−11.41, 36.36] |
| Treatment given geometry | M5 − M4 | −0.09 | [−17.10, 26.54] | [−19.54, 38.58] |
| Geometry given treatment | M5 − M3 | +7.76 | [−1.63, 20.09] | [−3.76, 24.44] |

Paired resampling used 20,000 draws of start dates. Negative values favor the added feature. The resampling conditions on the trained forecasts and five dates provide weak coverage. The [paired table](paired.csv) includes axon-weighted resampling, sign flips and omission diagnostics. Omitting one date at a time changed M3−LB from −12.16 to +3.92 µm. For M4−LB every omission left higher error. Only 34 records remain when excluding the three historical flags from evaluation. On those, LB and M3 scored 110.90 and 110.12.

## Confounding and coverage

Each date contained controls. All ten p75-MO observations came from 2017 and all twelve TrkB-MO from 2018. Controls numbered eight and seven respectively. On 2017 test records M3 beat LB (110.79 vs 122.33), but 2018 reversed this (128.08 vs 118.63). Adding year to both designs reversed the pooled treatment difference to +2.61 µm (115.90 vs 113.29, nominal 95% interval for difference −5.59 to +14.73). Holding out an entire year also increased M3 error relative to LB (145.33 vs 140.13). Each year holdout lacked the test knockdown in training, so use this only as a stress test. Year could capture acquisition, husbandry or cohort differences. It is not a mechanistic feature.

All 148 daily traces passed the source and tree checks. Every axon had one out-of-fold prediction per split and day-four length was available for each. The experimental batch identifier remains unknown. First imaging date is a proxy. Individual molecular concentrations, sex, clutch and batch crosswalks are unavailable. A decisive study would balance all groups within batches, measure early pathway state per neuron, and reserve entire new batches.

## Files

[Protocol](../PROTOCOL.md) · [Evidence](../evidence.md) · [Folds](../lock/folds.csv) · [Composition](composition.csv) · [Derived features](../lock/early.csv) · [Forecasts and outcomes](observations.csv) · [Execution log](execution.txt) · [Offline replay](../replay.py)

Individual trajectories by group are available for [control](Control.png), [TrkB-MO](TrkB-MO.png) and [p75-MO](p75-MO.png). Shaded regions start at the forecast cutoff. Each point is a complete-arbor estimate. The observed series is plotted alongside the matched learned models.

## Phase 3 decision

In a separate [Li Xenopus dendrite analysis](../../r003e_functional_prediction/li_xenopus/results/README.md), the tested geometry addition worsened errors. The [mouse transfer](../../r003e_functional_prediction/results/README.md) found inconclusive effects in both directions. Molecular labels, R003D geometry, early functional activity and the tested combinations remain inconclusive. Joint molecular, anatomical and functional prediction (F6) and the prioritized Xenopus functional study have insufficient data. **No-go for automated mechanism discovery and promotion.** Retain the frozen benchmarking process and require independent replication against matched baselines before advancing a feature. No full HIMARI implementation was attempted.
