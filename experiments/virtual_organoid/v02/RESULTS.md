# CHARITH v0.2 · What continued growth changed

**Tissue growth and electrical activity continued together after day 42 in every joint run.** Continuing growth changed the partners of cells already present. It also produced excessive late growth and overly persistent electrical activity when compared with independent human measurements. This remains a model for testing mechanisms. Its biological accuracy is insufficient to assign a developmental stage to an individual organoid.

[Download the interactive replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/v02/results/organoid-v02.html) · [Model parameters and data sources](README.md) · [Machine-readable results](results/summary.json)

## What happened after day 42?

![Radius, directed contacts and electrical activity through culture day 105](results/development.png)

The model represents cell families, a smaller population of sampled neural groups and their directed connections. Every joint run gained cells each day from day 43 to 105. Each daily sample had contacts and spikes. The frozen control used the same tissue and circuit through day 42. After that, its group membership, positions and tissue size stayed fixed while the existing circuit continued maturing. A third condition shifted spike timing before updating contact affinity and otherwise kept the growing tissue identical to the joint run.

| Median across 12 joint runs | Day 42 | Day 84 | Day 105 |
|---|---:|---:|---:|
| Simulated cells | 4.21 million | 11.87 million | 14.75 million |
| Radius | 1,407 µm | 1,988 µm | 2,138 µm |
| Sampled neural groups | 243 | 715 | 900.5 |
| Directed contacts | 1,855.5 | 5,640 | 7,136 |
| Spikes per second per group | 0.32 | 2.41 | 4.32 |
| Mean fraction of release pool available | 98.0% | 87.0% | 80.1% |

Medians of 12 integer counts can end in half units. Firing rates in this table are the unsmoothed one-second samples for the stated day. The number of simulated cells is inferred under a fixed packing assumption. No direct human cell count validates the late totals. The release pool represents a relative resource that recovers after firing. No molecular concentration was measured.

| Pairwise wiring difference | Day 42 | Day 84 | Day 105 |
|---|---:|---:|---:|
| Continued growth vs frozen, all groups | 0.0% | 89.5% | 93.8% |
| Continued growth vs frozen, groups present at day 42 only | 0.0% | 63.2% | 72.5% |
| Continued growth vs shifted timing | 0.3% | 11.8% | 15.7% |

Each value is the median Jaccard distance of directed edge sets across paired runs. It counts edges unique to one graph as a share of their union. The day-84 timing comparison exceeded the specified 5% threshold. Newly added units explain part of the difference from the frozen control. Even among the original units, many contacts were lost or changed as positions expanded and new units competed for limited inputs. Several processes vary together in this control, so we cannot isolate a single mechanism. These results do not show that altered wiring improved behavior or learning.

[Daily trajectories](results/development.csv) · [Paired comparisons](results/wiring.csv) · [Checks by seed](results/checks.csv)

## Comparison with human electrical recordings

The four connected organoids in the [12-week example](https://github.com/utokyoIkeuchilab/loop-connectoid-activity-MEA-analysis/tree/993820c1d1ac821dd70edea00171ff5bed5aa0a8) differ from our simulated isolated organoid. In the first 600 seconds we fitted a single event detection probability, 0.1302, on 60 windows from the upper two quadrants during the first five minutes, using three separate model seeds. We evaluated 60 windows from the lower two quadrants in the next five minutes. The split prevents reuse of the same events. All quadrants share a preparation. This file was previously explored for v0.1.

| Median per 10-second window, day 84 | Recorded | Joint | Frozen | Shifted |
|---|---:|---:|---:|---:|
| Detected events per second across 16 channels | 15.45 | 271.75 | 170.55 | 253.65 |
| Population count coefficient of variation | 1.394 | 0.985 | 0.958 | 0.894 |
| Average correlation between channels | 0.0063 | 0.3736 | 0.2559 | 0.3340 |
| Fraction of 50 ms intervals with events | 52.0% | 100.0% | 99.5% | 100.0% |

The joint arm moved slightly closer than frozen on variability and farther away on correlation. Neither reproduced the recordings. The event distribution helps explain the failure. The average rate used for calibration was 291.57 events/s while the median in those same windows was only 13.40. Held-out windows had a mean of 184.01 and a median of 15.45 events/s. Rare, intense periods raised the average far above a typical window. Matching an average across one block was insufficient to recover quiet intervals. The model includes common random input, adaptation and depletion, which are assumptions. Distinguishing true bursts from recording artifacts requires further signal analysis.

**Independent developmental comparison.** [Salmanzadeh and Halliwell](https://doi.org/10.3390/receptors4030012) reported 3 and 17 active electrodes at weeks 7 and 15. Joint simulations produced medians of 48 and 58. At week 7 the average rate among active electrodes was 40.2 spikes/min in the model versus 14 reported. These comparisons use a shorter simulated recording and simplified electrode geometry. They show excessive early recruitment, with unknown contributions from the detector, drive and developmental model.

[Simulated window metrics](results/virtual_mea.csv) · [Independent age comparison](results/external_mea.csv)

## Can early measurements predict later growth?

Yes, over a short horizon when the training data include comparable examples at the target ages. We did not establish that early size predicts connectivity, biochemical state or later electrical function. The machine learning models produce separate radius forecasts. The simulated lineage, mechanical and electrical states still come from the explicit developmental rules.

![Later-age forecasting errors](results/forecast.png)

### Six early measurements to four later ages

We adapted the time split and model families described by [Muppa et al., ECBIOS 2025, abstract EC250083](https://www.ecbios.asia/sites/default/files/2025-10/ECBIOS%202025_Abstracts_2.pdf#page=85). Our predictors use radius histories from the [published image annotations](https://doi.org/10.1038/s41597-024-03330-z). The original study described six shape features. No claim of exact reproduction is intended.

We withheld all organoids of one clone at a time. For the held-out organoids we supplied sizes only through day 16. The models learned from the other three clones, including their later ages. Each date has 64 test predictions. Observations repeat across dates. For organoid 50 only one lab had an annotated post-embedding measurement on day 12, so we used that observation alone.

| Mean absolute radius error (µm) | Day 19 | Day 22 | Day 25 | Day 30 | Overall |
|---|---:|---:|---:|---:|---:|
| Last observed size | 73.4 | 163.2 | 235.9 | 367.6 | 210.0 |
| Line through days 10, 12, 16 | 73.0 | 140.4 | 196.7 | 292.3 | 175.6 |
| Random forest | 20.2 | 53.2 | 105.7 | 175.3 | 88.6 |
| Gradient boosting | 18.9 | 55.0 | 98.2 | 145.4 | 79.4 |

**The most informative comparison used the same training clones.** In an exploratory check after these scores, we predicted each organoid's radius by adding the median change seen in the training clones to its own day-16 radius. That simple predictor scored **70.3 µm**, ahead of both ensembles. Using only the other clones' median size at each age scored 137.1 µm. Restricting the local line to the two post-embedding dates, days 12 and 16, scored 117.1 µm. These results favor a combination of individual starting size and a shared age-dependent growth pattern. The best method varied by held-out clone. With only four clone groups, an advantage for a particular model is uncertain.

[256 held-out forecasts](results/four_future.csv) · [Errors by horizon](results/four_future_mae.csv) · [Exploratory controls by clone](results/control_errors.csv)

### Other ages and new studies

Each column is a different question. Values are mean absolute errors in equivalent radius, in µm. Lower is better. The day-30 one-step experiment uses an increment predictor trained on four recent observations per training window. The external predictions reuse the same generic trajectory for both forebrain regions. There is no learned regional identity. Sizes, cell lines, tissue preparation and imaging methods can all differ.

| Method | Day 25 to 30, held-out clones | H9 from day 25, seven dates | Dorsal from H9 day 42, days 50 and 100 | Ventral transfer, days 50 and 100 |
|---|---:|---:|---:|---:|
| Last size | 133.0 | 306.6 | **48.8** | **583.4** |
| Straight line | **42.6** | **32.3** | 721.1 | 1,271.8 |
| Saturating ridge | 98.2 | 100.8 | 631.4 | 1,182.1 |
| Random forest | 56.3 | 41.1 | 1,084.8 | 1,635.5 |
| Gradient boosting | 54.7 | 40.7 | 1,140.1 | 1,690.8 |
| Cell lineage model | — | 47.9 | 464.1 | 1,014.8 |

The model fitted to the H9 data through day 42 predicted a mean-path radius of 1,559 µm at day 50 and 2,101 µm at day 100. Published dorsal means converted from diameter are 1,317.5 and 1,415 µm. The constant baseline won across these two dates. The day-100 radius was overpredicted by about 49%. The fitted exit probability reached the lower bound (0.002 per six hours), and the crowding scale reached the upper bound (25 million cells). Sustained late growth may reflect these assumptions. A measured radius alone cannot validate the number or identity of cells. The strong transfer errors argue for obtaining later data from the same protocol, especially when fitting the age at which growth slows.

[Day-30 predictions](results/clone_test.csv) · [Individual transfer targets and predictions](results/forecast_um.csv) · [Transcribed study summaries](reference.csv)

## Interpretation and reproducibility

The highest priority is to collect or locate repeated size and electrical measurements on the **same** human organoids beyond day 42. Reserve entire lines and later time periods for testing. Evaluate the distribution of quiet times and burst sizes separately from mean firing. Compare forecasts to a simple age-dependent growth baseline. This would test whether an apparent improvement transfers across organoids and whether morphology actually helps predict electrical maturation.

The [main protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/e5cec19ee0cef19384a99bb6d306dc4f62c497d2) preceded execution. The first input check stopped before scoring. We published [the six-to-four design](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/a65bb9a12b864fb14d6bc0cfe65f69f6040fd481) and [the missing-image handling](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/ed7f1f0f11ad59d98c42e7a408147b400b8d3a0c) before the successful run. We saw the first forecasts before specifying [the additional controls](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/947db4561d3655296fef3692c2ae3d4ae70c23c4).

All nine Python tests passed. JavaScript checks exercised 63 snapshots across three conditions at two logical canvas widths, plus playback, rotation and reset. These checks use drawing stubs. Browser layout has not been visually verified. Runs used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, scikit-learn 1.8.0 and Node 24.24.0. Run the commands in the [protocol](README.md) and use `python3 plot_v02.py` with Matplotlib 3.8+ for the figures.
