# R004B evidence and data decisions

[Overview](README.md) · [Study protocol](PROTOCOL.md) · [Equation review](VELOCITY.md)

Reviewed 20 December 2026. These decisions come from the GitHub audit, selected source files and public documentation. Counts below describe reported material. No independent sample size is established.

## Two additional GitHub projects

| Source | Consequence for the design |
| --- | --- |
| [DevoGraph graph builder](https://github.com/LspongebobJH/DevoGraph/blob/b8272b2f26a96b43c1cf5e5870144528f8622afc/devograph/datasets/datasets.py#L57-L159) | The code separates nearest-neighbour edges within a frame from lineage edges between frames. Use this distinction in M6 and M7. Rebuild the edges from the prefix and anonymous track links. Ablate spatial and ancestral information independently. |
| [CXY1369 dynamic graph](https://github.com/CXY1369/celegans-dynamic-graph-model/blob/0841d63a70611fa2ad50ac7e355b140d1e26af90/data_preprocessing.py#L215-L328) | The preprocessor includes random gene placeholders and a simulated data path. The [division display](https://github.com/CXY1369/celegans-dynamic-graph-model/blob/0841d63a70611fa2ad50ac7e355b140d1e26af90/text_output_embryo_development.py#L133-L220) uses randomized placement and recorded birth times. Reject these as measured predictors or evidence of independent forecasting. |

## Candidate data and exposure register

| Resource | Evidence and permitted role in the proposed study |
| --- | --- |
| [Wang data documentation](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/README.md#L215-L228) | Stored control, environmental and RNAi counts are 105, 120 and 2,075. Analysed counts are 105, 111 and 1,823. The [study description](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/README.md#L38-L60) reports a 75 s cadence. Verify timing per movie. The exposed 105 controls are for development. Obtain selection rules and the condition crosswalk before considering any transfer study. |
| [Xiao et al.](https://doi.org/10.1016/j.cels.2022.07.001) and [Du lab code](https://github.com/IGDB-DuLab/Single-cell-phenotype-analysis/blob/048b668fcf96017a5182a6e2e1d410ad53b20b1b/README.md#L1-L26) | Treat the control and genetic series as shared with Wang pending record linkage. Do not use one release to validate the other. Nuclear positions, identities and fluorescence can share a timestamp. Require channel and strain verification before considering a future reporter arm. |
| [Li wild-type files](https://github.com/paulvill/cell_lineage/tree/f3e2a244d2e5641a32044cb5f3907be404805970/data/Galaxy35-Cell-lineage-and-position-WT-compressed) and [original lab inventory](https://dulab.genetics.ac.cn/data_sharing.html) | First candidate for checking independence. The 28 compressed files may duplicate the 28 compressed embryos in the lab inventory. Ten uncompressed embryos are listed separately. Match original movies and acquisition groups to [S-BIAD169](https://www.ebi.ac.uk/biostudies/bioimages/studies/S-BIAD169) and to the Xiao material. Never sum aliases or pool mounting conditions. |
| [EmbAlign study](https://doi.org/10.17912/micropub.biology.002192) and [fold construction](https://github.com/mtran3357/EmbAlign/blob/486eb71936ca0f71fb53796d842ff10fb1d39720/src/aligner/benchmarking.py#L52-L103) | Eleven uncompressed embryos support a serious current-identity comparison. The Results report 96.6% mean frame accuracy through 190 cells, while the abstract and figure report 96.9%. Neither estimates location five minutes later. Refit by mounting condition and development fold. The audit found matching Git blob IDs in the [author](https://github.com/mtran3357/EmbAlign/tree/486eb71936ca0f71fb53796d842ff10fb1d39720/notebooks_final/data) and [lab](https://github.com/shahlab-ucla/EmbAlign/tree/ea432e790c2bac53c34562e47554c3e614a64699/notebooks_final/data) copies. Count each table once. Do not reuse shipped atlases or aligned coordinates for confirmation. |
| [Richards reference in LineagePhenotyping](https://github.com/jisaacmurray/LineagePhenotyping/blob/05ccbb5643e3e6627f94a80198d005bcee544a81/README.md#L172-L174) and EPIC | Timing references may help R004A. Keep EPIC sealed. Verify original identifiers against other releases before counting new specimens. The [series-level clock](https://github.com/jisaacmurray/LineagePhenotyping/blob/05ccbb5643e3e6627f94a80198d005bcee544a81/build_inputs.R#L279-L309) would need prefix-only reconstruction. |

## What else the repositories contribute

| Evidence | Design decision |
| --- | --- |
| [CellDev-LLM](https://github.com/JingfengPan/CellDev-LLM/blob/b6440fba8f171ff0a186fe99d1b76f87a3118bbc/README.md#L1-L21) uses one embryo with splits by cell. | Include a simple ridge predictor. Splitting cells cannot measure transfer to unseen embryos. Identity-indexed expression is reference information. |
| [abm-devoworm](https://github.com/Ashisane/abm-devoworm/blob/ee8ec9a060558aa053ecbbbc19188d10fdb1e573/mdg/abm/simulation_8cell.py#L139-L238) prescribes early divisions and axes. | Test passive packing without a future schedule. Any simulation supplied with actual divisions is an oracle comparison. |
| [AceTree-Py](https://github.com/shahlab-ucla/acetree_py/tree/8543119c1168a48327210b7c59ece6562388b6cf) supports relinking and manual annotation. | Use two blinded passes, one for the history and another for evaluation. Record the availability time of each edit. |
| [Xiao expression](https://github.com/IGDB-DuLab/Single-cell-phenotype-analysis/blob/048b668fcf96017a5182a6e2e1d410ad53b20b1b/02_expression.py#L36-L44) and [distance code](https://github.com/IGDB-DuLab/Single-cell-phenotype-analysis/blob/048b668fcf96017a5182a6e2e1d410ad53b20b1b/03_distance_matrix.py#L45-L74) use recorded histories to derive features. | Exclude whole-life averages, midpoint selection and whole-movie size normalization. Later test verified same-embryo CND-1 measurements with versus without the reporter in R004E. |
| [Population estimation](https://github.com/sushmanthreddy/Lineage_population/tree/8dbd3311e43cd94482b06b1a785541b1f384847f), [culture mask prediction](https://github.com/itsthedheeraj/AI-Agent-For-Cell-growth-Prediction/tree/84d5413f3231cec30c53ea7f62c9cb6711c2abd8) and [culture growth regression](https://github.com/Dreeeeeey/Cell-Growth-Prediction/tree/aca748d9d600bbcfa075be33f9a33bae57e1889c) address other targets. | None supplies a comparable lineage-resolved 3D endpoint. |
| [CHARITH Phase 3](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/7a3c59218e1ad2064e20046f2b76eadbf81da34f/experiments/r003d_molecular_prediction/README.md) separates code, predictions and evaluation. | Verify the revision and hashes at each step. Preserve negative findings and unavailable arms. |

## Required metadata before a split

Maintain one record per source file with a link to the original acquisition. Record source URL and version, file digest, specimen and movie identifiers, aliases, plate, slide, date, session, batch, maternal relationships, genotype, temperature, mounting, intervention and family, strain, microscope, channel, voxel dimensions, timestamp unit, cadence, gaps, coverage, tracking method, edit provenance, exclusions, exposure, terms and assigned dependency group. Record unknown fields explicitly. Preserve lineage links and visibility flags in an access-controlled companion table.

Keep the source datasets outside this repository. The [Wang repository](https://github.com/Jianguo-Wang/canalizationENV/tree/03e73e0a9eca20261e37a1126a4d90c309e196a0) displays CC BY-NC-ND 4.0. Verify intended use and redistribution for each source independently. Preserve permitted identifiers, exact versions, retrieval steps and hashes. No third-party code, raw tracks or altered tables are included here.

**Unsent metadata request**

> Could you provide a mapping from released series to original movie and acquisition session, including repeated releases or overlap across studies? We also need mounting, temperature, microscope calibration, frame timestamps or gaps, exclusion reasons, and whether lineage corrections used later frames. A de-identified metadata table is sufficient. Please omit biological outcomes.

**Next decision.** Determine whether an independently grouped, calibrated cohort can support the 300-second endpoint. If this remains unresolved, an internally locked comparison may inform model development, but independent forecasting remains unverified.
