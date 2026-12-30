# CHARITH · Developmental atlas audit

30 December 2026 · Question B, early measurements and later CNS geometry. The human comparison concerns the same missing link in a separate species.

**Decision.** Use spatial maps to check tissue identity and estimate candidate population patterns. No individual forecast has been validated. No model was trained here.

## Fruit fly

Download [the interactive 3D audit](CHARITH-Spateo-CNS.html) and [the Flysta3D evidence explorer](CHARITH-Flysta3D-CNS.html) and open locally. The first includes the source downloads, SHA-256 checksums, versioned code links and proposed evaluation. The second summarizes seven selected reconstructions and 741 reported associations from Table S7. [Underlying table extracts](flycheck.json).

[Spateo Figure S9](https://doi.org/10.1016/j.cell.2024.10.011) estimates paths by matching cells in two different embryos using both stages. The [code](https://github.com/aristoteleo/spateo-release/blob/1bd8a35e6e7b0dfc712d76b1c32987dc06652774/spateo/tdr/morphometrics/morphofield/sparsevfc.py#L66-L100) subtracts the original position from a matched later position. The [figure notebooks](https://github.com/aristoteleo/Spateo-notebooks/tree/547a89106b46d5785665b6caaf27fdb6dbc1c032) use precomputed mappings absent from the checked v2 files.

| Spateo time label | Specimen | CNS bins | Matching ID and section coordinates in Flysta3D |
|---|---|---:|---:|
| 7–9 h | E8-10_b | 5,213 | 5,213 at inferred 7.62 h |
| 9–10 h | E4-8_g | 5,055 | 5,054 at inferred 8.84 h |

The 4,097-bin CNS download is a subset of the later embryo. Flysta3D labels 998 matched head sensory bins as peripheral. Fix the tissue definition before comparing shapes. Avoid treating inferred ages as a measured interval.

The early v2 file includes 2,000 later coordinate entries (1,999 distinct positions including 416 later CNS bins). Early v1 has identical counts and within-embryo coordinates without this alignment. Check upstream preprocessing before using it. [Flysta3D-v2](https://pubmed.ncbi.nlm.nih.gov/40578340/) reports 43 embryonic samples across stages. Other specimens still need independent checks.

### Reproduction

Use Python 3 with NumPy and h5py. Download the six original H5AD inputs linked in the 3D audit, from [Spateo](https://github.com/aristoteleo/spateo-release/blob/1bd8a35e6e7b0dfc712d76b1c32987dc06652774/spateo/sample_data.py) and [Flysta3D](https://dbftp.genomics.cn/pub/SciRAID/stomics/STDS0000398/). Run from this directory.

```sh
python audit.py E7-9h_cellbin_tdr_v2.h5ad E9-10h_cellbin_tdr_v2.h5ad E9-10h_cellbin_tdr_v2_CNS.h5ad | diff audit.json -
python atlas-audit.py E7-9h_cellbin_tdr_v2.h5ad E9-10h_cellbin_tdr_v2.h5ad 07.62h_E8-10h_b_new_final_modified.h5ad 08.84h_E4-8h_g_new_final_modified.h5ad | diff cross.json -
python version-audit.py E7-9h_cellbin_tdr_v1.h5ad E7-9h_cellbin_tdr_v2.h5ad | diff v1.json -
```

All three comparisons reproduced the archived JSON. The HTML includes derived coordinates for display. Raw sequencing files and controlled human data are excluded.

## Human neural tissue

[HOSTA](https://pubmed.ncbi.nlm.nih.gov/43155171/) maps CS7–13. Its sequencing archives HRA007143 and HRA007340 require approval. The [original CHARITH comparison](../../experiments/hosta_hesta/RESULTS.md) used marker names from Extended Data Fig. 6 and examined image colors separately. It did not use controlled HOSTA count matrices.

[HESTA](https://pubmed.ncbi.nlm.nih.gov/42203883/) has 77 sagittal sections from 13 embryos grouped as CS12–13, CS14–15, CS17, CS18, CS19, CS20 and CS23. CS16, CS21 and CS22 lack separate samples. Nuclear RNA data cover CS19, CS20 and CS23. The [public directory](https://dbftp.genomics.cn/pub/SciRAID/stomics/STDS0000394/stomics/) lists a dedicated early 3D reconstruction of E2 with five featured genes. Its depth levels are spatial sections of one specimen. The two primary sections and reconstruction returned HDF5 headers on 30 December.

Both [E1S3 and E2S3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326) are CS12–13. The 28-marker spinal enrichment criterion passed in one of two primary sections. The subsequent analysis passed in eight of nine sections from those same two embryos. Additional sections cannot supply independent replication. No CS12 to CS13 transition was tested.

## Next decision

For the fly, seek calibrated CNS volumes from multiple individual embryos at a proposed 8 h cutoff and 10 h endpoint after egg laying. Confirm visibility and temperature first. Hold out whole animals, align from early landmarks only and compare mean symmetric surface distance in µm against unchanged shape and a training-only stage atlas. Report per-animal errors and uncertainty across embryos. Test perturbations separately. Cell motion needs tracked cells, whereas shape needs paired surfaces.

For human tissue, test population-level localization in separately staged specimens. Neither atlas supplies a continuous same-animal record linking RNA to protein activity, forces, cell movement and later neural geometry. Mouse [MOSTA](https://doi.org/10.1016/j.cell.2022.04.003) offers spatial RNA analysis in another species. [SAW](https://github.com/STOmics/SAW) requires antibody-derived reads for its joint protein workflow.
