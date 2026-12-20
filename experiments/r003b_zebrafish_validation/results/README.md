# R003B | Independent validation not performed

**No eligible direct or transfer cohort was verified.** Zero new larvae entered forecasting or scoring. Whether a fixed 24-hour slowing rule improves mean absolute error against the line or persistence remains unresolved. R003A's exploratory reduction is not an independent result. There is no biological forecast lock, score, interval, or trajectory plot to report.

## What the audit established

The [audit](audit.json) checked all 28 sheets in [Du et al. 2023](https://doi.org/10.1038/s41467-023-38973-w) against the pinned source hash. Only one header matched the nine nominal hours. It was Figure 1b, columns C–K, with 16 complete count rows. Both time blocks serialized to the archived R003A SHA-256 values, including row and cell IDs. This accounts for all 16 arbors from the same 15 larvae. No new candidate file met the documentation requirements to enter the cross-cohort duplicate screen. The empty decisions list means no approved imports. The [18 inventory entries](../inventory.csv) record pre-import decisions. The scan detects horizontal elapsed-hour headers, not arbitrary unlabeled data. Manual checks of worksheet headers, methods, supplements and repository records complemented it.

[Figure 1d–f](https://pmc.ncbi.nlm.nih.gov/articles/PMC10238477/) is the best follow-up lead. These cohorts have a six-hour schedule from 4 to 6 dpf but different lighting. The workbook reports detrended rates in Figure 1c,d (DDLD starting at B23 and LLLD at B47) and Figure 1e,f (DLDL and DDDL). Figure 1c derives from 1b. A local Cell1 label cannot establish fish identity. Without counts, mapping and non-overlap these cannot be tested. They would test transfer only. Supplementary Figure 1c has nine individually linked larvae but daily sampling. Supplementary Figure 10b–d shares Figure 4b–d data. The 2018 study describes short imaging windows and makes underlying data available by request. A request-only archive cannot be assumed to contain the missing series.

A direct test needs separately documented unperturbed larvae under 14 h light and 10 h dark starting at 4 dpf light onset. Each arbor needs raw counts at elapsed hours 0, 6, 12, 18, 24, 30, 36, 42 and 48, fish and arbor identifiers, cluster information, nominal phase, reporter and assay documentation, and a reliable exclusion of all R003A animals. For inference the protocol requires 12 independent units. Counts alone do not establish functional connectivity, learning or human development.

## Chronology and reproduction

1. [Initial protocol and code](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/2a103051c907d3e5936babf0e385fdc9b58302ee) on main verified before tests. Nine checks passed and a synthetic fixture lacked ids_namespace. No source audit ran in that failed invocation.
2. [Fixture fix](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/5f20468e288b2abe2fa155de4ce03a4337782926) verified before rerun. All 10 tests passed. The audit found only the spent cohort.
3. [Archive verification](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/74c83b78eecb6f6d797e4e48f5a60b74a892ac9f) added a stronger exclusion check without changing eligibility or analysis. All 15 implementation and documentation files read back exactly from GitHub before rerun. All 10 tests passed again. Two audits produced identical bytes.

See [test log](tests.log), [protocol](../PROTOCOL.md), [search](../SEARCH.md) and [checksums](SHA256SUMS). Commands from the experiment directory in a fresh checkout with the [pinned environment](../requirements.txt). Execution used a previously obtained copy of the same source workbook, verified by SHA-256. For a new checkout download it as in the parent README.

```sh
python -m unittest -v
python audit.py private/du.xlsx private/replay.json
cmp results/audit.json private/replay.json
sha256sum -c results/SHA256SUMS
```

The test runtime varies. Do not overwrite the archived test log. No new biological scores were generated. [Replication instructions](../README.md) cover the future Git lock path.

## Unsent request to the Du et al. corresponding authors

Could you share a blinded specimen manifest for any unused PGUSG larvae imaged every six hours from 4 to 6 dpf, especially under standard 14 h light and 10 h dark conditions? We have already used Figure 1b. Could you identify all overlaps with its 15 larvae, including controls shared across figures, and provide stable larva, arbor and clutch or batch IDs, light onset, age, reporter, imaging schedule, missing frames and reuse terms? For the other Figure 1 lighting cohorts, could you provide the original absolute Sypb-EGFP punctum counts before detrending? We would like the first five observations through hour 24 separately from the counts at 30, 36, 42 and 48 h, so a custodian can hold those outcomes until predictions are locked.

No authors were contacted.
