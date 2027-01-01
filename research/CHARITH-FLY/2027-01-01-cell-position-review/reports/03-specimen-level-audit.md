# CHARITH — Specimen-level data access audit

**31 December 2026 | Questions A–D**

I downloaded and inspected the four complete Zebrahub tracking files, 16 Drosophila supplementary videos, the available VNC MATLAB datasets and the ORN supplementary genotype table.

The audit produced a significant result. **We now have 39,455,903 actual zebrafish tracking observations and 12,811,408 verified early–later coordinate pairs separated by 30 frames.**

For Drosophila, I confirmed longitudinal measurements within individual recordings, although obtaining the original specimen-level measurements remains necessary for independent validation.

:chatgpt-content-reference{index="0"}[CHARITH-Specimen-Audit.zip](sandbox:/mnt/data/CHARITH-Specimen-Audit.zip)

The archive includes extracted experimental coordinate pairs, VNC numerical measurements, source URLs, checksums, audit scripts and a ready-to-merge research handoff.

---

# 1. Dataset access results

| Dataset | Downloaded | Inspected | Early–later pairing |
|---|---|---|---|
| Drosophila VNC 2022 | ✅ | ✅ | Partial numerical pairing |
| Drosophila VNC 2023 | ✅ | ✅ | Confirmed within videos |
| Drosophila ORN 2021 | ✅ | ✅ | Confirmed individual axon examples |
| Zebrahub ZSNS001 | ✅ | ✅ | Verified |
| Zebrahub ZSNS003 | ✅ | ✅ | Verified |
| Zebrahub ZSNS004 | ✅ | ✅ | Verified |
| Zebrahub ZSNS005 | ✅ | ✅ | Verified |

The Drosophila downloads comprise publicly accessible research supplements and numerical files. The complete original microscopy collections were not publicly available through the sources inspected.

---

# 2. Zebrahub — Complete numerical audit

## 2.1. Actual downloaded datasets

All four tracking files were downloaded completely and checked against their published file sizes and available checksums.

[Official Zebrahub download repository](https://zebrahub.sf.czbiohub.org/downloads)

| Recording | File size | Observations | Unique track IDs | Frames |
|---|---:|---:|---:|---:|
| [ZSNS001](https://d1ph6anzs0iv1p.cloudfront.net/royerlab/zebrahub/imaging/single-objective/ZSNS001_tracks.csv) | 890.58 MB | 21,697,591 | 1,605,333 | 791 |
| [ZSNS003](https://d1ph6anzs0iv1p.cloudfront.net/royerlab/zebrahub/imaging/single-objective/ZSNS003_tracks.csv) | 208.69 MB | 4,057,611 | 169,108 | 515 |
| [ZSNS004](https://d1ph6anzs0iv1p.cloudfront.net/royerlab/zebrahub/imaging/single-objective/ZSNS004_tracks.csv) | 377.69 MB | 7,239,919 | 397,507 | 600 |
| [ZSNS005](https://d1ph6anzs0iv1p.cloudfront.net/royerlab/zebrahub/imaging/single-objective/ZSNS005_tracks.csv) | 341.48 MB | 6,460,782 | 318,204 | 600 |
| **Total** | **1.82 GB** | **39,455,903** | **2,490,152** | — |

These are actual counts calculated from the downloaded files.

Track IDs represent continuous tracking segments. They should not automatically be interpreted as unique biological cells.

## 2.2. What the actual data look like

The following measurements were extracted directly from **ZSNS003**, track ID 9.

| Frame | Track ID | X | Y | Z | Observation ID |
|---:|---:|---:|---:|---:|---:|
| 21 | 9 | 1387 | 380 | 92 | 22008177 |
| 51 | 9 | 1394 | 439 | 91 | 52013769 |

Another example from **ZSNS005**, track ID 3:

| Frame | Track ID | X | Y | Z | Observation ID |
|---:|---:|---:|---:|---:|---:|
| 166 | 3 | 750 | 473 | 9 | 167004046 |
| 196 | 3 | 742 | 462 | 5 | 197006404 |

These are **real experimental tracking coordinates**, preserved in their original numerical units.

## 2.3. How many early–later measurements can be paired?

I matched observations using the recording identifier, track identifier and exact frame difference.

| Recording | One-frame pairs | 10-frame pairs | 30-frame pairs |
|---|---:|---:|---:|
| ZSNS001 | 20,092,258 | 12,300,904 | 6,653,840 |
| ZSNS003 | 3,888,503 | 2,838,022 | 1,758,710 |
| ZSNS004 | 6,842,412 | 4,405,428 | 2,148,699 |
| ZSNS005 | 6,142,578 | 4,201,148 | 2,250,159 |
| **Total** | **36,965,751** | **23,745,502** | **12,811,408** |

These pairs directly support investigation of movement prediction over different time horizons.

They are overlapping longitudinal observations, not millions of independent biological experiments.

---

## 2.4. Verified parent–daughter relationships

I also checked whether parent identifiers referred to existing tracks and whether daughter tracks began immediately after their recorded parents ended.

| Recording | Parent–daughter links | Parents with two daughters | Missing referenced parents |
|---|---:|---:|---:|
| ZSNS001 | 1,270,082 | 635,041 | 0 |
| ZSNS003 | 31,736 | 15,868 | 0 |
| ZSNS004 | 60,556 | 30,278 | 0 |
| ZSNS005 | 92,052 | 46,026 | 0 |
| **Total** | **1,454,426** | **727,213** | **0** |

### Additional integrity checks

Across all four files:

- No duplicate track–frame combinations.
- No missing intermediate frames within a track.
- No changes in parent identity within a track.
- No referenced parent ending at an incompatible frame.
- Every parent with recorded children had exactly two daughters.

**This establishes internally consistent lineage structure.** It does not independently establish that all 727,213 computationally identified divisions are biologically correct.

The unusually large number of divisions and track IDs in ZSNS001 deserves particular scrutiny.

---

# 3. A major discovery — Tracking survival bias

I selected frame 100 as a common numerical cutoff and investigated which tracks remained identifiable at frame 130.

| Recording | Tracks at frame 100 | Same ID at frame 130 | Retained |
|---|---:|---:|---:|
| ZSNS001 | 22,110 | 7,048 | 31.9% |
| ZSNS003 | 10,425 | 4,884 | 46.8% |
| ZSNS004 | 11,297 | 3,884 | 34.4% |
| ZSNS005 | 9,807 | 3,746 | 38.2% |
| **Total** | **53,639** | **19,562** | **36.5%** |

I exported all 53,639 starting observations, including those without a same-ID endpoint, into the audit archive.

This is important because selecting only the surviving tracks would exclude approximately 63.5% of the starting population.

A track can disappear because of:

- Cell division.
- Tracking fragmentation.
- Segmentation failure.
- Movement outside the observed region.
- Other biological or technical causes.

We must distinguish these possibilities before interpreting movement performance.

```mermaid
flowchart TD
    A["53,639 starting tracks"] --> B["19,562 retain their ID"]
    A --> C["34,077 lack a same-ID endpoint"]
    B --> D["Direct movement pairing"]
    C --> E["Check daughter tracks"]
    C --> F["Investigate tracking loss"]
    E --> G["Lineage-aware prediction"]
```

## 3.1. Coordinate calibration issue

The downloaded image metadata specify:

| Axis | Image sampling |
|---|---:|
| X | 0.439 µm |
| Y | 0.439 µm |
| Z | 1.24 µm |

However, ZSNS001 appears to contain already-scaled coordinates, whereas the other three files contain integer-valued coordinates consistent with voxel indices.

The physical duration of each tracking frame also requires confirmation.

**I have therefore retained native coordinate units and frame numbers.** Converting all four files identically could introduce systematic errors.

---

# 4. Drosophila VNC — 2022 mechanical dataset

### Karkali et al. (2022)

*Condensation of the Drosophila nerve cord is oscillatory and depends on coordinated mechanical interactions.*

- [Publication](https://pubmed.ncbi.nlm.nih.gov/35413236/)
- [GitHub repository](https://github.com/tes24/CNS-Paper)
- [Inspected revision](https://github.com/tes24/CNS-Paper/commit/49904f764719f2a6f2a234db51d3d4dd570bee4d)

I downloaded the repository and inspected its MATLAB files, documentation, mechanical analysis code and seven supplementary videos.

## 4.1. Numerical files actually available

| File | Contents | Usefulness |
|---|---|---|
| `KimoCNS_WTZIP1.mat` | Spatial and temporal mechanical measurements derived from the model | High |
| `Condensation.mat` | Parameter analysis | Supporting |
| `Sensitivity.mat` | Model sensitivity analysis | Supporting |

### WTZIP1 specimen-associated data

| Property | Extracted value |
|---|---:|
| Dataset identifier | WTZIP1 |
| Matrix dimensions | 104 × 48 |
| Time-step parameter | 10 minutes |
| Populated time rows | 12 |
| Finite strain entries | 550 |
| Finite stress entries | 550 |
| Adjacent same-bin pairs | 503 |

### Actual extracted numerical observations

| MATLAB time row | Spatial bin | X coordinate | Strain | Stress |
|---:|---:|---:|---:|---:|
| 21 | 1 | 3.92168 | −0.026923 | −1.214387 |
| 32 | 44 | 172.55334 | −0.112812 | −0.120905 |

The archive contains the complete 550-entry extraction.

### Important distinction

The strain and stress fields were calculated using a finite-element mechanical model. They are derived quantities.

The repository documentation describes original experimental displacement data, including:

- Eulerian positions.
- Velocity components.
- Acquisition times.
- Pixel calibration.
- Anatomical reference positions.

However, the complete underlying experimental displacement files referenced by the code were absent from the inspected repository.

**Verdict — Question B:** We can investigate temporal relationships within one available mechanical reconstruction. Independent specimen-level prediction remains blocked by missing experimental inputs.

---

# 5. Drosophila VNC — 2023 extracellular matrix dataset

### Serna-Morales et al. (2023)

[Extracellular matrix assembly stress initiates Drosophila central nervous system morphogenesis](https://pmc.ncbi.nlm.nih.gov/articles/PMC10390342/)

I downloaded and inspected all three supplementary videos.

| Video | Encoded frames | Resolution |
|---|---:|---|
| [Video S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC10390342.1/mmc2.mp4) | 3,582 | 960 × 540 |
| [Video S2](https://pmc-oa-opendata.s3.amazonaws.com/PMC10390342.1/mmc3.mp4) | 1,105 | 960 × 540 |
| [Video S3](https://pmc-oa-opendata.s3.amazonaws.com/PMC10390342.1/mmc4.mp4) | 2,490 | 960 × 540 |

Encoded video frames should not be confused with independent biological acquisition time points.

## 5.1. Confirmed longitudinal pairing

The most important finding is **Video S1, Part 6**.

I inspected separate frames showing the developing VNC and collagen IV in the same recording.

| Early measurement | Later measurement | Pairing |
|---|---|---|
| VNC morphology at 20 minutes | VNC morphology at 310 minutes | Confirmed visually |
| Collagen IV signal at 20 minutes | Collagen IV signal at 310 minutes | Confirmed visually |
| Early collagen distribution | Later VNC deformation | Same recording |
| Initial tissue boundaries | Subsequent tissue boundaries | Same recording |

That provides an observed developmental interval of **290 minutes**.

The video contains separate VNC, collagen and merged channels.

### Other available relationships

| Video section | Biological relationship |
|---|---|
| S1 Part 1 | Initial and subsequent VNC geometry |
| S1 Part 2 | Tissue geometry and movement fields |
| S1 Part 3 | Transition between condensation phases |
| S1 Part 4 | Glial movement during deformation |
| S1 Part 5 | Collagen deposition and condensation |
| S1 Part 6 | Collagen distribution and VNC morphology |
| S2 | Mutant development and abnormal condensation |
| S3 | Extracellular matrix movement |

### Remaining limitation

Figure 1 reports four embryos for repeated geometry measurements and three embryos for the collagen correlation analysis.

I could not verify a specimen key connecting these groups.

The published videos are also rendered presentations. Their overlays, projection methods and intensity processing limit quantitative reconstruction of original three-dimensional fluorescence measurements.

**Verdict — Question B:** This is our strongest fly candidate for testing whether an early extracellular molecular measurement predicts subsequent nervous system deformation.

The original microscopy stacks and specimen mapping are still required for a reliable independent forecast.

---

# 6. Drosophila ORN — Individual axon trajectories

### Cellular bases of olfactory circuit assembly revealed by systematic time-lapse imaging (2021)

[Full-text publication](https://pmc.ncbi.nlm.nih.gov/articles/PMC8545656/)

I downloaded all six supplementary movies and the supplementary genotype table.

## 6.1. Available recordings

| Recording | Subject | Encoded frames |
|---|---|---:|
| [Movie 1](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc1.mp4) | AM29-labelled ORNs | 528 |
| [Movie 2](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc2.mp4) | Single DM2 axon | 480 |
| [Movie 3](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc3.mp4) | Single DP1m axon | 681 |
| [Movie 4](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc4.mp4) | DM6 overshoot and pruning | 582 |
| [Movie 5](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc5.mp4) | Exploratory branches | 468 |
| [Movie 6](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc6.mp4) | DL1 projection neuron dendrites | 983 |

## 6.2. Verified early–later examples

I inspected the embedded biological timestamps and scale bars.

| Neuron | Initial observation | Later observation | Scale bar |
|---|---|---|---|
| DM2 ORN | 30 h APF, elapsed 00:00 | Elapsed 14 h 40 min | 20 µm |
| DP1m ORN | 30 h APF, elapsed 00:00 | Elapsed 9 h 40 min | 20 µm |
| DM6 ORN | Initial targeting | Overshooting and subsequent pruning | Available in recording |

APF means after puparium formation.

These examples support extraction of projected axon length, extension direction, branching events and trajectory corrections.

## 6.3. Critical discovery — Retrospective neuron identification

The full-text methods establish the following sampling structure:

| Experimental information | Value |
|---|---:|
| Initially dissected pupal brains | Approximately 1,000 |
| Selected brains | 75 |
| Individual ORNs analysed | 90 |
| ORN types | 28 |
| Imaging interval | 20 minutes |
| Main imaging duration | 24 hours |

The researchers determined ORN identities by immunostaining fixed explants **after time-lapse imaging**.

This changes our interpretation of the dataset.

We can investigate whether early axon geometry predicts later trajectory. However, supplying the retrospectively determined subtype as though it were an independently measured early identity would introduce information leakage.

The [supplementary table](https://ars.els-cdn.com/content/image/1-s2.0-S0092867421010138-mmc7.pdf) contains genotypes by figure panel. It does not provide the complete 90-axon-to-75-brain mapping.

**Verdict — Questions C/D:** Individual axon development is directly observable. The public material does not yet establish independent prediction of the first route from prospectively measured identity.

This remains a pupal olfactory comparison, separate from embryonic pioneer development.

---

# 7. Which biological measurements can now be paired?

| Early input | Later outcome | Species | Status |
|---|---|---|---|
| Nuclear XYZ position | Later XYZ position | Zebrafish | ✅ Numerically verified |
| Nuclear movement history | Future displacement | Zebrafish | ✅ Numerically available |
| Parent position | Daughter positions | Zebrafish | ✅ Lineage links verified |
| Local cellular neighbourhood | Later cellular position | Zebrafish | ✅ Computable |
| Early mechanical state | Later mechanical state | Fly | ✅ Derived numerical data |
| Early VNC geometry | Later VNC geometry | Fly | ✅ Video verified |
| Early collagen distribution | Later VNC morphology | Fly | ✅ Video verified |
| Early axon extension | Later axon trajectory | Fly | ✅ Video verified |
| Initial overshoot | Later pruning | Fly | ✅ Video verified |
| Early gene expression | Later position of the same cell | Fly | ❌ Unresolved |
| Named neuroblast ancestry | Final brain compartment shape | Fly | ❌ Unresolved |
| Prospectively measured pioneer identity | First axon route | Fly | ❌ Unresolved |

---

# 8. Updated recommendation for CHARITH

We now have three distinct opportunities for developmental prediction.

```mermaid
flowchart TD
    A["Zebrafish cell tracking"] --> B["Movement and division prediction"]
    C["Fly VNC microscopy"] --> D["Nervous system deformation prediction"]
    E["Fly ORN microscopy"] --> F["Axon navigation prediction"]

    B --> G["Evaluate developmental prediction principles"]
    D --> G
    F --> G

    G --> H["Investigate missing molecular and lineage relationships"]
```

These are separate experiments. Their outputs cannot yet be combined into a single experimentally validated developing nervous system.

## Recommended priority

| Priority | Investigation | Readiness |
|---|---|---|
| 1 | Zebrafish individual movement prediction | Numerical data available, calibration pending |
| 2 | Fly VNC geometry prediction | Public video pilot feasible |
| 3 | Fly axon trajectory prediction | Public video pilot feasible |
| 4 | Fly extracellular matrix prediction | Original microscopy required |
| 5 | Fly neuroblast-to-compartment prediction | Missing longitudinal linkage |

# 9. Research handoff

**Date:** 31 December 2026  
**Evidence record:** GitHub version dated 29 December, checked again before this audit.

**New evidence**

- 39,455,903 downloaded tracking observations.
- 12,811,408 verified 30-frame coordinate pairs.
- 727,213 structurally consistent binary lineage events.
- 550 extracted fly mechanical data points.
- 503 adjacent mechanical pairs.
- 16 downloaded and inspected Drosophila videos.
- Confirmed retrospective ORN identity assignment.

**Change in verdict:** Individual cellular movement prediction is now supported by accessible longitudinal numerical data in zebrafish. Shorter developmental relationships in Drosophila are directly observable in published recordings.

**Remaining uncertainty:** Biological independence, tracking accuracy, calibration, original fly microscopy availability and linkage between molecular identity and later anatomy.

**Next decisive action:** Verify zebrafish acquisition intervals and coordinate transformations, while pursuing the original Drosophila microscopy stacks and specimen identifiers. This would establish whether we can perform genuine held-out-animal forecasting.

**Deliverable:** CHARITH-Specimen-Audit.zip[CHARITH-Specimen-Audit.zip](sandbox:/mnt/data/CHARITH-Specimen-Audit.zip)

The archive contains extracted measurements and reproducible audit materials. The original 1.82 GB tracking files and published videos are referenced through their direct download URLs and checksums.

No predictive models were trained, and no GitHub files were modified.