# CHARITH | From one cell to the first neural circuits
Research review · 17 December 2026 · Evidence table and search record supplied separately

## One-page verdict

**The strongest result is partial self-construction.** An embryo model can make cell position affect gene expression, which changes how cells sort. A nervous-system model can let axons encounter targets, then use the generated connections to produce behavior. A fetal model can let movements change touch statistics and thereby change a simulated cortex. I found no verified implementation carrying the same human cells through all three processes. The missing evidence is continuity across them.

**Furthest defensible single-cell example in this review.** [Cang et al.](https://doi.org/10.1371/journal.pcbi.1008571) carry a mouse zygote representation to a late blastocyst with 128 cells, with coupled molecular and mechanical states. The endpoint is supported at the level of selected lineage markers and spatial patterns. Fertilization chemistry, the timing program, formation of a physiologically pumped cavity, implantation and subsequent nervous tissue remain outside that result. This is a best-supported candidate within the search, not a world record across species. A [worm trajectory simulator](https://doi.org/10.1371/journal.pone.0166551) reaches 350 cells but starts at four and imports lineage information.

**Strongest functional chain.** [Ferrario and colleagues](https://doi.org/10.1371/journal.pcbi.1009654) connect a reconstructed tadpole circuit to motor output and a swimming body. Their software can generate anatomical connectivity from sampled axons and dendrites. It also offers a statistical shortcut. The circuit begins with specified neuron types. Neither route establishes that a developing spinal cord acquired those types or learned through swimming.

**Closest to the central environmental question.** [Yamada et al.](https://doi.org/10.1038/srep27893) compare intrauterine and extrauterine conditions using a model at about 32 gestational weeks. Body mechanics change patterns of sensory coactivation. Activity-dependent synaptic changes alter how the cortical model represents the body. The age, supplied anatomy and learning rule matter. This result cannot date learning to day 56.

**The decisive experiment for CHARITH** would let local rules create an initially variable sensor-to-motor circuit and ask whether contingent feedback improves its later operation. A second circuit should receive the same sensory history without controlling it. After exposure, freeze plasticity and test both in identical unfamiliar conditions. Matching performance would undermine the claim that control over sensation mattered. A third, disconnected circuit tests whether sensory input mattered at all.

**Evidence boundary.** This review uses published results and static source inspection. Before the request to omit runs, I ran a reduced calculation using part of the Cang equations and launched the CE_locomotion search, which exited. No local numerical results enter the conclusions. No replay comparison was run. Several full supplements and release-specific source trees could not be verified. The table records the depth of each check.

---

## 1 · Developmental map and human clocks

The rows below describe separate demonstrations. A change of species, initial geometry or cell identity between rows breaks continuity. Even identical gene names do not establish equivalent developmental states.

| Starting material | Demonstrated within a model or linked pipeline | Missing handoff |
|---|---|---|
| One mouse cell | Cleavage, position-sensitive regulation, inner and outer lineages, sorting | Retain actual trophectoderm, epiblast, primitive endoderm, fluid and polarity during attachment |
| Constructed implantation tissues | Extraembryonic deformation changes epiblast shape | Generate the streak and axis on that inherited tissue |
| Specified epithelium or aggregate | Delamination or symmetry breaking | Generate patterned neural ectoderm, mesoderm and extracellular matrix together |
| Specified neural plate | Signal-dependent bending and cross-sectional closure | Retain progenitor histories through longitudinal closure, migration and differentiation |
| Assigned neuronal populations | Process growth, candidate contacts, synaptic networks and motor output | Derive excitability, glia, muscle and receptors from cell histories |
| Supplied fetal body and neural architecture | Movement changes sensations and synaptic weights | Demonstrate persistent, action-dependent improvement in a circuit that grew in that same body |

### Dating evidence without conflating measurements

PF means elapsed time after fertilization. Clinical gestational age (GA) usually adds about 14 days. This conversion is approximate. Carnegie stages (CS) describe morphology. [UNSW’s table](https://embryology.med.unsw.edu.au/embryology/index.php?title=Carnegie_stage_table) and [HDBR](https://hdbratlas.org/) use somewhat different age estimates. Stage a specimen from morphology first. Do not translate a paper’s ambiguous “weeks” without checking how the specimens were dated.

| Observation | Carnegie stage if defensible | Approximate PF | Approximate GA | What it establishes |
|---|---|---|---|---|
| Zygote, cleavage, free blastocyst | CS1–3 | days 0–5 | 2w0d–2w5d | Compartmentalization and lineage precursors |
| Attachment and implantation | CS4–5 | days 5–12 | 2w5d–3w5d | Maternal interface develops |
| Streak, axial organization, neural plate | CS6–9 | roughly days 13–21 | 3w6d–5w0d | Patterning and early folds |
| Closure underway, rostral then caudal neuropore closure | CS10–12 | roughly days 22–30 | 5w1d–6w2d | Anatomical closure varies along the axis |
| Spinal cell states sampled | CS12, 14, 17, 19 | roughly days 26–51 | 5w5d–9w2d | [Rayón et al.](https://explore.data.humancellatlas.org/projects/6621c827-b57a-4268-bc80-df4049140193) measured transcription in four embryos. No firing assay |
| First small movements detectable on ultrasound | No individual CS assignment | about day 38–39 | about 7.5 weeks | [Observed movement](https://pubmed.ncbi.nlm.nih.gov/33973235/). Source of drive unresolved |
| Proprioceptive afferents traverse dorsal horn, later approach motor pools | No direct CS | roughly 5.5 and 7 weeks if clinical dating | 7.5 and 9 GW as reported | [Histology](https://pmc.ncbi.nlm.nih.gov/articles/PMC1571543/) supports anatomical access. Functional transmission untested |
| End of requested window | around CS23 | day 56 | 10w0d | [Stage reference](https://hdbratlas.org/carnegie-stages/CS23.html). Morphology cannot establish learning |
| Excitable ventral horn neurons in slices | No matched CS | about 8 weeks if clinically dated | by 10 WG in sampled material | [Patch clamp](https://pmc.ncbi.nlm.nih.gov/articles/PMC4643092/) establishes evoked spikes in some cells. Earliest spontaneous network burst remains undated |
| Muscle spindle morphology | Beyond CS series if clinically dated | about 9–10 weeks under that convention | 11–12 weeks in study, dating convention uncertain | [Gastrocnemius specimens](https://pubmed.ncbi.nlm.nih.gov/7165119/). A capsule does not measure stretch sensitivity |
| PCW10 reference | Beyond CS23 | day 70 | 12w0d | [Human reference stage](https://virtualembryo.ai/stages?species=human&stage=PCW10). Do not equate PCW10 with GA10 |
| Movement-associated cortical oscillations | Beyond CS23 | paper uses historical age terminology | preterm cohort, paper reports 29–31 weeks postconceptional age | [Milh et al.](https://pubmed.ncbi.nlm.nih.gov/16950867/) measured movement and EEG in premature neonates. Outside the uterus |

**What can coexist by day 56?** Some movement, a developing sensory projection and evidence of electrical competence near the boundary are compatible. These observations come from different people, regions and assays. They do not establish when a particular movement first caused a sensory spike that changed a later movement. No defensible first date for that complete loop emerged. A human [muscle histology review](https://pubmed.ncbi.nlm.nih.gov/23622355/) describes primary myotubes during weeks 10–13 of gestation. Regional and assay differences make it unsafe to use that interval as the onset of all contraction.

## 2 · Ranked routes to continuous development

Ranking gives first priority to inherited state and observational constraints, then to causal comparisons and inspectable software. It ranks suitability for CHARITH. More cells alone confer no advantage.

1. **Cang, mouse.** Best combination of one-cell start, coupled fate and mechanics, and readable implementation. Restricted to preimplantation. Reuse the causal structure and output schema. Human parameters require separate inference.
2. **[Phase-field worm embryo](https://doi.org/10.1371/journal.pcbi.1009755).** Strong one-to-eight-cell benchmark for shape, contact area and packing. Each interface is a continuous field. Division timing and orientation and the enclosing shell constrain outcomes. Perturbed adhesion can change contacts. Good for a mechanics test with observable ground truth, poor for mammalian fate transfer.
3. **[MG# implantation work](https://doi.org/10.1371/journal.pone.0254763).** Most relevant next physical transition. Trophectoderm actions exert forces on neighboring epiblast, changing its position and geometry. Starts with tissues already defined. [MGSharpCore](https://github.com/guijoe/MGSharpCore/commit/67a877bbef43480209122c14ce0b242e12029c9e) describes C# neighbor and force updates. Exact publication scenario and license unverified.
4. **[sEMTor](https://semtor.github.io/gastrulation/).** A small epithelial simulation with a supplied primitive-streak region. Mitotic location, cycle progression and cortical mechanics affect whether a cell exits the layer. Use delamination probability and apical position at mitosis as outputs. The model cannot explain why the streak formed there.
5. **[Human gastruloid symmetry breaking](https://pmc.ncbi.nlm.nih.gov/articles/PMC12621816/).** Local differential adhesion alone gave variable sorting. Adding longer-range attraction made a single bipolar arrangement more robust. Outer Wnt-high and inner Nodal-high categories are supplied in the coarse model. The effective attraction does not identify a unique molecular carrier. [Source lead](https://github.com/hormoz-lab/Symmetry-Breaking/commit/81374ca22f149fae092ed48f283c6fa6787630b1) resolved to a revision, contents not confirmed.

### What is programmed in the leading mouse model?

[Source revision](https://github.com/yangyaw1/embryo-rule-based/commit/c6164184bea99070b2703914efb5bd61c9d2cba2) · [main.c](https://github.com/yangyaw1/embryo-rule-based/blob/c6164184bea99070b2703914efb5bd61c9d2cba2/embryo_SA_with_FGF/main.c) · [supplementary methods locator](https://doi.org/10.1371/journal.pcbi.1008571.s001) · [S4 control](https://doi.org/10.1371/journal.pcbi.1008571.s005)

- **Cell history.** Lines 20–44 define alternative adhesion schemes and FGF windows. Lines 882–1078 gate divisions, using a common early schedule and later cell-cycle conditions. Counts stop at 128. A daughter inherits a simulation history within those rules. The clock is supplied. Fertilization, metabolic control of cycle entry and unrestricted organ growth are untested.
- **Physical sensing.** Lines 1147–1225 use size-dependent distance cutoffs and local contact composition to allocate a sender’s FGF4 among eligible recipients. The allocation can include self. It scales with recipient noise and geometry. This is discrete sharing, not a solved extracellular diffusion field. Equation 7 in the paper assigns external forces to confinement and cavity formation. A cavity therefore does not validate ion transport or fluid conservation.
- **Intracellular response.** In signal_update, lines 1454–1631, received FGF enters an ERK activation term proportional to receptor × FGF/(Kd + FGF). Active ERK influences opposing Nanog and Gata6 production terms. Nanog also influences FGF production. A position change can thus alter a cell’s state and the signal its neighbors receive. Contact exposure separately changes a Cdx2 production parameter. The paper links identity to selective adhesion, which rearranges cells. I did not independently trace every OpenCL force kernel.
- **Important code detail.** In lines 1596–1606, a proposed decline in the response multiplier is overwritten by 1 before the on/off checks. With defaults, the late inner-cell branch switches its ERK influence on those transcription terms off at iteration 160000. The ERK equation itself remains active. The earlier branch has different coefficients. Calling this a universal extracellular FGF knockout would misdescribe the intervention.
- **Reported comparison.** Removing FGF-mediated interaction left reciprocal Nanog/Gata6 inhibition insufficient to recover the observed two-population pattern in the tested regimes. The [paper](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1008571) compares expression and positioning. Pattern agreement and parameter selection overlap. An independent human prediction requires held-out embryos.
- **Reproduction limits.** C99 and OpenCL, CPU or GPU platform selection near line 474, wall-clock seed at line 425, separate movement/contact/center kernels, PQR and signal outputs. The local environment lacked OpenCL headers and sys/sysctl.h. No full rerun is claimed. Source-level initialization deserves scrutiny because signal_init repeats assignments to some indices. That observation alone does not prove an uninitialized read.

### Energy, growth and the maternal boundary

Cleavage partitions existing material. A simulator that doubles biomass at every early division will create a spurious pressure signal. Track dry mass, water and lumen volume separately. A cell can change volume without synthesizing tissue. [Human peri-implantation flux modeling](https://pubmed.ncbi.nlm.nih.gov/35614526/) found that changing oxygen uptake altered predicted lactate transport. Flux balance constrains possible steady states under supplied network and exchange bounds. It does not select a unique real-time ATP trajectory or predict neural anatomy.

Early [uterine gland nutrition and low oxygen](https://pubmed.ncbi.nlm.nih.gov/19757391/) make a fixed late-placenta boundary inappropriate. Separate imposed maternal supply from transport across extraembryonic tissue and consumption by cells. [Image-derived placental transport](https://pubmed.ncbi.nlm.nih.gov/28269608/) offers a later exchange component. Its geometry must be replaced for earlier stages. Record oxygen, glucose, lactate, waste, pH, temperature, pressure, flow and maternal acceleration separately. No reviewed implementation propagated all those inputs to a human connectome. The evidence for fetal movement and contact is much stronger than the evidence for an end-to-end effect of maternal movement.

[SimuCell3D](https://doi.org/10.1038/s43588-024-00620-9) offers explicit deformable surfaces and polarized contacts. Its reported growth benchmark reached 125,000 cells in about one day on a 16-thread Xeon W-2245 under the paper’s mesh assumptions. This is a mechanics benchmark. Adding gene networks and excitable processes changes the cost. A recent [human–mouse mechanics preprint](https://doi.org/10.64898/2026.12.12.773217) reports species differences in relative trophectoderm tension and inner-cell-mass contractility. Treat that result as provisional and test interspecies transfer explicitly.

## 3 · How neural tissue becomes a circuit

### Specification and folding are separable

Neural induction establishes competent neural tissue. Regionalization gives it positional identities. Folding changes the distances over which signals travel. A successful tube cross-section could still contain incorrect progenitors. [Human microfluidic neural tissues](https://doi.org/10.1038/s41586-024-07204-7) are an experimental reference for gradient responses, not an executable embryo. [The Shh regulatory model](https://www.sciencedirect.com/science/article/pii/S0092867411013602) illustrates how signaling history and cross-repression among Pax6, Olig2 and Nkx2.2 can stabilize distinct progenitor domains. Transfer requires human response times, thresholds, proliferation and spatial measurements. A useful test changes exposure duration at fixed peak and scores the boundary after washout.

[Berkhout et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC11875186/) begin with a mammalian lumbar cross-section in CompuCell3D. The cellular Potts model updates cell shapes subject to effective energy costs. Apical and basal compartments are mechanically linked. Local signaling and rules for hinge formation change target spring lengths, bending the sheet and changing which surfaces meet. A reported apical target goes from 5 µm to zero. The implementation uses a 7 µm minimum cell width for numerical integrity. These are model choices. Tissue bending and the residual opening are computed.

The paper reports increases in simulated defect risk of 35 ± 11%, 45 ± 11% and 30 ± 10% for BMP4, NOG and ZIC loss respectively, using its own reporting convention. SHH, PTCH1 and GLI2 hyperactivation comparisons did not yield significant increases in that analysis. These numbers apply to model trials only. Opposing perturbations can both disrupt coordinated bending. Measure fold angle, cell shape and time to apposition to distinguish mechanisms producing the same final gap. A 2D slice cannot validate longitudinal zippering, whole-axis geometry or sensory function. I verified the [engine](https://compucell3d.org/) as a lead, not a release-matched project bundle.

### Differentiation, guidance and synapse formation

A progenitor’s location constrains access to signals. Division history and regulatory state influence whether daughters remain progenitors, migrate, become neurons or later support glial lineages. As axons extend, they sample guidance gradients, substrates, neighboring processes and targets. A geometric encounter is a candidate synapse. An operational synapse requires transmission with measurable latency, sign, reliability and a postsynaptic response. Transcripts, adjacency and electrophysiology therefore need distinct validation.

[NeuroDevSim](https://github.com/CNS-OIST/NeuroDevSim) provides 3D neuronal migration and process growth starting from supplied somas. A growth policy can respond to cues and collisions. Its existence does not specify a human growth-cone policy. Use the simulator to measure path length, crossings, branch distribution and target errors before moving to spike generation. Glial migration, trophic survival, conduction changes and receptor maturation remain independent calibration problems.

[Chick motor axon studies](https://pubmed.ncbi.nlm.nih.gov/15339650/) link altered spontaneous firing patterns with changes in guidance molecule expression and pathfinding. This is an important counterexample to an architecture that waits for finished anatomy before allowing activity. In [live zebrafish](https://pubmed.ncbi.nlm.nih.gov/31564455/), early active motor neurons join local ensembles that merge and recruit commissural populations as left–right coordination appears. These are biological observations. Neither establishes an identical human sequence. For CHARITH, compare the same spike count with different burst timing and measure target choice before movement is possible.

## 4 · Ranked functional models

### 1. Xenopus tadpole for constructing a usable network

[Paper](https://doi.org/10.1371/journal.pcbi.1009654) · [ModelDB 267146](https://modeldb.science/267146) · [source](https://github.com/ModelDBRepository/267146/commit/b096112c79cc284c3e9c820bc1fdc16f50f08815)

The anatomical model supplies classes, soma positions and empirically constrained distributions. In [Prototype_make_axon_mn_L.m](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/anatomical%20model/Prototype_make_axon_mn_L.m#L80-L191), lines 80 and 92 sample soma depth and axon length. Lines 177–191 check proximity, dendritic extent and a probability threshold, rejecting duplicates and self-connections. A second branch has a related check around line 258. Changing dendrite extent changes candidate partners even if class labels are unchanged. That is a source-level implication, not a new measured result.

The [archive](https://github.com/ModelDBRepository/267146) describes an anatomical route, a probability matrix averaged over networks and a NEURON functional model. Preserve the particular adjacency list for a continuity claim. Resampling from an average loses individual history. The paper links sensory stimulation to a decision circuit, motor discharges, muscular bending and fluid interaction. Body motion is downstream. A sensory stimulus initiating swimming does not prove that swimming reafference trained the circuit. The archive documents NEURON 7.3 and includes MATLAB code. I did not verify a complete body solver in that release.

### 2. Yamada and colleagues for environment-dependent plasticity

[Embodied fetal model](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908381/) · [Mori and Kuniyoshi](https://doi.org/10.7210/jrsj.28.1014) · [EMFANT](https://www.isi.imi.i.u-tokyo.ac.jp/public/emfant/)

In Yamada’s model, random motor input helps initiate movement in a supplied musculoskeletal system. The 32-week body has 21 rigid parts and 20 joints. Joint motion and contact produce proprioceptive and tactile signals. A spinal circuit processes body feedback. Cortical spike timing changes synaptic weights under a specified rule. Differences in the statistics of coactivation under intrauterine and extrauterine conditions influence learned body representations and subsequent multisensory integration. What is learned is the response organization of a supplied substrate. A cortex learning sensory associations need not be issuing the movements that produced them.

The earlier Mori work links receptor distribution and tactile experience to reflex-like behavior. Behavioral resemblance is weak evidence for a unique mechanism. EMFANT documents MuJoCo, reflex gains, muscle activation limits and an optional cortex with approximately 2.63 million neurons and 5.25 billion synapses. The site says code and assets are being prepared. Do not assign that optional scale to every earlier experiment or plan a build dependent on an unreleased package.

### 3. Zebrafish for separating intrinsic rhythm from movement

[eLife paper and supplements](https://doi.org/10.7554/eLife.67453) · [publication revision](https://github.com/Bui-lab/Code/tree/3268f1f684937f619b6ad87cd0297f8c7ea66db0) · [current revision checked](https://github.com/Bui-lab/Code/commit/f4826eca9d7286c4ad5c6051a4688a24067d4b23)

Single coiling, double coiling and beat-and-glide are distinct configurations. Specified cell classes, coupling patterns, drive and muscle connections produce different rhythms. The model computes local body angles as damped pendulums driven by left–right differences in muscle activity. This can generate a moving midline without fluid-mediated feedback. The three configurations provide developmental hypotheses. A run does not grow all three sequentially.

Figure 5 uses three 5-second periods with normal drive, targeted silencing and restoration. Removing V2a drive abolished tail beats in that configuration. The comparison establishes dependence on a circuit component. It does not establish learned connectivity. Reported swimming bouts were longer and interbout intervals shorter than the biological comparison. Retain these mismatches as benchmark failures. I verified the publication archive reference and repository root but could not establish function-level parity of the released scripts.

### 4. Worm locomotion for a transparent feedback path

[CE_locomotion](https://github.com/openworm/CE_locomotion/tree/3b8eda7b06ec80770f7e81b5a8a22167117c8067) · [independent biological context](https://pubmed.ncbi.nlm.nih.gov/23177960/)

[Worm.cpp](https://github.com/openworm/CE_locomotion/blob/3b8eda7b06ec80770f7e81b5a8a22167117c8067/Worm.cpp#L129-L243) advances the body, measures dorsal and ventral strain as (length − resting length)/resting length, updates stretch receptors, adds AVA/AVB commands to motor input, steps the nervous system and activates muscles that deform the body on the next step. This is a real computational loop. Lines 23–27 in Worm.h leave several strain transformations disabled. [main.cpp](https://github.com/openworm/CE_locomotion/blob/3b8eda7b06ec80770f7e81b5a8a22167117c8067/main.cpp#L150-L162) scores forward fitness only in the checked revision. The supplied trace routine separately changes commands and stretch gains. Between-generation optimization and in-lifetime learning must be scored separately. The code uses a 5 ms step, population 96, ten configured generations and clock seeds. Experimental work supports stretch coupling in worms. It does not validate this specific evolved parameter set or vertebrate circuitry.

### 5. Withdrawal-reflex learning for the smallest plastic circuit

[Petersson et al.](https://doi.org/10.1038/nature01719) used spontaneous twitches and correlation-based learning to explain functional organization of withdrawal responses. A twitch can reveal which patch of skin is displaced by which muscle. That relation can organize later responses without external class labels. The decisive alternative is learning correlations that are present in passive playback. Match the sensory distribution and change who controls its timing. Original code and numerical replay were unverified.

### Reusable components outside the ranking

[MIMo](https://github.com/trieschlab/MIMo) is a reusable infant embodiment with a verified MIT license at the inspected revision. [mimoTouch/touch.py](https://github.com/trieschlab/MIMo/blob/040b0ae4914cbfb26afdf830aa81775b90922f3f/mimoTouch/touch.py#L523) calls mj_contactForce at lines 523 and 1434. Observation methods near 678 and 1598 map simulated contacts into sensor outputs. A controller must use the observation to close the loop. Sensor placement and body geometry are inputs. NEURON and Brian2 are candidate electrical integrators. Only the former is confirmed in the tadpole archive. Neither supplies cell fate or synaptogenesis by itself.

[Human cortico-motor assembloids](https://pubmed.ncbi.nlm.nih.gov/33333020/) connect human neural and muscle components experimentally. They are valuable checks on transmission from neural activation to contraction. Separate tissue assembly, stimulated transmission, spontaneous coordinated output and feedback-driven refinement. Success at one leaves the others open.

## 5 · Human data and predictive resources

| Resource | Direct use | Limit |
|---|---|---|
| [HOSTA](https://doi.org/10.1038/s41556-026-02128-y) | CS7–13 early spatial cell territories and expression | Inferred lineage and regulatory relationships need causal tests |
| [HESTA](https://db.cngb.org/hesta/) and [paper](https://doi.org/10.1093/gigascience/giag063) | 77 sagittal sections, 13 embryos, CS12–23. Compare organ location and identity | Sections from distinct specimens cannot supply continuous trajectories |
| [HDBR Atlas](https://hdbratlas.org/) | Stage morphology and anatomical registration | Shape reference only |
| [Human Cell Atlas spinal data](https://explore.data.humancellatlas.org/projects/6621c827-b57a-4268-bc80-df4049140193) | Test progenitor and neuron proportions by stage and axial level | Four human donors restrict separation of donor and age effects |
| [Virtual Embryo predictor](https://virtualembryo.ai/predictor) | The demo describes a 50-step mouse E8.2 Foxf1 expression forecast | The human PCW10 viewer does not turn that forecast into a validated human perturbation |
| [Navigo](https://github.com/aristoteleo/Navigo-release/commit/ce995360fd750e68ed7e5f2639b6e81e4345e2df) | Mouse generative model, Python package and tutorial notebooks | Local data and checkpoints expected. Physical conservation, complete assets and external validation unverified |

Use CS12–13 overlap to align HOSTA and HESTA at matched anatomical landmarks. Keep donors distinct and hold out whole embryos. A random split of neighboring spots leaks local structure. Train a baseline that knows only stage and position. A molecular model should improve on it for an unseen specimen or perturbation. Dataset reuse permissions and controlled access must be checked per asset.

## 6 · Proposed CHARITH architecture and falsifiers

**One persistent world.** Give every cell a stable identifier and parent, plus birth time, position, volume, polarity, surface contacts, regulatory state, metabolic reserves and uncertainty. Preserve fluid and extracellular fields when resolution changes. A daughter receives partitioned material and inherited state. Neural extensions refer back to the originating cell. Every synapse records the two processes, creation event, delay and efficacy. A “day” is a reporting coordinate. Any timed intervention or change in parameters should be logged explicitly.

| Interface | State and units | Proposed starting update interval |
|---|---|---|
| Maternal boundary to tissue | Concentrations in µM, pressure in Pa, temperature in °C, velocity in µm/s | 1–60 s, event-driven for changes |
| Cell to medium | Amount in fmol, flux in fmol/s, diffusion in µm²/s | Adaptive, constrained by mesh and diffusion |
| Mechanics to regulation | Contact area in µm², strain dimensionless, tension in nN/µm | 0.1–10 s during remodeling |
| Regulation to fate | Molecule counts or explicitly normalized abundance, cell-cycle phase, ATP and dry mass | 10–300 s with event detection |
| Neurite to target | Tip position in µm, direction, receptor state, contact duration in s | 1–60 s with collision checks |
| Circuit to muscle | Voltage in mV, conductance in nS, current in pA, delay in ms | 0.025–0.1 ms for spikes |
| Muscle to receptor | Force in N, length in m, strain and contact pressure in Pa | 0.1–1 ms for motion and feedback |
| Activity to growth | Spike times in ms, calcium proxy, weight, branch survival probability | Event updates and 1–60 s structural checkpoints |

These are design values. Determine stability by step halving and conservation checks. For explicit diffusion in d dimensions on a uniform grid, require Δt ≤ Δx²/(2dD) before reaction constraints. Accumulate fast activity into slower calcium and stress histories and compare against fully resolved short intervals. At 0.1 ms per step, 56 days would require 48.384 billion global updates. Activate electrical solvers when cells acquire excitable properties and use local clocks. Do not invent a silent interval where the evidence is missing.

### Smallest developmental test

Start with two daughter cells sharing a mother’s regulatory state and a finite extracellular compartment. First test the mouse mechanism. Use a separate human calibration later. Give daughters a small recorded asymmetry, exchange FGF with measured contact geometry and let responses change secretion. Compare intact exchange, blocked response and replay of the unperturbed extracellular history after changing one daughter’s contact area. Keep total supplied ligand and baseline noise paired. Measure ERK history, Nanog/Gata6 divergence and recovery after contact restoration. A two-cell result tests a local mechanism only. Validate sorting in a larger aggregate.

A simple proposed balance for extracellular concentration is ∂c/∂t = D∇²c + secretion − uptake − decay. Record all terms in concentration per second. Integrate over the compartment and check that changes equal net boundary and cellular flux. Compare with a simpler model driven only by birth order and position. **Reject a necessary role for reciprocal signaling in that test** if the simpler model matches held-out direction and magnitude and feedback removal has no detectable effect within a prespecified equivalence range.

### Smallest developmental neural loop

Use one mechanically compliant segment, two opposing contractile elements, two sensory endings and two motor cells. Allow short processes to form candidate connections by contact. Supply excitability and a local plasticity rule. Do not supply the correct sensor-to-muscle assignment. Log all external drive. Initial motor variability may come from intrinsic bursting or injected noise. Compare these separately.

1. Record a live training history. For a paired independent body, replay that sensory stream with matched initial conditions and a small independent motor disturbance. Without a disturbance, exact replay can reproduce the same trajectory even with no causal feedback.
2. Compare live feedback, disconnected feedback, yoked replay, time-shuffled replay and live feedback with frozen weights. Match motion amplitude and sensory power where feasible. Include passive externally driven movement to separate reafference from generic stimulation.
3. Remove the training perturbation, allow fast activity to decay, freeze weights and expose all groups to common unseen loads. Measure recovery time, integrated absolute angle error, work, contact frequency, delays and structural changes. A reflex can correct immediate error without lasting learning.
4. Proposed engineering criterion, chosen before data collection, is at least 15% lower median post-training error than both disconnected and yoked controls with a paired 95% interval excluding zero, using at least 30 independent simulated bodies as a pilot. Recheck at half timestep and require less than 5% change in the primary measure. These are provisional engineering thresholds, not biological constants. Power a subsequent study from observed between-body variance.
5. If replay performs equally within a preregistered equivalence margin, claim only exposure-dependent organization. If frozen weights suffice, investigate mechanical accommodation or intrinsic dynamics. If performance transfers with a body swap but fails with a neural-state swap, track which state carried the benefit before claiming neural learning.

**Integration milestone.** Grow a short patterned neural and muscle strip with lineage-preserving geometry. Compare active versus silent axons before target contact, then separately block muscle output while retaining neural firing. This distinguishes direct activity-dependent guidance from movement-mediated refinement. A genuine bridge requires a change in early local experience to predict a later connection or behavior in the same simulated individual without reassigning cell identity. Only then expand to larger embryonic regions.

## 7 · Verification and search limits

The search record lists web-index queries and direct leads. This was a targeted scoping review with code inspection, not a preregistered systematic review. It covered indexed journal pages, PubMed, PMC, preprints, GitHub, institutional GitLab leads, ModelDB, Zenodo and BioStudies results. It did not independently exhaust Google Scholar, IEEE Xplore or Europe PMC. I prioritized mechanistic models with stated initial conditions and perturbations. I retained reduced models when they addressed a missing transition. Stem-cell experiments and atlases serve as external checks. No blanket claim of correction or replication clearance is warranted.

The source links pin selected revisions available during inspection. HEAD can differ from the code used in a paper. Only the Bui publication link here explicitly uses its archived paper revision. Cang’s supplement captions and links were available, but the S1 and S4 downloads failed. Some journal pages returned access challenges, so indexed methods and figure text were used. A complete per-model supplement, dependency and licensing audit remains unfinished. The CSV marks unknowns. A missing license entry means reuse rights were not established. The evidence table counts related variants separately. No local runs are used to validate the literature.

## Plain-language answer

Changing what a virtual cell experiences can change which genes become active, where that cell ends up and whether a tissue folds. Changing what a virtual neuron experiences can change its partners under growth rules, its activity and the connections it strengthens. A simulated body can change what its nervous system senses next. Today the reliable predictions are local to particular models. We still cannot take one human fertilized cell, change an early environmental condition and credibly predict the individual nervous system or learned behavior that will emerge by day 56.

