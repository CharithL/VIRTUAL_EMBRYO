# CHARITH R005B | Which touching neuron becomes a partner?

**Lock this plan before scoring.** Read the [data audit](DATA.md) and [independent run guide](README.md). Each age is a different *C. elegans* specimen. This study uses measured anatomy and known identities after hatching. No embryo model checkpoint is required.

## Primary question

For a sending neuron at 27 hours, can earlier anatomy help rank its future chemical partners beyond measured contact history and broad neuron types? In R005A neuron type was promising, probability estimates were low, and a coarse position feature hurt ranking. R005B makes the type-aware baseline harder to beat, separates growth from current length and checks partner choice within individual senders. This is a new eligibility time and a new reference. Do not directly compare absolute scores against the earlier experiment.

### Cohort and supervision

1. At each origin use only the prefix through that age. D1–D6 correspond to 0, 5, 8, 16, 23 and 27 hours. Require both endpoints in the R005A roster, with usable positive-length 3D skeletons and contact matrix rows throughout the prefix. A usable skeleton must have valid segment endpoints and nonzero total traced distance. Flag open ends in the audit. They may reflect the imaging boundary and remain eligible.
2. Enumerate all ordered nonself pairs. Exclude A → B if any prefix specimen reports that direction, including the origin. Retain only pairs in positive physical contact at the origin. B → A is separate. Do not supply synaptic degree, neuron identifiers, reverse edges or any later measurement as predictors.
3. Use the D6 cohort for the main experiment. Train on presence of a directed chemical site in D7 and D8 separately, one equally weighted row per traceable pair per animal. Their skeletons are used only for positive-length trace availability. In a multi-partner synapse count each partner once per record. Both adults are development data because they were already evaluated in R005A.
4. Assign every pair to one of five folds by the integer SHA-256 digest of `R005A|class1|class2` modulo five, with its two class names sorted. Apply the same map to every stage and donor. For each D6 pair, its model excludes its entire fold from both donors. Directions, homologues and repeated observations of the same class pair stay together. Other pairs can share neurons. Roster IDs and class membership support matching and splitting. No learned ID coefficients are used.
5. Freeze one out-of-fold probability per eligible direction per model. After sealing and exact replay, open the external tables. N2U is the **only primary adult**. JSH is the **L4 transfer check** on the same predictions. Assess each separately. Do not condition N2U on what happens in JSH. The later animals have no role in defining the forecast set or calibrating probabilities. Missing names are unknown at that endpoint. No adult contact map or label from another reconstruction can fill a missing record.

## Features

For every age, normalize contact area by the median positive off-diagonal area among the prefix's common neurons at that age and apply log(1 + ratio). Traces, proximity and physical contact are separate measurements. The four broad neuron categories are sensory, interneuron, motor and modulatory.

| Block | Definition |
|---|---|
| C | Normalized current and birth contact, maximum before origin and fraction of earlier observations touching. |
| T | Source and target category indicators plus all 16 ordered category combinations. |
| H | Trapezoidal time averages of binary contact and transformed area across the observed ages, fraction of consecutive changes in contact status, first positive observation time divided by origin time. These describe persistence across snapshots. Continuous duration is unobserved. |
| L | Each neuron's log current cable length. |
| G | Each neuron's change in log length per hour since D1 and over the last interval. Both growth and apparent shortening are allowed. |
| B | Each neuron's log(1 + branch points) now and its change per hour since D1. Count parent nodes with at least two children. |
| Q | For each source segment midpoint, find distance d to the nearest target segment midpoint in the same image. Average 1/(1 + d/r) with segment length weights. Repeat in reverse. Fix r at 5% of the median radial distance of neuron cable centres from their mean at the origin. This measures proximity at the available tracing resolution. |
| P | Secondary position control. At birth and origin, use distance between cable centres and each centre's radius from the population mean, divided by the age-specific median radius. Each cable centre is its segment-length-weighted mean midpoint. |

### Main fits

Use deterministic logistic regression with an unpenalized intercept, mean binary log loss and 0.001 times half the squared slope norm. Use training-fold means and population standard deviations, replacing near-zero scales below 1e-10 with one. Start at training log odds and zero slopes. Use the fixed R005A L-BFGS-B implementation. No random seeds, model selection or hyperparameter search. Stop on invalid data, failed optimization, empty test fold or one-class training.

| Model | Inputs and role |
|---|---|
| prevalence, contact, type | Fold training prevalence, C alone, T alone |
| reference | CT, the primary comparison baseline |
| expanded | CTHLGBQ, the primary candidate |
| no_type, no_contact | Remove T or both C and H. All candidates still touch at launch. |
| no_length, no_growth | Remove L or G separately. Remaining features can still correlate with size. |
| no_branch, no_proximity, no_persistence | Remove B, Q or H separately |
| with_position | Add P to the expanded model |

### Forecast horizon and probability errors

Compare two additional forecasts on the identical D6 candidates. Train `short` with the expanded feature definitions at D4, using only D1–D4 features and D5 and D6 as separate outcomes (7 and 11 hours later). Exclude the held class fold as above. Apply the resulting model to D6. For `short_shifted` add the difference between the training-fold log odds of D6 → D7/D8 and the training-fold log odds of D4 → D5/D6 to each short prediction's logit. Clip short probabilities to [1e-12, 1 − 1e-12] before this transform. The expanded model directly learns the D6 to adult task (23 hours to the Witvliet adults). JSH and N2U have no role in these corrections. Differences may also reflect stage, changing candidate sets and acquisition differences. This is a calibration comparison, not a pure causal test of elapsed time.

### Optional expression experiment

Fix the decision before adult fitting and external scoring. Use only the L1 reference and the four prespecified gene symbols in [panel.R](panel.R). Require unique, complete, finite, nonnegative values for each gene across the release types with some nonzero signal per gene. Map exact cell name first and exact class name second. Skip unmapped endpoints. Require at least 50 mapped D6 neurons, 500 mapped pairs and 20 mapped pairs per fold. Record exclusions. Do not select genes after scoring.

Refit all three variants on exactly the same mapped training and evaluation subset. `matched` repeats expanded, `with_expression` adds source and target log(1 + TPM) for syg-1, syg-2, nrx-1 and nlg-1, and `with_products` adds four cross-neuron products of those logged values, pairing syg-1 with syg-2 and nrx-1 with nlg-1 in both orientations. Test whether the products add information beyond the marginal expression values. Report an unavailable or ineligible panel explicitly. No comparison to the unmatched cohort establishes a molecular contribution.

## Decision and reporting

A **pass** requires all four unrounded differences for expanded minus reference on N2U at one or more reported chemical sites.

| Quantity | Requirement |
|---|---|
| Overall average precision (AP) | Greater than zero |
| Mean within-sender AP | Greater than zero |
| Brier score | At most zero |
| Log loss | At most zero |

AP sums precision times recall gained at each distinct descending score threshold. Ties enter together. For sender AP, first score each source's eligible partners separately, then average equally across sources with at least one positive and one negative. Report the number of qualifying senders. Folds are pooled after each pair receives its held-out score. Brier is mean squared probability error. Log loss uses natural logs and clipping at 1e-12. Report mean predicted minus observed rate and occupied calibration bins of width 0.1. When either label class or any eligible sender comparison is missing, mark the primary result inconclusive. A partial win is criterion unmet. Always report the component differences.

Apply the same descriptive rule separately to JSH without changing the N2U verdict. Neither a JSH win nor an omission or expression result can rescue a failed primary decision. Repeat ranking metrics with two or more sites as positives, treating zero and one as negative. No recalibration on these outcomes. Examine all prespecified omissions and horizon contrasts, including worse results. The strict rule is a study decision, not a significance test. One adult, one L4 and many correlated directions do not support population precision or claims about timing, causal growth, functional connectivity or individual development. Further redesign after unsealing requires fresh specimens for any new independent test.
