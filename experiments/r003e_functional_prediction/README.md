# R003E | Can activity help predict structure, and vice versa?

Frozen design dated 2026-12-20. This exploratory transfer uses developing **mouse** visual cortex. It cannot validate Xenopus or predict human development. Article-level summaries of stability, turnover and response subgroups are public. Source inspection before protocol freeze was limited to documentation, labels, schemas and linkage. No individual outcome comparisons guided design. See [sources.csv](sources.csv) for file locations and the eligibility rationale.

## Why the alternative cohort

The Li et al. study follows Xenopus through two stages, but the public examples did not establish an animal-level join. The Figshare workbook was inaccessible here. Before a new protocol, obtain a key linking both visits of the same tadpole and reconstructed neuron, early and late dendrite length in µm, matching evoked response or receptive-field measurements, stage, time, clutch, batch and exclusions. Require early features computed without future registration or selection. Use animal holdouts for the two-visit design. Never infer correspondence from row order. Do not pool species.

Mouse data permit exact mouse and neuron joins across two separate sheets. The article reports 14 neurons imaged over three visits and an interstimulus analysis restricted to cells imaged on D1 and D10. Both sexes were studied. The latter sample is selected for follow-up, so forecasts describe observable survivors only. The S11 response-maintenance flag and any grouping by later responsiveness are excluded. The ISI rate is ongoing calcium activity between stimuli, not isolated spontaneous firing. No early response amplitude, connectivity or receptive-field measure was verified for this analysis. Tuning half-width may depend on retained responsiveness and is excluded. Spine density summarizes sampled dendritic segments. It does not measure total arbor size, synapse count or fate.

## Analysis fixed before evaluation

- Strip quote marks and padding from the two first-column identifiers. Require unique mouse-neuron keys per sheet. Reject duplicate complete modality trajectories pending review. Audit the union of IDs, missing fields and eligibility. Keep each D1→D5 or D5→D10 transition with both quantities at both visits. No interpolation, zero filling or outcome-dependent thresholds. The later transition is a new one-visit forecast using observed D5. It is never presented as a D1 forecast.
- Use at least six mice overall. This feasibility floor leaves five training animals for up to three penalized slopes plus intercept. It is not a power calculation. Below six, stop. No formal decisions by window. Retain each eligible transition with equal weight within its mouse and give mice equal total weight in fitting and evaluation. Hold out all rows of one mouse together. Never use held-out targets in training. Typical sampling is every 4–5 days. Start-session indicator D1 vs D5 proxies age and is inseparable from repeated imaging and experience. No exact individual postnatal ages, acquisition batches, cages or litter IDs verified. Unknown clustering could narrow intervals spuriously.
- Predict the next absolute level of each quantity. F0 copies that quantity. F1 uses session alone. F2 uses early density alone. F3 uses early calcium rate alone. F4 combines density and session. F3_age combines calcium rate and session. F5 includes all three. F6 lacks a linked molecular measure. R003D treatments cannot be transferred. Only F0 is persistence. Others are separate weighted least squares fits with an unpenalized intercept, fold-only weighted centering and population scaling, unit scale for constants and fixed unit ridge penalty on each slope (weighted sum of squares, weights sum to training mice). Floor predicted levels at zero. No tuning.
- Estimate mean absolute error (MAE), root of mean squared error (RMSE), bias (prediction minus observation), and percentage gains 100 × (baseline − model) / baseline where baseline is positive. Aggregate squared error before the root. Pool the two windows for primary analysis, and also tabulate each window separately.
- Two predeclared primary MAE contrasts are F5 minus F4 for future density and F5 minus F3_age for future calcium rate. For paired uncertainty resample mice with replacement, carrying all their fixed test losses together, 10,000 times with NumPy seed 30305. Report percentile 95% intervals for MAE differences. Use Bonferroni two-sided 97.5% intervals within these two primary tests. Upper below zero supports an incremental association, lower above zero counts against it, otherwise inconclusive. F5 versus F0 and F1, session ablations and all other comparisons are descriptive. Cross-pilot interpretations are exploratory. Small samples and overlapping training sets limit coverage. Intervals condition on predictions and omit retraining uncertainty.
- Preserve unsuccessful contrasts. Avoid causal inference. Shared imaging quality, age, cell selection and segmentation can drive both measurements. Neither a lower point estimate nor an ISI effect establishes functional maturation or mechanism.

## Replication and gates

Use a clean checkout of the verified code commit without generated lock or results folders. Install requirements.txt with Python 3. The script fetches the source workbook from PMC if missing. Set R003E_CACHE to a directory containing the original workbook named mouse.xlsx to run offline. Source and script SHA-256 digests are recorded in the lock. The original workbook is excluded.

1. Push code and protocol. Verify the remote commit SHA and contents, including any fixes, before running even software tests.
2. In this directory run the commands below after assigning the verified full SHA to CODE_SHA.

```sh
python -m unittest -v
python E.py predict "$CODE_SHA"
```

3. Publish lock/ and compare the remote files byte for byte. Set MANIFEST_SHA256 to the SHA-256 digest of remote lock/manifest.json. Never use a local digest alone as evidence of publication. F0 columns represent observed starting states for each visit. No scored outcomes are provided in the lock.
4. Only after that verification run the following command. The scorer checks hashes, reads the predictions without refitting and emits results/metrics.csv, contrasts.csv, neurons.csv and two trajectory plots.

```sh
python E.py score "$MANIFEST_SHA256"
```

5. Publish results and the replication instructions. Preserve the full SHA sequence.
