# CHARITH · Virtual brain organoid v0.2

Can the same model continue tissue growth, electrical maturation and changing connectivity past culture day 42? Can earlier measurements predict later human organoid size? This is a computational pilot with a separate forecasting benchmark. Days refer to time in culture, with no conversion to embryonic age. The main arm has no day-42 switch.

[Read the results](RESULTS.md) · [Download the offline replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/v02/results/organoid-v02.html)

![Comparing continued tissue growth to holding anatomy fixed after day 42](results/development.png)

## Reproduce

Run inside this directory using Python 3.10+ and Node.js 18+ for the replay checks.

```sh
python3 -m pip install -r requirements.txt
python3 run_v02.py --fetch --workers 3
python3 four_future.py
python3 controls.py
python3 -m unittest -v
node test_viewer.cjs
```

The loader checks four pinned public inputs with SHA-256. It reuses the v0.1 downloads in the parent inputs directory. Without --fetch, all four files must already be present. To avoid overwriting checked-in results use --out scratch/repeat. No external data scripts run. The interactive organoid-v02.html contains the entire seed-101 replay. Choose a condition, drag to rotate, or play the 21 snapshots. The calculations run on a finer schedule than the displayed frames.

## Which variables are actually simulated?

| Layer | State and update | Source and limitation |
|---|---|---|
| Cell numbers | Counts of stem-like, committed and terminal cells for each of 24,000 founders. Mutually exclusive division, commitment, loss, output and exit events every six hours. | Fit H9 counts through day 21 and equivalent radii through day 42. These population measurements cannot identify individual fates. |
| Size | Equivalent radius equals a fitted factor times the cube root of cell number. After day 11, crowding reduces division by 1 / (1 + (total / K)²). | The model assumes a sphere and an effective packing density. Cell shape, layered cortex and nutrient diffusion remain unresolved. |
| Spatial organization | Sample about 240 circuit units by day 42, near random founder locations. New groups join after day 42. Scale with tissue radius, then move neighboring groups apart inside a spherical boundary. | The repulsion step is a mechanical approximation between groups. Contact distance equals 1.2 times radius divided by the cube root of group count. Relax 16% of each overlap per group and cap net motion at 12 µm per day. No measured positions or adhesion forces. |
| Electrical state | Age-dependent leaky integrate-and-fire units, shared stochastic input, individual noise, refractory periods and adaptation. Twenty percent inhibitory in expectation. | One simulated second per day starting day 14, at 2 ms resolution. Short independent probes for comparisons. Voltage and fast states reset between epochs. Noise and common input can induce bursts. |
| Synapse chemistry | Each source has a releasable pool. A spike releases 22% of what is available. Recovery time is 450 ms, transmitted current decays over 6 ms and spike adaptation relaxes over 160 ms. | Simplified kinetics in relative units. No measured molecular concentrations, receptor subtypes, developmental signaling networks or full chemical reaction system. |
| Wiring and regulation | Reach grows with age. Up to eight incoming partners selected by distance and learned affinity. Excess spike pairs with a 2–10 ms lag update affinity. Firing history adjusts excitability toward an age-dependent target. | The affinity and homeostatic bias persist across days. Activity changes partner selection and efficacy. It does not directly control cell divisions or the bulk radius. |

These mechanisms and numerical coefficients are modeling choices except for the fitted growth parameters and detection scale. The underlying equations and values are in [anatomy.py](anatomy.py), [physiology.py](physiology.py) and the shared [circuit code](../circuit.py). The nonlinear population forecast uses expected counts as an approximation when density affects growth. The actual developmental runs draw stochastic events.

## Protocol published before execution

Use 12 matched seeds, 101–112. The **joint** arm grows through day 105. The **frozen** arm retains day-42 tissue counts, proxy set and positions thereafter but still matures electrically and updates contacts. The **shifted** arm grows normally and circularly shifts spike trains independently only for the affinity update. All arms share identical growth draws, starting positions and noise for common units. Frozen and joint should coincide through day 42.

1. Check conservation and the matched controls. For all 12 joint runs check that day 105 exceeds day 42 for cells, radius and proxy count. Also check for daily cell gain with nonzero activity and contacts on days 43–105. Report any failure. Compare directed-edge Jaccard distance for each control at days 42, 49, 84, 100 and 105. Also restrict to shared unit IDs to distinguish partner changes from added units. The timing criterion inherited from v0.1 is median distance above 5% versus shifted at day 84. These are model effects, with no test of task learning.
2. Compare mean absolute radius error in micrometres against a constant last value and a straight line fitted to the last four ages. Report every method. A method must beat both baselines on the same cohort for an advantage there. All published summary points were visible during design. These are retrospective comparisons.
3. Use first-half top-left and top-right recording windows to estimate one detection probability from mean recorded event rate divided by mean joint model rate for separate seeds 901–903. Use no event matching in evaluation. Compare bottom-left and bottom-right windows from seconds 300–600 with three 10-second day-84 windows per seed and arm. Report median event rate, coefficient of variation of population counts, mean pairwise channel correlation and fraction of active 50 ms bins. As a descriptive check, compare absolute errors in variation and correlation against frozen tissue. Connected quadrants are dependent. The recording was also used in v0.1.
4. Apply the same detector to 60-second probes on normalized 8×8 grids on days 49 and 105. Report the median count of electrodes with at least five spikes per minute and the day-49 mean rate among active electrodes, summarized across seeds. Compare with published human data. Electrode geometry, recording length, culture protocol and acquisition differ. This stress test cannot verify the precise biological onset of activity.

## Machine learning and transfer

[Muppa and colleagues, ECBIOS 2025, abstract EC250083, p. 85](https://www.ecbios.asia/sites/default/files/2025-10/ECBIOS%202025_Abstracts_2.pdf#page=85) reported random forests and gradient boosting for forecasting brain organoid morphology. We use those two model families with radius histories, a narrower input than their image features. The abstract is preliminary evidence. We implemented our own test. [Trujillo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6778040/) used a regression model to estimate age from activity, a different task from forecasting future states.

* **Held-out clones.** Use the [64 tracked human brain organoids](https://doi.org/10.1038/s41597-024-03330-z) and the authors' [annotated areas](https://github.com/deiluca/robust_monitoring_organoid_growth/blob/9334db92c59e381afd843fca0338ea78bffd14e2/df_pred.csv). Average both laboratory areas before converting to equivalent radii. Use day 12 after embedding. The input check before the first score identified one missing image, organoid 50 at day 12 from Lab A. For this one age use only the available Lab B measurement in both forecasting tasks. No future value is used to fill the gap. Split by clone, keeping all images of every held-out organoid together. Learn next daily radius increments from four consecutive ages, current radius, recent slopes and time intervals on days 10–30 of the other clones. Forecast day 30 from measurements through day 25 for each held-out organoid. Use 200 forest trees and 60 boosting stages. No tuning on test data.
* **Transfer.** Fit the ensembles on all four clones and forecast in five-day steps from H9 histories without future inputs. Separately fit nonnegative ridge regression on saturating functions of age and a population model to the H9 data. Test from day 25 on the seven H9 dates through day 42. Then refit on H9 through 42 and score diameter divided by two at days 50 and 100 from an independent dorsal forebrain study. Report ventral organoids separately. Predictions after day 30 from tree models are extrapolations outside their training ages. The forecasts do not prescribe the simulation trajectory.
* **Sources.** [SANjar H9 data](https://github.com/Cibiv/SANjar/tree/86cb9f37bf527bd0657286066738d69ff7348d48/data-raw) and [week-12 spikes from four connected organoids](https://github.com/utokyoIkeuchilab/loop-connectoid-activity-MEA-analysis/tree/993820c1d1ac821dd70edea00171ff5bed5aa0a8) are pinned by [the original loader](../measurements.py). Use only the first 600 seconds described by the recording authors. [Reference values](reference.csv) are study summaries transcribed from [forebrain diameter, Results and Fig. 1a](https://doi.org/10.1038/s41467-023-40006-5) and [Salmanzadeh and Halliwell, sections 2.4 and 3.2](https://doi.org/10.3390/receptors4030012). The dorsal and ventral means are from distinct organoids at each age. No common specimen identifier connects growth and electrical sources.

### Six early measurements to four later ages

The ECBIOS abstract also describes a six-input, four-output time split. This additional, separately published test uses the authors' time split with the tracked dataset and only its area-derived radii. Run `python3 four_future.py` after obtaining the inputs. Leave one entire clone out. Given days 2, 5, 8, 10, 12 and 16 for each test organoid, predict days 19, 22, 25 and 30. Fit a separate forest and boosting regressor for each target day to predict change since day 16. Use only other clones for fitting. Compare with carrying day 16 forward and extrapolating a line through days 10, 12 and 16. Score equally across all 64 test organoids and four dates. This adapts the conference study to a single size measure. Its full feature set and original training splits are unavailable here.

### Additional controls after seeing the first forecasts

The six-to-four comparison with a local line favors models that have already seen how other clones grow at later ages. To check whether the individual growth history adds value, use `python3 controls.py` after four_future.py. For each held-out clone, compare the ensembles with two simpler predictors trained on exactly the same other clones. One uses their median radius at each target age. The other adds their median radius change since day 16 to the test organoid's day-16 value. Also compare a line using only days 12 and 16, both after embedding. Report by clone and overall with no model selection.
