# Loop round R04 | Adult C. elegans gap-junction totals per neuron

Frozen 20 December 2026 (UTC) before reading any Dataset7 or Dataset8 gap-junction record. Round 4 (earlier: R01 pass, R02 partial, R03 fail). Same eight animals as R01/R02 (Witvliet et al. 2021), new endpoint; not independent of R01/R02.

## Data

[dwitvliet/nature2021](https://github.com/dwitvliet/nature2021) at 0646af9d25896ae660f97d462eab2d67282f5625, `data/synapses/Dataset{4,5,6,7,8}_gapjunctions.json`. Each record is one annotated gap junction between `n1` and `n2`. SHA-256 of each file locked.

## Units and endpoint

Cells in the row or column labels of `tables/synapse_count_matrices.xlsx`. A cell's total is the number of gap-junction records in which it appears as `n1` or `n2` (a self-pair counts once). Units: cells with a total above zero in at least one of Dataset4, 5, 6. Target: Dataset8 total (zero if absent).

## Rules, split and pass rule

As R01: inputs 16, 23, 27 h; forecast 50 h; M0, M1 = a + b(t/24), M2 = a + b(1 − 2^(−t/24)); per-cell OLS, clip at zero. Pass = at least 12 units and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1; 10,000 paired bootstrap draws of cells, PCG64 seed 20261223.

## Secondary (descriptive)

Left/right pairs resampled together; target Dataset7; mean of Dataset7 and 8.

## Blinding

`source.py` reads only the three input files' records and the target files' hashes. Lock pushed and read back from GitHub before `score.py` opens the targets.
