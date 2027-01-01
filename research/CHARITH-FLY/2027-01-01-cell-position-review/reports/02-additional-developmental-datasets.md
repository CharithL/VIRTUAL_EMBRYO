# CHARITH | Fruit Fly / Zebrafish
## Additional developmental datasets — 31 December 2026

I reviewed the [VIRTUAL_EMBRYO repository](https://github.com/CharithL/VIRTUAL_EMBRYO), including the latest evidence record I could locate, the developmental atlas audit and the hidden-stage experiment.

**The most promising new direction is to investigate datasets that capture nervous system deformation and axon growth continuously within individual animals.** These could provide substantially stronger validation than comparisons between fixed developmental atlases.

## 1. Project context established

| Repository document | Status |
|---|---|
| [CHARITH-FLY-Evidence.html](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/atlas-review/CHARITH-FLY-Evidence.html) | Read — decision log dated 29 December 2026 |
| [Developmental atlas audit](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/atlas-audit-2026-12-30/README.md) | Read — 30 December 2026 |
| [Research journey](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/JOURNEY.md) | Reviewed |
| [Hidden-stage experiment](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/experiments/fly_cns_hidden_stage) | Reviewed |
| [Independent analyst handoff](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/experiments/fly_cns_hidden_stage/CLAUDE_HANDOFF.md) | Reviewed |

The existing evidence record contains 48 publications with overlapping classifications across A–D. Its central unresolved question remains whether early measurements and subsequent outcomes can be linked within independent specimens.

I have retained that decision criterion.

---

# 2. Drosophila — Highest-priority additional datasets

| Priority | Dataset or experimental resource | Question | Main opportunity |
|---|---|---|---|
| 1 | Serna-Morales et al., 2023 | B | Predict nervous system deformation |
| 2 | Condensation of the Drosophila nerve cord, 2022 | B | Predict tissue movement using mechanical measurements |
| 3 | Systematic olfactory circuit time-lapse imaging, 2021 | C/D | Predict individual axon trajectories |
| 4 | Dimensionality reduction in olfactory circuit assembly, 2025 | C/D | Predict routes from spatial constraints |
| 5 | Genetic core of brain neuroblast specification, 2026 | A | Identify molecular predictors of brain neuroblast identity |
| 6 | Developmental VNC transcriptional atlas | A/B | Connect temporal identity with descendant populations |

Several papers were already present in the broader screening archive. I have distinguished these reopened records from newly identified resources.

## 3. Dataset B1 — Directly measured nervous system deformation

### Serna-Morales et al. (2023)

**Extracellular matrix assembly stress initiates Drosophila central nervous system morphogenesis**

[Full-text publication and supplementary materials](https://pmc.ncbi.nlm.nih.gov/articles/PMC10390342/)

This is particularly relevant to the current hidden-stage experiment.

The researchers followed the developing ventral nerve cord (VNC) during approximately 12 hours of condensation, beginning at embryonic stage 15.

| Measurement | Availability |
|---|---|
| Live nervous system imaging | Yes |
| Three-dimensional reconstruction | Yes |
| Tissue length | Yes |
| Tissue width | Yes |
| Tissue height | Yes |
| Tissue volume | Yes |
| Tissue movement vectors | Yes |
| Collagen IV fluorescence | Yes |
| Genetic perturbations | Yes |
| Repeated geometry measurements | Four embryos |
| Collagen–movement correlation | Three embryos |
| Public raw specimen identifiers | Unconfirmed |

Figure 1 documents repeated measurements of nervous system geometry. Figure 2 investigates how extracellular matrix perturbations affect condensation. [cell.com](https://www.cell.com/article/S1534580723001351/pdf?utm_source=chatgpt.com#page=4)

### What makes this important?

The study identifies two distinct phases of morphogenesis:

- An initial asymmetric deformation.
- A subsequent more isotropic condensation.

Removing collagen IV severely disrupted both phases. Removing Perlecan produced a different developmental phenotype, particularly affecting the later phase. [cell.com](https://www.cell.com/article/S1534580723001351/pdf?utm_source=chatgpt.com#page=4)

This provides experimentally supported evidence that the surrounding extracellular matrix contributes to subsequent nervous system geometry.

### Potential predictive relationship

```mermaid
flowchart TD
    A["Early VNC geometry"] --> D["Future tissue deformation"]
    B["Collagen IV assembly"] --> D
    C["Local tissue motion"] --> D
    D --> E["Later length and width"]
    D --> F["Later height and volume"]
    D --> G["Later spatial boundaries"]
```

**Access limitation:** The authors state that microscopy data are available from the lead contact upon reasonable request. The supplementary recordings are accessible through the publication, but I have not obtained the complete raw microscopy collection. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC10390342/?utm_source=chatgpt.com)

**Verdict:** High-priority evidence for Question B. It supports a longitudinal tissue-shape prediction study. It does not establish that ancestry predicts individual brain compartments.

---

## 4. Dataset B2 — Mechanical dynamics of the developing CNS

### Condensation of the Drosophila nerve cord is oscillatory and depends on coordinated mechanical interactions (2022)

- [Original publication](https://www.sciencedirect.com/science/article/pii/S1534580722001678)
- [PubMed — PMID 35413236](https://pubmed.ncbi.nlm.nih.gov/35413236/)
- [GitHub — CNS-Paper](https://github.com/tes24/CNS-Paper)
- [Verified GitHub revision](https://github.com/tes24/CNS-Paper/commit/49904f764719f2a6f2a234db51d3d4dd570bee4d)

The study investigated developing neural tissue at cellular and tissue scales. It demonstrated that condensation involves oscillatory contractions and developed a mechanical explanation involving viscoelasticity, friction and temporal delays. [sciencedirect.com](https://www.sciencedirect.com/science/article/pii/S1534580722001678?utm_source=chatgpt.com)

### Relevant measurements and mechanisms

| Variable | Relevance |
|---|---|
| VNC length over time | Direct developmental outcome |
| Contraction dynamics | Temporal prediction |
| Neuronal and glial interactions | Local developmental mechanisms |
| Mechanical friction | Candidate physical parameter |
| Actomyosin contractility | Candidate biological driver |
| Time delays | Developmental dynamics |

### Why this could change our approach

Our existing work emphasizes molecular expression and spatial organization. These two independent VNC studies suggest that **mechanical state may provide additional predictive information about future nervous system geometry**.

That raises a testable question:

> Given the same initial CNS geometry, does measuring early contraction and extracellular matrix dynamics improve the prediction of subsequent CNS shape?

The public code revision is confirmed. Its complete numerical inputs, specimen mappings and reproducibility remain to be audited.

**Deduplication:** This publication was already present in the expanded screening archive. Its mechanical measurements and public repository justify reopening it.

---

# 5. Dataset C1 — Direct observation of individual axon trajectories

### Cellular bases of olfactory circuit assembly revealed by systematic time-lapse imaging (2021)

- [Full-text publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC8545656/)
- [PubMed — PMID 34551316](https://pubmed.ncbi.nlm.nih.gov/34551316/)
- [DOI — 10.1016/j.cell.2021.08.030](https://doi.org/10.1016/j.cell.2021.08.030)

This is one of the most useful additional resources for Questions C and D.

The investigators performed systematic time-lapse imaging of individual olfactory receptor neuron (ORN) axons during pupal olfactory circuit development.

The study describes 90 selected individual ORNs in an analysis based on arrival at the antennal lobe at 30 hours after puparium formation. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8545656/?utm_source=chatgpt.com)

### Available experimental observations

| Supplementary material | Observation |
|---|---|
| Figure 2 | Arrival timing and ORN-type representation |
| Figure 3 | Individual axon targeting |
| Movie 3 | DP1m axon targeting and transient branches |
| Movie 4 | DM6 axon overshooting and subsequent pruning |
| Movie 5 | Dynamic exploratory branches |

Movie 3 contains images acquired at 20-minute intervals. Movie 4 demonstrates axon overshoot followed by pruning during extended imaging. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC8545656/?utm_source=chatgpt.com)

### Biological significance

An axon can initially extend beyond its eventual destination and subsequently correct its trajectory.

```mermaid
flowchart TD
    A["Early growth cone"] --> B["Initial extension"]
    B --> C["Target exploration"]
    C --> D["Overshoot"]
    C --> E["Appropriate contact"]
    D --> F["Retraction and pruning"]
    F --> E
    E --> G["Stabilized connection"]
```

A model could therefore produce the correct final anatomy while generating an incorrect developmental trajectory.

### Relevance to CHARITH

Potential measurable outcomes include:

- First-turn angle in degrees.
- Growth-cone displacement in micrometres.
- Extension velocity in µm/min.
- Transient branch lifetime in minutes.
- Frequency of overshooting.
- Target arrival time.
- Subsequent pruning.

**Critical limitation:** The 90 axons cannot automatically be treated as 90 independent animals. We must also establish whether ORN subtype was determined independently before targeting or assigned retrospectively from the destination.

This is pupal olfactory development. It provides a comparison for embryonic pioneer guidance, while remaining a separate developmental system.

**Deduplication:** Previously indexed in the expanded archive as “stage not flagged.” Reopen for trajectory-level evidence.

---

# 6. Dataset C2 — Spatial constraints on axon navigation

### Dimensionality reduction simplifies synaptic partner matching in an olfactory circuit (2025)

- [Full-text publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614222/)
- [PubMed — PMID 40310920](https://pubmed.ncbi.nlm.nih.gov/40310920/)

The researchers investigated how developing olfactory receptor neuron axons and projection neuron dendrites encounter one another.

At 30 hours after puparium formation, six examined ORN types exhibited characteristic angular trajectories. However, some types, including DC3 and VA1d, showed substantial overlap. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC12614222/?utm_source=chatgpt.com)

| Property | Details |
|---|---|
| Developmental stage | 30 hours APF |
| Named populations | DC3, VA1d and other ORN types |
| Measured feature | Angular axon trajectory |
| Anatomical constraint | Antennal lobe surface |
| Relevant figures | Figure 2B–D and Figure S4 |
| Individual longitudinal pairing | Unconfirmed |

### Implication for Question C

A possible developmental strategy is to restrict axon navigation to a lower-dimensional anatomical surface before selecting a specific target.

This could substantially reduce the number of trajectories available to a growing axon.

However, the overlap between different ORN trajectories demonstrates that spatial position alone may be insufficient to distinguish target identity.

**Deduplication:** The earlier archive contains records for this research, including its preprint. Treat them as one study family.

---

# 7. Dataset A1 — Molecular specification of brain neuroblasts

### Comparative brain neuroblast specification study (2026 preprint)

[BioRxiv — DOI 10.64898/2026.08.27.747565](https://doi.org/10.64898/2026.08.27.747565)

This recent study investigates the genetic basis of brain neuroblast specification using Drosophila and Tribolium.

The Drosophila component isolates neuroblast nuclei from fixed embryos using Worniu staining and performs nuclear transcriptome sequencing. The study distinguishes brain-associated and ventral nerve cord neuroblast populations. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.08.27.747565v1.full.pdf?utm_source=chatgpt.com#page=10)

| Measurement | Availability |
|---|---|
| Neuroblast-specific transcriptomics | Yes |
| Brain versus VNC molecular comparison | Yes |
| Neuroblast marker analysis | Yes |
| Regional identity information | Yes |
| Same-cell longitudinal movement | No |
| Individual founder ancestry | Unconfirmed |
| Raw data accession | Requires verification |

### Importance for CHARITH

This study may help establish which molecular features distinguish brain-forming neuroblasts from other neural progenitors.

The potentially useful relationship is:

**Early regulatory state → regional neuroblast identity → probable descendant population.**

The second relationship remains insufficiently linked to individual longitudinal measurements.

I did not find the preprint DOI in the existing HTML evidence archive. It is a candidate new entry, pending full-text and accession verification.

---

# 8. Additional molecular dataset — Drosophila VNC

### Developmental transcriptional atlas of the Drosophila nerve cord

This resource investigates temporal neuronal identity and developmental lineage-associated transcription.

- [Zenodo — complete atlas, Loom format](https://zenodo.org/records/17183029)
- [Zenodo — neuronal subset](https://zenodo.org/records/17184090)
- [GitHub — FlyNeuroAtlas/DevSeqVNC](https://github.com/FlyNeuroAtlas/DevSeqVNC)
- [BioRxiv publication](https://doi.org/10.1101/2025.07.16.664682)

The Zenodo records contain downloadable single-cell gene-expression data associated with the developmental nerve cord atlas. [loom version)](https://zenodo.org/records/17183029?utm_source=chatgpt.com)

This resource could help investigate neuronal birth order and molecular identity. Its samples must remain separate from the embryonic VNC mechanical studies until developmental stages and cell populations can be matched.

---

# 9. Zebrafish — Independent comparison

## Zebrahub — Multiple downloadable whole-embryo tracking datasets

This is the strongest additional resource I located for studying individual developmental trajectories across multiple recording identifiers.

- [Zebrahub official website](https://zebrahub.sf.czbiohub.org/)
- [Direct data download catalogue](https://zebrahub.sf.czbiohub.org/downloads)
- [Tracking benchmark directory](https://public.czbiohub.org/royerlab/zebrahub/imaging/single-objective/tracks_benchmark/)
- [GitHub — Zebrahub analysis](https://github.com/czbiohub-sf/zebrahub_analysis)

### Confirmed tracking files

| Recording identifier | Tracking file |
|---|---|
| ZSNS001 | `ZSNS001_tracks.csv` |
| ZSNS003 | `ZSNS003_tracks.csv` |
| ZSNS004 | `ZSNS004_tracks.csv` |
| ZSNS005 | `ZSNS005_tracks.csv` |
| ZSNS001 — tail subset | `ZSNS001_tail_tracks.csv` |

The official download catalogue also provides microscopy volumes, tracking nodes, edges and Zarr-format tracking resources. [Zebrahub](https://zebrahub.sf.czbiohub.org/downloads?utm_source=chatgpt.com)

The tail subset of ZSNS001 must not be counted as a separate biological replicate.

### What Zebrahub could test

| Question | Independent zebrafish comparison |
|---|---|
| A | Can early spatial position predict later neural progenitor location? |
| B | Can ancestry and neighbouring cells predict later neural tissue structure? |
| C | Requires additional axon-specific imaging |
| D | Requires identified pioneer and follower populations |

The recording IDs provide a promising basis for independent specimen splits. Their biological independence, coordinate calibration, stage coverage and neural identity annotations still require file-level verification.

A successful zebrafish forecast would demonstrate that a predictive principle works in that zebrafish dataset. Transfer to Drosophila would require separate testing.

---

# 10. Consolidated dataset comparison

✅ Documented · ◐ Partial or requires verification · — Not established

| Dataset | Spatial position | Molecular state | Ancestry | Live movement | Axon routes | Perturbations |
|---|---|---|---|---|---|---|
| Flysta3D-v2 | ✅ | ✅ | — | — | — | — |
| Amat 2014 curated data | ✅ | — | ✅ | ✅ | — | — |
| Heidelberg tracking | ✅ | — | ✅ | ✅ | — | — |
| DynamicAtlas | ✅ | ◐ | — | ✅ | — | ✅ |
| Serna-Morales 2023 | ✅ | ◐ | — | ✅ | — | ✅ |
| VNC mechanics 2022 | ✅ | ◐ | — | ✅ | — | ✅ |
| ORN time-lapse 2021 | ✅ | — | — | ✅ | ✅ | ◐ |
| Olfactory matching 2025 | ✅ | ◐ | — | ◐ | ✅ | ◐ |
| Neuroblast specification 2026 | ◐ | ✅ | — | — | — | ◐ |
| DevSeqVNC | ◐ | ✅ | ◐ | — | — | — |
| Zebrahub | ✅ | ◐ | ◐ | ✅ | — | ◐ |

## 11. Which datasets can actually exchange information?

This remains the most important issue for our project.

| Biological relationship | Data sources | Current evidence |
|---|---|---|
| Spatial expression → neuroblast identity | Flysta3D + neuroblast specification atlas | Matched populations |
| Neuroblast identity → descendant movement | Molecular atlas + Amat | Missing individual linkage |
| Early movement → later tissue geometry | Live VNC imaging | Direct longitudinal evidence at tissue level |
| Extracellular matrix → tissue deformation | Serna-Morales | Experimental perturbation evidence |
| Mechanical dynamics → future tissue geometry | VNC mechanics | Candidate predictive relationship |
| Early axon extension → later targeting | ORN time-lapse | Direct longitudinal evidence |
| Early axon identity → first route | ORN studies | Identity leakage unresolved |
| Pioneer removal → follower organization | Existing DM1–DM4 evidence | Partial causal evidence |
| Early cellular state → final brain compartments | Combined datasets | Unresolved |

These relationships must remain separate until the required biological correspondence is demonstrated.

---

# 12. Recommended next validation priorities

These are proposed research criteria. I have not implemented or executed these experiments.

| Test | Early cutoff | Prediction horizon | Baseline | Error measure |
|---|---|---|---|---|
| Fly VNC deformation | Beginning of stage 15 | End of first condensation phase | Stage-matched average | Length, width and height error in µm |
| Mechanical contribution | Initial contraction measurements | Subsequent contraction cycles | Geometry alone | Displacement error in µm |
| ORN navigation | Last frame before route choice | First subsequent turn | Stage and initial direction | Angular error |
| ORN correction | Initial targeting attempt | Later stabilization | Persistent initial route | Target accuracy and correction time |
| Zebrafish cellular movement | Prespecified early imaging frame | 30–60 minutes | Constant velocity | 3D displacement error in µm |

All tests should hold out entire animals, report embryo-level uncertainty and evaluate previously unseen perturbations separately.

The four-embryo VNC geometry dataset would initially support an exploratory analysis. Its small sample size limits generalization claims.

---

# 13. Updated independent verdict

| Question | Current assessment | Change |
|---|---|---|
| **A. Neuroblast emergence** | Regional molecular specification is increasingly measurable. Individual founder prediction remains unresolved. | Improved molecular evidence |
| **B. Compartment formation** | Longitudinal CNS deformation appears experimentally accessible. Ancestry-to-compartment prediction remains unresolved. | Substantial improvement in available validation approaches |
| **C. Pioneer navigation** | Individual axon trajectories can be observed in a separate pupal circuit. Embryonic first-route prediction remains open. | Improved trajectory evidence |
| **D. Major tract formation** | Exploration, overshooting, pruning and stabilization can be distinguished experimentally. | Improved outcome definitions |
| **Cross-species validation** | Zebrahub provides several specifically identified tracking resources to investigate. | Improved data accessibility |

## 14. Ready-to-merge research handoff

**Date:** 31 December 2026  
**Record consulted:** CHARITH-FLY-Evidence.html, 29 December decision log, plus the 30 December developmental atlas audit.

**New evidence:** Longitudinal VNC deformation, extracellular matrix perturbations, mechanical contraction dynamics, individual ORN targeting recordings, a recent neuroblast specification preprint and multiple identified Zebrahub tracking files.

**Change in verdict:** A shorter predictive relationship involving early tissue measurements and later nervous system geometry now warrants priority investigation.

**Remaining uncertainty:** No newly identified resource establishes the entire chain from early molecular state through named neuroblast ancestry to brain compartments and major axon pathways in an unseen animal.

**Next decisive action:** Conduct a specimen-level data-access audit of the two VNC studies, the ORN time-lapse study and the four Zebrahub tracking files. Establish exactly which early and late measurements can be paired before selecting a forecasting experiment.

**Research status:** Targeted discovery completed. Full supplementary-file screening, numerical dataset inspection and saturation remain incomplete. No simulations were run, and no GitHub or shared evidence files were modified.