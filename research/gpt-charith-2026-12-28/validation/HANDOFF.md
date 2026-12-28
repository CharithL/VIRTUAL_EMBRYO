# CHARITH · Five independent validation assignments

**GPT handoff · 28 December 2026** · [Decision context](README.md) · [Evidence CSV](reports/evidence.csv)

Give an agent the shared instructions plus one numbered assignment. Work in the order below if one agent handles all five. These are proposed evaluations. No results are implied.

## Shared instructions for the receiving agent

Determine whether the claimed prediction is supported by measurements available at the stated starting time. Use the linked paper, supplement, pinned implementation and actual data files. Record versions, licences, checksums, access failures, sample identifiers and every input seen by the model. Separate author claims, source-code observations, reproduced results and your interpretation.

Start with a feasibility audit. For a computational reproduction, freeze the split manifest, preprocessing, baseline, metrics and decision rule before inspecting test scores. Keep validation separate from the final test. When authorized to run, version the protocol first and save predictions before scoring. Do not overwrite the originals, publish private data, rent compute or design a replacement architecture as part of this handoff.

Return a short report, source links with figure or code locations, a data and split manifest, and a results table with task, target, horizon, independent unit, sample counts, metric, comparator, paired difference and uncertainty. Report each animal, specimen or independent culture where feasible. Cells, electrodes and repeated random seeds are not independent animals. If replication is insufficient, show descriptive differences and state the limit. Classify each claim as supported, contradicted, inconclusive or blocked. Name the observation that could change the verdict. Preserve negative results.

## 1. STORIES — Does the spatial advantage survive a strict time cutoff?

**Question.** If all later measurements are unavailable during fitting, does local geometry improve prediction of the next population’s RNA distribution beyond expression alone?

[Paper](https://doi.org/10.1038/s41592-025-02855-4) · [Code](https://github.com/cantinilab/stories) · [PRESCIENT](https://github.com/gifford-lab/prescient) · [Reported splits, row 1](reports/evidence.csv)

1. Reconstruct the published early and late splits from the methods and metadata. Start with mouse E15.5 E1S2 to E16.5 E1S1, zebrafish 18 hpf slice 11 to 24 hpf slice 4, and axolotl regeneration day 20 replicate 3 to day 30 replicate 2. Check which source-age slices were used for fitting. Record shared animals and batches.
2. Trace cell filtering, variable genes, scaling, PCA, Harmony, registration and spatial weight selection. Compare the published processing with a strict run fitting every learned transformation on training observations only. Freeze the reference before projecting test data for scoring. If a method needs the held-out tissue to align the input, flag that dependency.
3. Compare STORIES with spatial weight zero, PRESCIENT, and carrying the source distribution forward. Use the same feature space and evaluation samples. Report Wasserstein distance and paired differences separately at each late horizon. Score any matching that needs target coordinates separately from autonomous forecasting.
4. Support a spatial contribution only where the strict spatial run improves on its matched zero-weight version. Distinguish beating PRESCIENT from demonstrating spatial value. Return a preprocessing dependency table and identify any advantage that disappears under isolation.

## 2. Devo — How long can a prediction feed the next prediction?

**Question.** Starting with a measured embryonic population, how far can Devo advance using its own outputs before errors erase its advantage over simple forecasts?

[Paper](https://doi.org/10.64898/2026.12.13.773672) · [Core model](https://github.com/siyuh/Devo/tree/73c55218d143b5a271d628fce44335ef36e7827f) · [Evaluation repository](https://github.com/zhoujt1994/devo_paper/tree/790935fe247cf9d0a7b78b08cf7bcd685d022672) · [Zebrafish split](https://github.com/zhoujt1994/devo_paper/blob/main/methods/4b_04_zebrafish_later_stages.md)

1. Reconstruct checkpoint training exposure by organism, age, experimental condition and embryo. Distinguish an age withheld for one knockout from an age absent from every training condition. Identify which future times, cell counts, cell types and covariates are supplied. Do not assume that 18 generated steps mean 18 unseen stages.
2. Trace two consecutive steps in the actual sampler and model configuration. Log start_stage, start_stage_u, target age and the source of the expression tensor. Determine whether continuous source time should advance, whether it does and whether the active checkpoint consumes it. Report evidence before calling this a defect.
3. Compare fully recursive predictions with one-step predictions reset to observed inputs, persistence and a training-only age trend. Hold initial cells and target schedule fixed. Report distribution distance, cell-type proportion error and rare-lineage loss at every horizon. Flag any target-derived labels or population sizes.
4. Define tolerable error from independent replicate variation or a prespecified downstream use. If no defensible tolerance exists, report relative performance without declaring a safe horizon. Return the error curves, first sustained baseline crossover and a trace of any observed time mismatch.

## 3. CytoBridge — Can it recover a known interaction rule?

**Question.** Can the model distinguish changes caused by neighboring cells from changes driven by a cell’s own state or a shared environment, even when different rules produce similar tissue snapshots?

[Spatial paper](https://doi.org/10.64898/2026.11.04.764438) · [Spatial implementation](https://github.com/zhenyiizhang/cytobridge-spatial) · [Data and checkpoints](https://cytobridge-spatial.readthedocs.io/en/latest/data_checkpoints.html) · [S8](https://cytobridge-spatial.readthedocs.io/en/latest/tutorials/paper_figures/loto_benchmark.html) · [Earlier implementation](https://github.com/zhenyiizhang/CytoBridge-NeurIPS)

1. Separate the two implementations and identify the exact outputs that can be compared with known truth. Reconcile the S8 MOSTA ratio from the six paired comparisons and distinguish interpolation from extrapolation.
2. Use an independently specified synthetic system with known intrinsic drift, neighbor effects, population change and noise. Include no interaction, attraction or repulsion, and a shared spatial cue producing correlated motion without direct interaction. Hide true trajectories, interaction labels and generating parameters from fitting.
3. Fit to sparse snapshots. Compare full, interaction-disabled and shuffled-prior variants against linear optimal transport on the same observations. Test new initial arrangements and withheld changes to interaction strength. Check whether correct priors disclose the answer.
4. Score snapshot error separately from direction and magnitude of the interaction contribution, false positives under the null, and the predicted change after intervention. Evaluate edge recovery only if the model exposes comparable edges. If incompatible rules match the observations equally well, report non-identifiability. Return a ground-truth versus inferred-effects table, including failure cases.

## 4. RegVelo — Do predicted perturbation effects transfer to unseen targets?

**Question.** Can a model fitted to normal development anticipate which neural crest descendants become depleted after disruption of a previously untested regulator?

[Published study](https://doi.org/10.1016/j.cell.2026.04.022) · [RegVelo](https://github.com/theislab/regvelo) · [Reproduction notebooks](https://github.com/theislab/regvelo_reproducibility) · [Figshare datasets](https://figshare.com/projects/RegVelo_reproducibility_datasets/226860)

1. Map wild-type spliced and unspliced RNA, regulatory priors, known terminal fates and experimental outcomes to their sources. Determine which targets were chosen because the model predicted an effect. Identify independent embryos and matched controls.
2. Separate prediction from normal observations alone, prediction with external priors and prediction informed by other perturbations. Keep each held-out target and combinations containing it out of tuning. Evaluate single and multiple disruptions separately. Record target-selection bias even if outcomes were hidden.
3. Recover the published metric definition and verify the reported single-target mean Spearman correlation near 0.35 against the final paper. Compare CellOracle, dynamo, no change and a training-only frequency baseline on identical targets. Report direction, rank correlation, absolute depletion error where defined and uncertainty across independent units.
4. Return one row per target and fate with predicted and observed changes, matched controls and effect direction. Distinguish ranking susceptible fates from predicting effect sizes. If all outcomes were previously public, describe the analysis as retrospective. Independent prospective confirmation requires a separate record of predictions made before measurement.

## 5. KIF1A — Are molecular and functional measurements linked closely enough to forecast development?

**Question.** Do early molecular or transport measurements predict later neurite, synaptic and electrical outcomes beyond what genotype and culture age already explain?

[Study](https://doi.org/10.64898/2026.01.14.699478) · [Zenodo record 22150245](https://zenodo.org/records/22150245) · [Archive review](reports/Zenodo.md)

1. Inventory the actual workbooks, sheets, column definitions, units, days in vitro and missing values. Start with the qPCR, protein, live synaptic vesicle precursor transport, neurite, synapse and multielectrode array files. Verify recorded measurement dates independently of filenames.
2. Build an identifier map from donor and cell line through clone, differentiation batch, culture, well, field and cell. For every assay pair classify the strongest valid linkage as same cell, same culture, matched sister cultures, same condition only or unlinked. Identify destructive endpoints. Never create pairs from row order or shared genotype alone.
3. For each defensible link, define the prediction time and later outcome. Compare age and genotype alone with added molecular measurements, then added transport features. Hold out whole differentiations or independent lines. Keep related wells together. Compare changes in prediction error and report replicate counts, batch effects and uncertainty. Treat electrode readings as nested measurements.
4. If only group summaries are available, stop at condition-level effects and specify the missing identifiers or measurements. Do not claim individual prediction or causal mediation. Return an assay compatibility matrix, a time-ordered measurement table and the strongest defensible forecast or a precise explanation of why none is possible.
