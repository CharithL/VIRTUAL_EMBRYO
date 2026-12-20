# R10 | Pass: the slowing rule beat both baselines for adult per-cell neurite volume

Round 10 (9 earlier rounds: 1 pass, 2 partial, 6 fail). For 205 C. elegans cells, M2 fitted to the 16, 23 and 27 h reconstructions gave the lowest error for each cell's adult (Dataset8, 50 h) neurite volume, with both paired intervals below zero. The pre-declared pass rule is **met**.

| Rule | MAE (µm³) | M2 minus rule | Paired 95% interval (µm³) |
|---|---:|---:|---:|
| M0 hold 27 h | 3.26 | −2.28 | [−2.52, −2.06] |
| M1 line | 1.72 | −0.74 | [−0.97, −0.52] |
| M2 slowing | 0.98 | — | — |

(Volumes converted from the file's nm³; 1 µm³ = 10⁹ nm³. Mean adult volume 6.21 µm³.) Mean signed errors: M0 −3.26, M1 +1.16, M2 −0.57 µm³.

## Sensitivity and secondary (pre-declared)

| Variant | M2−M0 | M2−M1 | Meets rule |
|---|---:|---:|---|
| Left/right pairs resampled together | [−2.58, −2.00] | [−1.02, −0.46] | yes |
| Dataset6 volume × 1.1³ (shrinkage correction) | [−0.83, −0.30] | [−2.38, −1.85] | yes |
| Total contact area per cell (secondary endpoint) | [−17.4, −13.6] ×10⁶ nm² | [−11.5, −8.3] ×10⁶ nm² | yes |

The verdict holds with or without the shrinkage correction, although the correction changes which baseline is closer (without it the line is second; with it, holding is second).

## How to read this pass

This is the loop's second pass. It comes after nine rounds and uses the same eight animals as R01 (synapse totals, pass), R02 (cable length, partial) and R04 (gap junctions, fail), so R01 and R10 are two endpoints of one dataset, not two independent replications. Within this dataset, the slowing rule wins for large per-cell totals of synapses, volume and contact, ties the line for cable length, and loses to persistence for sparse counts. Each age is a different isogenic animal; the comparison is retrospective and the paper's general growth trends were public.

## Evidence

[Protocol](../PROTOCOL.md); lock pushed at commit 1bcca5c4b12df55cb3191d4cf6abcd0d097bcd7e and read back from GitHub before Dataset8 was opened; [scores](scores.json), [observations](observations.csv), [run log](tests.log).
