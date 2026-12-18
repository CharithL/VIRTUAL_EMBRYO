# Do human organoids and gastruloids help predict an omitted human stage?

## Pilot specified before scoring

Compare human embryo plus mouse embryo data (HM) against those same inputs plus human cortical organoids and human gastruloids (HMOG). Hold out the expression profile of one CS13 embryo. Scores measure prediction of gene expression aggregated across cells in one specimen. They cannot establish how anatomy, lineage, physiology or intelligence develop.

The proposed [HOSTA CS11 test](../../research/day39/) requires sample-level data that the supplied supplements lack. The public CS13 pilot is a separate test with a different target. No synthetic embryo is substituted. Do not use the HOSTA heatmap, CS11 projections, target expression or fitted models from the data providers to train or tune this comparison.

## Inputs

| Code | Data | Use |
| --- | --- | --- |
| H | [Xu et al. human series](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE157329), public 1,361-gene aggregate matrix | CS12_emb1 as early anchor, mean of CS15-16_emb3 to emb5 as late anchor. Reserve CS13_emb2. |
| M | Mouse Organogenesis Cell Atlas, lifted to human IDs | Average profiles within E8.5, E9.5 and E10.5. E8.5 columns are technical groups. |
| O | [Gordon et al. human cortical organoids](https://doi.org/10.1038/s41593-021-00802-y) | Early culture samples at day 25, days 26–55 and days 56–80. Average within each bin. |
| G | [Human gastruloids](https://doi.org/10.1038/s41556-024-01487-8) | Seven profiles. Keep the five conventional and two RA profiles separate. |

H, M and G come from [Shendure lab staging matrices](https://github.com/shendurelab/Human-RA-Gastruloid/tree/38a5023c2f172f06a184b6a847a5ae057c964fb3/Staging). The authors' [preprocessing](https://github.com/shendurelab/Human-RA-Gastruloid/blob/38a5023c2f172f06a184b6a847a5ae057c964fb3/Staging/Pseudobulk_datasets.R) uses a preselected variable-gene panel. Upstream gene selection may have seen the target. This is an exploratory holdout conditional on that panel. O comes from [the study repository](https://github.com/dhglab/human_cortical_organoid_maturation/tree/7fa6969a473e123781bff44d0b182c75e396e36e). The input loader pins the revisions and SHA-256 hashes. It reads only the needed numeric matrices and metadata. No source data are redistributed here.

## Frozen comparison

1. Use one common set of genes. Keep unambiguous pairs unique by human ID, mouse ID and human gene symbol in the supplied mapping. Match names across all four matrices. Do not filter genes by expression. Normalize each column independently to log2(1 + counts per million) within this shared gene set.
2. Use a linear estimate from the human anchors with a late weight of 2/7, treating CS15–16 as 15.5. This is a stage-index assumption. Use the same weight for all arms. Also score a 20% shrinkage toward the mean of the other genes (H_mean).
3. For each augmented arm, use auxiliary profiles as features across genes. Standardize each feature over matched genes. Predict each gene’s human anchor estimate from the other genes using ridge regression, an unpenalized intercept and penalty 0.1 times panel size. Use exact leave-one-gene-out predictions with a fixed design. Mix 80% original anchor estimate and 20% ridge estimate. This tests whether similarities between genes in the auxiliary samples help smooth human estimates. It does not align culture days to Carnegie stages or generate new cell lineages.
4. Freeze predictions before scoring. Score H, H_mean, HM, HMO, HMG and HMOG on the same CS13 column. The primary quantity is MAE(HM) minus MAE(HMOG). Positive is better for the added sources. Also report RMSE, Pearson correlation and the number of genes whose errors decline or increase. Keep a human-only benchmark even if augmented models perform poorly.
5. Repeat 500 times after jointly shuffling O and G gene identities relative to H and M (NumPy seed 20261218). Count shuffles matching or beating HMOG. This control asks if correct gene matches matter. Randomizing column order would leave this regression unchanged. Shuffles are not biological replicates.
6. Report sensitivity to late weights 0.25, 1/3 and 0.5, auxiliary weights 0.1 and 0.4, and omitting each late embryo in turn. Change one setting at a time. Do not select a best setting on CS13. Require a positive primary difference, lower error than unassisted H, fewer than 25 competitive shuffles and positive differences under every sensitivity check before recommending a replication of this specific model.

Even a pass is limited to one aggregate profile. Genes within a single embryo are correlated. There is no estimate of between-embryo uncertainty, and brain, gastruloid and whole-embryo tissue mixtures and developmental timing differ. A stronger study needs untouched embryos at several stages and separate tests of neural cell composition and position.

## Reproduce

Use Python 3.10 or newer. From this directory run the following commands.

```sh
python3 -m pip install -r requirements.txt
python3 run.py --fetch --out local-results.json
python3 -m unittest -v
```

For offline use, put the five files named in [inputs.py](inputs.py) into the ignored inputs directory and omit --fetch. Inputs are checked before parsing. Replacing the held-out counts in the isolation test must leave all training arrays unchanged. The analytic leave-one-out predictions are tested against explicit refits.
