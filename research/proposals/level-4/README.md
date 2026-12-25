# CHARITH Level 4 | Can normal variation forecast a genetic disturbance?

**Design only · 25 December 2026.** No model has been fitted, run or scored for this proposal. This is a protocol and data feasibility audit. It does not dispatch a research task or authorize training.

[Dataset audit and measured normal variation](DATA.md) · [Fixed protocol and scoring rules](PROTOCOL.md) · [Normal split](normal-split.csv) · [Evaluator groups](challenge.csv)

## Decision

Start with [ZSCAPE](https://cole-trapnell-lab.github.io/zscape/downloads/) zebrafish. Use ordinary, uninjected embryos to predict the direction and relative size of downstream RNA changes in a separate set of embryos at 36 hours post-fertilization (hpf). Test whether a forecast identifies **which gene was disrupted**, even among interventions sharing a collection plate. A generic prediction of developmental delay should fail that comparison.

This is a first molecular test for CHARITH. A pass would support transfer from normal embryo variation to a fixed set of perturbations. It would leave causal identification, anatomical defects, neural wiring and whole-organism development open.

## Proposed split

| Role | Samples | Use |
|---|---:|---|
| Development | 392 embryos | Uninjected expt2, 18–36 hpf every two hours, after a minimum of 100 nuclei |
| Normal holdout | 79 | Remaining expt2 embryos, same age range and quality floor |
| Separate normal check | 48 | expt5 controls at 28°C, 24, 30 and 36 hpf. Check collection shift separately |
| Primary challenge | 115 perturbed embryos and 24 shared injection controls | 14 single-gene conditions on four plate codes at 36 hpf |
| Secondary | 16 more perturbed embryos and 12 more controls | Two singleton plates support a signed comparison but no within-plate target swap |

Counts are based on released IDs and inferred plate codes. They do not establish independent parental crosses, randomization or statistical power. Confirm plate and control provenance before execution. The reference file itself shares 167 IDs with the perturbation file. Exclude all expt3 from learning. Use original counts and a positive allowlist, never the published joint embedding, marker lists or cell types.

## Proposed experiment

1. A data steward isolates normal embryos, replaces gene names with anonymous IDs and withholds the target map. Select downstream features from normal observations alone. No curated regulatory edges, pathways, target-specific settings, pretrained biological models or experimental response labels.
2. Estimate a single rule relating natural within-age fluctuations to the rest of the transcriptome. Apply one identical suppression operator to every measurable gene. Preserve predictions for weak targets and count unsupported cases. Compare with a time-only model, ordinary correlation, no change and broken embryo pairings.
3. Freeze all predictions, failures, features, code, input hashes and scoring rules in GitHub. Independently verify the remote commit and prediction digest before the evaluator opens perturbation expression. Keep matched injected controls sealed too.
4. Compare intervention-minus-control changes, excluding direct target genes. Test matched versus swapped intervention identities on the same plate. Report every target, the strongest simple comparator and the effect of removing each plate. Never tune on these results.

## Why only a pilot

A normal-only, split-nucleus check on the 392 development embryos found a median within-age correlation of 0.195 across 8,153 sufficiently observed genes, compared with approximately zero after mismatching halves. This supports measurable sample variation. Technical effects and differences in cell composition can also cause it. Only five of the 14 primary targets meet the same high-count rule. Retain all 14.

The study used early interventions, while the dense normal time course starts at 18 hpf. The test concerns downstream response patterns at 36 hpf. It cannot reconstruct the unobserved earlier process. This is a public retrospective challenge with a future evaluator lock. The source paper, some published phenotypes and experimental design are already known. A genuinely prospective result requires new or independently sealed outcomes.

The mouse alternative pairs [MOCA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE119945) with [MMCA](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE199308). It offers independent studies but fewer same-age controls and strain confounding. Reserve it for replication.

[Primary study](https://doi.org/10.1038/s41586-023-06720-2) · [GEO GSE202639](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE202639) · [CHARITH precedent for locking predictions](../../../experiments/r003d_molecular_prediction/README.md)
