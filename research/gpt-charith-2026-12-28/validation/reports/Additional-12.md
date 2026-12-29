I found **12 additional relevant models and studies** beyond the previous ranked list. Several address gaps that the earlier virtual-cell models left unresolved, particularly the relationship between molecular expression, tissue mechanics, cell fate and neural function.

The most interesting discoveries for CHARITH are **CellFlow, Sig2Fate, the Ftz autoregulatory model and the neuroectoderm morphogenesis model**.

## 1. Additional ranked models

| Rank | Model or paper | Organism | Relevance to CHARITH | Validation |
|---:|---|---|---|---|
| 1 | **CellFlow** | Zebrafish | Predicts cellular expression and composition after genetic perturbations during embryogenesis | Withheld perturbation–age combinations [biorxiv.org](https://www.biorxiv.org/content/10.1101/2025.04.11.648220v1.full.pdf?utm_source=chatgpt.com#page=6) |
| 2 | **Learning a conserved mechanism for early neuroectoderm morphogenesis** | Fruit fly, human organoids | Connects protein distribution, mechanical forces and tissue movement | Temporal prediction and experimental perturbations [biorxiv.org](https://www.biorxiv.org/content/10.1101/2023.12.22.573058v1.full.pdf?utm_source=chatgpt.com#page=1) |
| 3 | **Sig2Fate** | Human gastruloids | Predicts cell identity from combinations of molecular signals | Independent colonies and pharmacological perturbations [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.05.17.725652v1.full.pdf?utm_source=chatgpt.com#page=2) |
| 4 | **Ftz bistable autoregulatory model** | Fruit fly | Predicts future gene-expression states from earlier molecular measurements | Three independent embryos [biorxiv.org](https://www.biorxiv.org/content/10.1101/2022.10.31.514335v1.full.pdf?utm_source=chatgpt.com#page=26) |
| 5 | **BMP–WNT–NODAL signaling model** | Human gastruloids | Predicts how tissue geometry changes signaling and cell-fate patterns | Previously unmodeled colony geometries [manuscript_final.docx](https://www.biorxiv.org/content/10.1101/440164v2.full.pdf?utm_source=chatgpt.com#page=1) |
| 6 | **Neural tube GRN precision model** | Mouse | Predicts how regulatory interactions determine neural tissue boundaries | Experimentally generated mutant mice [biorxiv.org](https://www.biorxiv.org/content/10.1101/721043v2.full.pdf?utm_source=chatgpt.com#page=54) |
| 7 | **Peshkin protein dynamics model** | Xenopus | Links developmental RNA expression to protein synthesis and degradation | Quantitative developmental proteomics [Page 9](https://static1.squarespace.com/static/645e56da651534627529c209/t/646bcaadddbed207d9f17d9d/1684785838188/nihms734321.pdf?utm_source=chatgpt.com#page=9) |
| 8 | **TabPFN developmental perturbation model** | Zebrafish | Predicts whole-embryo cell-type composition | Developmental-stage holdout with important input limitations [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.06.28.735106v3.full.pdf?utm_source=chatgpt.com#page=1) |
| 9 | **SCOPE** | Mouse hematopoiesis | Predicts alternative future cell fates and uncertainty | Experimental lineage barcodes [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.04.07.717037v1.full.pdf?utm_source=chatgpt.com#page=1) |
| 10 | **FlyVis** | Fruit fly | Predicts neural responses from anatomical connectivity and visual tasks | Comparison with experimentally characterized neurons [biorxiv.org](https://www.biorxiv.org/content/10.1101/2023.03.11.532232v1.full.pdf?utm_source=chatgpt.com#page=2) |
| 11 | **FateLimit** | Multiple developmental systems | Estimates when future cell fate becomes predictable | Multiple datasets and permutation controls [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.06.22.733672v1.full.pdf?utm_source=chatgpt.com#page=2) |
| 12 | **BLOOM** | Developmental transcriptomic datasets | Generates virtual embryonic cell populations using developmental and regulatory information | Abstract-level assessment only [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.10.26.761895v1?utm_source=chatgpt.com) |

## 2. Most important discoveries

### A. CellFlow — Predicting genetically modified embryos

**Paper:** [CellFlow enables generative single-cell phenotype modeling with flow matching](https://doi.org/10.1101/2025.04.11.648220)

**Code:** [GitHub](https://github.com/theislab/CellFlow) · [Reproducibility repository](https://github.com/theislab/cellflow_reproducibility)

This is particularly close to CHARITH's objectives.

The researchers examined zebrafish development at five stages.

- 18 hours after fertilization
- 24 hours
- 36 hours
- 48 hours
- 72 hours

They evaluated 71 withheld combinations of genetic perturbations and developmental stages.

| Measurement | Result |
|---|---:|
| Cell-type proportion prediction accuracy | 0.89 |
| Best baseline | 0.85 |
| Mean correlation of predicted and observed proportion changes | 0.43 |

They also used genetic perturbation observations at 18 and 24 hours to predict effects at 36 hours, including changes in hindbrain neural progenitors. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2025.04.11.648220v1.full.pdf?utm_source=chatgpt.com#page=6)

**Important limitation:** The framework uses control cellular states associated with the target developmental context. This substantially reduces the difficulty compared with independently generating the embryo's future state.

Nevertheless, it is one of the strongest candidates for testing whether developmental perturbation effects can be predicted.

---

### B. Predicting tissue movement from protein distributions

**Paper:** [Learning a conserved mechanism for early neuroectoderm morphogenesis](https://doi.org/10.1101/2023.12.22.573058)

This study directly addresses a missing physical component of CHARITH.

The researchers examined the relationship between three quantities.

| Quantity | Biological role |
|---|---|
| Myosin | Cellular contractile forces |
| E-cadherin | Cell adhesion |
| Tissue flow | Physical movement and deformation |

They developed a mathematical model that predicted their coupled dynamics during embryonic development.

The reported prediction error remained within approximately **25% over a 30-minute developmental interval**.

They also investigated the corresponding mechanisms in human stem-cell-derived neural tube organoids. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2023.12.22.573058v1.full.pdf?utm_source=chatgpt.com#page=1)

The quantitative forecast was demonstrated in fruit flies. The human experiments provide mechanistic support, with no equivalent human forecasting score established.

**Why this matters:** This is a particularly useful example of how molecular distributions can generate physical changes in developing neural tissue.

---

### C. Sig2Fate — Predicting human cell fate from molecular signals

**Paper:** [Interpretable decoding of cell fate from a snapshot of combinatorial signaling](https://doi.org/10.64898/2026.05.17.725652)

Published on bioRxiv in May 2026.

The researchers measured multiple signaling pathways in human gastruloids, including:

- BMP
- WNT
- NODAL
- FGF/ERK
- Hippo/YAP

They trained a model to infer cell identity from the combined signaling environment.

| Measurement | Result |
|---|---:|
| Experimental colonies | 6 |
| Cell-fate classification accuracy | 72% |
| F1 score | 0.65 |
| Validation | Leave-one-colony-out |

The model successfully generalized to several signaling perturbations.

However, it failed when LATS inhibition produced signaling combinations outside the training distribution. Training with additional examples restored performance. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.05.17.725652v1.full.pdf?utm_source=chatgpt.com#page=2)

**Critical distinction:** The primary benchmark decodes fate from a molecular snapshot at approximately 48 hours of differentiation. It does not independently forecast a future developmental stage.

Its value is in demonstrating how much information about cell identity can be extracted from local molecular conditions.

---

### D. Predicting future gene expression from an earlier molecular state

**Paper:** [A bistable autoregulatory module in the developing embryo commits cells to binary expression fates](https://doi.org/10.1016/j.cub.2023.06.060)

This is one of the strongest examples I found of a genuinely predictive molecular developmental model.

The researchers measured the initial state of the *fushi tarazu* regulatory system approximately 20 minutes before gastrulation.

The model incorporated:

- Initial transcription rate
- Initial mRNA abundance
- Initial protein abundance
- Protein degradation
- Positive autoregulation

It then predicted whether individual nuclei would enter a high-expression or low-expression state.

| Measurement | Result |
|---|---:|
| Independent validation embryos | 3 |
| Individual nuclei | 118 |
| Correctly predicted nuclei | 102 |
| Prediction accuracy | **86.4%** |
| Prediction horizon | 20 minutes |

The validation embryos were independent of those used to determine model parameters. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2022.10.31.514335v1.full.pdf?utm_source=chatgpt.com#page=26)

Most errors came from one embryo. I retained the complete 86.4% result instead of the higher score obtained after excluding that embryo.

**This paper is especially important for CHARITH because it demonstrates that an earlier molecular state can predict a later developmental decision in individual nuclei.**

---

### E. Predicting anatomical patterns from molecular gradients

**Paper:** [Dissecting the dynamics of signaling events in the BMP, WNT, and NODAL cascade during self-organized fate patterning in human gastruloids](https://doi.org/10.1371/journal.pbio.3000498)

The researchers developed a mathematical model describing interacting developmental signaling pathways.

They investigated whether changing the physical geometry of the developing tissue would change the resulting cellular pattern.

The model predicted that cell-fate territories would expand inward near colony corners. Experimental measurements confirmed this prediction. [manuscript_final.docx](https://www.biorxiv.org/content/10.1101/440164v2.full.pdf?utm_source=chatgpt.com#page=1)

This is useful evidence that tissue geometry acts as a biologically meaningful input to developmental signaling.

It also provides a way to investigate how identical genetic information can generate different spatial outcomes under different physical conditions.

---

### F. Predicting neural tissue boundaries from gene regulation

**Paper:** [Precision of tissue patterning is controlled by dynamical properties of gene regulatory networks](https://doi.org/10.1242/dev.197566)

The researchers modeled interactions between transcription factors responsible for neural tube development.

They predicted the consequences of removing a regulatory enhancer associated with Olig2 expression.

They subsequently generated mutant mice and examined the resulting neural tissue.

| Predicted consequence | Experimental result |
|---|---|
| Reduced Olig2 expression | Confirmed |
| Delayed Olig2 activation | Confirmed |
| Smaller motor-neuron progenitor domain | Confirmed |
| Less precise progenitor boundary | Confirmed |
| Reduced motor-neuron production | Observed |

The increased boundary width was statistically significant, with **p = 0.009**. [biorxiv.org](https://www.biorxiv.org/content/10.1101/721043v2.full.pdf?utm_source=chatgpt.com#page=54)

This study is highly relevant to CHARITH's human neural development milestone because it links gene regulation to the physical organization of neural progenitor populations.

## 3. An important methodological warning

### TabPFN and whole-embryo prediction

**Paper:** [Tabular Foundation Models Are Competitive Cellular Perturbation Predictors Across Biological Scales](https://doi.org/10.64898/2026.06.28.735106)

The study used an impressive dataset.

| Dataset property | Quantity |
|---|---:|
| Zebrafish embryos | 812 |
| Individual cells | 2,687,135 |
| Genetic perturbations | 28 |
| Developmental stages | 5 |
| Retained cell types | 98 |

Reported performance under developmental-stage holdout was:

| Model | Spearman correlation | R² |
|---|---:|---:|
| TabPFN | **0.808** | **0.704** |
| CatBoost | 0.763 | 0.662 |
| TabICL | 0.741 | 0.604 |
| Prophet | 0.533 | 0.651 |
| Mean baseline | 0.596 | 0.352 |

However, the methods describe constructing phenotype embeddings using control cell-type proportions at each developmental time point. These embeddings are included in the model inputs. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.06.28.735106v3.full.pdf?utm_source=chatgpt.com#page=1)

This introduces a substantial limitation for CHARITH.

Even when the target developmental stage is removed from the training rows, information about normal cellular composition at that stage appears to remain available through the input representation.

I would therefore classify this as **conditional perturbation prediction**, pending further code-level verification.

## 4. An important model for CHARITH's longer-term goal

### FlyVis — From anatomical wiring to neural function

**Paper:** [Connectome-constrained networks predict neural activity across the fly visual system](https://doi.org/10.1038/s41586-024-07939-3)

**Software:** [FlyVis documentation](https://turagalab.github.io/flyvis/)

The researchers constructed neural networks constrained by experimentally measured fruit-fly connectivity and trained them on visual motion estimation.

They then compared the resulting neural response properties with biological measurements.

| Measurement | Result |
|---|---:|
| Experimentally characterized cell types | 31 |
| Correct contrast preferences, ensemble | 31/31 |
| Correct contrast preferences, best individual model | 29/31 |
| Additional cell types with predictions | 34 |

These results concern ON/OFF contrast preference, a specific property of neural responses. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2023.03.11.532232v1.full.pdf?utm_source=chatgpt.com#page=2)

The model starts with existing anatomical connectivity. It does not discover how that connectivity developed.

For CHARITH, it provides evidence regarding the next question after the wiring problem has been addressed.

**How much neural function can emerge from anatomical constraints combined with a behavioral objective?**

## 5. Updated coverage of CHARITH's research requirements

Combining this search with the previous review gives the following candidate list.

| Research requirement | Most relevant candidates |
|---|---|
| Infer inherited regulatory mechanisms | RegVelo, CellOracle, neural tube GRN model |
| Predict molecular state transitions | scNODE, Ftz autoregulatory model, CITE-VAE |
| Predict RNA-to-protein dynamics | Peshkin model, SR2P |
| Model interacting molecular gradients | BMP–WNT–NODAL model, Sig2Fate |
| Predict cell-fate decisions | Dynamic Landscape Analysis, SCOPE, FateLimit |
| Predict changing cell populations | CellFlow, STORIES, BLOOM |
| Model spatial growth and migration | stVCR, CytoBridge, STORIES |
| Model cellular mechanical interactions | Neuroectoderm morphogenesis model |
| Model local cellular interactions | veloAgent, CytoBridge |
| Predict neural tissue organization | Neural tube GRN model, neuroepithelial cellular automaton |
| Predict anatomical wiring | Stochastic nerve-ring growth model |
| Predict neural activity from wiring | FlyVis, connectome-constrained LDS |
| Predict sensory-motor adaptation | Markov feedback controller |
| Predict retained learning emerging from development | Still unresolved |

## 6. Updated research priorities

For CHARITH's **first milestone through human day 56**, I would now prioritize these five additional papers for detailed investigation.

1. **CellFlow** — whole-organism developmental perturbation prediction.
2. **Neuroectoderm morphogenesis** — molecular-to-mechanical coupling.
3. **Ftz autoregulatory model** — independent future molecular-state prediction.
4. **BMP–WNT–NODAL model** — spatial organization of human developmental tissue.
5. **Neural tube GRN precision model** — experimentally validated neural pattern formation.

The most encouraging finding is that researchers have separately demonstrated predictive relationships between molecular expression, regulatory feedback, cellular identity, tissue geometry, mechanical movement and neural activity.

**The outstanding research problem is whether these relationships remain predictive when information must propagate from one developmental stage to the next without access to future measurements.**

I have not yet found a model demonstrating that entire sequence through human day 56.

No simulations were run. This is an additional targeted literature search, and the complete code, weights, preprocessing and publication-status audit remains incomplete for some of these new candidates.