# Eligibility audit | 22 December 2026

The source is Li et al., *Systems Properties and Spatiotemporal Regulation of Cell Position Variability during Embryogenesis* · [Du lab cohort list](https://dulab.genetics.ac.cn/data_sharing.html) · [BioStudies S-BIAD169](https://www.ebi.ac.uk/biostudies/studies/S-BIAD169) · [metadata](https://www.ebi.ac.uk/biostudies/api/v1/studies/S-BIAD169) · [lineage files](https://ftp.ebi.ac.uk/biostudies/fire/S-BIAD/169/S-BIAD169/Files/Cell_lineage_and_positions/).

## What was actually inspected

The study's metadata and README.xlsx identify 38 wild types and 67 mutants across six genotype groups. I retrieved and inspected the exported time series of 96 animals in seven original archives. Each row supplies a frame index, curated cell name and three nuclear coordinates. The first four count columns below refer to the first available frame. Reaching 350 means at least 350 concurrent named nuclei, even when a frame skips the exact number.

| Archive group | Movies read | Start 1 | Start 2 | Start 3 | Start 4 | Reached 350 | Eligible P0 through 350 |
|---|---:|---:|---:|---:|---:|---:|---:|
| WT compressed | 28 | 3 | 12 | 7 | 6 | 28 | 3 |
| WT uncompressed | 10 | 0 | 4 | 1 | 5 | 10 | 0 |
| glp-1(e2142) | 8 | 0 | 4 | 1 | 3 | 8 | 0 |
| hmp-2(qm39) | 14 | 0 | 5 | 2 | 7 | 14 | 0 |
| inx-2(ok376) | 13 | 2 | 4 | 1 | 6 | 13 | 2 |
| jac-1(ok3000) | 12 | 0 | 3 | 2 | 7 | 12 | 0 |
| skn-1(zu67) | 11 | 1 | 4 | 0 | 6 | 10 | 1 |
| **Inspected** | **96** | **6** | **36** | **14** | **40** | **95** | **6** |

The catalog also lists nine end-1(ok558) and end-3(dev85) double mutants. The public directory lists `Cell_lineage_and_position_end-1;end-3.7z`. Attempts at the file and study endpoints returned HTTP errors including 403 and 500. Their starting and ending stages remain unknown. They are excluded from this version. If recovered later, audit them separately before any use.

## Six eligible tracks

| Source ID | Group | Consecutive P0 frames |
|---|---|---:|
| WT-EMB08 | WT compressed | 1 |
| WT-EMB21 | WT compressed | 1 |
| WT-EMB24 | WT compressed | 2 |
| inx-2-EMB05 | inx-2(ok376) | 3 |
| inx-2-EMB13 | inx-2(ok376) | 2 |
| skn-1-EMB10 | skn-1(zu67) | 7 |

All six begin at frame 1 with P0 alone. The first split gives AB and P1. Frame numbers are consecutive, coordinates are finite, cell names are unique within frames, and there are no within-track gaps. Through the first frame reaching 350, every loss has two daughters under the lineage naming convention and every added name maps back to a disappearing parent. No pseudo-zygotes were reconstructed. This checks the deposited tracks. It does not independently verify microscopy annotations, missing physical acquisition times, fertilization time, separated pronuclei or the beginning of the P0 cell cycle. The cases are selected for continuous observation through 350. No estimate of arrest or survival is possible.

The 95 that reach 350 include some later-starting movies with irregular transitions. Seven of the 96 have at least one unmatched transition by the first crossing or end of recording. The uncompressed group and all non-P0 mutants are audit-only. The 25 later-starting compressed WT movies provide post-four training support. They contribute no fabricated early frames.

## Provenance and prior exposure

- The 28 compressed WT text files match the earlier [R004B audit mirror](https://github.com/paulvill/cell_lineage/tree/f3e2a244d2e5641a32044cb5f3907be404805970) byte-for-byte. Count each once. The separate 105 Wang/Xiao control movies cached for R004 started at two to four nuclei, with zero P0 starts. No pooling. RNAi and environmental perturbations were excluded.
- The designer used metadata, selected rows, frame counts including crossing times, and track continuity to choose this protocol. These public outcomes have prior exposure. The new operator can perform an independent execution. This is a retrospective pilot with no claim of a previously unseen discovery cohort.
- The archive SHA-256 values in [inputs.py](inputs.py) were calculated from the downloads. They pin exact bytes, with no claim of a publisher signature. The script checks duplicate tracks under translation, which cannot rule out shared imaging sessions, parents or re-tracking. Mutant genotype labels come from the deposit.
- No raw movies, third-party coordinates, private forecasts or individual error tables are distributed. Use the original data under their source terms and cite the deposit and authors.
