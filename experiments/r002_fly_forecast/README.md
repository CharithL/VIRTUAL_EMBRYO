# R002 · Forecasting fly circuit anatomy

[**Results and decision**](results/README.md) · [Predictions saved before scoring](results/LOCK.md)

A retrospective check of [the CHARITH protocol](../../research/proposals/r002/continuous-forecast.md) using [Dombrovski et al., Nature, Fig. 3e](https://doi.org/10.1038/s41586-025-09037-4). The [input manifest](manifest.json) pins the article source ZIP, workbooks, animal counts, split and checksums. No chart tracing. The two workbook copies contain the same experiment and are compared rather than stacked.

The outcome is mean overlap volume in µm³ between LPLC2 axons and giant fiber dendrites. This is cross-sectional. The same row number in different columns does not identify the same fly. Per the caption, each value represents one side per animal. Batch and side labels are absent. We retain every observation, including any zeros.

## Execution order

Publish this implementation before running tests. Use CPython 3.12.16 on CPU with the pinned packages. Work in this directory. Set CODE_SHA to the implementation commit, or use the recorded SHA in the published results for replication.

```bash
python -m pip install -r requirements.txt
python -m unittest -v test_rules
python extract.py run
python forecast.py run/train.csv run/forecast.json --commit "$CODE_SHA"
```

The extraction command can use a downloaded copy of the [PMC source archive](https://pmc-oa-opendata.s3.amazonaws.com/PMC12350164.1/41586_2025_9037_MOESM4_ESM.zip) via `--archive FILE`. It validates both sheets and separates the 96 h rows without printing values. The forecast process receives only the 48 and 72 h file. Commit the training extract and frozen forecasts before scoring. Record the commit as LOCK_COMMIT and the printed SHA-256 of the published forecast file as LOCK_HASH.

```bash
python score.py run --lock-hash "$LOCK_HASH" --lock-commit "$LOCK_COMMIT"
```

## Interpretation fixed before execution

- Compute M0 last mean, M1 absolute trend, M2 shared log rate and M3 per-genotype log rates. Use the two 96 h means as targets. The primary metric equally weights the groups' absolute errors. Signed error is prediction minus observation. Contrast error is the absolute error of the WT minus null difference.
- Within each of 5,000 draws, resample brains separately by age and genotype, refit each model, and use the same draws for every model. Recompute the best simple error in each draw. Use seed 20261219 and percentile intervals. No rate interval if any draw has undefined rates. Absent batch labels preclude batch adjustment.
- Advance M3 only if the lower 95% bounds for both min(M0,M1) minus M3 and M2 minus M3 exceed zero and it beats the better overall simple baseline in each group. Use M0 for an exact baseline tie. Choose no alternative rate after scoring.
- Save the primary score first. Then compare the reconstructed 72 h means from 48 and 96 h. A separate audit computes Welch p-values for comparison with the caption. Neither diagnostic is another forecast.
- The previously published pattern is known. One forecast age cannot establish out-of-study accuracy. No individual synapse, electrical activity or human embryo endpoint is evaluated. The conditional McFarland check uses a different assay and requires its own verified source rows.

Source measurements © the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), extracted and reshaped from the paper's source data. Cell addresses are retained for traceability. CHARITH forecasts and comparisons are new calculations.
