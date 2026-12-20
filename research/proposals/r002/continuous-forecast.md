# CHARITH R002 · Can we forecast hour 96 from hours 48 and 72?

[Illustrated protocol (PDF)](CHARITH-R002-protocol.pdf) · Includes a worked example with hypothetical values.

**Design v1 · 19 December 2026 · Proposed retrospective study.** This document describes an experiment. It contains no benchmark results, executable workflow or request for an automated run. Keep the original question about molecular predictors of synapse number open.

**Order of work.** Push the protocol to GitHub first. Before any future run, push the implementation, input manifest, splits, scoring rules and environment. Verify the commit on GitHub and record its SHA with any results. Record subsequent changes as new versions. Keep the original predictions and scores.

## 1. The smallest prediction we can check

Can an early rate of anatomical change predict how much the axons of LPLC2 visual neurons overlap the dendrites of the giant fiber (GF), a fly escape neuron, one day later? Does a separate rate for each genotype help beyond a shared rate and simple baselines?

[Dombrovski et al., Nature, Fig. 3d–e](https://doi.org/10.1038/s41586-025-09037-4) report overlap volume in cubic micrometres (µm³) from one side of each sampled brain. Time is hours after puparium formation (h APF). The study compares wild type (WT) with flies lacking DIP-ε (null). The counts below are from the caption.

| Age | WT brains | Null brains | Permitted role in the forecast |
| --- | ---: | ---: | --- |
| 48 h | 11 | 11 | Starting means |
| 72 h | 10 | 9 | Update each mean and estimate the earlier rate |
| 96 h | 14 | 13 | Score once after recording predictions |

Treat these as cross-sectional samples. A plotted line estimates a group mean at each age. It cannot identify how any one neuron grew. Overlap, synapse counts and electrical activity are different quantities. A model predicting one earns credit only for that measurement.

**Data check before implementation.** Start from the [article and Fig. 3 source data](https://pmc.ncbi.nlm.nih.gov/articles/PMC12350164/). The publication links source data. The per-brain rows have yet to be audited. Record the source version, table, units, assay, group, h APF, independent animal or row identifier, side, batch where known and exclusions. Check the six sample counts and distinguish technical repeats from animals. Keep genuine zeros. Keep missing observations separate. Resolve discrepancies before scoring. If only aggregate values are available, label any illustration descriptive and skip animal-level intervals. Do not generate pseudo-animals from a plot.

## 2. How time advances between observations

The bacterial precedent is [Thornburg et al., Cell](https://doi.org/10.1016/j.cell.2026.02.009). Their 4D model carried molecular and spatial state forward through a roughly 100-minute cycle. For instance, metabolic resources influenced DNA replication and adding membrane material changed geometry, which affected subsequent events. The [detailed methods preprint, Fig. 1 and morphology section](https://doi.org/10.1101/2025.06.10.658899) describes spatial steps of 50 microseconds, selected reaction and metabolic updates every simulated second, and updates to chromosome positions and cell shape every four seconds. Some events are discrete. A geometric rule constrained division shape because the full constriction mechanism was unresolved.

For the fly pilot, carry forward one state per group, mean overlap volume V. Let A and B be the observed 48 h and 72 h means for that group. For a forecast at time t between 72 and 96 h, put u = (t − 72) / 24. Lock all four rules before scoring.

| Rule | Forecast | What the comparison tests |
| --- | --- | --- |
| M0 · Hold | B | Does movement help at all? |
| M1 · Straight line | max(0, B + u × (B − A)) | Does repeating the previous absolute change work? |
| M2 · Shared percentage | B × exp(r × (t − 72)) | Does one relative rate work for both groups? |
| M3 · Separate percentages | B × exp(r_g × (t − 72)) | Does the genotype-specific rate improve the forecast? |

For M3, r_g = ln(B/A) / 24 per hour for each group. For M2, r is the arithmetic mean of those two log rates, giving the groups equal weight. Both percentage rules require positive training means in both groups. If that condition fails, report the rate comparison unavailable and retain M0 and M1. Do not add a fitted offset. A negative rate allows shrinkage. Neither rate model can reverse direction during the forecast.

The differential equation is dV/dt = r_g V. Over a step of length Δt its exact update is V(t + Δt) = V(t) × exp(r_g × Δt). The result can be read at any hour. Hourly values do not increase sample size. Beyond 96 h the rule has no declared use. The difference between M2 and M3 tests whether allowing two rates helps. Genotype labels alone cannot demonstrate that a gene's measured expression predicts a synapse.

**Illustration only.** If A = 100 and B = 150 µm³, the percentage rule gives about 184 at 84 h and 225 at 96 h. The straight line gives 175 and 200. Holding gives 150 at both ages. These numbers are invented. A new measurement could reject any of the rules.

## 3. Locked forecast, uncertainty and revision

1. Separate the 96 h rows before fitting. Use no adult counts, 96 h expression, later summaries, graph digitizations or features derived from them. Record predictions by model and group before revealing numerical outcomes. The paper already reports the outcome pattern, so this is a retrospective check.
2. Score each model by the arithmetic mean of the two absolute errors against the 96 h group means, in µm³. Also show the two signed errors and the absolute error in the predicted WT minus null difference. Never count interpolated points as observations.
3. With independent rows, resample whole animals within genotype and stage 5,000 times using seed 20261219. Refit and rescore every model on the same resample. Respect linked batches as clusters if identified. If independent units are unresolved, limit interpretation to descriptive errors. Report percentile 95% intervals for paired differences in error and the number of invalid draws. Omit rate intervals if any draws are undefined. These intervals reflect sampled animals, leaving uncertainty across future ages and studies unresolved.
4. Define the primary improvement as the lower of M0 and M1 errors minus M3 error. Define the added value of separate rates as M2 error minus M3 error. Report each comparison as well. Advance M3 to independent replication only if both improvements have positive lower interval bounds and M3 beats the better overall simple baseline in each group. Otherwise keep the lower-error simple rule as the reference and report any mixed results. A single withheld age cannot establish general accuracy.
5. After scoring, any correction becomes a new version. Diagnose the direction of the miss, propose one changed rule, push it first, and reserve fresh observations. A corrected fit to 96 h cannot serve as a second independent forecast.

**Separate interpolation question.** After the primary analysis, hide 72 h and use 48 and 96 h only. Compare the arithmetic and geometric midpoints against the observed 72 h means, subject to positivity for the geometric mean. Report this as a reconstruction check. Using a later endpoint would invalidate the original forecast.

## 4. How to challenge the model and return to wiring

- **Check for a turning point.** [McFarland et al., reviewed preprint, Fig. 2G](https://elifesciences.org/reviewed-preprints/96223v1) measure colocalized membrane pixels more frequently. If animal-level measurements and age labels are verified, separately use 48, 60 and 72 h to predict 84 and 96 h without updating at 84 h. Compare last value, a straight line and a log-linear trend fitted by least squares using all three earlier means, anchored at 72 h for forecasts and constrained to nonnegative outputs. Require positive means for the log rule. Report absolute errors in pixels and whether the direction of change from 72 h was correct at each age. A reported peak followed by decline makes this an informative stress test. Keep pixels separate from µm³. Never use these later values to tune the primary analysis.
- **Investigate actual event dynamics.** [Özel et al.](https://doi.org/10.1016/j.devcel.2019.06.014) used live imaging and stochastic transitions in fly R7 photoreceptors. A [follow-up study, Fig. 6](https://doi.org/10.1038/s41467-020-14781-4) modeled how the dynamics of fine protrusions influence synapse formation. For LPLC2, a candidate next model would allow new contacts to form, stabilize or disappear. Separate formation and loss rates require measurements of transitions or other independent constraints. A net change in overlap cannot identify them. Do not transplant R7 rates.
- **Return to the original R002 question.** For LPLC2 output onto the GF, look for independently localized, early Dpr13 and DIP-ε measurements linked to comparable later synapse counts. [GSE291561](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE291561) lists 48, 72 and 96 h RNA samples. Cell identities and visual positions must be defined without the target connectivity. Verify timing relative to synapse onset. A gene average assigned by position adds no within-position evidence. Separate cohort-level predictions from same-neuron forecasts. Compare anatomy and position alone with exactly the same inputs plus molecular evidence. Hold out entire animals, including all their hemispheres. Never substitute overlap for a count.

**Literature extraction.** Store one reviewed claim per source and assay with age, units, cell identities, animal, measurement, direction and uncertainty. Use papers to suggest candidate changes. A qualitative claim about contact or recognition cannot set a numerical rate. Preserve conflicts and mark any source describing the reserved outcome. The day-56 human embryo remains a separate question that needs human validation.
