# R003D | Does treatment or arbor geometry add predictive value?

Frozen design • 20 December 2026 • exploratory retrospective validation

## Estimand and information boundary

Forecast day-four total traced cable length in µm for a held-out Xenopus retinal axon given days 1–3. Use the 37 named contralateral daily series in the [R003C inventory](../r003c_xenopus/lock/source.json) unchanged. The day-four measurements and historical scores are known. This tests a different prediction task on reused animals. A code and prediction lock prevents undocumented changes, but cannot create a new cohort.

Follow the [R003C daily rules](../r003c_xenopus/PROTOCOL.md) including the three flagged series, spelling repairs and exclusion of unmatched Jacob. Discard fast recordings. Selection was for one labeled axon per tadpole per Methods. Use named axon as animal proxy. Dates, animal linkage across studies, clutches and tanks lack an independent registry. Sex unavailable here. Check the source byte hash, 148 distinct file hashes, unique IDs and early trajectories, frame structure and every tree. Stop on a discrepancy or missing file. Never replace observations, impute or remove outliers. Require the exact reference cohort, ≥5 start dates and ≥12 training series in each fold (pragmatic floor to exceed the largest learned feature count, no power assurance).

All times are nominal. At t = 0, 24, 48 hours obtain total length as the sum of 3D parent-child distances, terminal tips, forks with ≥2 children, branches between roots/forks and forks/tips, forks per 100 µm, cable-weighted spatial radius of gyration in µm and convex hull volume of XYZ nodes in µm³ (zero for lower-dimensional sets). The branch definition counts each path once. The radius integrates squared distance along edges about the cable centroid. Hull measures enclosing space, not tissue volume. Preserve zero-length edges. Coordinates are already converted. Require one connected root per tree as established previously. Day four at t = 72 h supplies only the target.

## Split and fixed models

Leave each entire day-one imaging date out in turn. This is the best available batch proxy. No verified experimental batch ID exists in the locked archive. Keep a held-out axon's repeated measurements together. For learned forecasts use other dates' day-four labels and only this date's early features. No clock-forward claim across calendar years. Log every fold. Refit leaving a whole year out as a separate transport stress test. Report held categories absent in training. Cross-year prediction cannot establish transfer for unseen knockdown groups. The date itself is never a predictor.

* M0 holds day three. M1 fits an intercept and signed slope against t/24. M2 replaces t/24 with 1 − 2^(−t/24). Fit separately by ordinary least squares per axon. Require agreement to 1e−8 µm with R003C's locked length forecasts.
* LB is the learned treatment-blind comparator. Use day-three length and the two successive daily length changes (µm per nominal day).
* M3 adds indicators for Control, TrkB-MO and p75-MO. These are experimental assignments. No concentration or molecular activity was measured per axon.
* M4 adds day-three tip count, fork density, radius of gyration and cube root of hull volume to LB. Raw branch and fork counts are recorded. Avoid redundant topological predictors.
* M5 adds both feature blocks to LB. LB_year and M3_year add the same 2018 indicator to their respective designs as a confounding check.

Each learned model predicts the change from day three to four. Standardize columns by training mean and population SD, omit columns constant to 1e−12 and fit a ridge regression with unpenalized intercept minimizing training MSE + 0.5 times the squared norm of slopes. This fixed penalty shrinks small-sample coefficients without a tuning stage. Use retained indicator columns as coded even for unseen levels. Add the predicted change to day three. Floor all forecasts at zero, never round. There is no hyperparameter search, feature selection, weighting by future performance or external calibration.

## Evaluation rules

Compute MAE (primary), RMSE and bias (prediction minus observation) in µm per axon, pooled with equal axon weights and separately by group, year and date. Positive improvement is 100 × (1 − MAE/model comparator MAE), with MAE in the numerator belonging to the candidate. Omit percentages against a zero denominator. Repeat summaries excluding flagged test records without refitting. Retain absolute predictions for each axon.

The five planned contrasts are M3−LB (treatment), M4−LB (geometry), M5−LB (combination), M5−M4 and M5−M3 (conditional additions). Negative paired absolute-error differences favor the first model. Report percentile intervals over 20,000 paired draws of five whole dates with replacement, weighting by total resampled axons, PCG64 seed 20261220. Give nominal 95% and Bonferroni 99% intervals within this five-contrast family. For each claim require an upper 99% endpoint below zero and a negative difference after omitting each date from evaluation. A lower endpoint above zero with consistently positive omissions indicates unsupported benefit. All others are inconclusive. Other intervals, resampling axons, baseline comparisons, two-sided exact date sign flips, date omissions, year adjustment, subgroups and year transport are descriptive. Omission diagnostics keep predictions fixed.

Resampling paired errors conditions on fitted forecasts. Overlapping training sets, unknown clustering, small samples and five proxy dates limit interval calibration. Even unanimous nonzero signs give two-sided sign-flip probability ≥0.0625 under date sign exchangeability. No population confirmation, causal identification or automatic promotion is permitted. Treat separate experiments as distinct exploratory families and do not combine p-values.

## Audit order

Verify code and protocol on GitHub before tests. Verify predictions, fold membership, early inputs, source hashes and lock there before scoring. Code fixes require another verified push before execution. Keep training outcomes internal until the score release. The scorer authenticates the manifest digest from remote readback, programs and prediction records before extracting labels. A separate operator step verifies GitHub commits. Retain null and adverse results.
