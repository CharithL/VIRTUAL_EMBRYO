# What the virtual brain organoid reproduced

**The model produced changing anatomy and electrical activity together during culture days 14–42.** Spike timing affected which simulated connections survived. The difference was small by day 42 and much larger by day 84, after tissue growth had stopped in the model. The independent recordings showed far more intermittent activity than the model produced.

[Open the protocol](README.md) · [Download the interactive replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/results/organoid.html) · [Inspect all primary scores](results/summary.json)

![Predicted and measured radii, differences in wiring and the comparison after matching event counts](results/comparison.png)

## 1. How well did the organoid grow?

Starting with 24,000 founder cells, the simulation tracked counts in each family. It used human H9 organoid cell counts through day 21 and equivalent radii through day 25. Each radius target was the median of the batch medians for that day. The forecast was derived from modeled mean cell counts. The stochastic replay shows one individual run, so its radius differs slightly.

| Radius forecast | Mean absolute error | Mean absolute percentage error |
|---|---:|---:|
| Lineage model | 79.5 µm | 6.32% |
| Keep day-25 radius fixed | 306.6 µm | 24.19% |
| Exponential trend | 115.0 µm | 8.65% |
| Straight line, exploratory | **32.3 µm** | **2.67%** |

**The model beat both planned comparisons. A straight line fitted to days 17–25 did better.** We added the straight line as a diagnostic after seeing the original results. There is no evidence here that the lineage mechanism is necessary for predicting bulk size. All seven predictions were low. At day 42 it predicted 1,292 µm and the measured median was 1,399 µm. This retrospective split used measurements from the same study and can share batches across dates. The forecast covers projected size only. The probability of producing another terminal cell reached its imposed ceiling of 0.96 per six-hour step. The fitted rates and cell types remain uncertain.

[Daily predictions and observations](results/radii.csv) · [Simulated family totals](results/growth.csv)

## 2. Does activity change which connections form?

For each of 12 seeds, the three rules shared the same lineage, spatial positions and random drive. One updated contact affinity using spike timing, one shifted the spike times of individual units and one used distance only. We compared each control with the timing rule. The distance below is the fraction of directed connections present in only one graph among all distinct directed connections in the pair. Values are medians across paired seeds.

| Culture day | Difference from shifted timing | Difference from distance alone | Firing rate per proxy with timing | With recurrent input removed |
|---|---:|---:|---:|---:|
| 28 | 0.00% | 0.00% | 0.13 Hz | 0.13 Hz |
| 42 | 3.36% | 3.44% | 1.96 Hz | 1.64 Hz |
| 84 | 40.16% | 32.56% | 49.59 Hz | 13.30 Hz |

**Both day-84 distances exceeded the planned 5% threshold in every seed.** Day-84 networks had 792–845 simulated units and 6,336–6,760 contacts. The total number of contacts was the same across rules for each seed at day 84. Their identities differed. The median paired increase in firing rate was 26.66 Hz versus shifted timing and 27.00 Hz versus distance alone. The timing rule affects both connection strength and partner selection, so these changes cannot be attributed solely to rewiring.

The larger effect came after tissue size and cell counts were fixed. This limits what the run says about joint growth. Age-dependent excitability and timing-dependent affinity are built into the model. No task, sensory feedback or evidence of useful learning was measured.

[Network probes](results/probes.csv) · [Within-seed differences](results/pairs.csv)

## 3. How close was the model to recorded activity?

The electrical reference is a separate 64-electrode recording of four connected cerebral organoids. It has no matched growth trajectory in this experiment. We compared each quadrant with a 16-channel projection of the isolated model. The table gives the median across the 12 coupled model probes and the range of four recorded quadrant medians. Each recorded median summarizes sixty 10-second windows in the first ten minutes.

| Activity measure, 50 ms bins | Model at day 84 | Recorded range |
|---|---:|---:|
| Average correlation between channels | 0.0949 | 0.0054–0.0165 |
| Population count coefficient of variation | 0.037 | 1.316–1.637 |
| Bins with any spikes | 100% | 42.25–53.50% |

**Both planned electrical measures fell outside the reference range.** The raw simulation counts every spike from hundreds of proxies. Electrodes sample only a portion of the activity. Different preparations and observation methods make the cause of this mismatch uncertain.

### What happens when we match spike counts?

After inspecting the first results we published a [follow-up protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/89c95d74883fa59bd06a22012810f34b6888c38c). We reproduced all 12 day-84 coupled probes. For each probe and each of 240 recorded windows we randomly kept the same number of simulated spikes as observed. The 2,880 samples share probes and windows. They are repeated comparisons of one recording, with no additional independent specimens.

| Recording quadrant | Count variation, recorded | Count variation, matched model | Pair correlation, recorded | Pair correlation, matched model |
|---|---:|---:|---:|---:|
| Top left | 1.637 | 1.169 | 0.01653 | −0.00002 |
| Top right | 1.523 | 1.289 | 0.00638 | 0.00013 |
| Bottom left | 1.316 | 1.125 | 0.00677 | 0.00019 |
| Bottom right | 1.502 | 1.210 | 0.00542 | 0.00054 |

Only about 0.030–0.040% of the simulated events remained, using the median retention for each quadrant. Variation moved closer to the recording but stayed too low in all four comparisons. Mean correlation shifted from above to below the measured range. Uniform sampling alone failed to reproduce both properties. This analysis used recorded counts directly, so it cannot serve as a separate predictive validation.

[Follow-up scores](results/diagnostics.json) · [Per-seed results](results/matched.csv)

## What to test before integrating with the virtual embryo

The next useful test is to predict both size and activity at later ages in **the same longitudinally measured organoids**. Hold out entire organoids, keep the linear baseline, and compare spikes through a calibrated electrode model. Track the same developmental interval for growth and activity. Measure the contact changes while tissue is still growing, separating effects on synaptic strength from changes in partner selection. Present evidence supports using this simulator to test assumptions. It does not establish human learning, spatial organization of a specific brain, or a mapping to embryonic age.

## Audit trail

* [Original pre-run code and protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/de65e96bbdfa76753cb1c31fa39d3ffbc9fdaf3d). The [README](README.md) links the SANjar growth data and the separate Duenki and Ikeuchi multielectrode recording. Input hashes are checked by [measurements.py](measurements.py).
* All eight Python tests passed. A second complete run produced byte-identical growth, radius, probe and paired tables, summary JSON and interactive HTML. The run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and three worker processes.
* [Viewer checks](test_viewer.cjs) covered 27 frames under each of three wiring rules at two logical widths with drawing stubs. Play, pause, drag and reset handlers passed. The browser could not reach the local preview, so the rendered layout remains unverified.
* To regenerate the optional figure after both analyses, install Matplotlib 3.8 or later and run `python3 plot_results.py`.
