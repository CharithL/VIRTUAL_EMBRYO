# CHARITH — Expanded cell-position prediction review

I extended the previous research, retrieved full-text versions of all ten previously ranked studies, and investigated additional models.

**CHARITH-Position-Audit.zip[CHARITH-Position-Audit.zip](sandbox:/workspace/scratch/7a3f89761040/CHARITH-Position-Audit.zip)**

The ZIP contains the study assessments, search queries, retrieval records and screening methodology.

## 1. Research coverage

| Assessment | Result |
|---|---:|
| Additional search queries | 58 |
| Distinct URLs investigated | 423 |
| Substantial text responses exceeding 20,000 characters | 213 |
| Records matching targeted positional prediction phrases | 44 |
| Studies and comparisons individually documented | 28 |
| Previous top ten full texts recovered | 10/10 |
| Short or unsuccessful retrievals under 1,000 characters | 123 |
| Exhaustive full-text screening | **Incomplete** |
| Literature saturation | **Unconfirmed** |

URLs include duplicate publications, supplementary material and unrelated results. The automated screening counts should not be interpreted as individual papers fully reviewed.

## 2. Important additional discoveries

### Updated ranking

Scores represent relevance to individual-cell position prediction, rather than reported scientific accuracy.

| Rank | Model | Organism | Relevant capability | Score |
|---:|---|---|---|---:|
| 1 | [Fickentscher 2013](https://pmc.ncbi.nlm.nih.gov/articles/PMC3797578/) | Worm | Individual 3D trajectory comparison | 96 |
| 2 | [Kuang 2022](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1009755) | Worm | Physical simulation and positional evaluation | 94 |
| 3 | [Guan 2020](https://cqb.pku.edu.cn/tanglab/pdf/133.pdf) | Worm | Individual position error through 51-cell configurations | **92** |
| 4 | [Observation-driven agent-based model 2016](https://doi.org/10.1371/journal.pone.0166551) | Worm | Division coordinates and migration distributions | **90** |
| 5 | [MorphoSim 2023](https://www.nature.com/articles/s41540-023-00265-w) | Worm | Cell deformation and mechanical development | 89 |
| 6 | [MultiCell 2026](https://pubmed.ncbi.nlm.nih.gov/41398502/) | Fly | Future individual-cell rearrangements | **88** |
| 7 | [Deep reinforcement learning 2018](https://academic.oup.com/bioinformatics/article/34/18/3169/4986416) | Worm | Individual migration path simulation | 85 |
| 8 | [Contractile and adhesive force mapping](https://pmc.ncbi.nlm.nih.gov/articles/PMC12236823/) | Worm | Mechanical prediction of cellular arrangement | **82** |
| 9 | [Observation-data-driven simulation 2018](https://pmc.ncbi.nlm.nih.gov/articles/PMC9097948/) | Worm | Selected individual-cell migration | 80 |
| 10 | [Walrus 2026](https://arxiv.org/abs/2610.16236) | Fly | Autoregressive tissue movement | 75 |
| 11 | [Myosin-driven flow 2018](https://elifesciences.org/articles/27454) | Fly | Molecular-to-mechanical prediction | 73 |

## 3. Most important new discovery for Drosophila

### MultiCell — Geometric learning in multicellular development

- [Published paper](https://pubmed.ncbi.nlm.nih.gov/41398502/)
- [Full preprint](https://arxiv.org/abs/2407.07055)
- [GitHub source code](https://github.com/HaiqianYang-MechE/MultiCell)

The researchers used geometric deep learning to predict whether neighboring cells in developing Drosophila embryos would lose their shared junctions.

| Prediction measurement | Reported result |
|---|---:|
| Short-term rearrangement accuracy | Above 82% |
| Five-minute prediction accuracy | Above 70% |
| Test AUC | 0.913 ± 0.004 |
| Individual-cell resolution | Yes |
| Experimental imaging | Yes |
| Source code | Available |
| Absolute future XYZ coordinate error | Not established |

These numerical results come from the preprint. I also verified the GitHub repository's description of individual junction-loss prediction. [researchgate.net](https://www.researchgate.net/publication/382111560_Multicell-Fold_geometric_learning_in_folding_multicellular_life?utm_source=chatgpt.com)

**This is highly relevant to Green and Richa's neuroblast research.**

It provides a potential mechanism for predicting how neighborhood relationships change as cells move during embryogenesis.

## 4. Guan 2020 — Quantitative individual-cell position comparison

[Reconstructing the multicellular structure of a developing metazoan embryo](https://cqb.pku.edu.cn/tanglab/pdf/133.pdf)

This study was overlooked in the previous ranking.

Researchers evaluated mechanical simulations at five developmental configurations.

| Developmental stage | Evaluated |
|---|---|
| 4 cells | Yes |
| 8 cells | Yes |
| 12 cells | Yes |
| 26 cells | Yes |
| 51 cells | Yes |

They measured the distance between simulated and experimental positions relative to each cell's radius.

### Results at 51 cells

| Measurement | Earlier model | Improved model |
|---|---:|---:|
| Mean positional distance relative to cell radius | 0.60 | **0.53** |
| Incorrect cell connections | 7.2% | **4.6%** |
| Cells with positional errors exceeding their radius | 3 | **1** |

These results are derived from the paper's normalized positional metric and reported connection errors. [cqb.pku.edu.cn](https://cqb.pku.edu.cn/tanglab/pdf/133.pdf?utm_source=chatgpt.com#page=3)

**Important limitation:** The authors initialized the system using experimental positions and evaluated mechanical equilibrium. This establishes reconstruction performance without demonstrating autonomous prediction from one cell to 51 cells.

## 5. Observation-driven agent-based model — 2016

[Full paper](https://doi.org/10.1371/journal.pone.0166551)

This study is particularly relevant to our previous CHARITH R004 experiments.

Researchers modelled:

- Cell-cycle duration.
- Division orientation.
- Cellular migration.
- Individual cellular identities.
- Variability across embryos.

They compared simulated and observed cell positions at AB32 and AB64 stages. Table 7 also compares the XYZ division coordinates of 12 founder cells. [journals.plos.org](https://journals.plos.org/plosone/article/file?id=10.1371%2Fjournal.pone.0166551\&type=printable\&utm_source=chatgpt.com#page=12)

The model uses experimentally derived movement statistics, so an independent unseen-embryo test would be necessary to establish forecasting performance.

## 6. Additional experimental dataset

### System-level quantification of early embryonic morphogenesis

[Full bioRxiv paper](https://www.biorxiv.org/content/10.1101/776062v1)

| Measurement | Availability |
|---|---|
| Wild-type embryos | **222** |
| Imaging | Four-dimensional confocal microscopy |
| Imaging interval | Approximately 1.5 minutes |
| Individual-cell migration | Recorded |
| Division orientation | Recorded |
| Division timing | Recorded |
| Mutant analysis | Included |

This study provides a potentially valuable independent benchmark for developmental movement prediction. [biorxiv.org](https://www.biorxiv.org/content/10.1101/2025.05.05.651928v1.full.pdf?utm_source=chatgpt.com#page=7)

The public availability of its complete machine-readable trajectory files still requires verification.

## 7. What the full-text screening changed

Several previously promising results require more cautious interpretation.

| Model | What it actually demonstrates |
|---|---|
| Fickentscher | Individual movement prediction with supplied division timing and orientation |
| Kuang | Positional reconstruction and mechanical parameter calibration |
| Guan | Mechanical equilibrium reconstruction from observed starting configurations |
| MorphoSim | Morphological and contact-pattern reproduction, including computational scaling |
| MultiCell | Future cell-neighborhood rearrangement |
| Reinforcement learning | Migration toward a specified destination |
| Walrus | Future tissue velocity fields |
| Myosin model | Approximately 90% agreement with tissue flow |

The distinction matters because none of these results alone establishes accurate autonomous prediction of all individual cells throughout embryogenesis. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC3797578/?utm_source=chatgpt.com)

## 8. Recommended combined architecture for CHARITH

```mermaid
flowchart TD
    A["Initial embryonic cells"] --> B["Green molecular fate model"]
    A --> C["Richa morphology and Notch model"]
    A --> D["MultiCell neighborhood prediction"]
    B --> E["Cell fate and division decisions"]
    C --> E
    D --> F["Mechanical movement simulation"]
    E --> F
    G["MorphoSim or cellGPU"] --> F
    F --> H["Predicted individual cell positions"]
    H --> I["CHARITH learned movement correction"]
    I --> J["Updated virtual embryo"]
    J --> B
    J --> C
    J --> D
```

The proposed combination would allow molecular fate decisions, cell-neighborhood changes and physical development to occur together.

## 9. Literature saturation assessment

| Research concept | Current evidence | Saturation |
|---|---|---|
| Mechanical cell-position simulation | Strong | Unconfirmed |
| Individual-cell trajectory comparison | Strong in worms | Unconfirmed |
| Cell-neighborhood prediction | Strong emerging evidence | Unconfirmed |
| Drosophila tissue movement prediction | Strong | Unconfirmed |
| Neural progenitor position forecasting | Limited | Unconfirmed |
| Autonomous development without future observations | Limited | Unconfirmed |
| Joint molecular and mechanical forecasting | Limited | Unconfirmed |
| Whole-brain developmental forecasting | Insufficient | Unconfirmed |

## Final verdict

**MultiCell is the most important newly identified Drosophila computational model for CHARITH.** Guan's model is particularly valuable for defining quantitative mechanical reconstruction benchmarks.

The expanded search produced genuinely new relevant studies, which means declaring literature saturation would be premature. The remaining retrieval gaps also prevent a defensible claim of exhaustive full-text coverage.

:chatgpt-content-reference{index="6"}[CHARITH-Position-Audit.zip](sandbox:/workspace/scratch/7a3f89761040/CHARITH-Position-Audit.zip) contains the research records and remaining coverage limitations.