# CHARITH · Fly CNS hidden-stage experiment · Results

30 December 2026 · *Drosophila* · Question B · written by Claude for Charith Liyanage

**Spatial information did not help over the simple forecasts.** On nine hidden embryos the spatial model M2 missed by 27.3 µm on average. The age-only trend M1 missed by 24.5 µm. A plain copy of the latest early embryo, M0, missed by 28.6 µm. M2 lost to M1 on 8 of 9 embryos, so it fails the registered test.

For the central question, whether early measurements can predict later nervous-system structure in unseen embryos without the final anatomy:

- **The typical later shape was partly predictable.** M1 saw eight earlier embryos and no later anatomy. Its error was 14.6% below a copy, and it won on 7 of 9 embryos. This is a secondary comparison. Its sign test gives p = 0.180, and 1.00 after the registered correction, so it needs new embryos before anyone relies on it.
- **The trend came close to the typical hidden shape.** M1 was nearer to a hidden embryo than the other hidden embryos were on average (24.5 against 27.7 µm, 9 of 9). This check was made after scoring.
- **Genes, neighbours and springs added nothing useful.** Each changed the error by less than 1%.
- **No individual embryo was predicted, and no mechanism was found.** All nine embryos received the same forecast.

The experiment is exploratory. The hidden interval was chosen after I had seen these embryos (section 5, row 4).

## 1. Scores

Error is the mean distance between forecast and embryo after one-to-one matching and a rigid turn, averaged over three samplings of 1,000 bins. All 14 forecasts were scored. None was blocked.

| Forecast | What it does | Uses, all from the 8 early embryos | Mean µm | Median µm | Three samplings µm | Error against M0 | Error against M1 |
|---|---|---|---|---|---|---|---|
| **M0** | Copy of the latest early embryo, 13.79 h | position | 28.6 | 27.2 | 27.8 / 30.2 / 27.9 | – | +17.1% |
| **M0_medoid** | Copy of the most typical of the three reference embryos (13.26 h in two samplings, 13.79 h in one) | position | 36.3 | 34.9 | 38.7 / 42.1 / 27.9 | +26.6% | +48.2% |
| **M1** | Age-only trend, extended to 16.50 h | position, age | 24.5 | 24.3 | 24.3 / 24.7 / 24.3 | −14.6% | – |
| **M2** | Spatial model: position and local geometry | position, age | 27.3 | 27.7 | 27.2 / 27.7 / 27.1 | −4.6% | +11.8% |
| **M3** | M2 + depth + own genes | position, age, RNA | 27.1 | 27.9 | 26.9 / 27.7 / 26.8 | −5.3% | +10.9% |
| **M4** | M3 + neighbours' genes | position, age, RNA | 26.9 | 27.4 | 26.5 / 27.4 / 26.8 | −6.1% | +9.9% |
| **M5** | M2 + springs between neighbours | position, age | 27.3 | 27.7 | 27.2 / 27.6 / 27.0 | −4.8% | +11.5% |
| **M2_depth** | Control: M2 + sequencing depth | position, age, depth | 27.3 | 28.1 | 27.1 / 27.8 / 27.0 | −4.8% | +11.5% |
| **M3_shuffle** | Control: M3 with shuffled genes | position, age, shuffled RNA | 27.2 | 28.0 | 27.1 / 27.7 / 26.9 | −5.0% | +11.3% |
| **M4_null_neighbors** | Control: M4 with shuffled neighbour values | position, age, RNA | 26.9 | 27.6 | 26.7 / 27.5 / 26.6 | −6.0% | +10.1% |
| **M4_shuffle** | Control: M4 with shuffled genes | position, age, shuffled RNA | 27.3 | 28.2 | 27.3 / 27.7 / 27.0 | −4.6% | +11.7% |
| C_linear | Extra control: one uniform stretch | position, age | 27.7 | 27.9 | 27.7 / 28.5 / 26.9 | −3.3% | +13.2% |
| C_position | Extra control: M2 without neighbours | position, age | 27.6 | 28.4 | 27.7 / 28.0 / 27.1 | −3.6% | +12.8% |
| C_still | Extra control: noise smoothing only | position | 28.8 | 27.2 | 27.9 / 30.5 / 28.2 | +0.7% | +17.9% |

Error on every hidden embryo in µm, by inferred age. Full tables: [scores.csv](forecast/scores.csv), [controls-scores.csv](forecast/controls-scores.csv).

| Forecast | 15.75 h | 15.77 h | 16.32 h | 16.53 h | 16.57 h | 16.63 h | 16.88 h | 17.34 h | 17.61 h |
|---|---|---|---|---|---|---|---|---|---|
| M0 | 37.7 | 23.5 | 32.7 | 25.2 | 24.4 | 26.5 | 29.8 | 30.9 | 27.2 |
| M0_medoid | 46.6 | 30.2 | 41.7 | 33.2 | 30.8 | 33.5 | 38.0 | 37.3 | 34.9 |
| M1 | 27.8 | 25.8 | 24.3 | 21.4 | 22.2 | 27.6 | 23.7 | 25.8 | 21.6 |
| M2 | 31.5 | 24.6 | 28.3 | 25.3 | 22.6 | 31.9 | 29.6 | 27.7 | 24.6 |
| M3 | 32.3 | 23.6 | 28.6 | 24.5 | 22.1 | 30.9 | 29.9 | 27.9 | 24.3 |
| M4 | 31.1 | 23.9 | 27.4 | 24.6 | 22.6 | 31.2 | 29.4 | 27.5 | 24.3 |
| M5 | 31.4 | 24.5 | 28.2 | 25.2 | 22.5 | 31.8 | 29.6 | 27.7 | 24.6 |
| M2_depth | 32.6 | 23.8 | 28.9 | 24.7 | 22.2 | 31.0 | 29.9 | 28.1 | 24.5 |
| M3_shuffle | 32.5 | 23.7 | 28.9 | 24.6 | 22.1 | 30.9 | 29.8 | 28.0 | 24.3 |
| M4_null_neighbors | 32.0 | 23.5 | 28.3 | 24.5 | 22.0 | 30.8 | 29.7 | 27.6 | 24.1 |
| M4_shuffle | 32.5 | 23.8 | 29.1 | 24.9 | 22.5 | 30.8 | 29.7 | 28.2 | 24.5 |
| C_linear | 31.4 | 25.1 | 28.8 | 25.2 | 22.6 | 32.7 | 30.8 | 27.9 | 24.7 |
| C_position | 31.5 | 24.8 | 29.0 | 25.3 | 22.3 | 32.1 | 29.8 | 28.4 | 25.3 |
| C_still | 37.9 | 23.6 | 32.9 | 25.6 | 24.7 | 26.9 | 30.0 | 30.7 | 27.2 |

### Placement and size, registered as secondary outcomes

| Forecast | Error without turning or shifting µm | Shift of the centre µm | Length error µm | Height error µm | Width error µm |
|---|---|---|---|---|---|
| M0 | 37.2 | 21.1 | 58.9 | 7.2 | 36.3 |
| M0_medoid | 44.2 | 22.4 | 86.0 | 8.0 | 41.0 |
| M1 | 36.3 | 22.4 | 20.0 | 7.5 | 32.9 |
| M2 | 70.8 | 64.2 | 18.7 | 30.8 | 58.2 |
| M3 | 89.3 | 84.8 | 19.4 | 31.8 | 54.0 |
| M4 | 83.3 | 78.6 | 19.5 | 29.3 | 53.9 |
| M5 | 70.7 | 64.2 | 18.6 | 30.8 | 58.9 |
| M2_depth | 93.4 | 89.2 | 19.3 | 32.0 | 54.0 |
| M3_shuffle | 92.5 | 88.2 | 19.9 | 31.9 | 53.8 |
| M4_null_neighbors | 91.4 | 87.2 | 20.0 | 30.7 | 54.1 |
| M4_shuffle | 99.8 | 96.0 | 21.3 | 31.5 | 53.4 |
| C_linear | 41.7 | 27.7 | 18.3 | 28.7 | 68.0 |
| C_position | 71.3 | 64.6 | 17.8 | 34.3 | 65.9 |
| C_still | 39.3 | 25.1 | 60.2 | 7.8 | 38.8 |

M1 improved the shape, not the position: without turning or shifting, its error is 36.3 µm against 37.2 µm for a copy. M2 to M5 misplace the whole CNS by 64.2–84.8 µm, probably because their age terms can only push the cloud as a whole. C_linear has no source-age term and shifts it by 27.7 µm.

### Registered comparisons

Negative differences favour the first forecast. The intervals resample the nine embryos only. They leave out uncertainty from the choice of training embryos, which section 4 shows to be large, and of the hidden interval. There were no ties.

| Comparison (first minus second) | Mean difference µm | 95% interval µm | Median difference µm | Error reduction | Wins | Range when one embryo is left out | Sign test p, unadjusted | p adjusted for 13 |
|---|---|---|---|---|---|---|---|---|
| M2 vs M1 | +2.88 | +1.47 to +4.14 | +3.66 | −11.8% | 1 of 9 | +2.49 to +3.39 | 0.039 | 0.430 |
| M2 vs M0 | −1.31 | −3.33 to +0.89 | −1.79 | +4.6% | 6 of 9 | −2.15 to −0.69 | 0.508 | 1.00 |
| M2 vs M0 medoid | −8.91 | −11.35 to −6.43 | −8.38 | +24.6% | 9 of 9 | −9.83 to −8.14 | 0.004 | 0.051 |
| M1 vs M0 | −4.18 | −6.63 to −1.63 | −5.10 | +14.6% | 7 of 9 | −5.00 to −3.47 | 0.180 | 1.00 |
| M3 vs M2 | −0.20 | −0.58 to +0.20 | −0.29 | +0.7% | 5 of 9 | −0.33 to −0.11 | 1.00 | 1.00 |
| M3 vs M2 depth | −0.14 | −0.20 to −0.09 | −0.14 | +0.5% | 9 of 9 | −0.16 to −0.12 | 0.004 | 0.051 |
| M3 vs M3 shuffle | −0.09 | −0.16 to −0.02 | −0.08 | +0.3% | 8 of 9 | −0.11 to −0.06 | 0.039 | 0.430 |
| M4 vs M3 | −0.24 | −0.66 to +0.12 | +0.00 | +0.9% | 4 of 9 | −0.33 to −0.12 | 1.00 | 1.00 |
| M4 vs M4 null neighbours | −0.05 | −0.40 to +0.26 | +0.14 | +0.2% | 4 of 9 | −0.13 to +0.06 | 1.00 | 1.00 |
| M4 vs M4 shuffle | −0.43 | −0.88 to −0.04 | −0.27 | +1.6% | 6 of 9 | −0.53 to −0.28 | 0.508 | 1.00 |
| M5 vs M2 | −0.07 | −0.10 to −0.05 | −0.09 | +0.3% | 8 of 9 | −0.08 to −0.07 | 0.039 | 0.430 |
| M5 vs M0 | −1.38 | −3.40 to +0.82 | −1.91 | +4.8% | 6 of 9 | −2.22 to −0.76 | 0.508 | 1.00 |
| M5 vs M1 | +2.80 | +1.40 to +4.07 | +3.56 | −11.5% | 1 of 9 | +2.42 to +3.32 | 0.039 | 0.430 |

### Extra controls, exploratory

They were frozen and locked with the main forecasts, and are not part of the 13 registered comparisons.

| Comparison (first minus second) | Mean difference µm | 95% interval µm | Median difference µm | Error reduction | Wins | Range when one embryo is left out | Sign test p, unadjusted |
|---|---|---|---|---|---|---|---|
| M2 vs C still | −1.51 | −3.49 to +0.62 | −2.04 | +5.2% | 7 of 9 | −2.32 to −0.89 | 0.180 |
| M2 vs C position | −0.27 | −0.50 to −0.04 | −0.22 | +1.0% | 7 of 9 | −0.34 to −0.20 | 0.180 |
| M2 vs C linear | −0.35 | −0.63 to −0.10 | −0.16 | +1.3% | 6 of 9 | −0.40 to −0.25 | 0.508 |
| C linear vs M1 | +3.23 | +1.77 to +4.67 | +3.60 | −13.2% | 1 of 9 | +2.74 to +3.71 | 0.039 |
| C linear vs M0 | −0.96 | −3.12 to +1.40 | −1.88 | +3.3% | 5 of 9 | −1.86 to −0.29 | 1.00 |
| C still vs M0 | +0.20 | +0.09 to +0.31 | +0.20 | −0.7% | 1 of 9 | +0.17 to +0.24 | 0.039 |

### Decision by the registered rule

M2 had to beat M1, M0 and the medoid copy by at least 10%, with at least six wins each. It reached −11.8% with 1 win, +4.6% with 6 wins, and +24.6% with 9 wins. **Decision: do not prioritize a replication of M2.** The rule also marks the comparison as fragile, because the interval against M0 includes zero.

The rule for secondary gains labels M3 "interesting", because it beat all its controls in every sampling. I don't count that as a gain. The rule has no minimum size, and the differences are 0.09 to 0.20 µm on an error of 27.1 µm. On invented embryos whose genes hold nothing beyond position, the same label appeared in 4 of 6 runs (section 4).

## 2. Figures

![Locked forecasts against every hidden embryo](figures/forecast_vs_hidden_embryos.png)

Locked forecasts (colour) over each hidden embryo (grey), first of the three samplings, turned as in the score. All panels share one scale. Numbers are mean errors over the three samplings.

![Errors on every embryo and paired comparisons](figures/errors_and_comparisons.png)

Top: the error on each hidden embryo for each model. Bottom: paired differences with 95% intervals from resampling the nine embryos.

![How firm is the 4.5 hour point](figures/how_firm_is_4_5_hours.png)

Top: the 120 pairs behind the earlier claim. Bottom: how the "4.5 h" moves when one choice changes.

## 3. Why the age trend won (exploratory)

| Middle 90% of the CNS, µm | Head to tail | Belly to back | Left to right |
|---|---|---|---|
| Hidden embryos, mean | 209 | 130 | 141 |
| M0, copy | 268 | 129 | 105 |
| M1, age-only trend | 221 | 131 | 110 |
| M2, spatial model | 218 | 99 | 83 |
| C_linear, uniform stretch | 206 | 101 | 73 |

- The main change is shortening. The CNS of the three reference embryos is 307 µm long on average, and that of the hidden ones 209 µm, with equal body length (450 µm).
- M1 and M2 both predict the shortening. M2 also squeezes the CNS from belly to back and from left to right, which did not happen. The likely reason is that M2 learns only from steps that start at 7.3–10.3 h and applies them after 13.8 h. M1 gives recent stages more weight.
- M1 lost on two embryos, 15.77 h and 16.63 h. They have the longest CNS of the nine, 234.5 and 237.5 µm.
- Smoothing of sampling noise explains nothing here. C_still did not beat a copy (+0.20 µm).
- A wider rotation search (16 starting positions, first sampling) keeps M1 best: M0 26.1, M1 22.8, M2 26.4 µm. M2's small lead over M0 disappears.
- My earlier squared-distance score also puts M1 first: M0 32.4, M1 28.8, M2 31.8 µm. Those values cannot be compared with the errors above, which use plain distances.

**Yardsticks that use the outcome.** They are not competitors.

| Compared with a hidden embryo | Mean distance µm |
|---|---|
| Two samples of that same embryo | 11.8 |
| Average shape of the other eight hidden embryos | 22.9 |
| **M1, locked forecast** | **24.5** |
| Another embryo of the hidden stage | 27.7 |
| M0, copy of the 13.79 h embryo | 28.6 |

The outcome-based average beat M1 on 8 of 9 embryos, by 1.5 µm on average. So with this score, little seems left to gain from a better forecast of the *typical* shape. That is an observation in one panel, not a limit.

## 4. What the calibration on invented embryos shows (exploratory)

The registered code ran on invented embryos whose truth is known.

| Invented world | Runs | Main rule fires | M2 beats M1 by 10% with 6 wins | M3 called interesting | M1 against a copy | M2 against a copy | M2 against M1 |
|---|---|---|---|---|---|---|---|
| Nothing changes with age | 12 | 0 of 12 | 5 of 12 | – | −27.3% | −20.0% | +5.7% |
| Pure age-driven shortening | 12 | 4 of 12 | 4 of 12 | – | +14.5% | +17.4% | +1.7% |
| Same, and genes only repeat position | 6 | 0 of 6 | 0 of 6 | 4 of 6 | +27.1% | +26.7% | −0.8% |

The last three columns are mean error reductions. The runs are few, so the counts are rough.

- **M1's win on real embryos is not a noise effect.** With nothing to find, M1 is 27% worse than a copy.
- **Beating M1 alone would prove nothing.** M2 did so in 5 of 12 runs with nothing to find. The registered rule rightly demands wins over the copies too.
- **The ranking of M1 and M2 depends on the training embryos.** In the age-driven world, M2 ranged from −27% to +26% against M1 (5th to 95th percentile) when all embryos were drawn anew. M2's loss here holds for these eight training embryos and could change with others.
- **Even a pass would have been weak evidence for spatial information.** With a purely age-driven change the full rule fired in 4 of 12 runs.
- **The "interesting" label for M3 means little.** It appeared in 4 of 6 runs whose genes hold nothing beyond position. They still lowered the error by 3.5% on average, more than the 0.7% on real embryos.

## 5. The five concerns about my earlier analysis

| Concern | What I had claimed | What reproduces | Correction | What stays uncertain |
|---|---|---|---|---|
| **1. The 5% ceiling** | At a 1.5 h step, a perfect forecast could beat a copy by about 5%. | The arithmetic: 1 − 28.66 / √(28.66² + (6.54 × 1.5)²) = 5.4%. | **It is not a limit, and my claim was wrong.** It assumes that the best forecast misses an embryo by as much as another embryo of the same age does. The locked test breaks that assumption. By the same reasoning, the most to gain over a copy here would be 3.3% (from 28.6 to 27.7 µm). M1 gained 14.6%. In an ideal case the old numbers would allow 33% at 1.5 h. | The lowest possible error is unknown. The distance between two samples of one embryo (15 µm in the old score) is sampling error. It must not be subtracted. |
| **2. The 4.5 h point, p < 0.001, dependent pairs** | Shapes differ clearly only after 4.5 h (3–9 h), p < 0.001 from 120 pairs. | All of it, to the last digit. The p value already shuffled whole embryos. With only the 120 late pairs: rank correlation 0.67, p = 0.0001. | The old p value also used 10 early pairs, so 130 in all. 4.5 h is where a fitted curve meets a 30% line that I chose. It is not an observed crossing. It moves to 3.3 h with a 20% line, 3.1 h with a straight line, 3.2 h without the two oldest embryos (2.5 to 6.6) and 5.9 h within stage 17 (3.6 to none). The 9 h limit lies beyond the longest observed gap, 7.6 h. Only 1 of the 27 gaps between reference and hidden embryos reaches 4.5 h. | In resampling, 0.1% of draws never cross and 10% cross only beyond their longest gap. Within stage 17 those shares are 3% and 92%. Do not use 4.5 h as a design constant. |
| **3. Stage, quality, pose, labels, clock** | Age drives the differences. | The link between age gap and shape holds without the two oldest embryos (correlation 0.69). Their depth is indeed low: 75 and 76 genes per bin against 126–157 in the others. | Stage and time cannot be separated. The reference embryos are stage 15–16 and all hidden ones stage 17. 13 of the 15 pairs at 4.5 h or more include a reference embryo. Within stage 17 without the two oldest, no age signal is detectable (correlation 0.22, p = 0.21), and no pair spans 4 h. With the collection-window clock the correlation falls to 0.31 (p = 0.028). | 12 of the 21 panel embryos have an inferred age more than 1 h outside their collection window, two of them by over 15 h. The files record no batch or chip. Left-to-right width varies from 105 to 175 µm among the hidden embryos, probably in part because of missing or tilted sections. |
| **4. Interval chosen afterwards, leakage, 46%** | Copying the earlier stage gave 41 µm, a typical same-stage shape 24 µm, so 46% to gain. | 46% is the median of nine per-embryo reductions (45.7%). | The quoted 41 and 24 µm are medians and give 42.9% (41.46% after rounding). The mean errors give 45.8% (from 42.6 to 23.1 µm). **More important, the 24 µm used the outcome:** that shape was built from the other eight hidden embryos. The copied shape was also a pooled one, a weaker opponent than the latest embryo. | I had seen drawings and distances of all 21 embryos before the interval was picked. The lock prevents later tuning. It cannot undo that choice. |
| **5. Do genes, local context and mechanics add information?** | Not tested before. | – | No useful gain. Genes: +0.7% against M2 and +0.3% against shuffled genes. Neighbour genes: +0.9% against M3. Springs: +0.3% against M2. All of them lost to M1. | M3 beat its controls in every sampling, but by 0.1–0.2 µm, less than genes that only repeat position gain by themselves (section 4). This does not show that genes carry no information. Movement was learned by matching positions, so the design cannot see different cell types moving through each other. A test on invented embryos confirms that blind spot. Spring stiffness was a fixed guess, not a measurement. With other training embryos the ranking could change. |

**Support for each age gap**, 120 pairs of 16 embryos. The last column shows how often the difference reaches the 30% line when whole embryos are resampled.

| Age gap | Pairs | Embryos | Median difference µm | Closest-age pairs are more alike by | Resamples at or above 30% |
|---|---|---|---|---|---|
| 0.0–0.3 h | 8 | 9 | 26.4 | – | – |
| 0.3–1.0 h | 25 | 16 | 26.4 | 0% | 0% |
| 1.0–2.0 h | 21 | 14 | 28.4 | 7% | 2% |
| 2.0–3.0 h | 21 | 16 | 32.6 | 19% | 18% |
| 3.0–4.0 h | 23 | 15 | 36.4 | 27% | 40% |
| 4.0–5.0 h | 11 | 12 | 35.6 | 26% | 43% |
| 5.0–6.0 h | 4 | 5 | 48.3 | 45% | 97% |
| 6.0–7.7 h | 7 | 6 | 45.7 | 42% | 82% |

Files: [historical-audit.json](audit/historical-audit.json), [diagnostics.json](audit/diagnostics.json) (registered audit.py), [the 340 distances](audit/pairs.csv), [the 46% table](audit/hidden-stage-table.csv), [archived code of both decision rules, the dated log and the code behind the 46%](audit/archive).

**Both versions of the old decision rule.** Rule 1 was written at 15:53 and tested at 16:26 on 30 December. It said STOP in 11 of 15 invented runs with a clear age signal. Rule 2 was written and tested at 16:43, right 40 of 40 times. The real results were opened at 16:59. Two limits: "40 of 40" covers only whether a signal exists, since no run ever returned GO. And rule 1, applied to the real embryos, says STOP (p = 0.17).

## 6. What was done, and what I had access to

| Step | Record |
|---|---|
| Code, plan and tests pushed before any test | [92c149118208a913f17cbd8d5bdc1d75a0df5360](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/92c149118208a913f17cbd8d5bdc1d75a0df5360) |
| Synthetic checks | 31 of 31 passed on the first run, and 10 of 10 again on the computer that made the export |
| Forecast lock pushed before any hidden embryo was opened | [e0db6152cb94345a93169f2aa1e6ef4eec6edb79](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/e0db6152cb94345a93169f2aa1e6ef4eec6edb79) |
| Hidden embryos exported and scored once | 19:35–19:44 EST, no exporter or model change after the lock |
| Scores, audit, figures and records pushed | [e0ee720c57fc4201804320c5491dd4134318c936](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/e0ee720c57fc4201804320c5491dd4134318c936) |
| Independent recomputation from the protocol text | 189 scores of M0–M5 and 8 of the 11 registered forecasts (all but the three shuffled controls) agree within 9e-13 µm ([verify.py](verification/verify.py)) |

- **Source.** Mendeley Data tvvjfr3c6j version 2, 2,953,437,768 bytes. Size and SHA-256 match the publisher's record. All 43 files are listed in [crosswalk-43.csv](provenance/crosswalk-43.csv): 30 usable and 13 low quality. My counts of sections, bins and depth equal Table S1 in all seven rows that I could check.
- **The earlier NPZ extract** had lost bin IDs and genes. The experiment went back to the original archive.
- **Genes.** Raw counts for the same bins exist in all eight early embryos, with 6,274 shared genes. No matching or filling in was needed.
- **Labels.** "CNS" in the published tissue annotation. Peripheral "PNS" bins are excluded. The authors' [preprint](https://www.biorxiv.org/content/10.1101/2024.02.06.577903) says that labels were made separately for each sample, which argues against leakage from later stages through the labels. Results remain conditional on these labels and on the inferred ages.
- **Pose.** Head and back were set within each embryo from its own organs. Marker genes confirmed both directions in all eight early embryos, including the doubtful one at 7.62 h (organ evidence 4 µm, genes 25 µm at 13.6 standard errors).
- **Access.** The archive stayed on Charith's computer. The fitting process saw eight early files. Folders with earlier results were hidden from it, and its file log shows no other data ([provenance](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/e0db6152cb94345a93169f2aa1e6ef4eec6edb79/experiments/fly_cns_hidden_stage/locks/fly-cns-v1-provenance.json)). I was not blind. One operator did both roles.
- **Changes from my plan.** The calibration ran 12, 12 and 6 repeats instead of 40, 40 and 20, because the first run was too slow. I stopped that run before it reported anything. One exploratory script was corrected before it gave a result. The preprint's supplement page needed an approval that timed out, so the stage is blank in 25 of the 43 crosswalk rows. None of these is a hidden or reference embryo.

## 7. What this cannot show

| Level | Status |
|---|---|
| Typical shape of a later group | Tested here. The age trend helped in this panel, exploratory. |
| One particular embryo | Not tested. Each embryo was measured once, so its own early state is unknown. |
| Causes and mechanisms | Not tested. No perturbation, no tracked cells, no measured force. |

## 8. Handoff, 30 December 2026

- **Question.** B: how much of later CNS shape can early measurements predict?
- **Evidence.** One locked test on nine hidden stage 17 embryos, trained on eight embryos of 7.3–13.8 h.
- **Decision change.** From "4.5 h steps and a 5% ceiling guide the design" to "neither number may guide a design". From "try spatial and molecular models" to "beat the age-only trend first".
- **Remaining confounds.** Stage and time move together, two clocks disagree, batch is not recorded, the interval was picked afterwards, and one set of eight embryos trains everything.
- **Next decisive action.** Register M1 against M0 as the only main test on new embryos that nobody has inspected. About 10 embryos are enough if the gain is as large as here, and about 32 if it is half as large. My estimate, from a paired t test with 80% power.
- **An independent panel can test** whether the age trend holds, and whether genes help once movement is learned with cell identity.
- **Only live imaging of the same animal can test** whether one embryo's early state predicts its own later CNS, which cells move, and why.

A ready-to-merge entry for the evidence record is in [EVIDENCE_ENTRY.md](EVIDENCE_ENTRY.md). It has not been merged.
