# CHARITH Level 4A | Fixed-panel molecular challenge

[Overview](README.md) · [Data evidence and limitations](DATA.md) · [Normal split](normal-split.csv) · [Evaluator groups](challenge.csv)

**Proposal v1. No model run.** The next authorized work would be design verification, then a separately approved implementation. All numerical cutoffs below are design choices. They are not measured performance or a power calculation.

## Claim at risk

Do small, reproducible differences between normally developing embryos contain information about **which downstream genes will change and in which direction** after a previously unseen disruption?

Test the narrowest version first. The unit is one whole embryo at one collection time. Different ages contain different animals. A fixed estimator sees only normal expression, age and sample grouping. A target ID and a generic suppression command define the query. No downstream effects are supplied. The response is a vector of signed relative RNA changes at 36 hpf, including shifts in tissue composition. This is a test of predictive information in normal variation. A correct answer could arise from a common upstream cause. It does not uniquely identify a causal wiring diagram.

## Before fitting

1. **Custodian.** Confirm that P codes are comparable collection blocks, identify which controls share injection and collection conditions, reconcile 812 released versus 804 reported embryos, and document parental crosses or their absence. Check whether phenotypic screening affected inclusion. The authors report selecting reagents for resemblance to established phenotypes. Even an untouched benchmark represents selected interventions. If block matching cannot be supported, keep this descriptive and require a new panel for inference. If group membership changes, version the design before unsealing.
2. **Isolation.** In a separate workspace build a count-only training export from the 392 allowlisted development IDs. Retain age, masked sample and gene IDs, and precomputed A/B membership from [the audit](DATA.md). Use an independently generated gene permutation and store the map with the evaluator. The trainer receives no challenge.csv, gene symbols, target list, UMAP, tissue labels, size factors, marker lists, test-derived feature filters, differential-expression tables, biology-pretrained parameters or online access. Never fit a transform on the combined releases. An independent reviewer checks the export against the manifest.
3. **No target selection.** Prepare a query for every feature, including genes below the output count floor. Emit the same outputs for each query. Only the evaluator reveals the 14 primary IDs after locking. The two singleton groups remain separate. No manual target exceptions, searches over intervention strength, conditioning on observed knockout efficiency, anatomy labels or repair after a failed prediction.
4. **Exposure ledger.** The designer saw target names, published examples, methods, metadata and normal expression summaries. During source identification a supplementary differential-expression workbook's sheet names, headers and row dimensions were visible. No differential-expression values were used. The mixed reference contains some expt3 columns that were skipped during count aggregation. The primary perturbation expression file has not been opened for this audit. Record any previous work with these outcomes by each participant. Use an independent implementation and scoring team where possible. This is model-blind retrospective validation, never a claim of prospectively unknown public biology.

## Fixed candidate and baselines

Use the exact split, normalization and half-specific, age-centered values in DATA.md. Write A and B for matrices with one row per retained normal embryo and one column per gene. Define X similarly from unsplit counts. Do not pool cells across embryos. A column with zero norm gives zero for every correlation involving it.

For each query j and output g, form the following dimensionless signed response score. The average uses both ways of separating the two measurements.

```text
C(j,g) = −[corr(A_j, B_g) + corr(B_j, A_g)] / 2
```

Correlations run over embryos after subtraction of age means. A high positive association gives a predicted decrease under suppression. This is an explicit, falsifiable linear response assumption applied to every gene. It supplies no biological edges or gene-specific settings. Cross-half measurement reduces some shared counting noise. It cannot distinguish a regulator from its downstream marker or recover nonlinear compensation. It is a first empirical predictor, not a simulator of how an embryo develops.

Use one fixed panel of readouts with at least ten total counts in at least half the development embryos. This yields 8,153 normal measurements. The evaluator removes the union of all 17 single-gene query IDs at 36 hpf from **every** scored vector after locking. Six overlap the readout set, leaving 8,147. This prevents identifying the target by its own expression or a different missing coordinate for each query. Whole-library normalization can still cause closure effects, so center each scored vector across outputs and additionally report sensitivity to a log-ratio readout below.

| Frozen comparator | Construction | What it checks |
|---|---|---|
| No change | All zeros | A forecast with the wrong sign is worse than silence |
| Age alone | Mean unsplit normal expression at 34 hpf minus mean at 36 hpf, identical for all queries | Generic developmental delay |
| Simple association | Negative Pearson correlation of unsplit, age-centered X columns | Does the extra measurement split help? |
| Unadjusted association | Same unsplit correlation before age centering, negated | Does normal within-age variation add to the time course? |
| Broken pairing | Same C after cyclically shifting the entire B rows within each age as in DATA.md | Is embryo-specific pairing important? |

No optimization or fitted amplitude is allowed in v1. All predictions are **relative signed scores**, never calibrated fold changes. Make an all-zero prediction for an unobservable query. Other numerical failures invalidate the lock. Record runtime failures and rerun only an identical verified build after resolving an infrastructure fault.

## Normal-only checks and lock

- Reproduce the identity checks, sizes, target-independent expression summaries and all 392 development assignments. Disjointness is tested using original IDs before masking. If they differ, stop and document the discrepancy.
- Freeze estimator, output panel, comparators, scorer, normalized readout definition, software environment, seed policy and all tests in a verified GitHub code commit **before** any future execution. Follow the [R003D lock convention](../../../experiments/r003d_molecular_prediction/README.md).
- As a diagnostic only, use the 79 normal holdouts then the 48 separate controls to check the correlation of normal predicted associations with age-centered associations estimated in those samples. Report the median across all queries with nonzero training variance and the count of zero vectors. Pool neither set into fitting. Report any batch shift and never choose a different predictor based on these checks.
- Write predictions and comparator outputs in a canonical order with gene-mask key commitment, sample and data digests, code SHA, exclusions and failure log. Use an immutable external artifact store for large arrays. Commit the SHA-256 manifest and immutable location separately. A second person verifies the remote lock and array hashes. The evaluator joins the secret map only after verification. Do not publish the deblinding map in the training checkout.
- The evaluator obtains the separate expression matrix and applies the frozen 100-nucleus floor, input alignment and same QC rules. Current metadata indicate no floor removals in the primary challenge. Keep raw controls and treated expression together on the evaluator side. No selection by observed response, measured guide efficiency or apparent significance. If a source file changes, stop and compare versions before scoring.

## Scoring once

Sum counts within each embryo and transform to log2(1 + counts per million), as for unsplit normal data. For target j use the equal-embryo mean of treated vectors minus the equal-embryo mean of ctrl-inj vectors from the same 36 hpf block. Share controls once per block. Use the fixed 8,147 features. Denote this observed vector by D_j. A technical sensitivity repeats scoring with log2(count + 0.5) centered over the same readouts per embryo. This never replaces the primary result.

For each method, construct S(i,j), the Pearson correlation across readouts between forecast i and observation D_j, comparing only within a block. Set a constant forecast's score to zero. If an observed contrast is constant or missing, report an invalid comparison and no pass. A broken data join also invalidates the test.

- **Signed fit F** is the mean diagonal of S, one vote per target across the 14. Report this alongside the number of positive, zero and negative cases.
- **Primary specificity T** is the mean over the same targets of S(i,i) minus the mean of S(i,j) for all other j in the same block. A generic delay forecast has T equal to zero. This statistic asks whether each forecast matches its own intervention better than the alternatives.
- **Reference distribution.** Permute entire observed target labels within each plate, recomputing the diagonal and the off-diagonal mean under each assignment. Enumerate 6! × 3! × 2! × 3! = 51,840 assignments, including the observed one. The one-sided tail fraction counts values at least as large as observed. This is a conditional target-matching diagnostic. It is an exact statistical test only under exchangeability. Target assignment may track well column, clutch or other unrecorded factors. Four plates cannot establish generalization to new batches.
- **Robustness.** Recalculate T after removing each block in turn. Report the four results and every target's score. For descriptive uncertainty use 10,000 paired resamples with PCG64 seed 41036. Resample embryos within each target and each control block once per draw, reusing that control draw for all its targets and for every method. Report percentile intervals for F, T and paired differences. If independent clutches are known, resample whole clutches jointly instead. If unknown, label intervals conditional on these specimens, potentially overconfident. Genes and nuclei are never inferential replicates.

## Interpretation fixed in advance

Call the **candidate** promising on this panel only if all are true.

1. F is positive, at least 10 of 14 signed fits are positive, and T is at least 0.05 correlation units.
2. The candidate's within-block tail fraction is at most 0.05 and T stays positive in every leave-one-block-out analysis.
3. Both F and T exceed the corresponding best frozen comparator. Report all pairwise margins and uncertainty even if tiny. If simple correlation works just as well, record no advantage for the proposed method.

These are pilot decision thresholds, not proof of causal identification or guaranteed statistical power. A block or selection problem prevents a blind-validation claim even with high scores. Report the singleton groups separately, never as extra successes in the primary analysis. No rescue by changing time, target list, strength, readout genes or statistical unit. A candidate failure can reflect inadequate measurement, effects before 18 hpf, mosaic interventions, confounding or a wrong response rule. It cannot establish that normal development contains no predictive information.

**Stronger follow-up.** A successful pilot warrants a new sealed panel with independent clutches, balanced target and control placement across multiple collection batches, frozen predictions made before outcome release and adequate earlier normal coverage. An anatomical or wiring claim needs a separately locked spatial endpoint. Do not recycle these 14 targets as a fresh blind benchmark after revision.
