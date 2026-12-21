# R004B study protocol

[Overview](README.md) · [Models](MODEL.md) · [Acquisition sources](EVIDENCE.md)

**Decision status.** These are proposed settings for implementation. The eligible independent groups, attainable precision, practical margin and measurement error remain unknown. No confirmatory study is frozen.

| Question | Required evidence | What limits the conclusion |
| --- | --- | --- |
| Can the model forecast movement? | M7 improves on M3 in held-out groups and beats simple motion controls. | A win only against M0 may reflect a typical trajectory. |
| Does earlier motion add information? | The motion-history comparison, verified-name atlas and exchange diagnostic favour the full model. | Identity, stage or acquisition artifacts may explain the difference. |
| Is the fixed equation useful? | In the separate cycle panel it beats the lineage mean and is competitive with fitted lags. | A tie does not identify a unique constant or mechanism. |
| Does the improvement transfer? | The gain persists on entire unseen conditions or independent labs. | Predictions made after exposure do not establish a causal intervention effect. |

## One forecast per embryo

1. Start with a verified wild-type series. Use the first complete census with at least 50 nuclei whose immediately preceding complete census has fewer than 50. Require consecutive scheduled frames across the crossing. A jump from 49 to 52 means 52 predictions. A movie beginning above the threshold cannot supply this example. Do not move the cutoff forward to replace a difficult case.
2. Require coverage of the preceding 600 seconds. Keep irregular observations and explicit gaps. Use only the prefix to decide the count, pose, pace, tracks, ages, parent links and quality flags. Require documented acquisition cadence and an observed target exactly 300 s later on that clock. For measured timestamps use the native precision, with at most half a second for rounding. A documented regular sequence with verified continuity may use its scheduled timestamps. Four intervals at 75 s qualify. Three at 90 s do not. Never interpolate a label or choose a horizon by inspecting errors.
3. Convert each spatial axis to µm, accounting for anisotropic voxels. Subtract the cutoff centroid once. Keep axes and origin fixed through scoring. No rotation, scaling, alignment or recentering using later clouds. Use prefix-only estimates of microscope drift as a diagnostic. Keep the primary destination in the original physical frame. If only a common isotropic scale is missing, an exploratory analysis may divide distances by the cutoff root-mean-square radius. Unknown relative Z scale prevents a 3D claim.
4. Separate permitted history from future truth at ingestion. If links or labels rely on later human edits, reconstruct the prefix blindly or classify the analysis as retrospective. No oracle series can support a prospective claim. Visually verifiable birth and division events may be used as soon as observed.

## Target construction in the sealed scorer

Give each nucleus visible at the cutoff one vote. For a founder $i$ and its observed descendant leaves $D_i$ at the horizon, let $b_{ij}$ be the number of binary divisions between $i$ and $j$. The scoring point is

$$
y_i = \sum_{j \in D_i}2^{-b_{ij}}x_j(t_0+300\,\mathrm{s}).
$$

A single intact nucleus has weight 1. After one split the daughters get half each. If only one daughter divides again, the intact daughter retains half and the two granddaughters each get a quarter. This convention prevents a faster-dividing branch from acquiring more weight. It measures neither cell volume nor daughter orientation. Opposite daughter displacements can cancel.

| Observation at the horizon | Scoring action |
| --- | --- |
| Visible, including a visible arrested nucleus | Score its measured centre. |
| Complete division tree, including simultaneous splits | Score the weighted point. Keep one row per original founder. |
| Death or disappearance of a required branch | Distinguish verified death from unknown disappearance. The spatial endpoint is undefined. Record the competing event or missingness. |
| Missing target frame, uncertain split, identity swap or tracking loss | Record reason and lost weight. Never renormalize the remaining daughter or pick the nearest point. |
| Missing model output | Do not drop the case. Require every planned row at lock. Use only explicitly specified fallbacks, record each use and halt a comparison if a required forecast cannot be produced. |

Publish prediction coverage for **all** cutoff nuclei and score coverage for each embryo and group. Use one common, model-blind truth mask. Report results separately for intact and split cases as descriptive analyses. Report embryos with no scorable targets. For missing locations with a physically defined target, bound the paired loss difference by plus or minus the distance between the two locked predictions, by the triangle inequality. Repeat the aggregate comparison under both bounds. If the conclusion changes, restrict it to observed targets. Do not impute a location for death.

## Cohorts and possible claims

Build a crosswalk linking every file and derivative to its movie, embryo and acquisition session before assigning any folds. Take connected components across shared specimens, repeated imaging, slides, sessions, related mothers and known common acquisition batches. Keep each component intact. Resolve uncertain links or quarantine the affected material. Unknown session IDs cannot create independent groups.

- **Development.** The 105 previously examined controls are development only. Use five grouped folds if possible, otherwise leave one group out. All transformations and learned baselines are fitted inside the training portion, including inner tuning for stacked models. If dependency groups cannot be recovered, restrict work to descriptive feasibility.
- **Primary evaluation.** Before any target access designate a single previously unexposed wild-type cohort with verified timing, mounting, calibration and independence. Seek the Li tracks first. Require a matching development mounting condition for the primary comparison. Keep other mounts and laboratories separate and label transfer as such. If no eligible cohort exists, report development results only.
- **Transfer.** Hold out entire genes or gene families and whole environmental conditions, along with linked acquisition groups. A forecast made after seeing a perturbed embryo addresses response continuation. Prediction before exposure would additionally require independent pre-treatment descriptors, matched controls and a new protocol. A split by embryo within a known treatment cannot establish unseen-treatment performance.

## Estimation and decisions

For each model, average 3D Euclidean distance in µm across scored starting nuclei within an embryo, then across embryos within an independent acquisition group. Use the unweighted mean of group losses as the primary summary. Report the embryo-weighted mean as a sensitivity. In every contrast subtract the comparator loss from the candidate loss. **Negative favours the candidate.**

Use only one primary contrast, M7 minus M3. Form a paired 95% percentile interval from 10,000 bootstrap resamples of complete independent groups, preserving every within-group pair. Report the individual group differences, leave-one-group-out means, number of embryos and number of independent groups. With few groups the bootstrap may be unreliable. Plan the smallest defensible group count on development clusters by checking interval coverage and the chance of achieving a half-width below the chosen margin over plausible group heterogeneity. If the planned precision or group count cannot be supported, classify as exploratory. No exact sign-flip assumption is needed for this design. A sign-flip sensitivity would require independent, sign-symmetric differences under its null. Do not count nuclei, folds or seeds as replicates.

**Proposed useful margin.** Before confirmation, specify $\delta$ in µm as the larger of 10% of the out-of-fold development M3 error and the median distance between blind repeat annotations of the same scoring point. This is an engineering decision that requires review against measurement precision. Repeat annotations are a reproducibility reference, not an estimate of the minimum attainable error difference. If repeats are unavailable leave practical significance unresolved. Do not use a timing Brier threshold for space.

Apply the following rows in order to the interval $[L,U]$.

| Condition | Interpretation |
| --- | --- |
| $U<-\delta$ | Evidence of useful improvement over M3. |
| $L>\delta$ | Evidence of material harm. |
| $L\geq-\delta$ and $U\leq\delta$ | Practically equivalent at this margin. Also report direction if zero is excluded. |
| $U<0$ or $L>0$, otherwise | Direction established, practical magnitude unresolved. |
| All remaining cases | Inconclusive. A wide interval permits useful effects in either direction. |

All other comparisons are diagnostic and receive labelled descriptive intervals. A primary win is evidence against this fitted M3 alone. Look for lower group-mean error than M0, M1, M2, M3+, the known-name atlas when available, and the timing-only history ablation, together with lower own than exchanged error, before interpreting the result as evidence for added movement history. If the known-name control is missing or the identifier fails, leave the identity explanation open. Prefer a simpler predictor if it performs as well. A mechanistic claim requires separate intervention evidence.

## Does the forecast belong to this embryo?

Before opening outcomes, match cutoff nuclei by verified prefix identity, exact count, mount and nearest pace in another independent group, without replacement. Use deterministic minimum-cost matching with a maximum pace gap of 0.25 training standard deviations and discard unmatched rows from this diagnostic only. Require comparable frozen anatomical axes. Precompute and lock both forecast assignments.

For two matched embryos A and B, write the candidate prediction as the known-name atlas destination plus a correction in common anatomical coordinates. Keep each embryo's own atlas prediction. Exchange only the two corrections, transform them back, and compare own versus exchanged error on both embryos. Summarize the difference by matched pair and report match coverage. A consistently smaller own error supports specimen-specific information. Better identity inference, tracking artifacts or a laboratory effect can still explain a gain. If no pairs qualify the diagnostic is unavailable.

## Diagnostics before interpretation

- On development material, measure residual variation in position, displacement, direction and neighbourhoods after adjusting for identity, pace and stage. Compare it with repeat annotation error. Report daughter separation variability independently of the centre score.
- Blindly re-annotate a preselected 10% of development movies, rounded up and stratified by mount and session where feasible. Use an independent reader for the horizon. Inspect anisotropy, drift, rotations and near-division errors.
- Report mean pairwise-distance error between founder centres, 6-neighbour overlap and displacement-angle error above the development repeatability threshold. Compare a global translation estimate from past motion. Report sibling-pair averages as a sensitivity. A centre-only model has no predicted daughter separation.
- Compare a velocity computed from the third-last and second-last frames with a target displacement starting at the last frame. This removes the shared coordinate from the velocity estimate. Retain all other inputs and report valid coverage. Use the analogous [cycle control](VELOCITY.md) for M4.
- The primary output is a point. If distributions are added later, preregister an energy score and coverage versus size of prediction regions. Do not label seed spread as calibrated uncertainty.

## Future execution order

1. Resolve [metadata and access](EVIDENCE.md), exposure and calibration without inspecting reserved outcomes. Keep EPIC sealed. Freeze the manifest, exclusions, code, dependencies and planned checks on GitHub. Verify the remote commit and file hashes before any execution.
2. With separate execution authorization, check prefix isolation, rotation and row permutation consistency, timestamp handling, branch weights, missing targets and split disjointness. Changing or deleting future rows must leave features and forecasts unchanged. Run development-only comparisons. Freeze margin, sample plan, model settings and split before confirmation.
3. Produce predictions from prefixes only. Lock every model, fallback and swap assignment with configuration, source, split, code and prediction SHA-256 digests. If a licence restricts publication, keep the exact bytes in authorized storage and publish only permitted commitments. Push and independently read back the lock before the scorer opens outcomes.
4. Score once, retain failures and exclusions, report all arms, and verify the results commit. A code correction requires a new version and the same verification order. Outcomes already seen remain exposed.
