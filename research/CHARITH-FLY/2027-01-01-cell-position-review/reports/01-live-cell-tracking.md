# CHARITH — Drosophila live-cell tracking dataset search

I found **two particularly promising tracking datasets and a large developmental imaging atlas** through searches of PubMed, Zenodo, GitHub, bioRxiv and associated research repositories.

The most important discovery is an alternative distribution of **Amat et al.’s original tracking data**, which was missing from our previous investigation.

## 1. Amat et al. (2014) — Original tracking data located

The **Virtual Embryo Zoo**, maintained by the Royer Group at Chan Zuckerberg Biohub, hosts tracking data attributed directly to Amat et al. (2014).

| Property | Details |
|---|---|
| Species | Drosophila melanogaster |
| File | `tracks_drosophila_bundle.zarr.zip` |
| Size | 44.7 MB |
| Format | Zarr compressed archive |
| Tracking | Performed by the original authors |
| Interactive visualization | Available |
| Complete 295-neuroblast annotation | Unconfirmed |
| Independent embryos | Unconfirmed |

The repository explicitly identifies the original publication and tracking authors. [Virtual Embryo Zoo](https://virtual-embryo-zoo.sf.czbiohub.org/dataset/drosophilam?utm_source=chatgpt.com)

**Download and inspection**

- [Direct tracking dataset download — 44.7 MB](https://d1ph6anzs0iv1p.cloudfront.net/royerlab/zoo/Drosophila/tracks_drosophila_bundle.zarr.zip)
- [Virtual Embryo Zoo — dataset page and interactive viewer](https://virtual-embryo-zoo.sf.czbiohub.org/dataset/drosophilam)
- [GitHub — inTRACKtive](https://github.com/royerlab/inTRACKtive)
- [GitHub — tracking file format specification](https://github.com/royerlab/inTRACKtive/blob/main/public/docs/file_format.md)

**Important limitation:** I located the direct archive URL, but the research interface could not retrieve the binary archive for inspection. We therefore cannot yet establish whether it contains the curated `NervousSystem.mat` equivalent or the broader automated tracking reconstruction.

This is nevertheless our strongest new lead for recovering the original data.

---

## 2. Heidelberg Drosophila Cell Tracking Dataset

**This is the strongest independent alternative I found for testing movement and division prediction.**

The Heidelberg Collaboratory for Image Processing provides manually annotated cell lineages from a developing Drosophila embryo during gastrulation.

| Property | Details |
|---|---|
| Imaging | Light-sheet microscopy |
| Developmental period | Gastrulation |
| Dimensions | 3D + time |
| Cells per frame | Approximately 800 |
| Time points | 100 |
| Approximate cell observations | 80,000 |
| Manual tracking | Yes |
| Cell division relationships | Yes |
| Segmentation | Available |
| Raw microscopy | Available |
| File formats | HDF5 and TIFF |
| Neuroblast identities | Unconfirmed |
| Embryos described | One |

The dataset includes dense manual lineage annotations, with multiple tracks connected through cell divisions. [hci.iwr.uni-heidelberg.de](https://hci.iwr.uni-heidelberg.de/benchmarks/Drosophila_Cell_Tracking?utm_source=chatgpt.com)

**Resources**

- [Dataset and downloads — Heidelberg](https://hci.iwr.uni-heidelberg.de/benchmarks/Drosophila_Cell_Tracking)
- [GitHub — ilastik tracking software](https://github.com/ilastik/ilastik)

### Importance for CHARITH

This dataset could support learning and evaluating:

- Three-dimensional nuclear migration
- Cell division timing
- Daughter-cell displacement
- Local cellular interactions
- Cell shape and movement relationships
- Lineage reconstruction accuracy

Unlike the Amat archive, its manual tracking and division annotations are explicitly documented.

---

## 3. DynamicAtlas — 478 Drosophila embryo recordings

**Mitchell et al. — DynamicAtlas: A morphodynamic atlas for Drosophila development**

This is particularly important for addressing our biological replication problem.

The repository contains 478 whole-embryo light-sheet microscopy recordings across 18 genotypes, covering developmental stages 6–9. [zenodo.org](https://zenodo.org/records/14285126?utm_source=chatgpt.com)

| Property | Details |
|---|---|
| Recordings | 478 |
| Genotypes | 18 |
| Developmental stages | 6–9 |
| Whole-embryo imaging | Yes |
| Tissue movement measurements | Yes |
| Genetic perturbations | Available |
| Temporal registration | Available |
| Individual cell lineage trees | Not established |
| Data size | 170.81 GB, December 2024 release |
| Analysis software | MATLAB and Python resources |

Most live datasets include tissue movement measurements obtained through particle image velocimetry (PIV). [datadryad.org](https://datadryad.org/dataset/doi:10.25349/D9WW43?utm_source=chatgpt.com)

**Resources**

- [Nature Methods publication](https://www.nature.com/articles/s41592-025-02897-8)
- [Zenodo — complete atlas record](https://zenodo.org/records/14285126)
- [Dryad — full dataset](https://doi.org/10.25349/D9WW43)
- [Zenodo — demonstration dataset](https://doi.org/10.5281/zenodo.14792464)
- [GitHub — DynamicAtlas](https://github.com/npmitchell/dynamicAtlas)
- [bioRxiv — original preprint](https://doi.org/10.1101/2022.05.26.493584)

The GitHub repository includes instructions for accessing both the demonstration and full datasets. [GitHub](https://github.com/npmitchell/dynamicAtlas?utm_source=chatgpt.com)

### Importance for CHARITH

DynamicAtlas could help answer questions that the Amat dataset alone cannot resolve.

- How consistent are developmental movements across embryos?
- How much biological variation exists in tissue movement?
- Can movement rules learned from normal embryos predict mutant development?
- Does local cell movement depend on larger-scale tissue deformation?

However, 478 recordings should not automatically be counted as 478 independent, comparable embryos. We need to inspect specimen identifiers, imaging channels, genotypes and recording metadata.

---

## 4. Additional live microscopy datasets

### 4.1. Drosophila embryogenesis — 500-timepoint light-sheet dataset

A Zenodo release provides a four-dimensional reconstruction of early Drosophila embryogenesis using fluorescently labelled nuclei.

| Property | Details |
|---|---|
| Time points | 500 |
| Duration | 4 hours 10 minutes |
| Approximate interval | 30 seconds |
| Starting stage | Cellular blastoderm |
| Imaging | Multiview light-sheet |
| Representation | 3D Gaussian splats |
| Persistent cell identities | Unconfirmed |
| Parent–daughter annotations | Unconfirmed |

[Zenodo — 500-timepoint Drosophila embryogenesis](https://zenodo.org/records/22804386)

The representation was fitted independently at successive time points. Persistent biological cell identities would require verification. Its independence from the original Keller laboratory recordings is also unresolved. [zenodo.org](https://zenodo.org/records/22804386?utm_source=chatgpt.com)

### 4.2. Janelia Digital Embryo — Neuroblast and epidermoblast lineages

The earlier SiMView imaging project provides recordings demonstrating reconstructed cell lineages.

Of particular interest is **Movie 11**, which displays three neuroblasts, one epidermoblast and their descendants within a developing embryo. [Janelia Research Campus](https://digital-embryo.janelia.org/digitalembryo.html?utm_source=chatgpt.com)

- [Janelia Digital Embryo — recordings and supplementary materials](https://digital-embryo.janelia.org/digitalembryo.html)

This could provide useful visual validation of neuroblast behaviour, although I have not established the availability of the underlying numerical trajectories or biological independence from Amat.

---

## 5. PubMed and bioRxiv — Neuroblast-specific experimental evidence

These studies deserve attention because they investigate the biological mechanisms responsible for neuroblast movement, emergence and lineage formation.

| Study | Experimental information | CHARITH application |
|---|---|---|
| [Myosin II promotes the anisotropic loss of the apical domain during Drosophila neuroblast ingression (2017)](https://pubmed.ncbi.nlm.nih.gov/28363972/) | Neuroblast ingression and cellular contraction | Learn mechanisms governing neuroblast emergence |
| [Neuroblast ingression independent of tissue fluidity (2026 preprint)](https://doi.org/10.64898/2026.08.03.742586) | Mutant experiments and mathematical modelling | Test movement mechanisms under perturbations |
| [Analysis of complete neuroblast cell lineages via DiI labeling (2014)](https://pubmed.ncbi.nlm.nih.gov/24048925/) | Experimental identification of neuroblast descendants | Validate predicted ancestry |
| [Reconstruction of complete neuroblast cell lineages via DiI labeling (2019)](https://pubmed.ncbi.nlm.nih.gov/31552652/) | Embryonic brain lineage reconstruction | Validate descendant identities |
| [Molecular markers for identified neuroblasts (2003)](https://pubmed.ncbi.nlm.nih.gov/12835380/) | Molecular identification of neuroblast populations | Connect molecular state with anatomical identity |
| [Live-cell imaging and automated 4D analysis of neuroblast lineages (2013)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3832664/) | Four-dimensional lineage analysis | Investigate asymmetric division and tracking methods |

These are experimental and methodological resources. I have not confirmed downloadable numerical tracking tables for each study. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/28363972/?utm_source=chatgpt.com)

### Particularly important discovery — 2026 bioRxiv preprint

The recent neuroblast ingression study investigates whether neuroblast internalization depends on surrounding tissue fluidity.

The researchers experimentally disrupted tissue intercalation and germ-band extension and examined the role of:

- Myosin anisotropy
- Cellular contractility
- Endocytosis
- Tissue fluidity
- Neuroblast ingression rates

They also incorporated cellular mechanisms into a mathematical model. [biorxiv.org](https://www.biorxiv.org/content/10.64898/2026.08.03.742586v1.full?utm_source=chatgpt.com)

**This is especially relevant to CHARITH Question A** because it provides candidate mechanisms that could explain why particular cells leave the neuroectoderm and become internalized during development.

---

## 6. Relevant GitHub repositories

| Repository | Function | Priority |
|---|---|---|
| [royerlab/inTRACKtive](https://github.com/royerlab/inTRACKtive) | Explore and visualize large-scale cell trajectories | Very high |
| [npmitchell/dynamicAtlas](https://github.com/npmitchell/dynamicAtlas) | Align developmental recordings across embryos | Very high |
| [ilastik/ilastik](https://github.com/ilastik/ilastik) | Segmentation and tracking | High |
| [FlyNeuroAtlas/DevSeqVNC](https://github.com/FlyNeuroAtlas/DevSeqVNC) | Developmental molecular atlas of the ventral nerve cord | High |
| [Flysta3D/multi_omics_atlas](https://github.com/Flysta3D/multi_omics_atlas) | Spatial and molecular developmental data analysis | High |
| [rajewsky-lab/distmap](https://github.com/rajewsky-lab/distmap) | Spatial mapping of gene-expression data | Supporting |

The molecular repositories provide complementary information for investigating developmental identity. Their inclusion does not establish that molecular measurements and live trajectories come from the same cells. [GitHub](https://github.com/royerlab/inTRACKtive/blob/main/README.md?utm_source=chatgpt.com)

---

## 7. Comparative evidence matrix

**Legend:** ✅ Documented · 🟡 Partial or unconfirmed · ❌ Not supplied by the described data product

| Dataset | Individual movement | Division ancestry | Neuroblast identity | Molecular information | Multiple recordings |
|---|---|---|---|---|---|
| Original `NervousSystem.mat` | ✅ | ✅ | ✅ | ❌ | 🟡 |
| Virtual Embryo Zoo — Amat | ✅ | 🟡 | 🟡 | ❌ | 🟡 |
| Heidelberg tracking | ✅ | ✅ | 🟡 | ❌ | ❌ |
| DynamicAtlas | 🟡 | ❌ | 🟡 | 🟡 | ✅ |
| Zenodo 500-timepoint | 🟡 | 🟡 | 🟡 | ❌ | ❌ |
| Janelia SiMView Movie 11 | ✅ | ✅ | ✅ | ❌ | 🟡 |
| Flysta3D | ❌ | ❌ | 🟡 | ✅ | ✅ |
| DiI lineage studies | 🟡 | ✅ | ✅ | 🟡 | 🟡 |

These resources should be deduplicated at the original specimen level before counting independent biological evidence.

## 8. How these datasets could work together for CHARITH

```mermaid
flowchart TD
    A["Flysta3D molecular states"]
    B["Amat and Heidelberg cell trajectories"]
    C["DynamicAtlas tissue movement"]
    D["Neuroblast perturbation experiments"]

    A --> E["Estimate developmental identity"]
    B --> F["Learn movement and division"]
    C --> G["Estimate tissue deformation"]
    D --> H["Constrain cellular mechanisms"]

    E --> I["Virtual developing embryo"]
    F --> I
    G --> I
    H --> I

    I --> J["Predict future positions and lineages"]
    J --> K["Validate on independent embryos"]
```

The molecular-to-movement connection remains a hypothesis requiring experimental validation.

## 9. Updated feasibility verdict

| CHARITH research objective | Current assessment |
|---|---|
| Reconstruct individual cellular movement | **Strongly supported** |
| Learn short-term 3D movement rules | **Feasible to investigate** |
| Learn cell division timing | **Feasible to investigate** |
| Learn parent–daughter spatial relationships | **Feasible to investigate** |
| Estimate collective tissue movement | **Strongly supported** |
| Investigate mechanisms of neuroblast emergence | **Promising** |
| Validate tissue movement across embryos | **Promising** |
| Validate neuroblast-specific movement across embryos | **Unresolved** |
| Predict movement directly from gene expression | **Unresolved** |
| Predict complete nervous system development from fertilization | **Insufficient evidence** |

### My recommendation

Our immediate priority should be these four resources, in order.

1. **Virtual Embryo Zoo — 44.7 MB Amat archive.** Determine whether the curated neuroblast lineages and subtype annotations are preserved.
2. **Heidelberg tracking dataset.** Establish an independent benchmark for movement and division prediction.
3. **DynamicAtlas.** Identify comparable embryos, genetic perturbations and available movement measurements.
4. **2026 neuroblast ingression preprint.** Extract experimentally supported mathematical relationships governing cellular internalization.

**The main finding is that we now have credible alternatives for studying developmental movement without depending entirely on `NervousSystem.mat`.** The remaining critical gap is obtaining multiple independently recorded embryos with experimentally identified neuroblasts, longitudinal coordinates and validated descendant relationships.