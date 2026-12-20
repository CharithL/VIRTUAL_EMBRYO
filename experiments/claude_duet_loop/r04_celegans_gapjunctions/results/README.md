# R04 | Fail: persistence was best for adult gap-junction totals

Round 4 (3 earlier rounds). For 169 C. elegans cells, M2 beat the line but not persistence for each cell's number of gap junctions in the adult (Dataset8), so the pass rule was **not met**. Mean adult total 9.9 per cell.

| Rule | MAE | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold 27 h | 4.88 | +0.68 | [−0.17, +1.49] |
| M1 line | 6.92 | −1.36 | [−1.78, −0.95] |
| M2 slowing | 5.56 | — | — |

Against the other adult (Dataset7) and the mean of both adults, persistence was clearly better than M2 (M2−M0 [+1.04, +2.79] and [+0.55, +2.02]). Resampling left/right pairs together did not change the verdicts.

## Reading

This repeats the pattern of R003C tips, R01 single connections and R02 terminal ends: for small, noisy counts, holding the last value beats extrapolating growth. M2's mean bias was close to zero (+0.24), so its loss came from scatter, not from a systematic under- or overshoot.

## Limits

Same eight animals as R01 and R02; gap junctions are harder to identify in EM than chemical synapses, so annotation noise may dominate. Cross-sectional, retrospective.

## Evidence

[Protocol](../PROTOCOL.md); lock pushed at commit e1917f37a2affbb5a1e71c2ac94dfcf8e285e3aa and read back from GitHub before adult files were opened; [scores](scores.json), [observations](observations.csv), [run log](tests.log).
