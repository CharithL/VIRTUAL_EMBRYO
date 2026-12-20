# R12 results: zebrafish RGC arbor synapse counts, daily (descriptive, no pass possible)

**Result: descriptive fail.** With 9 arbors this round was below the 12-unit floor and could not pass. Even so, the direction is clear: holding the last count (M0) was best; the slowing rule (M2) beat the straight line (M1) but not persistence.

| Test | Arbors | MAE M0 | MAE M1 | MAE M2 | M2 − M0 [95% CI] | M2 − M1 [95% CI] |
|---|---:|---:|---:|---:|---|---|
| Primary: 4, 5, 6 → 7 dpf | 9 | 7.8 | 19.0 | 10.3 | +2.5 [+0.2, +4.6] | −8.7 [−19.8, +4.0] |
| All rolling windows (3–5 → 6 … 6–8 → 9) | 9 | 8.9 | 14.9 | 9.7 | +0.8 [−1.0, +2.7] | −5.2 [−7.2, −2.9] |

MAE by target day (puncta): 6 dpf M0 36.2, M1 18.3, M2 29.7; 7 dpf 7.8, 19.0, 10.3; 8 dpf 4.4, 16.1, 5.7; 9 dpf 5.7, 10.3, 7.2.

**Why.** Mean punctum count per arbor was already about 115 at 6 dpf and stayed near that level through 9 dpf. Once an arbor's synapse count has levelled off, holding the last count wins; the slowing rule only helps while counts are still rising (the 6 dpf target, where the line was best and the slowing rule second).

**Method.** Protocol frozen and forecasts locked at commit 70b21dd before any count was read; the lock was read back from GitHub and the source hash and input values were checked again before scoring. Intervals are descriptive (10,000 bootstrap draws over arbors, PCG64 seed 20261220). One arbor per larva per the study; no duplicates with main's R003A data (Figure 1b) were checked beyond the study's own description.

Source: Du et al. 2023, Nat Commun 14:3195, doi 10.1038/s41467-023-38973-w, Source Data sheet Figure S1c, via the PMC open-access copy.
