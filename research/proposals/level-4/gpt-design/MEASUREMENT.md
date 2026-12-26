# Level 4B-0 · Measurement plan

25 December 2026. Fixed before calculating the new estimates. This is a descriptive measurement audit. No training, imputation, perturbation analysis, model comparison or held-out forecast is authorized by this document.

## Question

When two embryos collected at the same recorded age differ in the **ranks of gene abundances**, how much of that difference recurs in two disjoint samples of their nuclei? This question concerns repeatability in the released material. The halves share an animal, processing, hash assignment, staging and possible systematic error. A result cannot partition true development from those shared effects.

## Scope

- Use the [existing manifest](../normal-split.csv), unchanged. Restrict to its 392 development embryos after the original recovery floor. Verify expt2, 28C, ctrl-uninj, age and nucleus counts. Do not use either the 79 or the 48 diagnostic normals or any challenge profiles. The mixed reference is streamed. Coordinates of other columns are skipped before their count values are parsed.
- The source is the [ZSCAPE reference](https://cole-trapnell-lab.github.io/zscape/downloads/) from [Saunders et al.](https://doi.org/10.1038/s41586-023-06720-2). The [input hashes](../DATA.md) are checked again. Entry counts and each retained nucleus's UMI total must agree. A UMI counts a captured RNA molecule.
- The [feature mask](measurement/panel.txt) has one binary digit per row in ZSCAPE gene metadata order, ignoring whitespace. A one denotes membership in the previously audited 25,194 unique stable IDs shared among Daniocell, Zebrahub, ZSCAPE and White RNA-seq. This is the D,H,Z,W intersection in id_crosswalk.csv (SHA-256 8266331076aadb96545fe9d5c384e7314aba4e0dcb7ef83e82c14da68072da67). No expression threshold, marker, downstream phenotype, cell type, target list, published manifold or regulatory network is used.
- Split nuclei by alternating the SHA-256 order of cell names within embryo with original row order for ties, A first. This reproduces the Level 4A split. Partition the gene panel by ordering the stable IDs hashed with prefix B0-mask:0: into two sets of 12,597. Treat both sets in turn as the hidden readout and concatenate their **separately ranked** measurements. Average ties, including zero counts. Center ranks at (panel size + 1)/2 and divide by panel size. Here panel size means 12,597. Evaluate the same genes across A and B. No visible-to-hidden prediction is made.
- Repeat three times with prefixes B0:1: through B0:3: for cell names and B0-mask:1: through B0-mask:3: for genes. Report all repeats as sensitivity checks. The original assignment is primary.

## Estimand

For each age separately let A and B be matrices of ranked profiles with rows for embryos. For a pair i,j let a and b be their respective row differences in each half after the specified adjustment. Sum over eligible pairs and both gene panels within each age.

    R = 2 sum(a · b) / sum(||a||² + ||b||²)
      = 1 − sum(||a − b||²) / sum(||a||² + ||b||²)

Use the unweighted mean of the ten age-specific ratios. A common gene offset cancels. Preserve negative estimates. There is no cutoff for excluding a low-reliability age. Under a common signal with exchangeable, independent, zero-mean measurement errors, the ratio of expected numerator and denominator is the repeatable share of half-sample contrast energy. With systematic bias or coupled noise the interpretation is restricted to agreement. This statistic is neither an estimate of the fraction of genes regulated nor a certified ceiling for prediction from other genes. The earlier Level 4A gene-wise log-CPM correlation has a different scale, grouping and feature set.

### Adjustments

1. **Age only.** Use all pairs in the same age. Each age has one inferred P code. This also holds the code fixed. It cannot estimate independent age and plate effects.
2. **Local matching.** Use directed pairs to the three closest other specimens at the same age by Euclidean distance in the five standardized quality variables below. Break ties in manifest order. Report mean absolute gaps for all versus matched pairs. This is a sensitivity measure for the proposed prediction task. It does not change the primary estimate.
3. **Primary technical adjustment.** Within age and separately for each half, project the ranked columns off one common nuisance design. Use an intercept, log nucleus yield, log mean UMIs per nucleus, mean mitochondrial UMI percentage, mean log(1 + hash UMIs), median log(1 + top/second hash ratio), numeric well row and column, and the square of centered log total UMIs. The first five continuous variables after the intercept are the matching variables. Use whole-specimen quality summaries shared by both halves. These are descriptive nuisance adjustments and never prediction inputs. No cross-gene predictor is fitted. The orthogonal projection uses a relative singular-value tolerance of 1e−9. For residual matrices with zero column means, the all-pairs sum reduces to the number of embryos times the corresponding matrix inner product.
4. **Stronger adjustment.** Add categorical row and column effects and log mean detected genes per nucleus. This may remove biological variation as well. Report it separately. Whole-specimen covariates can couple the errors of the halves. No assumption of complete removal of technical effects is warranted.

### Sampling sensitivities

For the original split use exactly 50, 100, 200 or 300 nuclei per half where available. Use the first nuclei in the same hash order. Report separately for each size the original measurement on those same embryos, the fixed nucleus measurement, and the result after also sampling UMIs without replacement to an identical total within age and gene panel across specimens and halves. Use the smallest available total in that stratum and a fixed PCG64 seed. Omit only strata with fewer than ten eligible specimens in these size checks. Report retained ages and embryos explicitly. Changes across sizes can reflect eligibility. Compare with the original measurements on that size's own subset.

### Uncertainty and reporting

For the primary assignment, delete one whole embryo at a time, recomputing the projection. Add within-age jackknife variances and divide by 100. Report a normal approximation using 1.96 standard errors conditional on the sampled age groups and on independent embryos within age. Separately show each leave-one-P-code-out estimate. This does not quantify between-study or between-clutch uncertainty. Never count nuclei, pairs, genes, or repeats as independent animals.

Inspect the primary estimate, conditional interval, all ages, technical sensitivities and dependence on sampling depth before interpreting feasibility. If repeatability is indistinguishable from zero, flag the measurement as unresolved. Do not tune the panel, select ages or silently relax the adjustment. Any subsequent study using these 392 embryos is model-held-out and retrospective. The prior data audit and this analysis have already informed design decisions.

## Reproduction of the measurement only

The script needs Python with NumPy, pandas and SciPy, a C11 compiler, gzip, and roughly 3 GB of free temporary disk. Retain the three original reference files named zscape_reference_cell_metadata.csv.gz, zscape_reference_gene_metadata.csv.gz and zscape_reference_raw_counts.mtx.gz together in a local directory. The compressed objects are linked in [DATA.md](../DATA.md). From this document's directory, choose a fresh output path.

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 measurement/measure.py /path/to/reference /path/to/new-output

Scratch files hold selected count coordinates only and are removed on completion. No specimen-level expression is published. The script contains no model runner.
