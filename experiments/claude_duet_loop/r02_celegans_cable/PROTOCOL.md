# Loop round R02 | Adult C. elegans neurite cable length from three larval reconstructions

Frozen 20 December 2026 (UTC) before reading any adult skeleton value. Round 2 of the loop. Same eight isogenic animals as R01 (Witvliet et al. 2021), new endpoint: per-cell traced skeleton length, which R01 did not use. Not independent of R01. Retrospective: the paper reports roughly uniform nerve-ring growth; I have not seen per-cell adult lengths.

## Question

Does M2 forecast each cell's adult (50 h) skeleton cable length better than M0 and M1, using 16, 23 and 27 h?

## Data

[dwitvliet/nature2021](https://github.com/dwitvliet/nature2021) at commit 0646af9d25896ae660f97d462eab2d67282f5625: `data/skeletons/Dataset{4,5,6,7,8}_skeletons.json`, field `length` (the repository's precomputed skeleton length) and `ends` (terminal nodes). As in the repository's `get_skeletons`, Dataset6 lengths are multiplied by 1.1 for tissue shrinkage; no other scaling. Each file's SHA-256 is locked.

## Units

Cells named in the row or column labels of `tables/synapse_count_matrices.xlsx` (the paper's brain cells), present in the Dataset4, 5, 6 and 8 skeleton files, with `length` above zero in all three inputs. Target presence is checked by name only before the lock.

## Rules and pass rule

Identical to R01 (`../common.py`): M0, M1 = a + b(t/24), M2 = a + b(1 − 2^(−t/24)), per-cell OLS on hours 16, 23, 27, forecast at 50, clip at zero. Primary: MAE of cable length against Dataset8. Pass = at least 12 units and strictly negative upper 95% endpoints for M2 − M0 and M2 − M1, 10,000 paired bootstrap draws of cells, PCG64 seed 20261221.

## Secondary (descriptive)

Left/right pairs resampled together; target Dataset7; mean of Dataset7 and 8; terminal count (`len(ends)`) against Dataset8 with the same rules.

## Blinding

`source.py` writes input values and file hashes and checks target names only. Lock committed, pushed and read back from GitHub before `score.py` reads Dataset7 or Dataset8 values.
