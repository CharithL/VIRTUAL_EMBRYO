# HOSTA and HESTA | CS12–13 neural tissue overlap

**The 28-gene panel passed in one of two embryos. The required two-embryo result failed.** The markers identify a shared neural signal in some sections. This does not establish interchangeable expression scales, corresponding cells or a developmental transition.

We published the [protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/ad919edc3d929fd2112f25aa09c76e418342cb60) and [scoring code](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/7b420061636e6c7c20095a8289b10ca0afa12607) on main before running the analysis. The code uses real measurements. No simulated embryos or synthetic expression values enter the comparison.

## What was compared

[HOSTA Extended Data Fig. 6](https://www.nature.com/articles/s41556-026-02128-y/figures/14) provided the 28 marker names and 112 plotted fields from the CS12 and CS13 rows. We had access to the published images. We did not access the controlled HOSTA sequencing matrices. The primary check tests the marker selection. Only the separate image check uses the actual colors from those stage-specific images.

[HESTA section E1S3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629292) and [E2S3](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629296) provided spatial counts. Both carry the label CS12–13. We chose S3 because it is the sole same-numbered pair with spinal annotations. Section numbers do not guarantee corresponding anatomy. A spatial bin can contain multiple cells. The biological sample size here is two HESTA embryos.

## Primary result

For each gene, we subtracted its detection percentage in the prespecified comparison tissues from its detection percentage in spinal cord. The score is the median of these 28 differences, in percentage points (pp). Each section has its own reference distribution of 5,000 gene sets matched by how often genes were detected across that section.

| Measurement | E1S3 | E2S3 |
|---|---:|---:|
| All spatial bins | 6,824 | 13,257 |
| Spinal bins | 1,174 | 2,180 |
| Comparison bins | 4,609 | 8,635 |
| Markers detected more frequently in spinal bins | 27/28 | 18/28 |
| Panel median (pp) | **6.55** | **3.39** |
| Matched median (pp) | 1.60 | 2.51 |
| Matched 95th percentile (pp) | 3.01 | 4.51 |
| Random panels at least as high | 0/5,000 | 1,132/5,000 |
| Cleared threshold | Yes | No |

The positive E2 contrast was common among matched gene sets. A zero exceedance count for E1 does not mean a zero probability of error. The randomization describes genes in these two samples, without estimating uncertainty across people. Comparing with all other bins instead gave the same pass and miss. [Primary scores](results/enrichment.csv) · [Gene-level counts expressed as percentages](results/genes.csv)

## What agrees and what remains uncertain

* Across the 28 gene contrasts, the two HESTA sections had a Spearman rank correlation of 0.765. This compares HESTA to itself. Genes can have similar rankings even when the median effect changes.
* The HOSTA image comparison was weaker. At the default RGB cutoff, the rank correlations of color area with spinal detection contrast were 0.178 (CS12) and 0.228 (CS13) for E1, and 0.243 and 0.351 for E2. All 12 primary comparisons across the three cutoffs fell between 0.153 and 0.392. Image colors are sensitive to display settings, field selection and probe chemistry. These are exploratory image statistics and cannot assign either specimen to an individual stage. [Image fields](results/hosta_fields.csv) · [All correlations](results/image_correlations.csv)
* PAX6 and OLIG2 had positive contrasts in both S3 samples. They also had positive contrasts across all nine stored Z levels of the separate E2 reconstruction. That product includes just five genes and reuses tissue from E2. Its coordinates are a different product from the eight source sections and must not be added to the sample count. [Reconstruction results](results/reconstruction.csv)
* Tissue annotation may already incorporate marker genes. Differences in sequencing depth, sampled anatomy, cell mixtures and tissue labels can affect detection. Enrichment alone cannot establish a mechanism or biological equivalence.

## How much does section choice matter?

We designed the [follow-up](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/5ac6bd495f99f13a66eed5b7d1d11749176e8869) after the mixed primary result. It used every early section with spinal annotations. All 28 genes were present as columns in each of the nine matrices. This covers 100,818 spatial bins, including 19,905 labelled spinal cord.

| Section | Panel median (pp) | Matched 95th percentile (pp) | Cleared threshold |
|---|---:|---:|:---:|
| E1S3, primary | 6.55 | 3.01 | Yes |
| E2S1 | 6.16 | 5.51 | Yes |
| E2S2 | 4.73 | 4.32 | Yes |
| E2S3, primary | 3.39 | 4.51 | No |
| E2S4 | 5.33 | 1.56 | Yes |
| E2S5 | 4.78 | 2.15 | Yes |
| E2S6 | 5.49 | 1.83 | Yes |
| E2S7 | 5.04 | 2.24 | Yes |
| E2S8 | 2.28 | 0.19 | Yes |

Seven of eight E2 sections exceeded their matched thresholds. This includes all seven additional sections. E2S3 was the only miss. Section-specific background matters. For example, E2S8 had a lower raw contrast than E2S3 but a much lower reference threshold. We cannot count repeated sections as new embryos or replace the primary result with the follow-up.

Among the 28 genes, 18 had positive contrasts in all nine sections. This is a retrospective observation. Any panel chosen using these results needs an independent test. PAX6 varied from +29.84 to +52.32 pp and OLIG2 from +1.18 to +36.23 pp across E2. The range is spatial variation within one specimen. It cannot be read as elapsed developmental time.

[Section results](results/sections.csv) · [All 252 gene contrasts](results/section_genes.csv) · [URLs and hashes](results/section_sources.csv)

## Implications for the day-56 project

Use marker localization as a provisional check on simulated neural tissue. Do not assign E1 and E2 to consecutive stages. To train a transition model, use earlier human states and candidate developmental rules to predict distributions of cell identities, locations and gene measurements at a separately staged later checkpoint. Define how the model is observed by each assay before comparing predictions with data. Keep embryos together across train and test partitions. Evaluate at unseen intermediate stages and compare with age-only and simple interpolation baselines where appropriate. These two embryos cannot validate the path from fertilization to day 56.

## Checks

Three synthetic tests passed. A second run reproduced the six primary outputs byte for byte. A separate [row-wise audit](audit.py) verified detection percentages for all 28 genes in both sections and both comparisons. The additional-section script reproduced both primary section scores exactly. The audit also verified the number of plotted fields and monotonicity across image thresholds. These are computational checks. Biological replication requires new specimens.
