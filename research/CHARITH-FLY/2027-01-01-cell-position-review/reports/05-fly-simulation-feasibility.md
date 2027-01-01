# CHARITH — Drosophila developmental simulation feasibility audit

**We can combine these six studies to build a partial developmental simulator.** However, the available data are insufficient to validate continuous development from an embryonic cell population to a complete Drosophila brain.

I found three particularly useful resources:

- A **1.1 GB Drosophila neuroblast gene-expression dataset** containing 32,112 sampled nuclei.
- A **522.85 MB experimental data archive** associated with neuroblast selection.
- An accessible mathematical simulation repository containing MATLAB models and Python analysis notebooks.

The biggest limitation is the absence of verified, linked individual-cell trajectories covering the different developmental processes.

## 1. Data and simulation code availability

| Study | Raw data | Individual-cell trajectories | Simulation code | Reusability |
|---|---|---|---|---|
| **Green 2026 — Neuroblast selection** | 🟡 Upon request | 🟡 Recorded, upon request | 🟡 Analysis code referenced | High if obtained |
| **Richa 2026 — Morphological bias** | 🟢 Archive located | 🟡 Measurements confirmed, complete tracks unverified | 🟢 MATLAB simulation verified | **Very high** |
| **Cross-species atlas 2026** | 🟢 Raw count matrices verified | 🔴 Single-cell snapshots | 🟡 Analysis repository inaccessible | **Very high for identity** |
| **Green 2026 — Physical ingression** | 🟡 No public raw archive verified | 🟡 Recorded, download unverified | 🟡 Base simulator available | High |
| **Urbach 2003 — Brain neuroblast map** | 🟡 Published maps and figures | 🟡 4D observations, raw tracks unverified | 🔴 None located | High for validation |
| **Averbukh 2018 — Temporal differentiation** | 🟡 Experimental summaries | 🔴 No continuous individual tracks verified | 🟡 Equations and parameters available | High for reconstruction |

🟢 Located and verified at repository or source-file level.  
🟡 Partial availability, author request or additional verification required.  
🔴 No suitable resource identified.

I inspected the publications, repository listings and selected source-code files. I have not downloaded and executed every archive, so this is an availability and compatibility audit.

---

## 2. Individual study assessment

### ① Green et al. 2026 — Predicting which cells become neuroblasts

[Published article](https://pubmed.ncbi.nlm.nih.gov/42586066/)

I checked the published PDF you uploaded, including its data and code availability section.

The authors explicitly state that their reported data will be shared upon request.

| Resource | Availability |
|---|---|
| Original live-imaging recordings | Upon request |
| Individual nuclear trajectories | Recorded, request required |
| *scute* transcription measurements | Upon request |
| *lethal of scute* measurements | Upon request |
| Subsequent neuroblast fate labels | Upon request |
| Genetic perturbation measurements | Upon request |
| Segmentation and analysis code | Repository referenced |
| Complete developmental simulator | None identified |

**Code:** [Institut Pasteur 4DUnit GitLab](https://gitlab.pasteur.fr/4dunit)

The GitLab server was undergoing maintenance during my inspection.

The paper provides enough quantitative information to construct an approximate probabilistic model.

However, the published odds ratios alone cannot recover the complete prediction model, its calibration, correlations between predictors or embryo-to-embryo variability.

**What we should obtain from the authors**

- Embryo identifiers.
- Persistent cell identifiers.
- Cell coordinates over time.
- Distance from the mesectoderm.
- MS2 transcription intensities.
- Cell morphology.
- Delamination onset.
- Final neuroblast or epidermal fate.

This would allow a genuine unseen-embryo prediction experiment.

---

### ② Richa et al. 2026 — Morphology, Notch and neuroblast selection

[Full article](https://pmc.ncbi.nlm.nih.gov/articles/PMC7619482/)

**This is the most immediately promising simulation resource.**

#### Available resources

| Resource | Link |
|---|---|
| Experimental data — 522.85 MB | [Figshare](https://figshare.com/s/a3665194df21a645f6ff) |
| Original code | [GitHub](https://github.com/crou607/neurogenesis_analysis) |
| Archived code | [Zenodo 20612238](https://doi.org/10.5281/zenodo.20612238) |

The publication declares both data and code availability. The Figshare listing describes raw and analyzed measurements and displays a download option. Direct browser access subsequently returned HTTP 403, so I could not inspect every archived file. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC7619482/pdf/?utm_source=chatgpt.com#page=20)

#### Verified code contents

I successfully inspected source files from the GitHub repository.

| File | Function |
|---|---|
| `AreaContactLengthDurations.ipynb` | Cell area and contact analysis |
| `MultivariateModels.ipynb` | Multivariable statistical prediction |
| `PreTranscriptionNBvsNonNBAreas.ipynb` | Early morphological differences |
| `ROCArea.ipynb` | Predictive performance of area |
| `ROCContact.ipynb` | Predictive performance of contact |
| `ROCDuration.ipynb` | Predictive performance of duration |
| `changing_initial_difference_no_delamination.m` | Simulates initial morphological differences |
| `changing_delamination_speed_iterations.m` | Simulates different delamination speeds |
| `SOP_DefaultParams_rho_adapted_weighted.m` | Model parameters |
| `PlotDataNBDelamDurationTransDuration.m` | Delamination and transcription analysis |

The indexed repository inventory reports **18 MATLAB scripts and eight Jupyter notebooks**. [openscicode.org](https://openscicode.org/paper/doi_10.1016_j.cub.2026.07.041/?repo=zenodo%3A20612238\&utm_source=chatgpt.com)

The source code references experimental input files including:

- `CombinedMatrixPreWindowFirstSignFrameFINAL0925.csv`
- `AreasInPreSignallingWindows.csv`
- `ControlData.mat`
- `CystsData.mat`
- `CanoeData.mat`

These are concrete leads for recovering the experimental measurements. I could not confirm that the Figshare archive contains all of them or that they retain complete frame-by-frame cell coordinates.

**CHARITH value:** We can potentially reuse an existing mathematical model of lateral inhibition, incorporate cell geometry and compare its predictions against measured cellular behavior.

---

### ③ Cross-species neuroblast atlas — August 2026

[Research article](https://www.biorxiv.org/content/10.64898/2026.08.27.747565v1)

**This is the strongest molecular dataset among the six studies.**

I directly inspected the GEO accession and verified the following downloadable file listings.

#### [GEO GSE337265](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE337265)

| File | Size |
|---|---:|
| `GSE337265_raw_matrix_Drosophila_NBs.h5ad` | **1.1 GB** |
| `GSE337265_raw_matrix_Tribolium_NBs.h5ad` | 319.7 MB |
| Brain neuroblast label-transfer annotations | 197.8 KB |

| Biological measurement | Quantity |
|---|---:|
| Drosophila neuroblast nuclei | **32,112** |
| Tribolium neuroblasts | **37,137** |
| Combined | **69,249** |

The associated BioProject describes the cross-species comparison and distinct transcription-factor patterns of brain and ventral nerve cord neuroblasts. [NCBI](https://www.ncbi.nlm.nih.gov/bioproject/1484590?utm_source=chatgpt.com)

#### Additional resources

| Resource | Availability |
|---|---|
| [Processed expression matrices](https://doi.org/10.6084/m9.figshare.33338799) | Author-reported deposit |
| [Raw confocal images](https://doi.org/10.25625/QLDOOT) | Author-reported deposit |
| [Analysis notebooks](https://github.com/SalmonellaIB/Single_cell_neuroblasts) | Returned 404 during inspection |
| [BioProject](https://www.ncbi.nlm.nih.gov/bioproject/1484590) | Verified |

These repositories are identified in the preprint's data and code availability statement. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.08.27.747565v1.full.pdf?utm_source=chatgpt.com#page=52)

#### What can we learn?

- Neuroblast molecular classifications.
- Brain-specific transcription-factor combinations.
- Regional genetic differences.
- Conserved developmental programs.
- Candidate regulatory relationships.

**Critical limitation:** These are destructive sequencing measurements. The same cell cannot be followed through subsequent development using this dataset alone.

Also, the GEO sample metadata emphasize Tribolium, although the Drosophila raw expression matrix is explicitly listed. I verified the fly count-matrix listing, without independently confirming the corresponding fly raw sequencing reads.

---

### ④ Green et al. 2026 — Physical neuroblast ingression

[Full preprint](https://www.biorxiv.org/content/10.64898/2026.08.03.742586v1.full)

This paper contains a genuine physical developmental simulation.

The authors extended an existing open-source framework called **cellGPU**. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.08.03.742586v1.full?utm_source=chatgpt.com)

**[GitHub — cellGPU](https://github.com/sussmanLab/cellGPU)**

| Component | Availability |
|---|---|
| GPU-accelerated cellular simulation | Available |
| Voronoi models | Available |
| Vertex models | Available |
| Tissue elongation extension | Described |
| Neuroblast ingression extension | Described |
| Myosin-dependent mechanics | Described |
| Endocytosis-contractility coupling | Described |
| Authors' complete modified source code | Not located |
| Raw experimental trajectories | Not located |

The paper's simulation implementation starts with 256 cells in a periodic domain and selects five central cells to represent ingressing cells.

This reveals a particularly important opportunity for CHARITH.

**The existing mechanical simulation requires an initial designation of ingressing cells. Green's selection research and Richa's model could potentially supply that designation.**

| Existing mechanical model | Proposed CHARITH integration |
|---|---|
| Designated ingressing cells | Predicted neuroblast selection |
| Initial cell geometry | Developmentally generated geometry |
| Mechanical ingression | Preserve physical simulation |
| Measured ingression duration | Validation target |
| Mutant measurements | Independent mechanism evaluation |

This is a promising integration hypothesis requiring experimental verification.

---

### ⑤ Urbach et al. 2003 — Embryonic brain neuroblast formation

[Published research](https://pubmed.ncbi.nlm.nih.gov/12835378/)

This study is especially valuable because it directly investigates **brain development**, whereas several other studies primarily investigate ventral neuroectoderm.

| Resource | Availability |
|---|---|
| Approximately 100 neuroblasts per hemisphere | Published |
| Neuroblast spatial maps | Published |
| Developmental timing | Published |
| Mitotic domains | Published |
| Proneural gene distribution | Published |
| Original 4D microscopy recordings | No public archive located |
| Machine-readable cell trajectories | No public archive located |
| Simulation code | None located |

The researchers identified differences between brain and trunk neuroblast formation, including regions in which adjacent cells can both become neuroblasts. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/12835378/?utm_source=chatgpt.com)

**CHARITH value:** We could digitize the published developmental maps and use them as anatomical benchmarks.

However, using those same maps both to initialize the simulator and to demonstrate successful prediction would create circular validation.

---

### ⑥ Averbukh et al. 2018 — Temporal neuronal differentiation

[Full research article](https://pmc.ncbi.nlm.nih.gov/articles/PMC6303102/)

This study provides a mathematical model that can potentially be reconstructed even without its original executable code.

The model contains:

- Four ordinary differential equations.
- Seventeen independent parameters.
- Transcription-factor production and degradation.
- Regulatory interactions.
- Experimental mutant constraints.

The study focuses on the well-characterized NB7-1 lineage. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC6303102/?utm_source=chatgpt.com)

#### Verified supplementary resources

| Supplement | Contents |
|---|---|
| [Supplementary file 1](https://doi.org/10.7554/eLife.38631.013) | Mathematical equations and parameters |
| [Supplementary file 2](https://doi.org/10.7554/eLife.38631.014) | Transcription-factor combinations and neuronal fates |
| [Supplementary file 3](https://doi.org/10.7554/eLife.38631.015) | Experimental sample counts |
| [Supplementary file 4](https://doi.org/10.7554/eLife.38631.016) | Parameter ranges |

The temporal model concerns four principal transcription factors.

```mermaid
flowchart LR
    A["Hunchback"] --> B["Krüppel"]
    B --> C["Pdm"]
    C --> D["Castor"]
```

Their changing expression levels contribute to the temporal identity of successive neuronal progeny.

**CHARITH value:** We can independently implement the published equations and test whether they reproduce the documented expression sequences and mutant phenotypes.

The model would require lineage-specific adaptation before application across the entire brain.

---

# 3. Can we combine all six?

## Proposed CHARITH developmental architecture

```mermaid
flowchart TD
    A["Early embryonic neuroectoderm"] --> B["Spatial coordinates and gene expression"]
    B --> C["Green selection model"]
    B --> D["Richa morphology and Notch model"]
    C --> E["Individual neuroblast probability"]
    D --> E
    E --> F["cellGPU physical ingression"]
    F --> G["Updated cell geometry"]
    G --> D
    F --> H["Neuroblast molecular identity"]
    I["32,112 Drosophila expression profiles"] --> H
    H --> J["Averbukh temporal regulation"]
    J --> K["Successive neuronal identities"]
    L["Urbach brain maps"] --> M["Independent anatomical evaluation"]
    H --> M
    K --> N["Future axon and dendrite simulation"]
```

The connection from updated geometry back into the selection model is particularly important. It allows physical development and molecular signaling to influence each other throughout the simulation.

## 4. Compatibility between studies

| Integration | Compatibility | Main difficulty |
|---|---|---|
| Green selection → Richa morphology | **High conceptual compatibility** | Different experimental specimens |
| Richa → Physical ingression | **High conceptual compatibility** | Mapping signaling states into mechanical parameters |
| Physical ingression → Urbach brain atlas | Moderate | Head and trunk developmental differences |
| Urbach → Single-cell atlas | Moderate | Matching named neuroblasts to molecular clusters |
| Single-cell atlas → Averbukh | Moderate to low | Missing lineage-specific temporal measurements |
| Averbukh → Complete neuronal population | Low | Limited validated lineage coverage |
| Neuronal population → Brain connectivity | Insufficient | Axonal guidance and synapse formation data required |

### The most important incompatibility

Consider one hypothetical embryonic cell.

| Measurement | Source | Same biological cell? |
|---|---|---|
| Early *scute* expression | Green | Cell A |
| Notch transcription | Richa | Cell B |
| Physical ingression | Mechanical study | Cell C |
| Transcriptomic identity | Single-cell atlas | Cell D |
| Brain position | Urbach | Cell E |
| Temporal neuronal differentiation | Averbukh | Cell F |

These measurements cannot currently be joined using a shared biological cell identifier.

Machine learning could estimate probabilistic relationships between these datasets. Those inferred relationships would require independent validation.

# 5. What can we realistically simulate?

| Developmental objective | Current feasibility |
|---|---|
| Individual cellular geometry | 🟢 Feasible |
| Notch-mediated lateral inhibition | 🟢 Feasible |
| Probabilistic neuroblast selection | 🟡 Partial |
| Physical neuroblast ingression | 🟡 Requires reconstruction |
| Neuroblast molecular classification | 🟢 Feasible in principle |
| Temporal transcription-factor dynamics | 🟢 Reconstructable |
| Brain-specific neuroblast distribution | 🟡 Experimental |
| Individual neuronal lineage prediction | 🟡 Limited |
| Fertilization to complete brain | 🔴 Insufficient |
| Axonal pathway formation | 🔴 Additional models required |
| Synaptic connectivity | 🔴 Additional models required |
| Functional brain development | 🔴 Additional models required |

# 6. Recommended first experiment for CHARITH

## R007A — Predicting embryonic neuroblast formation

I recommend starting with a smaller simulation that combines selection and physical development.

### Competing models

| Model | Input and mechanism |
|---|---|
| M0 | Random selection |
| M1 | Position alone |
| M2 | Cell geometry alone |
| M3 | Proneural expression alone |
| M4 | Notch lateral inhibition |
| M5 | Position + expression + geometry |
| M6 | Combined molecular and mechanical simulation |
| M7 | Combined simulation with learned error correction |

### Evaluation

| Prediction | Metric |
|---|---|
| Which cell becomes a neuroblast | AUPRC |
| Neuroblast probability | Brier score |
| Neuroblast position | Distance in µm |
| Delamination onset | Error in minutes |
| Neuroblast number | Count error |
| Apical area dynamics | Trajectory error |
| Mutant response | Held-out perturbation accuracy |

Training and evaluation should be separated by embryo. Models requiring jointly measured expression and geometry must wait until compatible measurements are verified.

## 7. Final independent verdict

**Proceed with a partial simulator.**

The strongest discovery from this audit is that we have complementary resources for three developmental processes:

1. **Selection** — Green and Richa.
2. **Physical development** — cellGPU and the neuroblast ingression model.
3. **Molecular identity and differentiation** — the cross-species atlas and Averbukh.

Urbach provides a potential anatomical evaluation target.

The immediate priority is obtaining Green's individual-cell dataset, inspecting Richa's complete experimental archive and locating the modified cellGPU implementation.

The principal bottleneck is now **linked experimental evidence between developmental stages**. Additional GPU capacity can support extensive simulations and parameter searches, but it cannot establish missing biological relationships by itself.