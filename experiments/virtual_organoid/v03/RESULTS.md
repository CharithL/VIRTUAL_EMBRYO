# CHARITH v0.3 | Predicting human brain organoid development

**Keep age as the reference for predicting later electrical activity.** Adding tissue area and NTRK2 gene expression more than doubled the mean error when predictions used only information available at the preceding electrical recording. Early size and cell line helped predict growth within familiar lines. Recent electrical activity helped predict the next 50 milliseconds. Neither finding demonstrates how growth produces functional maturation over weeks.

This is a retrospective test of candidate models for CHARITH. We could not link individual organoids across all four kinds of measurement in the sources we checked. The first comparison uses approximate published study averages from different samples. The other three use separate human organoid datasets. We kept the studies separate and used culture days throughout.

[Primary protocol and code before scoring](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/0706e22224a806fdb82370bef405970bea5969c5) · [Follow-up checks designed after the primary results](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/1438a5b5236713b061361bc2fafe4d39b588ef6e) · [Sources and reproduction instructions](README.md)

![Model errors for electrical development, growth and calcium, followed by simulated and recorded event rates](results/comparison.png)

## 1. Could earlier measurements predict later firing?

We used days 34 and 64 as the initial electrical history, then predicted days 99, 120 and 161 in sequence. The models gained access to each electrical observation only after making that prediction. The target was the approximate study average reported by [Fair et al.](https://doi.org/10.1016/j.stemcr.2020.08.017). The electrical rates, areas and gene expression values in [stages.csv](stages.csv) are rounded estimates from text representations of published figures. We could not verify them against original numeric tables. The decimals below describe model comparisons on those inputs, with limited biological precision.

| Information used | Mean absolute error in spikes/s |
|---|---:|
| Repeat last electrical value | 83.3 |
| Straight line in age | 47.1 |
| **Age alone, log scale** | **31.5** |
| Age + area + NTRK2 available at the preceding electrical recording | 69.4 |
| Age + NTRK2 available at the preceding recording, exploratory | 56.4 |
| Age + updated area | 65.5 |
| Age + updated NTRK2 | 28.0 |
| Age + updated area + updated NTRK2 | 52.3 |
| Same updated combination with a fixed cell fraction adjustment | 46.0 |

**Why the timing matters.** Only the final prediction changed when we withheld newer RNA measurements from the age plus NTRK2 model. From day 120 it predicted 241 spikes/s for day 161. With the day-150 RNA measurement it predicted 374. The approximate recorded value was 350. Age alone predicted 279. The RNA update reduced the final error enough to offset worse estimates on both earlier dates. It offers a hypothesis about measuring current maturation, with little support here for a long-range forecast.

Only two ages had cell fractions. The fixed adjustment changed the day-161 estimate by about 7%. We could not learn an independent cellular effect. NTRK2 measures expression of one gene. It does not establish an inherited genetic effect or a causal mechanism.

Across 1,000 runs perturbing each approximate figure reading by up to 15%, the updated combined model beat both age models 6.6% of the time. The version restricted to information available at the prior recording never did. Updated NTRK2 plus age beat log age alone in 58.5% of runs, falling to 0.2% with earlier RNA. These are sensitivity checks under an assumed error range. Three test ages cannot support a reliable estimate of generalization.

[Per-age estimates](results/stage_predictions.csv) · [RNA timing check](results/gene_check.csv) · [Primary scores](results/summary.json) · [Exploratory scores](results/exploratory.json)

## 2. Did early growth predict later size?

We followed [64 human organoids from four cell lines](https://doi.org/10.1038/s41597-024-03330-z). We used six radii through day 16 to predict radius on days 19, 22, 25 and 30. We held out whole organoids or whole lines in separate analyses. The 256 organoid-age pairs in each evaluation include repeated measurements.

| Growth predictor | Known line, new organoid MAE in µm | Entirely unseen line MAE in µm |
|---|---:|---:|
| Typical change across training lines | 59.63 | **70.29** |
| Typical change within the line | 34.45 | Unavailable |
| Early radii | 42.17 | 99.71 |
| Early radii and line identity | **33.51** | Unavailable |

With a familiar line, adding its identity improved the early-radius model. The advantage over simply using the line's median growth was less than 1 µm. For an unfamiliar line, the pooled median change performed better than the early-radius regression. The identity label can also encode donor and laboratory differences.

[Growth predictions](results/growth_predictions.csv)

## 3. Did neighboring regions predict calcium activity?

In [one 24-second movie](https://pmc.ncbi.nlm.nih.gov/articles/PMC13260836/), we predicted eight successive one-second windows for each of 25 regions. The mean absolute error was 0.204 percentage points of baseline fluorescence for repeating the last second, **0.199 for each region's own history**, 0.241 after adding population activity and 0.247 after adding spatial features. Of 199 shuffled spatial assignments, 98 matched or beat the true layout.

We found no evidence of predictive benefit from location in this example. The regions share one movie and their masks use the full movie. The experiment cannot rule out spatial effects in other preparations.

[Calcium prediction errors](results/calcium_errors.csv)

## 4. Can a model reproduce quiet and active periods?

We fit the first five minutes of [one connected preparation](https://doi.org/10.1038/s42003-026-09589-9) and evaluated the following five. The four electrode groups share one preparation. They are dependent. The earlier v0.2 analysis had also used this recording.

**Predicting the next 50 ms from the observed preceding interval.** The table shows the mean squared error of predicted probabilities, also called the Brier score. Lower is better.

| Event | Constant frequency | Model using previous state | Relative error reduction |
|---|---:|---:|---:|
| Any activity | 0.24592 | 0.20350 | 17.2% |
| At least 20 events | 0.08820 | 0.01215 | 86.2% |
| Crossing into at least 20 events from below, exploratory | 0.00726 | 0.00667 | 8.0% |

The advantage was much smaller when the preceding interval was below the threshold. This check included 158 crossings in 21,652 eligible intervals. Much of the predictability reflected continued high activity. A crossing is a statistical threshold, with no independent biological burst annotation.

**Generating five minutes without further observations.** Each model generated 12 runs per electrode group. We compared ten-second windows with the recording. Here the aim is agreement with both recorded columns.

| Source | Median events/s | 90th percentile events/s |
|---|---:|---:|
| **Recorded** | **13.45** | **853.28** |
| Independent Poisson channels | 238.50 | 328.50 |
| Independent draws of recorded channel vectors | 227.70 | 352.32 |
| 50 ms transition model | 141.95 | 583.30 |
| One-second transition model, exploratory | 34.65 | 712.26 |

The slower model came closer to both values, but its typical activity was still 2.6 times the recorded median. Median channel correlation was also too high (0.152 versus 0.007). These models resample training observations. They do not explain how a developing circuit generates activity.

[Electrode errors](results/electrode_scores.csv) · [Threshold crossings](results/onsets.csv) · [Transition models](results/transition_models.json) · [Primary windows](results/simulated_windows.csv) · [Slower model windows](results/slow_windows.csv)

## Decision for CHARITH

Keep these models as benchmarks alongside v0.2. For a new line, compare growth against pooled median change. For electrical simulation, measure both the duration of quiet periods and the onset of high activity on an independent recording. Do not infer a gene-driven change in connectivity from these comparisons.

The highest priority for a joint model is a dataset with persistent organoid identifiers, repeated imaging and electrical recordings, and molecular measurements with explicit sample relationships and times. Keep destructive measurements from sibling organoids labeled separately. Hold out entire donors and compare against age and prior activity using a fixed forecast date. That would test whether anatomy and molecular state add predictive information for the same developing organoid.

**Reproduction.** All ten software tests passed. Repeating both analyses with the same inputs and seeds reproduced all eleven CSV and JSON outputs byte for byte. The follow-up checks reuse the same data. Independent biological replication remains open.
