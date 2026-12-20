# R003E | Mixed information did not reliably improve either forecast

**Update after the original freeze.** The user supplied all seven Li data files and the appendix. The [Xenopus follow-up](../li_xenopus/results/README.md) supersedes the initial access issue. File identifiers do not establish cross-modal linkage. Two separate forecasts were scored. See also the [other Xenopus leads](EXTRA_SOURCES.md).

**Both primary tests were inconclusive.** In the [mouse visual cortex dataset from Tsimring et al.](https://doi.org/10.1038/s41467-025-60825-y), adding the other biological measurement increased average absolute error in both directions. The intervals still allow a small benefit. The intended [Li et al. Xenopus](https://doi.org/10.1002/dneu.70007) comparison and a model including molecular information (F6) have **insufficient data** here.

| Next visit | Model without the added feature | MAE before → after adding it | Change in MAE with adjusted interval | Mice with lower MAE |
|---|---|---|---|---|
| Spines/µm | F4 density and session | 0.131034 → 0.137054 with calcium | +0.006020 [−0.000693, +0.022860] | 3/8 |
| Somatic interstimulus calcium rate, Hz | F3_age calcium and session | 0.007459 → 0.007846 with density | +0.000387 [−0.000330, +0.001297] | 4/8 |

Intervals use 10,000 paired mouse resamples of fixed held-out losses. Bonferroni correction gives 97.5% intervals for the two primary contrasts. MAE rose by 4.59% and 5.19% respectively. RMSE also rose by 7.05% and 2.43%.

## What drives the comparison

- Against persistence, F5 reduced MAE by 22.76% for density and 29.54% for calcium. Session alone reduced it by 30.02% and 29.44%. Much of the apparent benefit over copying the last value is obtainable without combining modalities.
- Adding calcium to F4 lowered density MAE 2.17% from D1 to D5 but raised it 12.46% from D5 to D10. Adding density to F3_age raised calcium MAE 1.47% and 12.69% in those windows. These are descriptive sensitivities. The second forecast starts from observed D5.
- F3 with calcium alone had the lowest pooled MAE for both outcomes. It was one of several model comparisons. A confirmatory test in new mice would be needed before preferring it.
- The [calcium trajectories](ISI_Hz.png) show a marked D5 peak in BM029-Cell12 that neither plotted model anticipated. The [density trajectories](spines_per_um.png) show large individual shifts despite forecasts near the center of the distribution. All eligible neurons were retained.

## Coverage and interpretation

The [eligibility log](../lock/eligibility.csv) lists 34 morphological neuron keys across 15 mice. All 14 functional keys matched both quantities at all three visits. The remaining 20 neurons had no matched functional record in that panel. The analysis included **8 mice, 14 neurons and 28 transitions**. Each mouse contributed 1–4 neurons and one held-out fold. No exact duplicate joint trajectory was found. The workbook limits inference to neurons available for follow-up. Visit approximates age during the visual critical period. It also tracks exposure to the imaging protocol. Exact ages, litter and batch keys were unavailable. Eight mice provide limited precision and bootstrap intervals omit training variability. These comparisons cannot establish causal effects on circuit maturation.

See [metrics](metrics.csv), [paired comparisons](contrasts.csv), [per-neuron forecasts and observations](neurons.csv), [source locators](../sources.csv) and [protocol](../README.md). Source data come from the [author workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC12217950.1/41467_2025_60825_MOESM4_ESM.xlsx), Fig S3A-C and Fig S11B-D, columns A–D, with units from Supplementary Figs 3a and 11b. The figures here were drawn from numerical measurements. The original article and figures are [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/).

The [code and protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/41beffe69b521f1216388f09f51f5f3849a8669f) preceded all four passing tests. The [forecast lock](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/65579274d273a14405560196a8768c1c2cd77fd3) was verified before scoring with manifest SHA-256 `782c7eb4a930b747303b447aa341f5a9d30f105d69d1eb14823938d53de4d8fa`.
