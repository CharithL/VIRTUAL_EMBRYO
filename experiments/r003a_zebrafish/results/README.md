# R003A results · Predicting a zebrafish neuron's next day

**The daily term failed the primary test.** At 36 h, the straight line missed by 8.825 fluorescent puncta per arbor on average. Adding a 24 h sine and cosine increased the error to 11.009. The daily model was closer for 7 of the 16 arbors. Its mean error was higher for all 120 possible ways to identify the two arbors from a shared larva.

**A separate lead for replication.** M2, which allows the rate of change to slow down, had the lowest average error across all four horizons. Its error was 19.4% lower than the line across those horizons. The primary 36 h scores of these two models were nearly identical. This is an exploratory result and the half-life was an assumption. Keep the linear and persistence baselines. Compare the same fixed slowing rule against both in a separate raw-count cohort before adopting it.

[Illustrated report](CHARITH-R003A-results.pdf) · [Frozen forecast record](LOCK.md) · [Full metrics](metrics.csv) · [Individual observations and predictions](arbors.csv) · [Pairing sensitivity](pairings.csv) · [Summary](scores.json)

## Errors in counts per arbor

These are means of absolute prediction errors, with each of the 16 arbors weighted equally. The hours are elapsed time from light onset at four days after fertilization. The prediction cutoff was hour 24. Lower is better. The last column weights the four follow-ups equally and is descriptive.

| Model | 30 h | 36 h primary | 42 h | 48 h | Four-time average |
| --- | ---: | ---: | ---: | ---: | ---: |
| M0 · Hold the 24 h count | 7.563 | 11.438 | 8.438 | 11.875 | 9.828 |
| M1 · Straight line | **5.050** | 8.825 | 12.038 | 14.588 | 10.125 |
| M2 · Slowing rate | 5.697 | **8.811** | **8.392** | 9.734 | **8.159** |
| M3 · Line + daily rhythm | 7.339 | 11.009 | 12.554 | 13.692 | 11.148 |
| M4 · Slowing rate + daily rhythm | 6.876 | 9.176 | 8.599 | **9.601** | 8.563 |

At 48 h, M1 overpredicted by 11.89 puncta on average (signed error). M2 overpredicted by 0.71 on average and had smaller absolute error than M1 on 11 arbors. M4 narrowly won the last time point. The best observed model depends on the forecast horizon.

The interval from 0 to 24 h contains one daily cycle. Estimating a trend and a daily wave uses four coefficients for five points. Such a fit can be sensitive to measurement noise. A secondary approach took the wave from other fish instead. Its 36 h error was still 0.42 to 1.46 puncta above the line across the possible groupings. A failed timing forecast does not disprove circadian biology.

## What if two cells belong to the same fish?

The source reports 16 retinal ganglion cells from 15 larvae and identifies cells only in this block. For each possible shared pair, we averaged the two arbors' absolute errors, then weighted the 15 larvae equally. There are 120 possible assignments of that pair. These are alternate interpretations of one dataset.

| At 36 h, first model minus second | Range of fish-weighted MAE differences | Assignments favoring first model | Envelope of conditional 95% intervals |
| --- | ---: | ---: | ---: |
| M3 minus M1, primary | +1.62 to +2.73 | 0 / 120 | −0.93 to +5.25 |
| M3 minus M0 | −2.02 to +0.79 | 88 / 120 | −8.10 to +7.81 |
| M2 minus M1 | −0.51 to +0.43 | 56 / 120 | −2.87 to +2.87 |
| M4 minus M1 | −0.29 to +0.83 | 11 / 120 | −2.32 to +3.27 |
| M4 minus M2 | −0.12 to +0.89 | 6 / 120 | −2.54 to +3.17 |
| M4 minus M3 | −2.53 to −1.31 | 120 / 120 | −5.43 to +2.03 |

A negative difference favors the first model. Each assignment used 5,000 paired resamples of whole larvae (seed 20261219). The envelope runs from the smallest lower bound to the largest upper bound. It summarizes assignment sensitivity and has no single coverage guarantee. The observed M3 disadvantage is robust to the missing ID, but sampling uncertainty still permits either sign under some assignments. Unknown batches add uncertainty.

The predeclared requirement was that the M3 minus M1 upper interval bound be below zero in every assignment and that M3 also beat M0 in every assignment. Neither requirement was met. No model was tuned after scoring.

## Scope and provenance

We forecast the next observations of previously seen retinal axon arbors. The study's group pattern was published. This is an exploratory retrospective time split. It cannot establish generalization to a new cohort. Sypb-EGFP puncta are fluorescent structures. These counts alone cannot resolve simultaneous formation and elimination, verify synaptic partners, measure activity or validate human development.

1. [Code and decision rule](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/a69f533dbac78e15e95114c475189486d0386892) were verified on GitHub before the seven synthetic checks ran. All seven passed.
2. [Predictions](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/fe69e6c698c5671e102fc7045af968f56488286c) were generated from [80 early counts](early.csv) and verified on GitHub before scoring the [64 subsequent counts](late.csv). All 320 model predictions and the additional 120 conditional transfer scenarios were frozen together.
3. The [verification script](../verify.py) independently reconciled persistence, linear predictions, all 20 model-by-time MAEs and 2,400 conditional MAEs with the saved outputs.

Source — Du et al., [Circadian regulation of developmental synaptogenesis via the hypocretinergic system](https://doi.org/10.1038/s41467-023-38973-w), Nature Communications 14, 3195 (2023), [source data](https://pmc-oa-opendata.s3.amazonaws.com/PMC10238477.1/41467_2023_38973_MOESM3_ESM.xlsx), Figure 1b, B4:K19, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We reformatted and split the raw counts by elapsed hour, retaining worksheet row IDs. Models and graphics are CHARITH analyses.

## Reproduction

Use the [pinned environment and instructions](../README.md) with the following values. For byte-for-byte forecast checking, use the original numerical environment. Minor BLAS differences can change last-place digits, in which case compare the recreated file to the original first. Preserve the published lock.

```sh
CODE_SHA=a69f533dbac78e15e95114c475189486d0386892
LOCK_COMMIT=fe69e6c698c5671e102fc7045af968f56488286c
LOCK_HASH=37ed14fa013b62d7f45fe3c39ce33b827704266dc934288e0999191525af2584
```

To verify the archived numbers without re-fitting, run `python verify.py results` from the experiment directory.
