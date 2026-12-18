# CHARITH · Virtual brain organoid v0.1

This computational pilot asks whether a cell-lineage model fitted to early organoid growth predicts later tissue size, and whether the relative timing of spikes changes which simulated connections survive. The [first protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/de65e96bbdfa76753cb1c31fa39d3ffbc9fdaf3d) was published before the simulations.

**[Read the results](RESULTS.md)** · [Download the offline replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/results/organoid.html)

![Growth, differences in connectivity and count-matched electrical signals](results/comparison.png)

**Scope.** Culture days describe time in vitro. There is no mapping to the age of an embryo. The virtual organoid combines different studies. The model represents a population of cell families and a small sample of persistent circuit units. The 3D coordinates, contact rules and excitability are hypotheses. No cell or synapse has been individually reconstructed from a patient.

## Run and inspect

Use Python 3.10+ with NumPy and SciPy. Run from this directory.

```sh
python3 -m pip install -r requirements.txt
python3 run.py --fetch --workers 2
python3 -m unittest -v
```

To test before simulating, first retrieve the files with `python3 -c 'from measurements import verified; verified(True)'`. The loader checks SHA-256 hashes against two pinned public repositories. No downloaded code is executed. To work offline, place the three files listed in [measurements.py](measurements.py) into the ignored inputs folder under the local names shown there. Use `--out scratch` to keep tracked results unchanged. The default output is results.

Open the generated organoid.html in a browser. It embeds the day-by-day counts and one seed's sampled network, contact lists and spike bins, with no external libraries. Rotate by dragging and use the slider to change culture day. The background dots illustrate tissue volume. Only the colored circuit units correspond to explicit model positions. A 1-second simulation epoch plays back in slow motion. The standard 10-second measurement probes are separate.

## Anatomy and growth test

The inspiration for cell fates is the [SAN model](https://doi.org/10.1371/journal.pcbi.1012054). We use a new discrete-time branching model with different transition rules. No published fitted SAN rate estimates enter this fit. It uses the [SANjar H9 measurements](https://github.com/Cibiv/SANjar/tree/86cb9f37bf527bd0657286066738d69ff7348d48/data-raw). These were previously available for inspection, so this is a retrospective time split.

* Track S (stem-like), A (committed) and N (terminal, non-dividing) counts in each of 24,000 founder families. Use six-hour steps. S can be lost until day 3, then divide until day 11. Thereafter an S cell commits with probability c, splits into two S cells with probability c/2 or persists. A cells produce an additional N with probability o or become N with probability 0.025 per step. Events for a given cell are mutually exclusive. N cells persist. A terminal state alone tells us little about cell identity.
* Use median viable counts through day 21. SANjar flags undercounting by flow cytometry from day 25. Estimate the initial loss from day 3. Fit the remaining division, commitment, output and packing parameters jointly by least squares on log counts and three times log equivalent radius. The expected radius uses the cube root of expected total cells. This assumes constant average packing. The calibration constrains overall growth. It cannot identify true lineage composition.
* Combine the radius observations within each culture day by taking the median of the batch medians. Use through day 25 for calibration. Compare seven dates (28, 31, 32, 35, 37, 38 and 42) with equal weight. Primary measure is mean absolute radius error in micrometres. Also report mean absolute percentage error.
* Require lower error than **both** a flat day-25 estimate and a log-linear extrapolation trained on days 17–25. Day-to-day measurements may share batches. This is no independent laboratory replication. The fit uses radii derived from projected area, so it cannot verify tissue folding, layering or geometry.

## Circuit test

* Use 12 matched seeds (101–112). Sample one circuit proxy per 4,000 terminal births in expectation. Each has a birth time, parent family and spatial point near a randomly located founder in a unit ball. Positions expand with the estimated radius. Assign inhibitory polarity to 20% in expectation. Each proxy stands for a group of cells. No mechanical or physical axon simulation is implied.
* Starting on day 14, run one second of activity every two days through day 42, then weekly through day 84. From day 42 onward freeze cell counts and tissue radius. Age changes excitability, noise, synaptic efficacy and reach. Each target can take up to eight contacts. The contact score combines proximity with a slowly changing affinity. No self-contacts. No continuous 84-day electrical recording is simulated.
* Each electrical epoch uses a leaky integrate-and-fire model at 2 ms resolution, threshold 1, reset to zero and 4 ms refractory period. A lag of 2–10 ms measures excess post-after-pre events on connected pairs. This changes affinity, hence the gain and ranking of contacts at later epochs. The time constants and gains in [circuit.py](circuit.py) are experimental assumptions.
* Compare coupled timing, independent circular time shifts for each unit before updating affinity, and distance alone. Shifting retains each unit's spike count. Share all births, positions and noise streams within each seed. For scoring on days 28, 42 and 84, run independent ten-second probes with recurrent transmission on and off under the same noise. Probes never update the network.
* Primary circuit check is median directed-edge Jaccard distance above 0.05 compared with **each** control at day 84. A pass demonstrates a wiring effect under these rules. It does not establish improved function, sensory feedback or biological learning. Report paired firing-rate differences as a separate outcome.

## Independent electrical reference

The example recording comes from [Duenki and Ikeuchi, Communications Biology (2026)](https://doi.org/10.1038/s42003-026-09589-9) and their [MEA analysis repository](https://github.com/utokyoIkeuchilab/loop-connectoid-activity-MEA-analysis/tree/993820c1d1ac821dd70edea00171ff5bed5aa0a8). It contains four connected cerebral organoids, unlike the isolated model. The README describes 10 minutes and the code uses 1,200 seconds. Use only the first 600 seconds. Group 64 electrodes into four 4-by-4 quadrants. Compare 60 non-overlapping 10-second windows per quadrant with 10-second day-84 model probes projected to a 4-by-4 grid. Individual electrodes do not correspond to individual neurons.

Report average pairwise Pearson correlation across nonconstant channels and population count coefficient of variation in 50 ms bins. For each measure report whether the model median across seeds falls within the range of the four experimental quadrant medians. Undefined values are omitted explicitly. These are descriptive checks across preparations. No parameter is fitted to these spikes and no raw data are republished. A match cannot establish generalization or developmental timing. These recordings are separate from the H9 growth measurements.

## Auditing

The output tables record per-seed lineage counts (growth.csv), age and condition probes (probes.csv), matched differences (pairs.csv) and measured versus projected radii (radii.csv). summary.json includes the fitted parameters, active parameter bounds, external comparisons, and decision checks. Viewer snapshots are for seed 101 only.

Tests cover the fit boundary, a reset and repeat of stochastic growth, conservation of cells, viable positions, lack of self-contacts, maturation, recurrent blockade, timing order, reference layout, and forecast scoring. Always assess results against controls even when software tests pass.

## Published run and exploratory checks

[Download the standalone replay](https://raw.githubusercontent.com/CharithL/VIRTUAL_EMBRYO/main/experiments/virtual_organoid/results/organoid.html) and open it in a browser. [Primary scores](results/summary.json) and [per-day predictions](results/radii.csv) come from the [original protocol](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/de65e96bbdfa76753cb1c31fa39d3ffbc9fdaf3d). The later viewer edits change text and layout only.

The primary run underestimated radius on all seven held-out dates. Its day-84 activity was much more continuous than the reference. After seeing these results we specified two exploratory checks. They do not change the original model or its decision criteria.

1. Fit a straight line to the day 17–25 radius measurements used for the exponential baseline. Compare it with the same seven held-out dates.
2. Reproduce each of the 12 original day-84 coupled probes. For each of the 240 reference windows, randomly select exactly the observed number of events without replacement from that model probe. Preserve the selected grid coordinates and bins. Summarize medians over 60 windows per quadrant, then over seeds. This tests how sensitive the comparison is to the number of detected events. The thinning fraction is set by the recording. This cannot independently validate an electrode model. Multiple draws from one probe remain dependent.

After the main run, use the following commands in this directory. The viewer script requires Node.js 18 or later. Its drawing stubs test JavaScript interaction logic without checking browser layout or pixels.

```sh
python3 diagnostics.py --workers 3
node test_viewer.cjs
```
