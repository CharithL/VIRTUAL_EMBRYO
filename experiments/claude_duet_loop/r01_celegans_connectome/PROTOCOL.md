# Loop round R01 | Adult C. elegans synapse output from three larval connectomes

Frozen 20 December 2026 (UTC), before reading any adult synapse count. Round 1 of the Claude Duet forecast loop. Retrospective: Witvliet et al. 2021 published group trends (synapse number rises several-fold from birth to adulthood; existing connections strengthen). I had not seen per-neuron adult counts. Each time point is a different isogenic animal, so a "trajectory" here is one named neuron followed across animals, not one cell followed in one animal.

## Question

Does the fixed slowing rule M2 forecast each neuron's adult chemical synapse output more accurately than persistence (M0) and a straight line (M1)?

## Data

Witvliet et al., Nature 596:257 (2021), [code and tables](https://github.com/dwitvliet/nature2021) at commit 0646af9d25896ae660f97d462eab2d67282f5625, file `tables/synapse_count_matrices.xlsx` (sheets Dataset1 to Dataset8; columns presynaptic, rows postsynaptic, chemical synapse counts). Ages from `src/data/dataset_info.py`: Dataset4 16 h, Dataset5 23 h, Dataset6 27 h (L3), Dataset7 and Dataset8 50 h (adult). The file's SHA-256 is recorded in `lock/source.json`; the run stops if it differs.

## Rules and split

Inputs are Dataset4, Dataset5 and Dataset6 at 16, 23 and 27 h. The single forecast is at 50 h. Rules are R003B/R003C's, unchanged, in hours (`../common.py`): M0 last value; M1 a + b(t/24); M2 a + b(1 − 2^(−t/24)); per-unit OLS on the three early points only; clip at zero; no tuning, no pooling across units.

## Primary endpoint and pass rule

Unit: each presynaptic column label present in every sheet whose column total (all postsynaptic rows) is above zero in at least one input sheet. Endpoint: column total in Dataset8, the complete adult reconstruction used for the paper's adjacency analyses. Mean absolute error over units.

Primary contrast M2 MAE − M1 MAE; second gate M2 − M0. 10,000 paired bootstrap draws of whole units, PCG64 seed 20261220, 95% percentile intervals. **Pass** = at least 12 units and a strictly negative upper endpoint against both M0 and M1. Strictly positive lower endpoint favours the comparator; otherwise inconclusive.

## Sensitivity and secondary (descriptive, cannot rescue a failed primary)

- Cluster bootstrap resampling left/right homologous pairs together (cluster key = name without a final L or R when the counterpart exists in the sheet).
- Target Dataset7 alone, and the mean of Dataset7 and Dataset8.
- Connection level: each pre→post pair with a count above zero in at least one input; target Dataset8.
- Results by neuron born embryonically vs post-embryonically are not split (no pre-declared hypothesis).

## Blinding and integrity

`source.py` hashes the workbook, checks that all sheets share the same labels (header labels only), and writes the input sheets' totals to `lock/early.json`. `forecast.py` writes `lock/predictions.json`. These, with `lock/source.json` and `lock/SHA256SUMS`, are committed and pushed to `claude-duet-experiment`; the bytes are read back from GitHub at that commit before `score.py` opens any adult sheet. Locked files are never edited after scoring; any correction is disclosed in the results.
