# R003A · Forecasting presynaptic puncta in zebrafish

[**Observed results**](results/README.md) · [Frozen predictions](results/LOCK.md) · [Illustrated report](results/CHARITH-R003A-results.pdf)

**Question.** Can a 24-hour timing term improve a straight-line forecast of a retinal ganglion cell's punctum count 12 hours ahead? This is an exploratory retrospective time split. The publication already describes a daily pattern. The primary analysis forecasts the future of observed arbors. It does not estimate accuracy in a new cohort.

## Evidence and split fixed before execution

Use [Du et al., Nature Communications 14, 3195 (2023)](https://doi.org/10.1038/s41467-023-38973-w), [source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC10238477.1/41467_2023_38973_MOESM3_ESM.xlsx) and the checked [manifest](manifest.json). Figure 1b reports 16 retinal ganglion cells in 15 larvae. The first block of the workbook contains raw counts of Sypb-EGFP puncta per axon arbor at six-hour intervals under a light-dark cycle. Time zero is light onset at four days after fertilization. These fluorescent structures are proxies. This experiment does not measure functional connectivity or individual formation and loss events.

| Role | Hours | Excel cells | Records |
| --- | --- | --- | ---: |
| Fit | 0, 6, 12, 18, 24 | C4:G19 | 80 |
| Primary evaluation | 36 | I4:I19 | 16 |
| Secondary evaluation | 30, 42, 48 | H4:H19, J4:K19 | 48 |

Reject a workbook with a different SHA-256. Keep zeros. Stop on missing or malformed counts. No exclusions, future normalization, published detrended rates, cross-panel joins, or updates after 24 h. Panel 2d has different sampling and lighting. The local cell labels do not link those data to this cohort. Freeze predictions and commit them before reading numerical outcomes for scoring.

## Models

Fit every trajectory separately by ordinary least squares to all five early counts, apart from persistence. Let t be elapsed hours, L = t/24, D = 1 − 2^(−t/24), and W = c sin(2πL) + d cos(2πL). All parameters except the fixed timescales are local to the arbor. Use continuous predicted counts, flooring at zero without rounding.

| ID | Rule | Mean function |
| --- | --- | --- |
| M0 | Persistence | Count at 24 h |
| M1 | Straight line | a + bL |
| M2 | Slowing change | a + bD |
| M3 | Straight line with daily timing | a + bL + W |
| M4 | Slowing change with daily timing | a + bD + W |

For M2 and M4 the rate magnitude halves in 24 h. This is an explicit modeling assumption, not a measured biological constant. A signed slope permits decline. The daily period is fixed by the experimental clock. The harmonic fits use four parameters on five observations, so overfitting is plausible. No frequency, cutoff or damping choice will be tuned after scoring. LD imaging alone cannot establish whether a daily effect is endogenous, driven by light, or correlated with maturation.

**Secondary check of transfer at 36 h.** For each possible larva assignment and each held-out fish, estimate a common daily component by averaging early M3 sine and cosine coefficients over the other 14 fish, weighting each fish equally. Both arbors of a shared fish stay together. Subtract that wave from the focal arbor's five early counts, fit its own intercept and linear slope, then restore the transferred wave at 36 h. Only early values are used, including for donors. Freeze these predictions too. Report descriptive ranges without treating folds as independent experiments.

## Scoring and decision

1. Score the mean absolute error (MAE) in puncta per arbor at 36 h. The primary contrast is M3 minus M1. Negative favors adding the daily term. Report all models at each horizon. Also show signed bias, RMSE, median absolute error and counts of arbors improved. The average across four horizons is descriptive, never 64 independent animals.
2. The sheet does not identify which two arbors share a larva. Evaluate all 120 possible pairs. For each pairing, average the two absolute errors within the shared larva, then average all 15 larvae equally. Report minimum and maximum MAE, paired error contrasts and sensitivity to how the pair is assigned. A pairing is an assumption, not another observation.
3. Within each assignment take 5,000 paired bootstrap draws of 15 whole larvae with replacement (seed 20261219, same index draws for every assignment). Report conditional 2.5th and 97.5th percentile bounds, plus their envelope across assignments. No refitting is needed for local forecasts because each prediction depends solely on its own early history. The envelope is a sensitivity summary, not a calibrated confidence interval over unknown identities. Possible shared batches and other dependencies remain unmeasured.
4. Flag the primary comparison for independent replication only if every assignment has a negative upper interval bound for M3 minus M1 and a negative M3 minus M0 mean error difference. All other contrasts are exploratory. No retroactive model substitution. These results cannot validate an LPLC2 replication, a combined four-mechanism model or human development.

## Running the frozen protocol

Use CPython 3.12.16 on CPU with the pinned packages. Push and verify this code first. Record the implementation revision as CODE_SHA. Work in this directory, in a fresh output folder.

```sh
python -m pip install -r requirements.txt
python -m unittest -v test_rules
python data.py run
python forecast.py run/early.csv run/forecast.json --code "$CODE_SHA"
```

For an offline run, supply the original downloaded workbook via `python data.py run --xlsx FILE`. The extraction step separates the future file without displaying it. The forecast program reads only the early counts. Commit and verify early.csv and forecast.json. Use their forecast commit as LOCK_COMMIT and the printed forecast SHA-256 as LOCK_HASH.

```sh
python score.py run --lock-commit "$LOCK_COMMIT" --lock-hash "$LOCK_HASH"
python verify.py run
```

Source measurements by Du et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). CHARITH separates the time blocks and retains sheet row numbers. Predictions, uncertainty calculations and interpretations are CHARITH analyses.
