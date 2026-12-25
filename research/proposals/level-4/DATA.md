# What the files support

[Decision](README.md) · [Proposed test](PROTOCOL.md) · [Normal allocation](normal-split.csv) · [Challenge groups](challenge.csv)

**Scope.** This was a sample inventory and a descriptive measurement check on normal counts. No model fitting, perturbation simulation, predictions or scoring. Counts below are from public downloads checked on 25 December 2026. “Enough” here means enough for a first comparison between targets. It does not establish power for an unknown effect, or independence of all embryos.

## Candidate datasets

| Resource | Evidence checked | Decision |
|---|---|---|
| [Saunders et al., ZSCAPE](https://doi.org/10.1038/s41586-023-06720-2) · [GSE202639](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202639) | Both cell and gene metadata files, reference count matrix restricted for summaries to development IDs, study design and supplement. 1,056 distinct uninjected IDs with age over 19 stages. Separate genetic experiment with a large simultaneous panel. | Best pilot. Same study, distinct embryo IDs and experiments. Clutches, selection and plate effects remain uncertain. |
| [Zebrahub transcriptomics](https://zebrahub.sf.czbiohub.org/transcriptomics) · [paper](https://doi.org/10.1016/j.cell.2024.09.114) | Portal documents 40 individual fish, four per stage at ten stages starting at 10 hpf. Earlier coverage than ZSCAPE and a separate single-cell platform. | External normal check if gene identifiers and stage agree. Too few per stage for the primary split. No paired challenge established for this release. |
| [Cao MOCA, GSE119945](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE119945) + [Huang MMCA, GSE199308](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199308) | Distinct studies. Normal mouse IDs at E9.5 through E13.5 number 15, 11, 13, 10 and 12. Mutant study sampled 22 mutant groups and four WT backgrounds at E13.5. | Best mammalian backup. Only a subset are plain single-gene loss of function. After author QC only three C57BL/6 WT controls remain. Separate strain and protocol shifts from intervention effects. |
| [Qiu, GSE228590](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE228590) + MMCA | All 19 GEO cell annotation files checked. Only embryo_48 and embryo_49 have the E13.5 label. | Useful temporal reference. Dense sampling over time is different from replicated differences at one age. Do not pool with MOCA before resolving provenance. |
| [Zebrafish cranial neural crest, GSE256008](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE256008) | Series design and [example sample](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM8084106). 26 sample records, including library-specific sequencing. The inspected record gives a stage and tissue. | Neural follow-up only. I could not establish per-embryo replication, independent WT trajectory and guide-to-embryo map from these records. Libraries are not independent animals. |

### Mouse audit trail

For [MOCA annotation](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE119nnn/GSE119945/suppl/GSE119945_cell_annotate.csv.gz), count distinct (id, day) pairs. The sample column is cell-specific. In [MMCA annotation](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE199nnn/GSE199308/suppl/GSE199308_cell_annotate.csv.gz), ignore embryo_NA and deduplicate embryo_id, Mutant and Background. There are 103 assigned embryo IDs including 16 WT. [MMCA Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC10665194/) remove embryos 41 and 104. The GEO labels are a C57BL/6 WT and a Ttc21b KO. This leaves 101, including 15 WT and 86 mutant embryos. The WT groups are not interchangeable. Some authors' exclusions used the full study and are a further reason to treat replication as retrospective.

For [Qiu annotations](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE228nnn/GSE228590/suppl/), union the distinct day and embryo_id pairs over cell_annotation.run_* files including both parts of run 17. Deduplicate repeated runs. The release contains 95 ID strings across all ages, whereas the GEO summary describes 83 embryos. Use the age-specific IDs above. Resolve auxiliary runs, inclusion and strain before any secondary analysis.

## Zebrafish data isolation

Download the two cell and gene tables from the [authors' portal](https://cole-trapnell-lab.github.io/zscape/downloads/). Tables are gzip CSV. Preserve original row order for linking to count matrices. Never align cell barcodes across experiments by string alone. The authors describe [individual well processing and QC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10665197/) and [supplementary experiment metrics and conditions](https://pmc-oa-opendata.s3.amazonaws.com/PMC10665197.1/41586_2023_6720_MOESM4_ESM.xlsx).

1. Count rows per (timepoint, expt, gene_target, embryo, temp). Read literal NA as missing. The reference has 1,241,018 rows, with 85,130 missing embryo and time assignments. There are 1,223 named embryo IDs. Of these, 1,056 are ctrl-uninj and **167 also appear in the perturbation release**. The latter include 107 ctrl-inj, 52 other control labels and eight tbx16-mut. Exclude expt3 wholesale from learning. Never load the combined object to infer features.
2. There are 545,049 reference rows assigned to the 1,056 named ctrl-uninj IDs. Of these embryos, 1,025 have at least 100 nuclei. No named ctrl-uninj ID overlaps the perturbation file. Restrict to expt2, 28C and even hours 18–36 for the main allocation. Use expt5 uninjected 28C IDs separately as a batch check. This does not imply that every 28C control had identical handling.
3. For each of the ten expt2 ages, sort 48 embryo IDs by ascending SHA-256 of the exact UTF-8 ID without newline. First 40 are development, remaining eight reserved. Apply the 100-nucleus floor **after** allocation, with no replacements. Development retained per age is 38, 40, 40, 40, 40, 40, 35, 40, 40 and 39. Total 392 embryos with 253,055 nuclei. The normal holdout has 79 with 51,518. Expt5 adds 48 with 58,014. The floor is a feasibility choice after inspecting recovery ranges, not an externally validated cutoff.
4. In the perturbation metadata the release has 2,687,135 rows and 812 embryo IDs, with 645 non-control and 167 control IDs. The paper reports 804 embryos and 159 controls. The gap is numerically eight controls. Its cause is unverified. The paper's Table 1 workbook experiment metrics and named target totals are a cross-check, not a reason to silently discard IDs. Reconcile the difference before opening any outcomes. If membership or matching changes, publish the correction and new lock first.
5. Choose 36 hpf because it lies in the replicated normal window, has separate normal controls and has broad single-target coverage. Among the 17 single-gene labels at this time, use no combinations, no -mut labels and only ctrl-inj as comparator. Each of these 17 maps to one common gene ID. Codes such as P2 are parsed from the final underscore-delimited plate and well fields in expt3. They are provisional matching blocks, not proof of independent crosses. All challenge IDs exceed the quality floor. P3 has no ctrl-inj at 36 hpf, so exclude hgfa. P9 and P10 each have one eligible target, so use them only for signed secondary estimates. In challenge.csv the control count repeats for each target in a block. Count it once per block.

| 36 hpf plate | Single targets | Perturbed embryos | Shared controls | Role |
|---|---:|---:|---:|---|
| P2 | 6 | 47 | 8 | Primary |
| P7 | 3 | 28 | 4 | Primary |
| P16 | 2 | 16 | 4 | Primary |
| P19 | 3 | 24 | 8 | Primary |
| P9 and P10 | 2 | 16 | 12 | Secondary |
| P3 | 1 | 8 | 0 | Excluded |

## Does normal variation survive measurement noise?

Only development-assigned nuclei contributed. I streamed the reference matrix, checked all 523,335,834 coordinate entries against the header and matched summed UMIs to the metadata for the selected development columns before the floor. Zero discrepancies. Both gene tables have the same 32,031 unique IDs. The 392 retained embryos contributed 300,318,295 counts.

Within each embryo sort nuclei by SHA-256 of the exact cell field, with source row as tie-breaker. Put alternating rows in A and B, starting with A. For each half sum counts, divide by total counts in that half, multiply by one million and transform with log2(1 + value). For each half and gene subtract the corresponding age mean. Across embryos correlate A and B residuals for each gene using Pearson correlation. For the negative control pair each A with the preceding retained B in the same age's hash-sorted list, wrapping around. This is a single descriptive mismatch, not a significance test.

| Quantity | Matched halves | Mismatched within age |
|---|---:|---:|
| Median correlation across 8,153 genes | 0.1953 | −0.0004 |
| Genes with correlation ≥0.20 | 3,988 | 27 |
| Genes with correlation ≥0.30 | 2,313 | 2 |

Eligibility here is at least ten total counts in at least 196 development embryos. Across individual ages the median matched correlation over these genes ranged from 0.157 to 0.285. The overall signal is encouraging but modest. Depth, dissection quality, shared capture efficiency and cell composition can produce such repeatability too. Age is partly confounded with plate. The halves share one animal and are never two biological replicates.

**Key limitation.** Only five of the 14 primary intervention genes reach that count floor. The rule selects downstream readouts only. It must never be used to drop test cases. For example, one primary gene was detectable in only 49 of 392 normal embryos. A failure on sparse genes is a finding about observability. A separate tissue-aware study would need a new test panel.

## Files and integrity

Use the exact object names under [ZSCAPE S3](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/). Hashes below are SHA-256 of compressed bytes. No raw matrices are redistributed.

| Object | SHA-256 |
|---|---|
| [zscape_reference_cell_metadata.csv.gz](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_reference_cell_metadata.csv.gz) | `48c6aac585dda7a846cfb211ca72ae1c53013d27878eda052e4bee17241dbb1e` |
| [zscape_reference_gene_metadata.csv.gz](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_reference_gene_metadata.csv.gz) | `2474ae0d453448da321e7540c48703b86030c406f2ee3b293ffedaaba31f0072` |
| [zscape_reference_raw_counts.mtx.gz](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_reference_raw_counts.mtx.gz) | `824b2b827ec2471df9b9af8704ddb51d0338cbbdc75d604d884561b172dea091` |
| [zscape_perturb_full_cell_metadata.csv.gz](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_perturb_full_cell_metadata.csv.gz) | `89050e0158507c228e36dc1fdbd6820821c3ee0654c7ae9015037c239933d458` |
| [zscape_perturb_full_gene_metadata.csv.gz](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_perturb_full_gene_metadata.csv.gz) | `4ab39cbc59986ec013f1f74e3224ad2d0f8717d67be54266397f81329ceb4094` |

[Challenge expression](https://trapnell-lab-s3-zscape.s3.us-west-2.amazonaws.com/zscape_perturb_full_raw_counts.mtx.gz) was checked by HTTP HEAD only. Its reported size was 3,031,865,087 bytes. A separate evaluator must hash the actual download. The original data release applied filtering, hashing and some manual curation. No claim of complete independence of upstream preprocessing is warranted.
