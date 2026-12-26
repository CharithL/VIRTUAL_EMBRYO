# Level 4B-0 · What repeats between samples of the same embryo?

**25 December 2026 · Descriptive measurements only.** The [measurement plan and code](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/19cc2e0d1bd0b0b95795ea660bc2c0d0da9699f2/research/proposals/level-4/gpt-design) were committed and verified on GitHub before the first calculation. The calculation finished with no changes to that plan.

**Main finding.** After accounting for recorded age and measured technical factors, agreement between disjoint nuclear halves was **R = 0.03840** on a scale where zero is no agreement and one is exact agreement. Under independent symmetric measurement error this would correspond to roughly **3.84%** of the measured contrast energy recurring between halves. The conditional 95% interval is 0.03534–0.04146. All ten ages gave positive estimates. The result supports a small repeatable component at the available depth. Its biological origin and predictability from different genes remain open.

## What was measured

For two normal embryos collected at the same age, ask which genes rank higher or lower in one embryo. Repeat on other nuclei from the same two embryos, using the same gene panels. Compare those two difference vectors, retaining their magnitudes. The reported R pools over genes and pairs within each age, then averages the ten age estimates equally. It measures agreement of **same-gene** contrasts across halves. [The estimator and all adjustments are specified here](MEASUREMENT.md).

| Same 392 embryos, original split | R | Interpretation |
|---|---:|---|
| Same age and inferred plate code | 0.07152 | Includes specimen-level technical differences |
| Three nearest quality matches per embryo within age | 0.04888 | Less imbalance with no projection |
| **Age and linear adjustment for measured technical factors** | **0.03840** | Primary estimate |
| Also adjust for categorical well position and gene detection | 0.03441 | More aggressive adjustment may remove biological differences |

In the primary calculation each half was adjusted separately for nucleus yield, mean RNA counts per nucleus, mitochondrial fraction, barcode signal and separation, well row and column and curvature in total count depth. One inferred plate code occurs per age. Comparing within age holds that code fixed, but cannot separate an age shift from a plate shift. The authors describe processing individual embryos in separate wells in the [paper](https://doi.org/10.1038/s41586-023-06720-2). The code names inferred from the release do not establish clutch independence or random allocation.

The drop from 0.07152 to 0.03840 is 0.03312 agreement units. Interpreting that entire drop as technical contamination would overstate the evidence. Cell yield and mitochondrial RNA can themselves vary with development. Conversely, all nuclei from one embryo share handling, which can leave an artificial signature even after the adjustment. Tissue mixture, fine age differences, maternal and genetic variation are unresolved. The 0.03840 estimate is **neither a fraction of genes nor a prediction accuracy**. A contrast may repeat without being inferable from any visible gene.

## Results by collection age

| Hours post-fertilization | Embryos | Inferred block | Age only | Primary adjusted | Stronger adjustment |
|---:|---:|---|---:|---:|---:|
| 18 | 38 | P2 | 0.0500 | 0.0243 | 0.0251 |
| 20 | 40 | P7 | 0.0543 | 0.0358 | 0.0367 |
| 22 | 40 | P13 | 0.0980 | 0.0474 | 0.0432 |
| 24 | 40 | P2 | 0.0548 | 0.0423 | 0.0365 |
| 26 | 40 | P7 | 0.0625 | 0.0430 | 0.0320 |
| 28 | 40 | P13 | 0.0716 | 0.0325 | 0.0333 |
| 30 | 35 | P4 | 0.0985 | 0.0442 | 0.0404 |
| 32 | 40 | P12 | 0.0661 | 0.0465 | 0.0422 |
| 34 | 40 | P19 | 0.0696 | 0.0375 | 0.0298 |
| 36 | 39 | P4 | 0.0898 | 0.0305 | 0.0249 |

All four split and mask assignments gave 0.03840, 0.03859, 0.03873 and 0.03843. These reuse the same embryos. Omitting one inferred P code at a time gave 0.03750–0.03968. The conditional embryo jackknife standard error is 0.00156. The interval does not include uncertainty from new laboratories, clutches, protocols or shared preparation errors.

## How much does sampling depth matter?

All columns below use the primary technical adjustment. In each row compare the same eligible set across the three columns. Equal RNA counts means sampling UMIs without replacement to a common total within each age and gene panel.

| Nuclei per half | Embryos | Ages | Original depth, same subset | Fixed nuclei | Fixed nuclei and UMI total |
|---:|---:|---:|---:|---:|---:|
| 50 | 392 | 10 | 0.03840 | 0.01427 | 0.01230 |
| 100 | 376 | 10 | 0.03826 | 0.02052 | 0.01861 |
| 200 | 321 | 9 | 0.04045 | 0.02870 | 0.02635 |
| 300 | 222 | 8 | 0.04393 | 0.03751 | 0.03391 |

With 50 nuclei per half and equalized UMI counts, the same 392 embryos retain about one third of their original adjusted agreement. Throwing away most nuclei to make inputs uniform would be costly. At 200 nuclei per half the 18 hpf group drops out. At 300, both 18 and 36 hpf drop out. A direct comparison of the first and last rows therefore mixes depth with sample selection.

## Audit trail

- Streamed all 523,335,834 coordinate headers from the [reference release](https://cole-trapnell-lab.github.io/zscape/downloads/). Only 155,328,527 entries in the 253,055 allowlisted nuclei contributed. The 300,318,295 total UMIs matched metadata with zero individual nucleus mismatches. All three input file digests matched. The reference mixes experimental groups, so filtering by the positive list was essential.
- The CSV reader warned about mixed types in the embryo ID column of two metadata chunks. All selected IDs, exposure fields, ages, temperatures, individual counts and per-nucleus totals passed the locked checks. Missing assignments remain outside the positive list.
- Only the 392 normal development specimens contributed. No 79-sample normal holdout, 48-sample external check or perturbation expression was analyzed. No gradient update, model inference, forecast comparison, hypothesis test or intervention was run.
- The older [Level 4A check](../DATA.md) reported median correlation 0.1953 over 8,153 abundance-filtered genes on a log-CPM scale. The new estimate aggregates contrasts in relative ranks on 25,194 genes with no abundance filter. The numbers address different measurements. They do not establish a decline from 19.53% to 3.84%.

[All conditions](results/summary.csv) · [Age-level measurements](results/by-age.csv) · [Technical matching gaps](results/balance.csv) · [Versions, counts, masks and jackknife](results/measurement.json) · [File digests](results/SHA256SUMS)

In the age table CSV, a zero limit means the original sample depth. A zero minimum panel UMI field means that no thinning budget was imposed. The mean_delta_sq column gives the average squared half-contrast per gene, averaging both halves. Scaled contrasts remain uncalibrated relative expression, without a fold-change interpretation.

**Decision.** Retain the full sample depth and every prespecified age. A modest normal-only transfer study is defensible. The evidence does not authorize causal or perturbation claims. The 392 specimens have informed design via these aggregate measurements. They can be excluded from model fitting but can no longer constitute a design-blind cohort.
