# R003C | The slowing rule beat persistence for length. Its advantage over a line remains uncertain.

For the 37 daily Xenopus retinal axon arbors, a fixed 24-hour half-life gave the lowest average absolute error for day-four reconstructed length. The **primary comparison was inconclusive**. Retain the line as a benchmark. There is no general win over both baselines.

![Mean absolute errors and paired differences](comparison.png)

## Primary result

Day 4 was withheld. All rules used the same first three images. Differences below zero favor slowing. Errors are in µm of total traced cable, including terminals.

| Rule | MAE | Slowing minus rule | Paired 95% interval | Reduction |
|---|---:|---:|---:|---:|
| M0 hold day 3 | 147.12 | −27.17 | [−44.81, −9.77] | 18.5% |
| M1 line | 129.11 | −9.16 | [−50.83, +31.33] | 7.1% |
| M2 slowing | 119.95 | — | — | — |

Bootstrap intervals use 10,000 paired draws of complete daily trajectories with seed 20261219. They assume independent animals as supported by selection for one labeled axon in the [daily imaging methods](https://doi.org/10.1371/journal.pbio.3002070). The archive has no explicit cross-experiment animal or clutch key. This is a retrospective time holdout in published animals, with group findings already public. It is not an external validation of zebrafish punctum counts.

## Stability of the result

| Daily group | Arbors | Hold last | Line | Slowing |
|---|---:|---:|---:|---:|
| Control | 15 | 132.25 | 149.23 | 115.57 |
| TrkB-MO | 12 | 193.60 | 140.18 | 149.84 |
| p75-MO | 10 | 113.63 | 85.64 | 90.65 |

The aggregate advantage over the line came from controls. The line was better in both perturbation groups. These are descriptive subgroup comparisons. They cannot establish a causal response to treatment. Leaving out each of five start-date groups in turn gave M2−M1 differences from −25.82 to +2.33 µm. Excluding the three predefined filename flags left 34 series with a difference of −13.36 µm. Every included tree had one root. No locked series was dropped after scoring.

## Secondary outcomes

Mean absolute error in number of terminal nodes. For the fast recordings, errors were averaged across four forecast horizons within each arbor before averaging across arbors.

| Task | Series | Hold last | Line | Slowing |
|---|---:|---:|---:|---:|
| Day-four terminal tips | 37 | 10.30 | 15.15 | 11.25 |
| Terminal tips at 150–240 min | 28 | 6.02 | 13.55 | 13.08 |

Persistence was best for both tip-count endpoints. The fast series used the same half-life under changing visual stimulation, with only two hours of history. The 28 recordings are not 28 confirmed independent animals. Do not add them to the daily count to infer an animal sample size.

## Evidence and replay

- [Frozen design](../PROTOCOL.md) and [source study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10101647/). [Figshare project](https://figshare.com/projects/BDNF_signaling_in_correlation-dependent_structural_plasticity_in_the_developing_visual_system/160870).
- [Source record](../lock/source.json) includes selected frames, master sheets, hashes and exclusions. A daily series lacked master-sheet assignment. The fast screen rejected two overlapping versions and four flagged series. The analysis used 148 daily and 252 fast SWCs. Geometry was read for only early frames until lock verification.
- [Early measurements](../lock/early.json), [forecasts](../lock/predictions.json), [observations and errors](observations.csv), [metrics and sensitivity](scores.json). [Length plot](daily_length.png), [daily tips](daily_tips.png), [fast tips](fast_tips.png).
- [Code](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/d44592bc5d3407359cebee6e072220035d550a3b) verified before tests. One time-grid assertion expected a tuple instead of a list. [Test correction](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/0504970421f8bdb819c81cfe657926d0b9360cd2) verified before rerun. [Seven checks passed](tests.log).
- [Prediction commit](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/9a3fd831e40015915d48394cfc229806ae5cdca5) read back in full before scoring. No parameters changed. [Chart-only adjustment](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/7ee3fe1ef32bb503bc2710f1d27db01e63ea2972) after scoring corrected title spacing and added the comparison chart.
- [Replay instructions](../README.md). In the final checkout, use CODE=0504970421f8bdb819c81cfe657926d0b9360cd2 and LOCK_COMMIT=9a3fd831e40015915d48394cfc229806ae5cdca5. Set these explicitly instead of using the current results SHA. Reproducing with the versioned provider lists and the same verified file cache gave identical source, early, prediction, observation and score bytes. From this directory run `sha256sum -c SHA256SUMS` to verify published artifacts.

These estimates compare three rules on reconstructed structure. The analysis does not predict spatial branch placement, demonstrate a biological 24-hour half-life, count synapses, measure learning or establish a human developmental model.
