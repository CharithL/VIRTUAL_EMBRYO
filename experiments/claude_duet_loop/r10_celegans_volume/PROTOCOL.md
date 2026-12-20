# Loop round R10 | Adult C. elegans neurite volume per cell

Frozen 20 December 2026 (UTC) before reading any Dataset8 volume or contact value. Round 10 (earlier: R01 pass; R02 and R09 partial; R03–R08 fail). Same eight animals as R01, R02 and R04 (Witvliet et al. 2021); new endpoint.

## Data

[dwitvliet/nature2021](https://github.com/dwitvliet/nature2021) at 0646af9d25896ae660f97d462eab2d67282f5625: `data/physical_contact/Dataset{4,5,6,8}_volumes.csv` (Cell, Volume_nm^3) and `Dataset{4,5,6,8}_adjacency.csv` (contact matrix). As in the repository's `get_volumes`, no shrinkage scaling is applied to Dataset6; a sensitivity multiplies Dataset6 volume by 1.1³. Hashes locked.

## Units, endpoint and rules

Cells in the row or column labels of `tables/synapse_count_matrices.xlsx` present in all four volume files with volume above zero in all three inputs (target presence checked by name only before the lock). Endpoint: Dataset8 volume. Inputs 16, 23, 27 h, forecast 50 h; M0, M1 = a + b(t/24), M2 = a + b(1 − 2^(−t/24)); per-cell OLS, clip at zero.

## Pass rule

At least 12 units and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1; 10,000 paired bootstrap draws of cells, PCG64 seed 20261230.

## Secondary (descriptive)

Left/right pairs resampled together; Dataset6 ×1.1³ sensitivity (separately locked forecasts); per-cell total contact area (row sum of the adjacency matrix over cells in the same label set) with the same rules.
