# R03 | Fail: no rule was clearly better for day-3 Xenopus tectal dendrite length

Round 3 (2 earlier rounds). For 23 tectal neurons, one per tadpole, imaged daily (Chorghay et al. 2023), the slowing rule tied persistence and its advantage over the line was not resolved. The pass rule was **not met**. All 23 cells had a day-3 value.

| Rule | MAE (µm) | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold day 2 | 138.9 | −0.2 | [−25.9, +30.1] |
| M1 line | 167.4 | −28.8 | [−81.4, +20.4] |
| M2 slowing | 138.7 | — | — |

Mean day-3 length 793 µm. Mean signed errors: M0 −98.5, M1 +48.4, M2 −64.3.

## Secondary (descriptive)

| Endpoint or subgroup | n | M0 | M1 | M2 |
|---|---:|---:|---:|---:|
| Branch tips, all (MAE) | 23 | 12.4 | 15.1 | 11.8 |
| Length, immature (<500 µm on day 0) | 15 | 111.7 | 146.4 | 88.2 |
| Length, mature | 8 | 189.9 | 206.9 | 233.4 |
| Length, columns labelled Control | 10 | 206.9 | 204.6 | 210.1 |
| Length, columns labelled d-serine | 13 | 86.6 | 138.8 | 83.7 |

Tips: M2 was nominally lowest, intervals inconclusive (M2−M0 [−2.40, +1.05]). Subgroups are too small for inference. The group column split (Control columns 1–16, d-serine 17–32) gives 10 and 13 cells, while the paper's legends give 13 and 10, so the group labels may be swapped; the primary result does not depend on them. Against the prior from Wu et al. (1999), M2 did best for immature arbors, not mature ones.

## Limits

23 cells is small; daily arbor length is noisy (one day's change is often larger than the trend). Retrospective; group-level d-serine effects were published. Same laboratory as R003C.

## Evidence

[Protocol](../PROTOCOL.md); lock pushed at commit 7e445decd40021b068f8f57e1090cc7845aa41c6 and read back from GitHub before day 3 was read; [scores](scores.json), [observations](observations.csv), [run log](tests.log).
