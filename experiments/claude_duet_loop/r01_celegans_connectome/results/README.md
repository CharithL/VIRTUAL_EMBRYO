# R01 | Pass: the slowing rule beat both baselines for adult per-neuron synapse output

Round 1 of the loop; no earlier rounds. For 155 C. elegans neurons, M2 fitted to the 16, 23 and 27 h connectomes gave the lowest mean absolute error for each neuron's chemical synapse total in the 50 h adult (Dataset8). Both paired intervals sit below zero, so the pre-declared pass rule is met.

| Rule | MAE (synapses) | M2 minus rule | Paired 95% interval | Reduction |
|---|---:|---:|---:|---:|
| M0 hold 27 h | 21.99 | −8.47 | [−10.65, −6.41] | 38.5% |
| M1 line | 15.84 | −2.33 | [−4.06, −0.60] | 14.7% |
| M2 slowing | 13.52 | — | — | — |

Mean adult total was 50.7 synapses per neuron. Mean signed errors: M0 −21.9, M1 +2.2, M2 −6.9. The line was nearly unbiased on average but scattered more; the slowing rule undershot slightly but erred less per neuron.

## Sensitivity (pre-declared)

| Variant | M2−M0 interval | M2−M1 interval | Meets pass rule |
|---|---:|---:|---|
| Left/right pairs resampled together | [−11.21, −6.00] | [−4.28, −0.25] | yes |
| Target Dataset7 (other adult) | [−9.35, −5.44] | [−6.19, −2.91] | yes |
| Target mean of Dataset7 and 8 | [−10.96, −7.00] | [−5.25, −2.07] | yes |

## Secondary: single connections did not follow

For 2,232 pre→post connections (target Dataset8, resampled by presynaptic neuron), persistence was best: MAE M0 1.68, M1 2.66, M2 2.05 (M2−M0 [+0.26, +0.47]). As in R003C's tip counts, rules that extrapolate growth help for totals but not for small, noisy counts on individual connections.

## Limits

Retrospective: the paper's group trend (several-fold synapse addition) was public. Each age is a different isogenic animal, so units are named neurons followed across animals, and the neurons share a nervous system rather than being independent animals; the left/right clustering only partly addresses this. Both adults were imaged at the same nominal age. This shows the fixed M2 rule forecast per-neuron synapse totals better than the two baselines in this dataset. It does not show a biological 24 h half-life or anything about human development. This run's shell could reach only GitHub and PyPI, so the round was limited to data published on GitHub.

## Evidence

- [Protocol](../PROTOCOL.md) frozen and [lock](../lock/) pushed at commit 84d3e8dfa2436836588ad93985c71511ee092252, read back byte-for-byte from GitHub before `score.py` opened an adult sheet.
- [Scores](scores.json), [per-neuron observations](observations.csv), [run log](tests.log). Source workbook SHA-256 in [source.json](../lock/source.json).
- Replay: clone https://github.com/dwitvliet/nature2021 at 0646af9, then `python3 score.py <checkout>` from this round's folder.
