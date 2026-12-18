# CHARITH · Development Lab

Open [dist/index.html](dist/index.html) in a browser after downloading the project. The viewer is entirely local and needs no build or network. From the prototype directory, run `node experiment.js` to reproduce the benchmark. Tested with Node 24.

The human view uses anatomical milestones and approximate sizes. A separate population of artificial cells controls the later body schematic. The project explores activity-dependent growth and movement. It does not implement continuous human embryogenesis.

## What is actually computed

For cell i, the organizing principle is Cᵢ(t + Δt) = F(Cᵢ(t), neighborsᵢ(t), environmentᵢ(t)). This representation is useful because every proposed input to F can be disabled or replayed. The present F is explicitly hypothetical.

| Component | Supplied by the modeler | Calculated during a run |
| --- | --- | --- |
| Human geometry | Approximate windows, length ranges and stage landmarks. Geometric head, curved trunk and limb shapes. | Position and orientation of articulated regions from the three mechanical coordinates. Each view is independently magnified. |
| Local folding at CS8–13 | A symmetric sheet with 16 segments on each side, stage-dependent target curvature, damped angular springs and a cap against crossing. | Segment positions and the separation of the edges divided by flat width. The geometry cannot predict a clinical defect or the timing of fusion. |
| Division at steps 0–114 | Seven generations, seeded timing and orientation, volume split, adhesion, soft repulsion and a positional gradient. | Daughter positions, contacts, abstract cue histories and final arrangement. Total volume is conserved. There is no mass growth during these divisions. |
| Fate and initial growth at steps 115–239 | Four roles, thresholds, signs, a maximum of seven possible outgoing paths per neural cell and up to three initial contacts. | Local scores, assigned roles, distance-ranked candidates, first contact times and the initial graph. |
| Coupled activity at steps 240–599 | Noisy rate units, antagonistic muscle pairs, prescribed stage windows, a weak oscillating external load, drag, elastic coupling and a soft limit. | Neural activity, muscle activation, bend, velocity, contact and sensory history. Signals are normalized. Noise drives activity. There are no action potentials. |
| Structural change | In the growth condition a new branch extends along a fixed path at speed 0.00075 + 0.008 × smoothed source activity in model distance per step. Once at the target, local activity correlations bias formation and pruning every 15 steps. | Which extra tips arrive by the deadline, which contacts exist and their weights. Paths are straight and candidates preselected. Growth does not discover new directions or change human cell fates. |
| Probe at steps 600–720 | Hold the final body dimensions, clear fast state, restore live sensing, freeze weights and connectivity, then apply two common pulses. | Cumulative absolute angular displacement from neutral, averaged over three axes, and root mean square bend. Both endpoints are dimensionless-model readouts with angles expressed in radians. |

The circuit and the displayed late body use the same calculated angles. Stage lengths change inertia and muscle effectiveness through an assumed mapping. The image does not supply collision geometry. Contact is an excess-angle approximation, and the membrane is illustrative. The lower and upper limbs share a drive. No human data were used to fit these equations.

## Paired experiment

The experiment ran 32 independent seeds × two motor-noise histories × three sensory conditions × three structural conditions, or **576 runs**. Live uses the body's own signals. Replay gives A the live sensory history of B and vice versa. Off sets the movement-dependent signal to zero. Each twin keeps its own noise and starting graph across comparisons. The replay pair therefore has exactly the same two sensory histories in aggregate. There is no independent biological sample here.

| Structural condition | Mean live vs replay difference in final edge identities | Median error, live | Median error, replay | Median error, off |
| --- | ---: | ---: | ---: | ---: |
| Growing branches, turnover and weights | 35.53 | 12.016 | 11.999 | 11.758 |
| All paths available, turnover and weights | 52.55 | 12.586 | 12.675 | 12.125 |
| Fixed graph, changing weights | 0.00 | 13.755 | 13.776 | 13.200 |

An edge identity difference counts a directed source–target pair present in one final graph only. Two circuits can contain the same number of edges and connect different partners. The medians use 32 seed means, after averaging the two twins within each condition. Lower error favors return to neutral, a deliberately narrow engineering objective.

With growing branches, **15.39 candidate paths** on average reached their target in only one of the live and replay conditions (95% interval 12.47–18.31). The corresponding final wiring difference was **35.53 edges** (32.60–38.46). Mean total edge count was 243.02 in live and 242.20 in replay. Their paired difference of +0.81 (−0.40 to +2.02) does not establish a net increase.

Live minus replay error averaged +0.035 (−0.032 to +0.102). Live minus off error averaged +0.394 (+0.256 to +0.531). The latter favored disconnected training for this particular neutral-return objective. The 15% improvement target proposed in section 6 of the standalone review was **not met**. The simulations show that an imposed activity-sensitive growth rule can change connectivity. They do not establish adaptive learning or a human developmental mechanism. The difference between the two structural arms also reflects different times at which targets become available.

Intervals are descriptive paired t intervals using 31 degrees of freedom and one observation per seed. They quantify seed variability under these equations. They exclude neither model misspecification nor alternative explanations. No preregistration, multiplicity correction, timestep-convergence test, anatomical fit or out-of-sample human validation was performed. A differing edge count is a sensitivity measure and has no inherent direction of benefit.

## How to inspect and reproduce

1. Open the prototype at CS23 and press **Motion**. This loops the 40 stored steps for that stage. Select **Replay** and **Off** to inspect the same starting circuit under different training histories. Slide the timeline to CS9–13 and adjust resistance or replay the sheet folding.
2. In **Cell lab**, choose **From one cell** and press play. Select a colored cell to inspect its parent and cue. Gold tips show extra growing branches. Inspect step 599 and then the common probe from step 600.
3. In **Experiment**, compare paired outcomes. Turn off activity-guided growth to allow turnover with all targets available. Turn off formation and pruning for the weights-only condition. Export CSV saves the six runs for the selected condition and seed. The default interactive seed is 42, outside the benchmark.
4. For the full benchmark, extract the ZIP and run `node experiment.js` from its root using a current Node.js installation. No packages or network connection are required. The script rebuilds `analysis/runs.csv`, `analysis/paired.csv` and `analysis/summary.csv`. It checks volume conservation, finite states, deterministic replay, matched sensory histories, zero input in the disconnected condition, the event ledger, branch reachability and freezing during the test.

## What evidence would strengthen the next version?

The most informative human checkpoint is CS12–13, where two human transcriptomic atlases overlap. First compare stage-specific cell identities and locations with those references. Use independent human spinal-closure data for an anatomical endpoint. A cross-sectional gap cannot be scored as posterior neuropore length. That requires a longitudinal tissue model and a spatially resolved closure boundary.

For the circuit question, add shuffled replay, passive displacement with motors blocked, and fully frozen weights. Compare branch arrival and survival after matching movement amplitude. The same neural lineage must survive a change in body geometry. Establish numerical convergence before interpreting a performance advantage. The current model cannot determine whether neural fate itself depends on movement because all four roles are assigned before the motor loop starts.

## Primary references and project material

- [Virtual Embryo human stage index](https://virtualembryo.ai/stages?species=human) and [UNSW Carnegie stage table](https://embryology.med.unsw.edu.au/embryology/index.php?title=Carnegie_stage_table) support the milestones, approximate age windows and sizes. Stage is defined by morphology.
- [HOSTA](https://www.nature.com/articles/s41556-026-02128-y) spans CS7–13. [HESTA](https://www.nature.com/articles/s41586-026-10545-0) covers CS12–23. These are prospective validation sources. No transcriptomic matrices or third-party embryo meshes are bundled.
- [Human primary spinal neural tube closure](https://elifesciences.org/articles/88584) provides a human anatomical reference. [Fetal onset of general movements](https://pubmed.ncbi.nlm.nih.gov/18091359/) is a behavioral reference. Ultrasound gestational ages and post-fertilization ages use different clocks.
- [Ferrario et al.](https://doi.org/10.1371/journal.pcbi.1009654) and [Yamada et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/) motivate different parts of the sensorimotor loop. Neither supplies a validation dataset for this synthetic controller.
- [Mouse cleavage model source](https://github.com/yangyaw1/embryo-rule-based), [CHARITH source materials](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/research) and [later tadpole studies](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/Tadpole-Update.md). The prototype was written independently. No third-party simulator is embedded.
