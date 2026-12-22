# CHARITH R005B v2 | Which touching neuron becomes a partner?

**Lock this plan before scoring.** Read the [data audit](DATA.md) and [independent run guide](README.md). Each age is a different *C. elegans* specimen. This study uses measured anatomy and known identities after hatching. No embryo model checkpoint is required.

## Primary question

For a sending neuron at 27 hours, does detailed anatomy improve forecasts beyond measured contact history, neuron types **and the wiring already observed**? The amendment adds an early-network baseline to both sides, minimum ranking gains, paired uncertainty analysis and shared-edge counts. The [original plan](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/a15ac07bab69f05cf18eea56eba6f16d6ec4e91e/experiments/r005b_wiring/PROTOCOL.md) remains visible. Its comparison gets a separate verdict from the same run. Only the v2 contrast on N2U determines the new primary result. The designers used R005A results to choose the amendment. D7 and D8 are training animals. No new outcome files are needed to set these rules.

### Cohort and supervision

1. At each origin use only the prefix through that age. D1–D6 correspond to 0, 5, 8, 16, 23 and 27 hours. Require both endpoints in the R005A roster, with usable positive-length 3D skeletons and contact matrix rows throughout the prefix. A usable skeleton must have valid segment endpoints and nonzero total traced distance. Flag open ends in the audit. They may reflect the imaging boundary and remain eligible.
2. Enumerate all ordered nonself pairs. Exclude A → B if any prefix specimen reports that direction, including the origin. Retain only pairs in positive physical contact at the origin. B → A is separate. The new R, I and D blocks may use chemical reports through the origin only, before filtering down to eligible candidate pairs. All other fits retain the v1 feature definitions. No future edges, trained identity codes, full-life connection lists or adult degrees enter the predictors.
3. Use the D6 cohort for the main experiment. Train on presence of a directed chemical site in D7 and D8 separately, one equally weighted row per traceable pair per animal. Their skeletons are used only for positive-length trace availability. In a multi-partner synapse count each partner once per record. Both adults are development data because they were already evaluated in R005A.
4. Assign every pair to one of five folds by the integer SHA-256 digest of `R005A|class1|class2` modulo five, with its two class names sorted. Apply the same map to every stage and donor. For each D6 pair, its model excludes its entire fold from both donors. Directions, homologues and repeated observations of the same class pair stay together. Other pairs can share neurons. Roster IDs and class membership support matching and splitting. No learned ID coefficients are used.
5. Freeze one out-of-fold probability per eligible direction per model. After sealing and exact replay, open the external tables. N2U is the **only primary adult**. JSH is the **L4 transfer check** on the same predictions. Assess each separately. Do not condition N2U on what happens in JSH. The later animals have no role in defining the forecast set or calibrating probabilities. Missing names are unknown at that endpoint. No adult contact map or label from another reconstruction can fill a missing record.

## Features

For every age, normalize contact area by the median positive off-diagonal area among the prefix's common neurons at that age and apply log(1 + ratio). Traces, proximity and physical contact are separate measurements. The four broad neuron categories are sensory, interneuron, motor and modulatory.

| Block | Definition |
|---|---|
| C | Normalized current and birth contact, maximum before origin and fraction of earlier observations touching. |
| T | Source and target category indicators plus all 16 ordered category combinations. |
| R | For A → B, two flags for B → A. One indicates any report in the prefix. The other indicates a report at the origin. |
| I | For A → B, three flags for the mirrored direction A′ → B′. Record whether the mirror is evaluable, ever reported and reported at the origin. For an unavailable mirror all three flags are zero. A measured but absent mirror has flags 1, 0, 0. |
| D | Count distinct incoming and outgoing partners for both endpoints after excluding each other. Repeat for the union of early observations and the origin alone. Transform all eight counts with log(1 + count). Repeated sites and stages do not increase the distinct-partner count. |
| H | Trapezoidal time averages of binary contact and transformed area across the observed ages, fraction of consecutive changes in contact status, first positive observation time divided by origin time. These describe persistence across snapshots. Continuous duration is unobserved. |
| L | Each neuron's log current cable length. |
| G | Each neuron's change in log length per hour since D1 and over the last interval. Both growth and apparent shortening are allowed. |
| B | Each neuron's log(1 + branch points) now and its change per hour since D1. Count parent nodes with at least two children. |
| Q | For each source segment midpoint, find distance d to the nearest target segment midpoint in the same image. Average 1/(1 + d/r) with segment length weights. Repeat in reverse. Fix r at 5% of the median radial distance of neuron cable centres from their mean at the origin. This measures proximity at the available tracing resolution. |
| P | Secondary position control. At birth and origin, use distance between cable centres and each centre's radius from the population mean, divided by the age-specific median radius. Each cable centre is its segment-length-weighted mean midpoint. |

Only common, traceable neurons enter R, I and D. Use exact same-class L/R counterparts in the roster, available throughout the prefix. Both endpoints must have counterparts. Exclude self-mirrors and mirrors equal to the reverse direction from I. No dorsal/ventral swaps or assumed mirrors for unpaired cells. This rule describes a geometric correspondence and makes no assumption of functional symmetry. The audit reports the number of evaluable mirrors and earlier reverse and mirror records. A recorded zero still means no annotation. Early wiring is unevenly observed.

### Main fits

Use deterministic logistic regression with an unpenalized intercept, mean binary log loss and 0.001 times half the squared slope norm. Use training-fold means and population standard deviations, replacing near-zero scales below 1e-10 with one. Start at training log odds and zero slopes. Use the fixed R005A L-BFGS-B implementation. Fitting uses no randomization, model selection or hyperparameter search. Only resampling uses a seed. Stop on invalid data, failed optimization, empty test fold or one-class training.

| Model | Inputs and role |
|---|---|
| prevalence, contact, type | Fold training prevalence, C alone, T alone |
| network | CTRID, the v2 reference |
| combined | CTRIDHLGBQ, the v2 candidate |
| reference, expanded | CT and CTHLGBQ, the original v1 comparison |
| contact_length, reference_length, network_length | CL, CTL and CTRIDL. These test whether current size alone explains a gain at different baseline strengths. |
| reverse, mirror, degree | Add R, I or D separately to CT |
| combined_no_* | Drop one of L, G, H, B, Q, R, I or D from combined. Compare with combined on identical eligible rows. |
| no_type, no_contact | Remove T or both C and H. All candidates still touch at launch. |
| no_length, no_growth | Remove L or G separately. Remaining features can still correlate with size. |
| no_branch, no_proximity, no_persistence | Remove B, Q or H separately |
| with_position | Add P to the expanded model |

### Forecast horizon and probability errors

Keep the original horizon and expression experiments as secondary comparisons. Neither can substitute for the v2 primary result.

Compare two additional forecasts on the identical D6 candidates. Train `short` with the expanded feature definitions at D4, using only D1–D4 features and D5 and D6 as separate outcomes (7 and 11 hours later). Exclude the held class fold as above. Apply the resulting model to D6. For `short_shifted` add the difference between the training-fold log odds of D6 → D7/D8 and the training-fold log odds of D4 → D5/D6 to each short prediction's logit. Clip short probabilities to [1e-12, 1 − 1e-12] before this transform. The expanded model directly learns the D6 to adult task (23 hours to the Witvliet adults). JSH and N2U have no role in these corrections. Differences may also reflect stage, changing candidate sets and acquisition differences. This is a calibration comparison, not a pure causal test of elapsed time.

### Optional expression experiment

Fix the decision before adult fitting and external scoring. Use only the L1 reference and the four prespecified gene symbols in [panel.R](panel.R). Require unique, complete, finite, nonnegative values for each gene across the release types with some nonzero signal per gene. Map exact cell name first and exact class name second. Skip unmapped endpoints. Require at least 50 mapped D6 neurons, 500 mapped pairs and 20 mapped pairs per fold. Record exclusions. Do not select genes after scoring.

Refit all three variants on exactly the same mapped training and evaluation subset. `matched` repeats expanded, `with_expression` adds source and target log(1 + TPM) for syg-1, syg-2, nrx-1 and nlg-1, and `with_products` adds four cross-neuron products of those logged values, pairing syg-1 with syg-2 and nrx-1 with nlg-1 in both orientations. Test whether the products add information beyond the marginal expression values. Report an unavailable or ineligible panel explicitly. No comparison to the unmatched cohort establishes a molecular contribution.

## Decision fixed before external scoring

For N2U at one or more reported chemical sites, compute **combined minus network**. Apply these gates to unrounded values on the common scored rows. A pass requires every row below.

| Metric | Required difference | Additional condition |
|---|---:|---|
| Overall average precision (AP) | ≥ +0.010 | Lower 95% resampling bound above zero |
| Mean within-sender AP | ≥ +0.010 | Lower 95% resampling bound above zero |
| Brier score | ≤ 0 | Report the interval even if it crosses zero |
| Log loss | ≤ 0 | Report the interval even if it crosses zero |

One absolute percentage point in **each** ranking metric is a preselected practical requirement. It prevents a tiny ranking gain from deciding the study. It is a design choice, without a validated biological effect size. Probability metrics guard against deterioration. A small negative change with an interval spanning zero is insufficient evidence of improved probability estimates. Missing point scores or inadequate resampling for any of the four metrics make the primary comparison inconclusive. Other failures are reported as criterion unmet.

Use the same v2 rule descriptively for JSH. For each animal also report the original v1 decision for **expanded minus reference** with strictly positive ranking differences and both probability errors non-increasing, without a magnitude or interval gate. Output all four decisions in `decisions.csv`. Only the N2U v2 row has `primary=1`. Keep the reported thresholds even if the v1 and v2 conclusions differ.

AP sums precision times recall gained at each distinct descending threshold. Ties enter together. For sender AP, score each source's eligible partners and average equally across senders with both positive and negative examples. Report the count. Pool held predictions before scoring. Brier is mean squared probability error. Log loss uses natural logs and clipping at 1e-12. Report mean predicted minus observed rate and occupied calibration bins of width 0.1. Repeat ranking metrics at two or more reported sites as positives, treating zero and one as negative. Do not recalibrate or select models on either external animal.

## Uncertainty and class sensitivity

Use the [fixed implementation](robustness.py) for each animal separately on the primary one-site panel. Estimate paired changes for combined minus network, expanded minus reference and network minus reference. Include overall AP, sender AP, Brier and log loss. Preserve frozen predictions. Do not refit.

1. Group eligible endpoints by neuron class from the shared roster, including homologues together. Let K denote the number of represented classes. Draw K classes with replacement and equal probabilities in each of 2,000 replicates. Use NumPy PCG64 with seed 5002, classes sorted lexically, and the same multiplicities for all models and both endpoints within the animal.
2. For distinct endpoint classes i and j with multiplicities m_i and m_j, give the direction weight m_i × m_j. For a within-class direction use m_i once. Dropping a class removes all incident directions, both incoming and outgoing. Compute weighted AP using cumulative weights at tied thresholds. For sender AP, first recalculate each sender's weighted ranking, skip senders missing either label and average with each remaining sender weighted by its class multiplicity.
3. Take the 2.5th and 97.5th percentiles of paired differences using linear interpolation. Exclude undefined draws per metric. Require at least 1,900 valid draws per metric. Record counts. The unweighted calculation must agree with the regular scoring path to within 1e-10. Also remove each class once in turn and report the range and sign reversal count across valid deletions.
4. These are conditional sensitivity intervals over the observed classes. They do not cover fitting uncertainty, missing tissue, unobserved animals or repeat sampling of the worm population. They are descriptive, without a formal significance or multiplicity claim. One adult and one larva cannot determine animal-level uncertainty.

## Repeated and variable wiring

Use only D6 candidate directions traceable in both members of each comparison. For D7 with D8 and, separately, JSH with N2U, count both, first only, second only and neither. Report unavailable directions and intersection divided by union (Jaccard), blank if the union is empty. Repeat at one and two sites. D7/D8 overlap describes training labels only. No model uses a shared-edge label as an input or a training outcome.

Using only the frozen external forecasts, report AP for ranking edges observed in both JSH and N2U against all other eligible pairs, and against directions seen exactly once. Where either label class is absent, return blank. These are secondary ranking diagnostics. Differences can reflect developmental age, animal variation, incomplete tissues and annotation. Even agreement cannot establish continuous conservation in one animal.

## Operator record

Use the [Opus instructions](OPUS.md). A declaration of prior access and manifest generation time are covered by the seal. Record it in an independent timestamped task log. The scoring receipt preserves the operator-supplied log time and local times of first external read attempt in the completed scoring call and completion. Disclose any earlier attempts separately. Local timestamps cannot establish historical blindness on their own. If either external outcome has already been inspected by the operator, stop the blind run. If these endpoints have already been scored in a different project run, flag that history to the requester. Any post-scoring redesign requires different data for a new independent claim.
