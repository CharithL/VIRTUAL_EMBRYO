# R003E extension • Li et al. Xenopus within-modality forecasts

## Freeze and scope

20 December 2026. Additional exploratory protocol after receiving the public deposit from the user, after the distinct mouse and axon pilots were scored. It does not change their primary comparisons. The original R003E access limitation is superseded by this file audit. [Li et al.](https://doi.org/10.1002/dneu.70007) • [Data 1–7, CC BY 4.0 per deposit](https://doi.org/10.6084/m9.figshare.30483140.v1). The article reports paired visits for 10 animals in Fig 1 and 9 in Fig 3. Aggregate patterns, RF match medians, labels and some excluded gradient strings in S4 were visible. No late individual values were used for design.

The manual file review found no common animal key between the morphological and RF panels. First validate this using Prism's internal CSV row labels and stage metadata. Compare case-folded names in grouped source tables, remove padding and trailing exclusion stars. Never infer a link from position, descriptors, cohort size or the identity of the authors. Audit Data 6 for named keys. Exclude XY views from the join because they reuse soma labels or append stage suffixes. Stop if a cross-modality key is found and investigate provenance before any new design. Never assign anonymous SNR rows to neurons. Excel confirms the unordered paired values in Figure 1 A17:B26 and Figure 3e A3:B11 within rounding tolerance. Prism supplies the identifiers. These are two representations of the same study.

## Measurements

- Data2_cell + tectum volume.prism, table C2ECD4C6 (Fig 1e). Dendrite total branch length in µm, one labeled tectal cell per named tadpole. Early features additionally use D650077E branch tip count and E11C4B4B dendrite spanning volume in µm³ (cube root). Stage 45 → 48. This is a different endpoint from R003D retinal axons.
- Data4_neuropil RF.prism, C4368AD0 (Fig 3e). The overlap of normalized 50 × 50 histograms of receptive-field phases in labeled dendritic and surrounding neuropil recordings is a dimensionless match in [0,1]. Higher values mean more similar RF distributions. It is a functional summary derived from visually evoked GCaMP6s maps, not an anatomical area, synapse number or activity rate. Prism labels stages 45 and 48. Use early 45/46 → late 48 per article because the early stage varies. No precise ages, sex, litter or batch keys available.
- In each Prism archive, data/sheets/*/sheet.json references data/tables/<UUID>/data.csv and data/sets/*.json. Columns are row title, early and late. All file hashes and table locators go in the lock. Named records only. Do not interpret summary or empty lines as animals. Require exact expected counts (10 and 9), finite complete measurements and no duplicate paired trajectories. At least eight animals per pilot leaves ≥7 training units for at most three slopes plus intercept. No imputation. Any discrepancy halts execution.

## Prespecified exploratory analysis

Two separate leave-one-animal-out predictions. Both have one transition per animal. F0 copies the early endpoint. F1 reduces to the training mean because visit is constant. No estimable age effect, no fabricated intermediate visits. F2_length uses early branch length. F2_geometry adds early tips and cube root of spanning volume. F3_match uses the early functional match. F4 has the same effective information as F2 with constant age. F5, F6 and the reverse cross-modality comparisons are ineligible. Never pool either test with mouse results or claim that morphology predicts activity from these files.

Fit subsequent levels by ridge with training-only mean centering and population scaling, unit scale for constant columns, unpenalized intercept and penalty 1 on summed squared-error scale. No tuning. Clip length at zero and RF fraction to [0,1]. Equal animal weights. Report MAE, RMSE, signed prediction minus observation bias and 100 × (1 − candidate MAE / reference MAE) when reference is nonzero. Two exploratory questions govern interpretation.

1. Does early geometry add to length for future length? F2_geometry minus F2_length.
2. Does early RF match add to the common visit for future RF match? F3_match minus F1.

Use paired differences in absolute error resampled by animal with replacement 10,000 times, PCG64 seed 30306. Nominal percentile 95% and Bonferroni 97.5% intervals within these two tests. Upper adjusted bound below zero supports a predictive gain, lower above zero counts against, otherwise inconclusive. Others descriptive. Conditional intervals omit refitting uncertainty and the very small samples limit coverage. The endpoints cannot resolve the cross-modal question.

## Run order

Use the parent requirements.txt and CPython 3.12.16. After byte verification of code and this protocol on GitHub, run in this directory with an empty lock and results destination.

~~~sh
python -m unittest -v
python li.py predict "$CODE_SHA" --folder "$DEPOSIT"
~~~

DEPOSIT contains the six original Prism files, Data1_plot data.xlsx and Data Appendix.docx. Commit and verify the complete lock on GitHub before setting DIGEST to the verified SHA-256 of lock/manifest.json. Only then run the scorer. The replay command checks forecasts and estimates from the released derived data without the deposit.

~~~sh
python li.py score "$DIGEST" --folder "$DEPOSIT"
python li.py replay "$DIGEST"
~~~

All code amendments require verified commits before execution. Release newly generated predictions, derived measurements and plots with attribution to Vanessa J. Li, David Foubert, Anne Schohl and Edward S. Ruthazer. No original uploaded archives are redistributed.
