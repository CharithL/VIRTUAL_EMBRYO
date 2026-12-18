# Withheld CS13 pilot results

**Human-only interpolation had the lowest error.** Adding both human cortical organoid and gastruloid profiles reduced mean absolute error by 11.83% relative to human plus mouse. The combined estimate still had 5.13% more error than human-only interpolation. The model failed the predeclared requirement to beat the human-only estimate.

The [pre-run protocol and code](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/317cdce924dd7614c70e62af735791e1f0b456ee/experiments/organoid) were published before testing or scoring. The [full results](results.json) contain all conditions and sensitivity checks. No model settings were chosen from the result.

## What the pilot measured

The target was a single human embryo (CS13_emb2), using one CS12 and three CS15–16 embryos as reference points. Within each gene, the task was to estimate the withheld specimen’s expression aggregated across sampled cells. Only 784 of the original 1,361 human gene IDs met the common mapping and availability requirements. Each condition used those same 784 genes. This is one biological test specimen.

The auxiliary datasets contributed 38 mouse profiles across three times, 19 early cortical organoid samples in three culture-age bins and seven gastruloid profiles. Mouse profiles include technical groups. Input counts and group sizes are distinct from the number of independent target embryos.

## Comparison

Lower mean absolute error (MAE) and root mean square error (RMSE) are better. Both use log2(1 + counts per million) within the common gene panel. Correlation measures how well the expression pattern across genes tracks the observed pattern.

| Inputs | MAE | RMSE | Pearson r |
| --- | ---: | ---: | ---: |
| Human endpoints (H) | **0.55538** | **0.76631** | 0.96438 |
| Human with shrinkage to the mean | 0.73910 | 0.93022 | 0.96438 |
| Human + mouse (HM) | 0.66219 | 0.85525 | 0.96201 |
| HM + cortical organoids | 0.65312 | 0.84344 | 0.96045 |
| HM + gastruloids | 0.58368 | 0.78758 | 0.96309 |
| HM + both (HMOG) | 0.58387 | 0.78725 | 0.96311 |

The first addition alone reduced HM error by 1.37% and the second by 11.86%. Including organoids alongside gastruloids raised MAE by just 0.00020 compared with gastruloids alone. The difference is too small to support a claim about cortical organoids across embryos. Under these rules the mouse-based estimate started 19.23% above human-only error, so the gain mostly recovered lost accuracy. The study design does not isolate whether either additional source helps a human-only model without mouse data.

## Predeclared checks

| Criterion | Observed | Outcome |
| --- | --- | --- |
| HMOG improves on HM | MAE fell by 0.07832. Errors fell for 453 genes and rose for 331. | Pass |
| HMOG beats H | 0.58387 versus 0.55538 | **Fail** |
| Fewer than 25 of 500 shuffles match or beat HMOG | Zero. The central 95% of shuffled MAE reductions ranged from −0.00244 to +0.00172. | Pass |
| Positive improvement over HM for each sensitivity check | All eight were positive. Relative gains ranged from 4.68% to 23.33%. | Pass |

Shuffling broke gene correspondence between the added sources and the reference. The result supports a contribution from correctly matched genes in this specimen. Shuffles do not measure population-level significance. The sensitivity range describes model choices on this same specimen.

## Limits and decision

Keep human-only interpolation as the benchmark. The public human matrix was prefiltered upstream, possibly using the omitted sample. Within this pipeline the held-out expression values never enter training. The input panel, shared gene selection and differing tissue compositions all limit interpretation. This is an exploratory comparison of a ridge-based smoothing rule. It gives no direct evidence on CS11, cellular ancestry, spatial organization or a continuous zygote-to-day-39 simulation.

For a new study, reserve several untouched human embryos before gene selection. Include human plus gastruloids and human plus cortical organoids without mouse, with matched tissue types and separate position checks. Any change to the model after seeing these results needs new test specimens.

## Reproducibility

The four [checks](test_pilot.py) passed, including replacing the target counts and verifying identical training inputs, and comparing the ridge shortcut to explicit refits. The [pilot](run.py) ran twice with byte-identical JSON using Python 3.12.16, NumPy 2.3.5 and OPENBLAS_NUM_THREADS=1. Set that variable before following the [download and run instructions](README.md#reproduce). Floating-point rounding and the recorded runtime versions can differ on other systems.
