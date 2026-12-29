# CHARITH | Four additional literature searches

28 December 2026 • 28 additional articles • 24 bioRxiv full texts and four journal-only assessments in this search. The separate CSV lists the version reviewed and linked journal records. Each article appears once. Experimental constraints and statistical associations are included alongside computational models.

## What changes for the first milestone

The strongest early-embryo evidence comes from altering lineage composition after a model has been fitted. The strongest direct human evidence here concerns tissue geometry and signaling in culture. Neither validates an embryo-wide human trajectory through day 56. The hierarchy below gives priority to experimental independence and proximity to the biological question. Numbers across different outcomes are not comparable.

## Ten additions worth reading first

1. **[Lineage-size feedback (Saiz)](https://www.biorxiv.org/content/10.1101/2019.12.27.889006v2)** — Can population imbalance redirect remaining progenitors? Fig 6 recovery weakened with age as uncommitted cells disappeared. No predictive error verified. No blind embryo split verified. Marker-based fate calls.

2. **[Human neural-fold vertex model](https://www.biorxiv.org/content/10.1101/2021.07.24.453659v2)** — Can geometry change anatomy at similar apical contractility? Fig 4 and S13, one central hinge at 150 µm versus two lateral hinges above 150 µm in this system. Empirical tissue dimensions informed modeling. No universal human threshold.

3. **[Nodal capture and transport](https://www.biorxiv.org/content/10.1101/2019.12.30.891101v1)** — Is receptor replenishment needed to maintain a stable gradient? Fig 5, outward traveling band observed instead of a monotonic gradient. No error verified. Signaling readout used for mutant identification at some stages. No frozen specimen split.

4. **[BMP and WNT fate decision model](https://www.biorxiv.org/content/10.1101/2022.11.11.516212v1)** — Does the order of molecular signals affect lineage choice? 4 h initial BMP and 44 h WNT pathway activation yielded stronger BRA and greater SOX2 reduction. Marker response was measured. No blind accuracy estimate.

5. **[Wnt signal recording and sorting](https://www.biorxiv.org/content/10.1101/2023.06.02.543474v1)** — Does fate-related signaling precede sorting into position? 90–96 h window informative for later axial position. No classification accuracy verified. Lineage population tracking, not exact future coordinates. Later expression defines outcomes.

6. **[Integrated BMP signaling](https://www.biorxiv.org/content/10.1101/2023.04.10.536068v1)** — Does integrated exposure contain as much information as the full trace? Fig 3, raw integral about 83%. Denoised 97% uses final fate markers. Threshold optimized from labels. Fate-based smoothing makes 97% unsuitable for prospective comparison.

7. **[Growth-cone persistence, bias and noise](https://doi.org/10.7554/eLife.12248)** — Can a molecular gradient explain directional bias independently of speed? Predicted rate of turning falls within 20–40 min, with population saturation. Selected initial headings and measured motion statistics. Cannot identify the next individual turn.

8. **[Anomalous diffusion and branching](https://www.biorxiv.org/content/10.64898/2026.06.05.729577v1)** — Is short-term tip motion sufficient for later arbor shape? Four-parameter model improved morphology but missed two-phase Class I growth. Motion statistics from observed development. No unseen individual branch survival test.

9. **[Motor-cortex spine stabilization](https://www.biorxiv.org/content/10.1101/2021.01.27.428554v1)** — Does structural persistence relate to retained motor skill? Fig 4N day 8 association r=0.89 and 0.75. Group difference persisted at day 38. No independent animal forecast. Correlations are for training performance, not day 38.

10. **[Persistent vs volatile adaptation](https://www.biorxiv.org/content/10.1101/2022.08.18.504373v1)** — Can persistence after a short pause predict next-day retention? Persistent r=0.71 vs overall r=0.14. Volatile component constrained slope zero. Nonnegative regression constrained. No independent cohort used for reported correlation.

## Three distinctions that affect CHARITH

- **Geometry and molecular history.** Width altered the number of neural hinges in human tissue cultures. The width threshold is specific to that assay. In mouse gastruloids an earlier Wnt signal separated populations that later occupied different axial locations. This is evidence for temporal order, with population-level uncertainty about individual destinations.
- **Wiring and synaptic function.** The [worm motif study](https://doi.org/10.1016/j.neuron.2019.10.031) describes 94.6% coverage of existing synapses. The [bilinear study](https://doi.org/10.7554/eLife.91532) instead evaluates gap-junction discrimination. Its 0.6435 ROC AUC barely exceeds 0.6428 for the comparator. Neither is a clean early-to-adult test on unseen animals. For CHARITH’s wiring work, scoring held-out edges and holding out an entire adult answer different questions.
- **Retention and behavioral readout.** The human adaptation study has a genuine next-day measurement but fits the relationship within the cohort. [Honeybee activity](https://www.biorxiv.org/content/10.1101/2020.12.30.424797v1) correlated with behavior during the same retention trial. [Mouse spine survival](https://www.biorxiv.org/content/10.1101/2021.01.27.428554v1) correlated with training performance. Day 38 group differences do not establish an individual spine-based forecast one month ahead.

## Search log

Targeted indexed bioRxiv PDF searches, journal and PubMed checks, and follow-up searches by author, model and citation. The dates are indexed availability through the review date. These are representative query families. Neither the source index nor the citation chains provide an exhaustive census.

| Round | Terms and citation paths | Included |
|---|---|---:|
| 1 | Mouse blastocyst FGF4 neighborhood, lineage size, gastruloid BMP history, Wnt recording, Oep gradient, neural tube hinge mechanics and calcium vertex models. Followed the prior signaling and neuroectoderm literature. | 7 |
| 2 | Teague → Camacho-Aguilar timing study. BMP imaging → Tuazon, Zinski, 3D and cross-species BMP models. Mouse ICM → spatial inference. Mammalian hinge mechanics → Karzbrun. Expanded to innexin expression and wiring motifs. | 8 |
| 3 | Growth-cone turning and NGF, microscopic kinematics, arbor branching, selective stabilization, pathfinding connectomes, predictive retina, motor cortex spine survival. Followed growth and wiring leads into primary imaging studies. | 7 |
| 4 | Spine persistence → motor learning retention and offline reactivation. Sensory responses → habituation, mushroom-body output, olfactory prediction error, dynamic foraging, savings and 24-hour visuomotor memory. | 6 |

## Audit limits

Full text means relevant methods and results were inspected. The version column identifies where the numerical claim comes from. A journal link alone does not imply that every revision was compared. Selected title, DOI and correction searches identified no confirmed withdrawal among included papers. Status checks were incomplete. A question mark in the CSV means unverified. Code links identify reported resources. No weights were downloaded and no simulations were run. When no independent performance metric was verified, the table labels biological measurements, qualitative comparisons, sample counts or model outputs instead. Mechanistic studies often provide no ranked machine-learning comparator. Gene selection or normalization independence should not be inferred where the split remains unclear.

