# CHARITH v0.3 · What can earlier measurements predict?

This version tests whether additional biological measurements improve forecasts. The support for matching measurements differs across four sources. We keep the four clocks and outcomes separate. The data do not support training a single digital twin of a particular human brain organoid across all four modalities.

[Read the results and see the comparisons](RESULTS.md)

## Reproduce

Run from this directory in the existing repository with Python 3.10 or newer. The parent code supplies pinned downloads and the electrode processing used in v0.2.

```sh
python3 -m pip install -r ../v02/requirements.txt
python3 run_v03.py --fetch --inputs-only
python3 -m unittest -v
python3 run_v03.py
python3 followup.py
```

Without --fetch, all six checksum-verified source files must be in the parent inputs directory. Use --out scratch/repeat to avoid overwriting published files. To regenerate the comparison chart, install matplotlib 3.8 or later and run `python3 plot_v03.py` after both analyses. Do not treat the synthetic windows as independent biological replicates.

## Protocol specified before scoring

### 1. Developmental ages in one study

[Fair et al., Stem Cell Reports (2020)](https://doi.org/10.1016/j.stemcr.2020.08.017) report area, cellular composition, gene expression and multielectrode activity during human cerebral organoid development. [stages.csv](stages.csv) contains approximate graph readings from the text representations of panels 1B, 2D and 6C, and cell fractions from panel 3B. These are retrospective, rounded, study-level estimates. They have not been checked against original numerical tables. Use them to probe the design, never as precise raw measurements. The recording summaries have four organoids per age, the single-cell comparison has two organoids in total and the PCR measurements came from pooled material. The source does not establish cross-modal pairing by individual. NTRK2 expression is an RNA measurement, separate from inherited genetic variation.

* Use spike rates at days 34 and 64 as initial history. Fit only to earlier electrical labels for each prediction at days 99, 120 and 161 in order. Compare the last observation, a straight line in age and ridge regression of log spike rate against log age. Add log projected area, log NTRK2 expression or both. All ridge fits use a fixed 0.10 penalty on slopes and a free intercept. Use the latest available measurement strictly before each target, without future interpolation. Refit after each new electrical measurement.
* Distinguish an **updated estimate** using intervening non-electrical measurements from a **forecast at the last recording** that holds those measurements fixed. The latter uses the same fitted model. Measure mean absolute error (MAE) over the three ages. An advantage requires lower error than both age regressions. Results supporting an updated estimate do not imply that it could have been made at the earlier recording.
* A separate scenario multiplies the updated estimate by the ratio of the latest excitatory plus inhibitory percentage to the first observed sum, only once both measurements exist. The two cell measurements allow one late change and **cannot support fitting a cellular effect**. This scenario is a fixed sensitivity check. Never fill an early cell fraction from a later measurement.
* Draw 1,000 repeat readings with independent uniform perturbations of plus or minus 15% to approximate graph values, holding figure labels fixed. Report the frequency of beating both age models. The range is a chosen stress test, with no statistical confidence interpretation. The study endpoints were known during design. There are too few ages to separate correlated features reliably.

### 2. Anatomy and clone background

Use the [64 tracked human organoids](https://doi.org/10.1038/s41597-024-03330-z) and [previous preprocessing](../v02/four_future.py). Average paired imaging areas before converting to radius. Day 12 uses only the post-embedding image, with one available lab for organoid 50. One line represents each background, so line ID can encode donor or technical effects. No causal gene effect is identifiable from these labels.

* Input radii on days 2, 5, 8, 10, 12 and 16. Predict changes from day 16 at days 19, 22, 25 and 30. Keep each organoid and both imaging views in one fold. For known lines use four shuffled, clone-stratified folds. For new lines hold out each entire clone. Use a shared median change, within-line median change, ridge on early radii and ridge adding one-hot clone ID. Standardize from training rows only. Use ridge penalty 10. No outcome tuning.
* Report MAE in µm over the 256 organoid-age pairs in each split. On unseen clones no within-line reference exists, so use the shared median and omit the ID model. Adding clone ID must outperform its radii-only version and the within-line median before claiming added value in known backgrounds.

### 3. Spatial information and calcium fluorescence

Use the [Osaki et al. organoid example](https://github.com/TatsuyaOsaki/network-analysis-organoid-imaging/tree/67ec054d6a0552e28a74e9c3323590a91b5515ec/Matlab/example_data/CO_calcium_activity/suite2p) and [study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13260836/). Check that the 25 raw fluorescence traces in both files are identical and in the same order. The 120 frames span 24 seconds at 5 Hz. These are regions of interest (ROIs), not 25 verified neurons. We condition on masks extracted from the complete movie. A truly prospective study would segment each mask from training frames only. We exclude the example's [dlx_index](https://github.com/TatsuyaOsaki/network-analysis-organoid-imaging/blob/67ec054d6a0552e28a74e9c3323590a91b5515ec/Matlab/%2Bfunction/dlx_indexing.m) because its preprocessing uses full-trace spike counts.

* Normalize each ROI by its first 10 frames. Predict the following five-frame mean using the last two seconds. Fit on targets ending at frame 74, leave a five-frame gap and score eight successive one-second windows starting at frame 80. Predictors may use newly observed history. The model stays fixed.
* Compare persistence, own recent measurements, other-region mean added, and a spatial model adding the four closest neighbors' recent and previous means, mean neighbor distance and log mask pixel count. Use train-standardized ridge with penalty 10. Compare with 199 fixed random shuffles of ROI positions and sizes. Report MAE in percentage points of baseline fluorescence. To favor spatial information require lower error than all simpler models and fewer than 10 of the shuffles matching or beating the spatial error. The shuffles are a diagnostic, with no population-level inference from one movie. Calcium is an indirect activity signal.

### 4. Temporal patterns in actual multielectrode recordings

Use the [12-week connected preparation](https://github.com/utokyoIkeuchilab/loop-connectoid-activity-MEA-analysis/tree/993820c1d1ac821dd70edea00171ff5bed5aa0a8) of [Duenki and Ikeuchi](https://doi.org/10.1038/s42003-026-09589-9) that was also used in v0.2. Retain the first 600 s. For each 16-channel quadrant learn only from seconds 0–300 and score seconds 300–600. Recording and quadrant dependencies prevent treating these as distinct subjects. These windows have been seen in earlier project analyses.

* At 50 ms resolution use total counts of 0, 1, 2–4, 5–19 and 20 or more. Fit a Markov transition matrix with one pseudo-observation from the training distribution per row. Forecast each next bin using only the preceding observed state. Compare the mean squared probability error (Brier score) for any event and for at least 20 events with constant training frequencies. A gain requires improvement for both outcomes on average across quadrants.
* Separately simulate 12 five-minute draws per quadrant without feeding in any test observation. Compare independent channel Poisson draws, resampled simultaneous 16-channel vectors, and a Markov chain sampling from the training vectors of each state. Resampling preserves within-bin dependence. Report 10-second activity profiles, including median and upper-decile event rate and the fraction of active bins. These are statistical observation models, not an explanation of spike generation by developing tissue. No raw participant files are published.

The project has no dataset here combining repeated measurements of all four modalities from the same individual. In particular [this other forebrain study](https://doi.org/10.1038/s42003-026-11439-7) describes staining and RNA measurements in separate organoids made with the same protocol. A common protocol or age is insufficient for joining records.

## Exploratory checks after the first scores

Run `python3 followup.py` after the primary analysis. The following checks were designed after seeing the primary results and use the same test data. Their scores cannot be taken as independent replication.

1. Recalculate the age plus NTRK2 estimate after withholding every gene measurement later than the preceding electrical observation. Compare both variants with log age using the same 1,000 perturbations.
2. Restrict the electrical high-state prediction to bins whose preceding state was below 20 events, excluding persistence within the high state. Compare the five-state probabilities with the training frequency conditional on the preceding state being below 20. Count each transition across this threshold, with no claim that it is a verified biological burst.
3. The 50 ms model missed long quiet windows. Learn a separate three-state chain on one-second counts (0–49, 50–499, 500 or more), using the same training duration and smoothing. For each generated second draw 20 individual 50 ms channel vectors from training seconds in that state. Start at the last training state. Compare medians and the 90th percentile of 10-second event rates to the primary scores, with no further parameter adjustment. This is an empirical resampling model.
