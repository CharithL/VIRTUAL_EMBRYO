# CHARITH — Zenodo research findings

**The most promising discovery is a human neuronal development dataset that connects genetic mutations, protein expression, axonal transport, neurite growth, synapse formation and electrical activity within one experimental system.**

I also found a prenatal primate Patch-seq dataset, a longitudinal learning and structural plasticity model, and several complementary archives that address individual gaps in CHARITH.

Together, these provide a more promising experimental foundation for CHARITH than relying exclusively on developmental cell atlases.

However, I did not find a verified archive containing every measurement from gene regulation through learning in the same developing individual.

## 1. Ten most useful archives for CHARITH

Ranked by biological relevance, measurement compatibility, reproducibility and potential to test developmental predictions.

| Rank | Archive | Organism | What it connects | Priority |
|---:|---|---|---|---|
| **1** | KIF1A axonal trafficking and synaptic development | Human iPSC neurons | Genetics → proteins → growth → synapses → activity | Exceptional |
| **2** | Electrophysiological maturation of the primate prefrontal cortex | Rhesus macaque | Development → gene expression → electrical function | Exceptional |
| **3** | hh_sbi | Mouse | Ion-channel genes → biophysical parameters → electrical activity | Exceptional |
| **4** | Functional and structural spine remodeling during learning | Mouse | Experience → calcium activity → persistent structural changes | Exceptional |
| **5** | Human forebrain organoid spike and RNA-seq data | Human | Gene expression and developing network activity | Very high |
| **6** | Mouse neocortex Patch-seq | Mouse | Gene expression → electrophysiology → neuronal morphology | Very high |
| **7** | Pando brain organoid GRN dataset | Human | Regulatory mechanisms → cell identity | Very high |
| **8** | Axonal remodeling in the developing visual system | Zebrafish | Cellular interactions → wiring → sensory function | Very high |
| **9** | Developmental connectomes | *C. elegans* | Anatomical growth → connectivity maturation | High |
| **10** | Functional limb muscle innervation | Xenopus | Neural differentiation → muscle activation | High |

The KIF1A and prenatal primate datasets deserve particular attention because they directly address relationships that were missing from our previous developmental prediction experiments. [zenodo.org](https://zenodo.org/records/22150245?utm_source=chatgpt.com)

---

# 2. Verified archive inventory

The following tables distinguish files actually listed on Zenodo from components described only in papers or software documentation.

**Verification conventions**

- **Confirmed** means the file appeared in the retrieved deposit listing.
- **Documented** means accompanying documentation identifies the component.
- **Unverified** means the component may exist inside an archive, but its presence was not independently established.
- **NR** means the requested information was unavailable in the retrieved metadata.

Zenodo concept DOIs and individual version DOIs are different identifiers. I have preserved that distinction wherever it could be established. I have not inferred missing concept DOIs from adjacent record numbers.

## 2.1 Record identifiers, versions and licences

| Rank | Zenodo record and DOI | Version | Linked publication | Licence |
|---:|---|---|---|---|
| 1 | [22150245](https://zenodo.org/records/22150245) · External DOI 10.64898/2026.01.14.699478 | August 2026 deposit | [KIF1A and synaptic development](https://doi.org/10.64898/2026.01.14.699478) | NR |
| 2 | [10.5281/zenodo.15243470](https://zenodo.org/records/15243470) | v2 | [Neuron, 2025](https://doi.org/10.1016/j.neuron.2025.04.025) | NR |
| 3 | [10.5281/zenodo.15463046](https://zenodo.org/records/15463046) | v1.0.0 | [Patterns, 2025](https://doi.org/10.1016/j.patter.2025.101323) | GPL-3.0-only |
| 4 | [10.5281/zenodo.20953155](https://zenodo.org/records/20953155) | June 2026 deposit | [Science Advances](https://doi.org/10.1126/sciadv.aec3961) | NR |
| 5 | [10.5281/zenodo.22755004](https://zenodo.org/records/22755004) | v3 | [Communications Biology](https://doi.org/10.1038/s42003-026-11439-7) | CC BY 4.0 |
| 6 | [10.5281/zenodo.3336165](https://zenodo.org/records/3336165) | v1 | [Nature Communications, 2019](https://doi.org/10.1038/s41467-019-12058-z) | NR |
| 7 | [10.5281/zenodo.23668130](https://zenodo.org/records/23668130) | v1 | [Nature, 2023](https://doi.org/10.1038/s41586-022-05279-8) | CC BY 4.0 |
| 8 | [10.5281/zenodo.5894604](https://zenodo.org/records/5894604) | 1.0 | [Nature Neuroscience, 2022](https://doi.org/10.1038/s41593-022-01023-7) | NR |
| 9 | [10.5281/zenodo.5637219](https://zenodo.org/records/5637219) | v1 | [Nature, 2021](https://doi.org/10.1038/s41586-021-03778-8) | NR |
| 10 | [4969430](https://zenodo.org/records/4969430) · [10.5061/dryad.9sj250q](https://doi.org/10.5061/dryad.9sj250q) | v1 | [eLife, 2018](https://doi.org/10.7554/eLife.30693) | CC0 via Dryad |

The linked Zenodo DOIs above are the retrieved record-level identifiers. Separate all-version identifiers remain unverified for most records. The KIF1A record displays the article DOI, while the Xenopus record uses its Dryad identifier. [zenodo.org](https://zenodo.org/records/22150245?utm_source=chatgpt.com)

## 2.2 Actual downloadable files

These are confirmed filenames and sizes from the archive listings. For larger deposits, I have selected the files most useful to CHARITH.

| Rank | Confirmed files | Size | Format |
|---:|---|---:|---|
| 1 | `2025-07-01_KIF1A_qPCR.xls` | 2.1 MB | XLS |
| | `20250325 WB analysis.xlsx` | 19.5 kB | XLSX |
| | `NEURITE LME.xlsx` | 23.7 kB | XLSX |
| | `KIF1A live SVP MT analysis.xlsx` | 27.5 kB | XLSX |
| | `KIF1A SVP Average Velocity all trials.xlsx` | 308.9 kB | XLSX |
| | `20250415 KIF1A SynJ analysis FINAL.xlsx` | 608.5 kB | XLSX |
| | `MEA compiled.xlsx` | 17.4 kB | XLSX |
| | `MEA monoculture.xlsx` | 48.2 kB | XLSX |
| 2 | `data.zip` | 25.6 MB | ZIP |
| | `Processing code for Patch-seq paper.R` | 190.3 kB | R |
| | `Manuscript Figures.R` | 21.2 kB | R |
| | `src.zip` | 36.5 kB | ZIP |
| 3 | `berenslab/hh_sbi-v1.0.0.zip` | 178.6 MB | ZIP/Python |
| 4 | `Matlab_analysis_code-main.zip` | 23.6 kB | ZIP/MATLAB |
| | `Neuron_model_code-main.zip` | 19.2 MB | ZIP/model code |
| 5 | `Indiv_organoids.zip` | 7.6 MB | ZIP |
| | `population_results.zip` | 208.4 MB | ZIP |
| | `analysis_scripts.zip` | 106.1 kB | ZIP |
| | `all_fig_table_data_revision2.xlsx` | 318 kB | XLSX |
| | `RNAseq-results_Heatmap_07.10.24.pdf` | 565.7 kB | PDF |
| 6 | `ephys-patch-seq.zip` | 12.8 GB | ZIP |
| | `ephys-patch-morph.zip` | 14.3 GB | ZIP |
| | `patch-seq-counts.csv` | 13.7 MB | CSV |
| | `patch-seq-rpkms.csv` | 20.9 MB | CSV |
| | `layer4-cells.xlsx` | 11.2 kB | XLSX |
| | `layer4-mice.xlsx` | 25 kB | XLSX |
| | `morphologies.zip` | 73.3 MB | ZIP |
| 7 | `data_python.tar.gz` | 353.2 MB | TAR.GZ |
| | `data_R.tar.gz` | 1.5 GB | TAR.GZ |
| | `patterning_genes.tsv` | 6.5 kB | TSV |
| 8 | `xiao_et_al_dataset.zip` | 9.7 GB | ZIP/HDF5 |
| 9 | `Adult_neuron_3d_models.zip` | 225.2 MB | ZIP |
| | `all_models.blend.zip` | 902.4 MB | Blender |
| | `README.md` | 1.8 kB | Markdown |
| 10 | `Fig2b-e raw images.zip` | 13.5 MB | ZIP/images |
| | `Fig4sup1 imaging control.zip` | 5.5 MB | ZIP/images |
| | `Fig4sup1 imaging d-tubo.zip` | 8.3 MB | ZIP/images |

Sources for the file inventory. [zenodo.org](https://zenodo.org/records/22150245?utm_source=chatgpt.com)

---

# 3. Biological measurement compatibility

This is the most important part of the investigation for CHARITH. Having multiple measurements in the same research paper does not establish that they describe the same biological individual.

| Rank | Organism and developmental age | Sample information | Inputs → outputs | Matching quality |
|---:|---|---|---|---|
| 1 | Human induced neurons, including DIV21–24 | WT and three mutation classes; assay-specific replicates | Genotype, RNA, protein → trafficking, neurites, synapses, MEA | Genotype and experimental group confirmed. Cross-assay cell IDs unverified |
| 2 | Rhesus macaque, prenatal PCD85–155 | 16 animals, 256 Patch-seq cells | RNA and developmental age → action potentials and maturation | Same-cell RNA and electrophysiology |
| 3 | Mouse motor cortex, adult | 955 selected cells | Electrical recordings and gene expression → inferred conductances | Same-cell source measurements, derived model parameters |
| 4 | Mouse frontal association cortex, learning over several days | Exact total NR | Experience and calcium activity → spine survival or elimination | Longitudinal same-spine observations in study; raw archive linkage unverified |
| 5 | Human forebrain organoids, 75–367 days | 49 initial, 45 analysed, 356 active channels | Age and bulk RNA context → network activity | Individual electrical recordings, RNA pairing unverified |
| 6 | Adult mouse sensory cortex, median age approximately 71 days | 110 mapped Patch-seq cells | RNA → electrical and cell-type properties | Same-cell Patch-seq; morphology overlap requires checking |
| 7 | Developing human brain organoids | Vignette subset size and age NR | Regulatory regions and transcription factors → expression | Multimodal analysis supported; exact barcode correspondence unverified |
| 8 | Larval zebrafish, early visual system development | Per-fish directories, total NR | Glial intervention → sensory responses and behaviour | Fish-level imaging identifiers documented |
| 9 | *C. elegans*, birth to adult | Eight developmental connectomes | Anatomical development → changing connectivity | Homologous neurons across separate animals |
| 10 | Xenopus tadpoles, approximately stages 50–57 | Assay-specific counts NR | Motor-neuron maturation → muscle activation | Developmental-stage and experimental-group matching |

Sources include the primary studies and accompanying deposit documentation. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13552237/?utm_source=chatgpt.com)

**DIV** means days in vitro. **PCD** means post-conception day.

---

# 4. Detailed assessment of the ten recommendations

## 1. KIF1A — The strongest new discovery

[Zenodo archive](https://zenodo.org/records/22150245) · [Research paper](https://doi.org/10.64898/2026.01.14.699478)

The researchers used genetically related human iPSC-derived neurons carrying different KIF1A mutations to examine neuronal development.

The archive contains 21 listed spreadsheet files covering multiple biological levels.

| Biological level | Available measurement |
|---|---|
| Genetic | Wild-type and KIF1A variants |
| Molecular | qPCR |
| Protein | Western blot measurements |
| Intracellular transport | Synaptic vesicle precursor movement |
| Physical growth | Neurite outgrowth |
| Connectivity | Synaptic measurements |
| Electrical function | MEA recordings |
| Developmental progression | Measurements across culture maturation |

The study found that different mutations affected trafficking, neurite growth and synaptic development differently. Some variants delayed growth, while another supported outgrowth but disrupted transport dynamics.

Reported measurements include 74 moving vesicle precursors from three independent experiments and 15 axons from three independent experiments for particular analyses. [zenodo.org](https://zenodo.org/records/22150245?utm_source=chatgpt.com)

### Why this matters

```mermaid
flowchart TD
    A[Genetic variation] --> B[RNA and protein expression]
    B --> C[Intracellular transport]
    C --> D[Neurite growth]
    C --> E[Synaptic cargo delivery]
    D --> F[Synapse formation]
    E --> F
    F --> G[Electrical network activity]
```

This provides an experimental system in which several parts of CHARITH's proposed developmental chain can be evaluated together.

**Validation evidence:** Multiple genetically controlled conditions and independent experimental replicates.

**Missing components:** Confirmed cell-by-cell correspondence across assays, continuous lineage tracking, raw live-imaging movies and a predefined forecasting test set.

**Question CHARITH could answer:** Can early molecular and transport abnormalities predict subsequent changes in neuronal growth and electrical maturation?

**Recommendation:** Investigate this archive first.

---

## 2. Prenatal primate electrophysiological maturation

[Zenodo archive](https://zenodo.org/records/15243470) · [Research paper](https://doi.org/10.1016/j.neuron.2025.04.025)

This study is particularly relevant to the original CHARITH objective of allowing functional development to proceed alongside anatomical development.

The researchers collected measurements from prenatal rhesus macaque prefrontal cortex.

| Developmental group | Age |
|---|---|
| 1 | PCD85–90 |
| 2 | PCD95–100 |
| 3 | PCD105–110 |
| 4 | PCD125 |
| 5 | PCD145 |
| 6 | PCD155 |

The study included 16 macaques and 256 Patch-seq cells.

The proportion of sampled neurons capable of generating action potentials increased from approximately 0% in the earliest group to 95% in the latest group. Neuronal morphology also became increasingly complex. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC12331439/?utm_source=chatgpt.com)

### What makes it valuable

- Actual prenatal development.
- Gene expression and electrophysiological measurements from individual cells.
- Several developmental ages.
- Morphological maturation measurements.
- Archived analysis scripts.

**Matching identifiers:** Patch-seq cell identities and animal-level metadata should support hierarchical analysis. The precise column names inside `data.zip` remain unverified.

**Validation evidence:** Observed electrophysiological maturation across six age groups.

**Missing components:** Continuous tracking of individual neurons over prenatal development, a human equivalent and a predefined held-out developmental cohort.

**Question CHARITH could answer:** Can gene expression predict when a developing neuron becomes electrically functional?

This is probably the best direct developmental benchmark discovered in this search.

---

## 3. hh_sbi — Connecting genes to electrical mechanisms

[Zenodo archive](https://zenodo.org/records/15463046) · [GitHub](https://github.com/berenslab/hh_sbi) · [Research paper](https://doi.org/10.1016/j.patter.2025.101323)

This research combines statistical inference with biophysical neuronal simulation.

The authors analysed 955 selected mouse cortical neurons and used simulation-based inference to estimate parameters of Hodgkin–Huxley-type models.

### Documented software components

| File | Purpose | Verification |
|---|---|---|
| `favourite_training_schedule.zip` | Saved inference model-related parameters | GitHub documentation |
| `favourite_training_schedule.pickle` | Extracted saved object | GitHub documentation |
| `full_batch.npz` | Synthetic simulations | External download documented |
| `best_1000_Euclidean_sims.npz` | Selected simulations | External download documented |
| `full_batch_without_rSS.npz` | Alternative synthetic simulations | External download documented |
| `M1_features.pickle` | Electrical feature measurements | GitHub documentation |
| `SmartSeq_cells_AIBS.pickle` | Additional expression data | External download documented |
| `preprocess.ipynb` | Data preprocessing | GitHub documentation |
| `build_simulations.ipynb` | Biophysical simulations | GitHub documentation |

The software documentation identifies Brian2 as a simulation component. Raw electrophysiological recordings have additional external dependencies. [Zenodo](https://zenodo.org/records/15463046?utm_source=chatgpt.com)

```mermaid
flowchart TD
    A[Ion-channel gene expression] --> B[Statistical relationship]
    C[Recorded electrical activity] --> D[Simulation-based inference]
    D --> E[Biophysical parameter estimates]
    B --> E
    E --> F[Neuron simulation]
    F --> G[Predicted electrical behaviour]
```

**Validation evidence:** Electrical recordings constrain the inferred biophysical models.

**Missing components:** A prenatal developmental version, directly measured channel densities and verified inclusion of every pretrained component inside the Zenodo release.

**Question CHARITH could answer:** Can measured gene-expression changes be translated into plausible changes in neuronal electrical behaviour?

This is the strongest candidate for CHARITH's electrical simulation component.

---

## 4. Experience-dependent structural and functional plasticity

[Zenodo archive](https://zenodo.org/records/20953155) · [Research paper](https://doi.org/10.1126/sciadv.aec3961)

This study examined mouse dendritic spines during fear conditioning and extinction using longitudinal structural and functional imaging.

It investigated how calcium activity during experience relates to whether a particular spine survives subsequent remodeling.

The researchers also developed a computational model addressing this relationship. [zenodo.org](https://zenodo.org/records/20953155?utm_source=chatgpt.com)

### Archived components

- MATLAB analysis code.
- Neuronal simulation model code.
- A separate DOI cited by the publication, [10.5281/zenodo.20301802](https://doi.org/10.5281/zenodo.20301802), whose relationship to the inspected release requires further verification.

### Relevance to Hebbian learning

```mermaid
flowchart TD
    A[Experience] --> B[Neural activation]
    B --> C[Local calcium activity]
    C --> D[Spine stabilization or elimination]
    D --> E[Persistent connectivity changes]
    E --> F[Changed future responses]
```

The study provides evidence relevant to activity-dependent structural plasticity. It does not independently establish a universal Hebbian learning rule.

**Matching identifiers:** Longitudinal spine identity in the experiment. The exposed code archive does not establish the presence of the complete raw spine-by-time measurement table.

**Missing components:** Verified raw observations, complete animal counts, and a developmental rather than mature learning context.

**Question CHARITH could answer:** Can experience-dependent neural activity predict which physical connections persist?

---

## 5. Human forebrain organoid RNA and electrical activity

[Zenodo archive](https://zenodo.org/records/22755004) · [Research paper](https://doi.org/10.1038/s42003-026-11439-7)

This is especially relevant to the previous CHARITH organoid experiments.

### Experimental measurements

| Property | Value |
|---|---:|
| Initial organoids | 49 |
| Analysed organoids | 45 |
| Active recording channels | 356 |
| Age range | 75–367 days |
| Median age | 136 days |
| Electrodes per MEA | 8 |
| Sampling frequency | 30 kHz |
| Standard recording duration | 600 seconds |
| Extended duration | 1,800 seconds |

The study included spontaneous spike measurements, network analyses and supporting bulk RNA-seq information.

The investigators also evaluated observed network relationships against shuffled controls. [zenodo.org](https://zenodo.org/records/22755004?utm_source=chatgpt.com)

### Earlier archive versions

| Version | Record |
|---|---|
| Earlier release | [18298694](https://zenodo.org/records/18298694) |
| v2 | [20286251](https://zenodo.org/records/20286251) |
| v3 | [22755004](https://zenodo.org/records/22755004) |

The later release includes RNA-seq material and revised analysis outputs. [zenodo.org](https://zenodo.org/records/22755004?utm_source=chatgpt.com)

### Important limitation

I could confirm the individual organoid archive and RNA heatmap. I could not confirm a numerical RNA count matrix with an identifier corresponding to every electrically recorded organoid.

Therefore, this should currently be classified as:

- **Individual-level electrical data:** Confirmed.
- **Bulk molecular characterization:** Confirmed.
- **Same-organoid RNA-to-electrical pairs:** Unverified.
- **Same-cell RNA-to-electrical pairs:** Unverified.
- **Longitudinal recordings of every organoid:** Unverified.

**Question CHARITH could answer:** Can developmental age and network characteristics predict the emerging electrical organization of human neural tissue?

---

## 6. Mouse Patch-seq — An independent molecular and electrical benchmark

[Zenodo archive](https://zenodo.org/records/3336165) · [Research paper](https://doi.org/10.1038/s41467-019-12058-z) · [GEO GSE134378](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE134378)

This is one of the strongest accessible datasets for testing whether CHARITH can translate molecular information into functional neuronal properties.

It includes:

- RNA count matrices.
- Normalized expression measurements.
- Electrophysiological recordings.
- Reconstructed morphologies.
- Cell metadata.
- Animal metadata.

The publication reports 110 Patch-seq cells mapped to transcriptomic reference populations across sensory regions. [zenodo.org](https://zenodo.org/records/3336165?utm_source=chatgpt.com)

**Matching identifiers:** `layer4-cells.xlsx` and `layer4-mice.xlsx` are promising metadata sources for establishing cell and animal correspondence.

The morphology and Patch-seq electrophysiology archives are separate. Their complete three-way overlap should be established before claiming RNA–morphology–electrical triplets.

**Validation evidence:** Comparison of electrophysiological, transcriptomic and anatomical properties across sensory cortical regions.

**Missing components:** Developmental time series, growing axons and longitudinal functional maturation.

**Question CHARITH could answer:** Does a molecular-to-electrical model generalize to neurons from a different cortical region or independent experiment?

---

## 7. Pando — Gene regulatory mechanisms in human organoids

[Zenodo archive](https://zenodo.org/records/23668130) · [GitHub](https://github.com/quadbio/Pando) · [Research paper](https://doi.org/10.1038/s41586-022-05279-8)

This is a useful discovery for the inherited regulatory component of CHARITH.

Pando models relationships between transcription factors, regulatory regions and downstream gene expression.

The archived example data support both R and Python implementations. The deposit also contains a specific list of genes associated with brain-region patterning. [zenodo.org](https://zenodo.org/records/23668130?utm_source=chatgpt.com)

| Input | Inferred output |
|---|---|
| Transcription-factor expression | Regulatory relationships |
| Candidate binding regions | Regulatory influence |
| Target-gene expression | Gene modules |
| Patterning genes | Regional differentiation mechanisms |

**Validation evidence:** The associated research includes experimental investigation of regulatory relationships. The vignette deposit itself has not been established as containing the complete perturbation evaluation set.

**Missing components:** Verified fitted regulatory network, predefined held-out conditions, electrical measurements and a continuous physical growth model.

**Question CHARITH could answer:** Can inferred inherited regulatory relationships explain the emergence of different neural cell identities?

---

## 8. Zebrafish axonal remodeling and sensory function

[Zenodo archive](https://zenodo.org/records/5894604) · [Research paper](https://doi.org/10.1038/s41593-022-01023-7)

This research investigated how oligodendrocyte precursor cells influence axonal remodeling and development of the visual system.

The archive documentation describes three experimental groups of data.

| Directory | Measurements |
|---|---|
| `freely_swimming` | Motor behaviour |
| `OMR` | Optomotor responses |
| `receptive_field_imaging` | Visual response imaging |

Additional documented files include:

- `data_from_suite2p_unfiltered.h5`
- `anatomy.mask`
- `manual_alignment_offsets.h5`

The imaging data are organized into individual fish directories, with anatomical masks and fluorescent traces. [zenodo.org](https://zenodo.org/records/5894604?utm_source=chatgpt.com)

**Matching identifiers:** Individual fish directories are documented for receptive-field imaging. The relationship between each behavioural fish and imaging fish remains unverified.

**Validation evidence:** Experimental comparison between control and cellular-ablation conditions.

**Missing components:** Confirmed longitudinal branch identities, synapse-by-synapse fate labels and a complete molecular expression matrix.

**Question CHARITH could answer:** Can local cellular interactions during physical development predict changes in sensory function?

---

## 9. Developmental connectomics in *C. elegans*

[Zenodo archive](https://zenodo.org/records/5637219) · [Research paper](https://doi.org/10.1038/s41586-021-03778-8)

Witvliet and colleagues reconstructed eight nervous systems spanning development from birth to adulthood.

The developmental connectomes cover 225 neurons in the reconstructed region.

The Zenodo deposit provides 3D anatomical assets and Blender models. [zenodo.org](https://zenodo.org/records/5637219?utm_source=chatgpt.com)

### Why this is useful

Unlike many vertebrate developmental datasets, identifiable corresponding neurons can be compared across animals and developmental stages.

| Measurement | Status |
|---|---|
| Developmental connectivity in study | Available |
| Anatomical 3D models in deposit | Confirmed |
| Identifiable corresponding neurons | Supported |
| Same animal followed throughout development | No |
| Raw adjacency matrices in inspected listing | Unverified |
| Longitudinal synapse formation events | Unverified |
| Molecular measurements | Missing from inspected archive |

**Validation evidence:** Multiple reconstructed developmental nervous systems.

**Question CHARITH could answer:** Can earlier neural geometry and connectivity predict later-stage connectivity better than a simple growth baseline?

The corresponding connectivity tables should be located and validated separately before registering this as a forecasting benchmark.

---

## 10. Xenopus functional neuromuscular development

[Zenodo archive](https://zenodo.org/records/4969430) · [Dryad](https://doi.org/10.5061/dryad.9sj250q) · [Research paper](https://doi.org/10.7554/eLife.30693)

This study investigated how motor neurons begin activating developing limbs during Xenopus metamorphosis.

An important finding is that functional innervation can emerge before the mature cholinergic transmitter phenotype is established.

The deposit includes raw imaging data and experimental control conditions. [zenodo.org](https://zenodo.org/records/4969430?utm_source=chatgpt.com)

### Implications for CHARITH

A developing simulated organism may acquire early functional capabilities while its neural components are still differentiating.

That supports our previous decision to allow anatomical and functional development to proceed concurrently.

**Validation evidence:** Developmental observations and experimental pharmacological comparisons.

**Missing components:** Calibrated force measurements, continuous motor-neuron trajectories, synchronized molecular profiles and complete neuromuscular simulation parameters.

**Question CHARITH could answer:** Can immature neural circuits produce functional movement before reaching their mature molecular identity?

---

# 5. Additional valuable archives

## 11. Direct muscle activation and force measurements

[Zenodo 23733907](https://zenodo.org/records/23733907) · [Research paper](https://doi.org/10.3389/fbioe.2025.1628679)

This is the clearest directly paired muscle activation and force dataset discovered during the search.

| Property | Details |
|---|---|
| Organism | Human, chronic stroke survivors |
| Participants | 3 |
| Trials | 376 |
| EMG channels | 13 muscles |
| Force/torque channels | 6 |
| Sampling frequency | 1 kHz |
| Format | MATLAB v7 |
| Licence | CC BY 4.0 |
| Version | 1.0 |

| File | Size |
|---|---:|
| `P01.zip` | 97.7 MB |
| `P02.zip` | 130.2 MB |
| `P03.zip` | 100.5 MB |
| `README.md` | 17.6 kB |

Each trial contains EMG, force, torque, task-state and trial metadata. Participant files include calibration information.

**Matching quality:** Strong. Participant, session, block, trial and sampled time provide a documented basis for joining observations.

Its principal limitation is the adult clinical context. It cannot directly establish embryonic muscle parameters. [zenodo.org](https://zenodo.org/records/23733907?utm_source=chatgpt.com)

**CHARITH application:** Validate the mathematical relationship between muscle activation and generated force.

---

## 12. DeepD3 — Actual trained neural network weights

[Zenodo 7590705](https://zenodo.org/records/7590705) · [Research paper](https://doi.org/10.1371/journal.pcbi.1011774)

This was one of the clearest discoveries of actual archived trained model files.

| Confirmed model | Size |
|---|---:|
| `DeepD3_8F.h5` | 2.5 MB |
| `DeepD3_8F_94nm.h5` | 2.5 MB |
| `DeepD3_16F.h5` | 9 MB |
| `DeepD3_16F_94nm.h5` | 9 MB |
| `DeepD3_32F.h5` | 35 MB |
| `DeepD3_32F_94nm.h5` | 35 MB |

- Record version: 0.1.0.
- Model family DOI cited by the paper: [10.5281/zenodo.7590704](https://doi.org/10.5281/zenodo.7590704).
- Companion data DOI: [10.5281/zenodo.7590772](https://doi.org/10.5281/zenodo.7590772).
- Architecture variants differ in capacity and image resolution.
- Licence and complete companion evaluation file inventory remain unverified. [zenodo.org](https://zenodo.org/records/7590705?utm_source=chatgpt.com)

**CHARITH application:** Automatically measure dendritic spines in microscopy datasets to construct structural observations for validation.

DeepD3 is an observation-extraction model. It does not itself forecast developmental growth.

---

## 13. Drosophila molecular regulation of synaptic growth

[Zenodo 4955531](https://zenodo.org/records/4955531) · [Dryad](https://doi.org/10.5061/dryad.9f1p2) · [Research paper](https://doi.org/10.1371/journal.pone.0151621)

This deposit examines Syndecan-mediated regulation of neuromuscular synapse growth in third-instar Drosophila larvae.

Confirmed examples include:

| Filename | Size |
|---|---:|
| `24B Sdc RNAi Sdc and FasII.tif` | 333.5 kB |
| `24bflsdcpbs3.tif` | 420.1 kB |
| `24Bsdcdeltac1pbs13.tif` | 378.1 kB |
| `24Bsdcdeltac2pbs11.tif` | 428.7 kB |
| `24bsdcdeltacytopbs5.tif` | 467.7 kB |

The research examines the relationship between molecular perturbations and synapse morphology. [zenodo.org](https://zenodo.org/records/4955531?utm_source=chatgpt.com)

**Matching quality:** Experimental condition and image-level matching. Individual longitudinal synapse tracking remains unverified.

**CHARITH application:** Test whether molecular information improves predictions of synaptic growth beyond geometric information.

This provides a useful complementary investigation following our previous fruit-fly benchmark difficulties.

---

## 14. Zebrafish spinal-cord proteomics

[Zenodo 17735080](https://zenodo.org/records/17735080) · [Research paper](https://doi.org/10.1038/s41467-023-42339-7)

This archive contains proteomics data collected two days after spinal-cord injury.

| File | Size |
|---|---:|
| `proteinGroups.txt` | 66.3 MB |
| `20201009_coreQEP2_NiKr_LC12-18_SA_Orbi3672_Sample12_B.raw` | 2 GB |
| `20201009_coreQEP2_NiKr_LC12-18_SA_Orbi3672_Sample12_C.raw` | 2.6 GB |

Version v1, CC BY 4.0. [zenodo.org](https://zenodo.org/records/17735080?utm_source=chatgpt.com)

This could inform exploratory studies of protein changes associated with axonal regeneration.

It is an injury-regeneration dataset. Developmental equivalence and matching with individual growing axons have not been established.

---

# 6. Investigation of the originally requested models

Several candidate models have useful software and publication records, although their Zenodo deposits have differing levels of verification.

| Model | Located material | Archived weights or parameters | Verdict |
|---|---|---|---|
| Dynamic Landscape Analysis | Zenodo DOI, GitHub, companion data references | Model inference code documented; fitted files unverified | Highly promising |
| RiboNN | Multiple Zenodo identifiers, software repository | Weight licensing and software documented; deposit contents unverified | Highly promising |
| hh_sbi | Zenodo release and GitHub | Saved inference component documented | Strongest verified simulation candidate |
| CellTRIP | Zenodo DOI and GitHub | Trained policies unverified | Promising |
| Devo | Arc Institute project | Zenodo checkpoint unverified | Further investigation |
| CytoBridge | GitHub and documentation | Zenodo checkpoint unverified | Further investigation |
| Pando | Zenodo example datasets | Fitted GRN unverified | Useful immediately for analysis |
| DeepD3 | Six HDF5 model files | Confirmed | Ready for extraction evaluation |

## Dynamic Landscape Analysis

- [Zenodo 15584010](https://doi.org/10.5281/zenodo.15584010)
- [GitHub](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-)
- [Published research](https://doi.org/10.1371/journal.pbio.3003953)

The development project includes single-cell RNA analysis, flow cytometry analysis, global model simulation and parameter inference.

The authors' documentation references:

- `NeuralEarly_celltype.h5ad`
- `Human_celltype.h5ad`
- `requirements.txt`

The research also points to Figshare companion deposits, including [31342810](https://doi.org/10.6084/m9.figshare.31342810) and [31342816](https://doi.org/10.6084/m9.figshare.31342816).

I could confirm these references through publication and repository documentation. The complete Zenodo file listing and fitted parameter posterior inventory were unavailable. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13588503/?utm_source=chatgpt.com)

**Importance:** This remains a particularly relevant candidate for predicting transitions between neural progenitor identities.

## RiboNN

[Research paper](https://doi.org/10.1038/s41587-025-02712-x)

I located six associated Zenodo identifiers through indexed research-software metadata.

| Associated DOI |
|---|
| [10.5281/zenodo.15360345](https://doi.org/10.5281/zenodo.15360345) |
| [10.5281/zenodo.15360346](https://doi.org/10.5281/zenodo.15360346) |
| [10.5281/zenodo.15375573](https://doi.org/10.5281/zenodo.15375573) |
| [10.5281/zenodo.17251928](https://doi.org/10.5281/zenodo.17251928) |
| [10.5281/zenodo.17257104](https://doi.org/10.5281/zenodo.17257104) |
| [10.5281/zenodo.17258709](https://doi.org/10.5281/zenodo.17258709) |

A separate model-weights licence is referenced in the software repository.

The exact version relationships, weights filenames, sizes and archived test sets could not be verified from the accessible deposit pages. [explore.openaire.eu](https://explore.openaire.eu/search/software?pid=10.5281%2Fzenodo.15360345\&utm_source=chatgpt.com)

RiboNN predicts translation efficiency from mRNA sequence. CHARITH would still require additional information about transcript abundance, protein degradation, localization and developmental context to estimate local protein concentrations.

## CellTRIP

- [Zenodo 23878893](https://doi.org/10.5281/zenodo.23878893)
- [GitHub](https://github.com/daifengwanglab/CellTRIP)
- [Nature Computational Science paper](https://doi.org/10.1038/s43588-026-01102-w)

The paper identifies a Zenodo archive containing associated datasets.

Its evaluation includes mouse cortical spatial information, perturbation measurements, simulated cell dynamics and Drosophila developmental data. The paper also identifies external validation resources, including GSE71585. [nature.com](https://www.nature.com/articles/s43588-026-01102-w?utm_source=chatgpt.com)

**Potential application:** Learn how cells change their state and interact with neighbouring cells.

**Outstanding issue:** I could not verify the Zenodo checkpoint inventory or whether the archive contains trained reinforcement-learning policies.

## Devo and CytoBridge

The searches recovered the [Devo project](https://arcinstitute.org/news/devo) and [CytoBridge documentation](https://cytobridge.readthedocs.io/en/latest/index.html), along with the [CytoBridge repository](https://github.com/zhenyiizhang/CytoBridge).

A sufficiently identifiable Zenodo record containing their trained checkpoints, developmental evaluation splits and accompanying model parameters was not established during this investigation.

They should remain candidates in CHARITH's research inventory.

---

# 7. Which missing biological relationships have we actually found?

| Required relationship | Best discovery | Evidence strength |
|---|---|---|
| Regulatory mechanism → cell identity | Pando, Dynamic Landscape Analysis | Strong candidate |
| RNA sequence → translation efficiency | RiboNN | Strong candidate |
| RNA → protein in developing neurons | KIF1A | Experimental group-level |
| RNA and protein in the same growth-cone compartment | Poulopoulos research | Compartment-level evidence |
| Protein transport → neuronal growth | KIF1A | Strong experimental evidence |
| Molecular signals → subsequent growth | KIF1A, Syndecan | Experimental-condition evidence |
| Physical interactions → sensory organization | Xiao zebrafish | Strong experimental evidence |
| Gene expression → electrical function | Primate and mouse Patch-seq | Same-cell evidence |
| Electrical function → biophysical parameters | hh_sbi | Model-based inference |
| Synapse formation → later branch survival | No fully verified archive | Major gap |
| Experience → lasting wiring changes | Mouse spine remodeling | Longitudinal evidence |
| Neural development → muscle activation | Xenopus | Developmental evidence |
| Muscle activation → physical force | Human EMG dataset | Direct synchronized evidence |
| Anatomical growth → connectivity | *C. elegans* | Cross-sectional developmental evidence |
| All mechanisms in one developing individual | None verified | Major gap |

## Growth-cone RNA and protein measurements

A particularly relevant research lead is:

**[Subcellular transcriptomes and proteomes of developing axon projections in the cerebral cortex](https://doi.org/10.1038/s41586-018-0847-y)** — Poulopoulos and colleagues.

The researchers isolated developing axonal growth cones and investigated their transcriptomes and proteomes.

This is valuable because whole-cell gene expression may poorly represent the molecular conditions at the actively growing end of an axon. [nature.com](https://www.nature.com/articles/s41586-018-0847-y?utm_source=chatgpt.com)

However, a verified Zenodo archive containing jointly identified individual growth cones, their RNA, protein measurements and subsequent trajectories was not located.

This remains a priority search target.

---

# 8. What is actually reproducible?

| Archive | Downloadable measurements | Source code | Trained model files | Fitted parameters | Explicit held-out dataset |
|---|---|---|---|---|---|
| KIF1A | Yes | Unverified | — | Unverified | Unverified |
| Primate Patch-seq | Yes | Yes | — | Unverified | Unverified |
| hh_sbi | Partial/external | Yes | Documented | Documented | Unverified |
| Spine remodeling | Raw data unverified | Yes | Unverified | Unverified | Unverified |
| Human organoid | Yes | Yes | — | Unverified | Unverified |
| Mouse Patch-seq | Yes | External/NR | — | — | Unverified |
| Pando | Example data | GitHub | Unverified | Unverified | Unverified |
| Zebrafish | Yes | External | — | — | Unverified |
| *C. elegans* | 3D models | External/NR | — | — | Unverified |
| Xenopus | Images | NR | — | — | Unverified |
| DeepD3 | Companion reference | Yes | **Confirmed** | **Confirmed weights** | Companion requires inspection |

**The distinction between validation evidence and a reusable evaluation dataset is important.** An article can demonstrate a model's accuracy without releasing the exact independent samples or split assignments needed to reproduce that evaluation.

I could not verify a predefined, independently held-out developmental forecasting set across the ten main archives.

---

# 9. Recommended CHARITH architecture based on these findings

The archives suggest a modular developmental simulator in which molecular, anatomical and electrical states evolve together.

```mermaid
flowchart TD
    A[Inherited regulatory state]
    A --> B[Pando and DLA]
    B --> C[Gene expression]
    C --> D[RiboNN and protein dynamics]
    D --> E[Transport and physical growth]
    D --> F[Ion-channel maturation]
    E --> G[Neural geometry and connectivity]
    F --> H[Electrical activity]
    G --> H
    H --> I[Muscle activation]
    I --> J[Movement and sensory feedback]
    J --> H
    H --> K[Activity-dependent plasticity]
    K --> G
    K --> C
```

| CHARITH component | Research resources |
|---|---|
| Regulatory development | Pando, Dynamic Landscape Analysis |
| Translation | RiboNN |
| Protein transport and growth | KIF1A |
| Physical development | Existing CHARITH growth models |
| Cellular interactions | CellTRIP, Xiao zebrafish |
| Electrical maturation | Primate Patch-seq, hh_sbi |
| Connectivity development | Witvliet, existing Ferrario research |
| Muscle activation | Xenopus, EMG-force archive |
| Structural learning | Mouse dendritic spine remodeling |
| Measurement extraction | DeepD3 |

This is a proposed integration architecture. The individual components have not been demonstrated to share compatible biological states, units or timescales.

---

# 10. Recommended next experiments

I would organize the next CHARITH investigation into four independent benchmarks.

| Experiment | Primary dataset | Prediction question | Proposed independent evaluation |
|---|---|---|---|
| **A — Functional maturation** | Prenatal primate Patch-seq | When does a neuron become electrically active? | Hold out animals and developmental ages |
| **B — Molecular growth** | KIF1A | Can molecular and transport measurements predict later growth and synapses? | Hold out genetic conditions or experimental batches |
| **C — Electrical mechanism** | hh_sbi and mouse Patch-seq | Can molecular information predict electrical characteristics? | Independent animals and cortical regions |
| **D — Structural learning** | Mouse spine remodeling | Can neural activity predict persistent structural connectivity changes? | Hold out animals and future imaging sessions |

Each benchmark should retain simple comparison methods, including age-only prediction, linear regression, persistence and population averages where appropriate.

Our earlier CHARITH experiments demonstrated why these comparisons matter. Additional biological complexity must earn its place by improving predictions on unseen observations.

---

# 11. Unsuccessful searches and access limitations

| Search target | Outcome |
|---|---|
| Dynamic Landscape Analysis fitted posterior files | DOI and documentation found. Complete file inventory unverified |
| RiboNN archived model weights | Multiple identifiers found. Exact files unverified |
| CellTRIP trained policies | Dataset DOI found. Checkpoint listing unavailable |
| Devo Zenodo checkpoint | No verified record recovered |
| CytoBridge Zenodo checkpoint | No verified record recovered |
| Growth-cone RNA, protein and later growth in the same tracked unit | Relevant publication found. Complete matched archive unresolved |
| Drosophila R7 synapse formation and branch-fate archive | No qualifying Zenodo record verified |
| LPLC2–GF independent developmental replication | No qualifying archive verified |
| Human organoid numerical RNA matrix paired with individual MEA IDs | RNA heatmap confirmed. Pairing unresolved |
| Complete developmental connectome matrices in Witvliet deposit | 3D assets confirmed. Matrix files unverified |
| Embryonic muscle activation and calibrated force | Adult paired data located. Embryonic equivalent unresolved |
| Full molecular-to-learning longitudinal organism dataset | No qualifying archive verified |

Several direct Zenodo page requests were inaccessible through the retrieval service. I recovered a number of their actual listings through indexed Zenodo pages, publication documentation and companion repositories. This was a public archive investigation rather than an exhaustive Zenodo API enumeration.

No large datasets were downloaded. No models were executed. Compressed file contents, internal sample identifiers and checksums were not independently audited.

---

# Final verdict for CHARITH

**This investigation is promising.**

The most consequential findings are:

1. **KIF1A** provides a human experimental connection between molecular abnormalities, physical neural growth, synapse formation and electrical function.
2. **Prenatal primate Patch-seq** provides real developmental measurements of the emergence of electrical function.
3. **hh_sbi** provides a computational mechanism for estimating biophysical neuronal properties.
4. **Mouse spine remodeling** provides a connection between experience and persistent anatomical changes.
5. **Human organoid recordings** provide a network-level functional benchmark.

These discoveries address several missing relationships from our earlier experiments.

The remaining central challenge is establishing reliable transitions between these biological levels using compatible measurements and independent validation.

**My recommendation is to prioritize the KIF1A and prenatal primate Patch-seq archives for the next CHARITH benchmark.** They offer the strongest opportunity to determine whether molecular development can predict subsequent anatomical and functional maturation before we attempt a larger integrated simulation.