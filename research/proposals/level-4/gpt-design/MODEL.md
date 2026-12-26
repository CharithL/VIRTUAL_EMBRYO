# GPT design · A normal-only molecular state for CHARITH

**Proposal, 25 December 2026. No model execution.** The [reference module](model_reference.py) specifies the encoder, decoder and loss. It has not been imported, compiled, trained or tested. A data custodian, training pipeline, comparators and independent scorer would still need implementation and a separate GitHub lock before any run.

## Scientific claim

Can a common representation learned from normal zebrafish specimens in three studies predict differences in concealed gene measurements between two same-age individuals measured by another study?

The [4B-0 measurement](FINDINGS.md) found modest agreement when both halves measure the **same** genes. A future predictor must use **other** genes, different nuclei and an unseen study. Neither the 0.03840 adjusted agreement nor the 0.04888 local-match agreement is a pass threshold. There is no claim that either value can be attained.

Use self-supervised learning. The answer for training is a second measurement, and the output is a relative rank contrast. The model receives no pathway list, known regulators, gene names, tissue labels, precomputed trajectory, knockout information or annotations of biological relationships. The supplied correspondences are common gene identity, membership in one specimen, and the study protocol used for pairing. The design assumes that some relationships transfer across protocols. This is the claim to test.

## Experimental boundary

| Source | Unit and grouping | Role |
|---|---|---|
| [Daniocell](https://daniocell.nichd.nih.gov/) | One biological pool per collection and stage. Combine high and low loading channels from the same material. Never split a multiplexed run across folds. Treat Drop-seq and 10x as separate protocols. | Normal source with cell-level splits. Use the precise early stage metadata where available. |
| [Zebrahub](https://doi.org/10.6084/m9.figshare.20510367.v1) | One embryo, four at each audited 10, 12, 14, 16, 19 and 24 hpf stage. Count the duplicate 14/15 hpf release once at 14. | Normal source with individual cell splits. Also a separate reciprocal transfer fold. |
| [White RNA-seq](https://elifesciences.org/articles/30860) | One library per pool of 12 embryos. No artificial cell splits. | Normal source using disjoint genes from the same library. Report a sensitivity without this weaker task. |
| [ZSCAPE](https://cole-trapnell-lab.github.io/zscape/downloads/) | One embryo per row in the 392-ID development allocation, with disjoint nuclear halves. | Future scoring only. No training, calibration, age fitting, checkpoint selection or gene filtering on this study. |

Limit source stages to the audited normal range through 36 hpf. No DeTCT or microarray profiles in the primary fit. Their narrower panels should remain external questions. Leave the 79 and 48 reserved ZSCAPE normals and all interventions untouched. No cells from pooled sources receive invented embryo identities.

The custodian must verify the 25,194 stable IDs in [the locked mask](measurement/panel.txt) against the four original count tables, use a common anonymous permutation and keep its key outside the training checkout. Use the exact structural intersection from the earlier audit. Keep missing measurements distinct from observed zeros. Stop on missing IDs, duplicated specimens, provenance uncertainty or panel disagreement. Do not select genes by target coverage, observed change or the 4B-0 results.

## One training example

1. Select a source with equal probability by study and a protocol within study. Draw two distinct biological units i and j from the same protocol, without using their ages to create pairs. Use each biological unit with equal marginal probability. Never match two studies by an assumed biological state.
2. Split cells uniformly without replacement inside each unit into two nearly equal parts A and B. Keep all nuclei at evaluation. The sampling sensitivity found that equalizing at 50 nuclei per half with common UMI totals reduced agreement to 0.01230 on the same 392 embryos. For White, use the same bulk library on both sides and disjoint gene sets.
3. Randomly divide all anonymized genes into two sets V and H of 12,597 each. Both specimens use the same division. Present only counts from A on V. Rank the genes in V separately per specimen. The target consists of ranks from B on H, computed independently. Average ties, then subtract (12,597 + 1)/2 and divide by 12,597. No denominator for an input uses hidden counts.
4. Predict H for i and j. Minimize the mean over H of the **squared** difference below. Repeat with the halves reversed and with V and H exchanged. Each forward pass receives only its designated input. Use fresh partitions for subsequent training batches.

    error(g) = [prediction(i,g) − prediction(j,g)] − [observed(i,g) − observed(j,g)]
    loss = mean_g error(g)^2

A constant prediction per gene cancels. It gives the same loss as a zero-difference forecast, which generally has positive squared error. In training, the hidden side provides supervision and can become visible on a different pass. In evaluation the model is frozen before either direction is scored.

## Architecture

The state is a 16-number vector per specimen or biological pool. W and Vmask are learned tables of size 25,194 by 16. The input x contains centered observed ranks, with zeros at concealed coordinates. The binary visibility vector m distinguishes a concealed coordinate from an observed central rank.

    z = tanh(x W + (m − 0.5) Vmask + b)
    prediction(H) = z W[H]ᵀ

The output reuses W. All studies share both tables and the 16-dimensional bias. No learned assay code is needed at inference. The model has 806,224 trainable scalars, despite its narrow state. The number of independent embryos and pools is small, so the linear comparison and grouped validation are essential. The bottleneck dimensions have no assigned biological meanings. The contrast objective leaves the absolute origin across studies uncertain.

**Proposed fit settings.** Start W with independent zero-mean Gaussian values of standard deviation 1/√25,194, and the mask table and bias at zero. Use AdamW with learning rate 0.0003, weight decay 0.01, betas 0.9 and 0.999, epsilon 1e−8. One update averages four panel and half directions for eight pairs per study with equal study weight. Use seeds 4101, 4102 and 4103. Retain every seed, report each and average forecasts for the prespecified ensemble. No biological or target-specific initialization.

These settings are proposed pilot choices. Before fitting, commit exact source manifests, grouping keys, folds, validation masks, seeds, preprocessing, software versions and all scorer code. Use grouped source-only validation to choose the update count from 250, 500, 1,000 and 2,000 by lowest mean validation contrast loss across studies and seeds, breaking ties toward fewer updates. Keep a complete clutch, pool, multiplexed run or technical family together. If a source lacks enough independent validation units for within-protocol pairs, document that limitation and resolve the fold design before a run. Refit from scratch on the authorized sources for the chosen duration. Never select the best seed.

## Future evaluation, currently locked out

Freeze all transforms, software, thresholds, weights and baseline fits before the evaluator receives them. Do not pass the quality variables or ages to the encoder. The evaluator should lock predictions and exact specimen and mask assignments before computing scores. No target-domain adaptation or normalization fitted on ZSCAPE is allowed.

### Molecular endpoint

Use the 4B-0 original nuclear split and both complementary gene panels. In each direction the readout is the other set of genes measured in the opposite half. Calculate a score per age t, summing over both half directions, both gene directions, hidden genes and specimen pairs.

    Q(t) = 1 − sum((predicted difference − observed difference)^2)
                 / sum(observed difference^2)
    Q = equal-weight mean of Q(t) over all ten ages

A zero forecast gives Q = 0. Negative is worse. Do not divide by the measured R. Flag a missing age or zero denominator as an invalid primary comparison.

- **Primary model comparison.** Use the three nearest same-age quality matches per embryo from the [precommitted rule](MEASUREMENT.md). This preserves the proposed matched-pair task. The corresponding same-gene agreement was 0.04888.
- **Required technical check.** On all within-age pairs apply the same 4B-0 nuisance projection to both predicted and observed rank matrices after forecasts are frozen. Recompute Q. Its same-gene measurement counterpart is 0.03840. This scoring-only projection can remove biology and can couple errors. Report the matched result separately.
- **Sensitivity.** Report full within-age pairs without projection, the stronger adjustment, each age, alternate mask assignments, each leave-one-P-code-out value and all three seeds. Keep every result. For uncertainty delete one embryo at a time and reconstruct matches and projections. Use paired changes in Q, retaining the same omitted specimen for every method. Qualify the intervals for shared clutches and batch effects.

### Comparators and decision

| Comparator | Question |
|---|---|
| Zero difference and recorded age alone | Can the model distinguish same-age individuals? |
| Reassign the readout half to another embryo within age and inferred block | Does it require correct specimen pairing? Report a fixed collection of 100 derangements using PCG64 seed 4110. |
| Same architecture with the nonlinearity removed | Does the nonlinear state contribute? |
| Source-only PCA on visible ranks followed by ridge regression to hidden ranks | Can an ordinary linear representation explain the result? Use 16 components or the available centered rank if smaller, and choose ridge penalty on grouped source validation only. |
| Source-only quality regression using visible library depth and cell yield where available | How much of the gain is available from sampling quality alone? Use the same eligible sources for this comparison. |
| Single-source fits and a fit excluding White | Does combining studies or bulk supervision help? |

A transferable molecular signal requires positive matched and technically adjusted Q, correct pairing better than the average shuffled pairing, and positive conditional lower 95% bounds for those three comparisons. Check that the adjusted score stays positive after each block omission. Treat uncertainty as conditional, given the limited independent collections. Claim a benefit from nonlinear modeling or integration only if paired improvements also exceed the strongest corresponding linear or single-study comparator with positive lower bounds. Report inconclusive results if uncertainty spans zero. No relaxation after inspection.

### Separate checks of scope

After training, an independent regularized linear readout may learn age from frozen source embeddings with source ages only. Report rank ordering of held-out stage medians and absolute age error without a new scale or offset. A clock can pass even if the molecular score fails. For a reciprocal, exploratory whole-study transfer check, start from scratch, omit Zebrahub completely and train on Daniocell and White only. Use all same-age pairs of the four fish per age. A full within-age nuisance projection is infeasible with four fish. Do not use this fold to choose the primary method.

No stage result establishes a common developmental law. Tissue proportions, handling, residual staging and unmeasured family effects can explain a molecular gain. A subsequent experiment would have to forecast later normal populations. Masked reconstruction cannot serve as a knockout operator.

## Evidence behind the choices

[Random masking in single-cell self-supervision](https://doi.org/10.1038/s42256-024-00934-3) motivates the learning task. We exclude curated gene programs. [Hrovatin et al.](https://doi.org/10.1186/s12864-025-12126-3) show the difficulty of cell and nucleus integration. Their evaluation uses cell annotations, so it is unsuitable as our selection rule. [Weinreb et al.](https://doi.org/10.1073/pnas.1714723115) explain why snapshots leave dynamics underdetermined. [PRESCIENT](https://doi.org/10.1038/s41467-021-23518-w) and [DiffusionOT](https://pmc.ncbi.nlm.nih.gov/articles/PMC13557085/) are relevant to a later forecasting experiment. The paired contrast, numerical settings and decision rules here are proposed for CHARITH.
