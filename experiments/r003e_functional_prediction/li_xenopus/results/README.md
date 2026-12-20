# Li et al. • No shared key between the anatomical and functional files

The user supplied the workbook, six Prism files and data appendix after the original R003E protocol was frozen. This supersedes the earlier access note. **The files permit two within-modality forecasts, but the intended Xenopus cross-modal comparison has insufficient data.** No ID in the grouped morphology tables matched any named functional table. Different labels do not rule out specimen reuse under aliases. No crosswalk was supplied. We did not join on row number or combine animal counts.

## File audit

| Source | Finding and use |
|---|---|
| Data Appendix.docx and Data1_plot data.xlsx | Appendix maps panels. Figure 1 A17:B26 and Figure 3e A3:B11 agree with the paired Prism measurements within the frozen tolerance, without relying on order. They supply no cross-panel specimen key. |
| Data 2 and 3 | Ten paired morphology IDs. For example, Amaterasu, Anzu and Bergamot. Extract early tip count, spanning volume and paired total dendrite length from Data 2. Data 3 measures soma position. |
| Data 4 | Nine paired RF IDs including Karna, Moksha and Xiaolongbao. Use the fractional histogram match in Fig 3e for a separate functional forecast. The two distributions share neuropil voxels. This metric is not a measure of connectivity. |
| Data 5 | Six cell body RF animal summaries drawn from the functional names. No match to the morphology keys. |
| Data 6 | The amplitude, noise and signal-to-noise tables have no usable animal row labels. Thousands of values cannot be converted into thousands of animal trajectories. |
| Data 7 | Ten named gradient entries per grouped table with repeated slices. Nine names also appear in Data 4. None matches Data 2. Some gradient fits were flagged in Excel. No gradients used. |

See the [complete table inventory](../lock/inventory.csv) and [source hashes](../lock/manifest.json). Named row counts apply to alphabetically named rows in grouped tables. The XY views are excluded from the key search. Early and late are paired by the actual row title within the approved Prism table. The existence of a colored anatomical mask in Fig 3 does not supply a measurement of early dendritic geometry for those nine tadpoles.

## Additional exploratory forecasts

| Outcome | Animals | Model | MAE | RMSE | Bias |
|---|---:|---|---:|---:|---:|
| Dendrite length, µm | 10 | F0 hold | 558.73 | 790.12 | −550.31 |
| | | F1 training mean | 580.07 | 796.48 | 0.00 |
| | | F2 length | 504.42 | 640.83 | −37.79 |
| | | F2 length + geometry | 629.20 | 752.68 | −8.42 |
| RF match, fraction | 9 | F0 hold | 0.07815 | 0.11070 | −0.04264 |
| | | F1 training mean | 0.06348 | 0.07963 | 0.00000 |
| | | F3 early match | 0.06391 | 0.08251 | +0.00364 |

**Geometry benefit unsupported in this particular pilot.** Adding tip count and cube-root spanning volume raised MAE by 124.79 µm or 24.74% against the length-only regression. The paired 97.5% interval was +63.66 to +183.83 µm. In the ten-animal sample the richer model had larger absolute errors for nine animals. This conclusion concerns the frozen predictor and conditioning set. It does not imply that geometry is biologically irrelevant.

**Early RF match inconclusive.** MAE was 0.000429 higher than the training mean, or 0.68% worse. The 97.5% interval was −0.00723 to +0.00843. A comparison to persistence alone would have suggested 18.22% lower error. Stage is constant within each forecast and cannot provide an individual age effect. Intervals use 10,000 paired animal draws of held-out errors, conditional on fitted predictions. They can be optimistic with such small samples and overlapping training folds. The two additional tests were frozen separately and are exploratory.

[Length trajectories](length_um.png) · [RF match trajectories](RF_match.png) · [Metrics](metrics.csv) · [Contrasts](paired.csv) · [Observations](observations.csv) · [Protocol](../README.md)

## What would change eligibility

A documented alias key or a new paired set with same-animal early and late morphology and functional records could support the intended test. For a neuron-level claim, require the labeled neuron or ROI identity across both visits, its early-only segmentation method and the animal grouping for cross-validation. Never impute that link.

**Unsent request to Li and Ruthazer**

Could you confirm whether the tadpoles in the Data 2 and 3 morphological analyses overlap those in the Data 4 and 5 functional analyses? If so, could you share a deidentified animal and neuron crosswalk with stages, batches and exclusions? If the cohorts differ, are paired dendritic reconstructions and receptive-field measurements available for the same labeled cells at both visits? We would use these for held-out forecasting and respect your data-use terms.

Derived from Vanessa J. Li, David Foubert, Anne Schohl and Edward S. Ruthazer, [article](https://doi.org/10.1002/dneu.70007) and [Figshare v1](https://doi.org/10.6084/m9.figshare.30483140.v1), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We normalized identifiers, selected fields, transformed volume and generated predictions and new plots. Original files remain with the depositor.
