# CHARITH–FLY | Can we grow the wiring of a larval fruit fly brain?

**Independent research assignment · 29 December 2026 · Ready to hand to a research agent**

## 1. The question and the decision

Act as an independent research team in developmental neurobiology, Drosophila genetics, microscopy, connectomics, computational neuroscience, causal inference and scientific software. Search through the date you start. State the date, databases, access limits and software versions.

> Given only information available at fertilization, how much of the first-instar Drosophila melanogaster brain can we predict by simulating development? Can we recover the local rules that produce its wiring, distinguish competing rules experimentally and explain how a developing circuit becomes capable of learning?

The key decision for CHARITH is **which biological system, starting time and prediction target would give the strongest first test of developmental rule discovery**. Investigate the full fertilization-to-larva objective even if a smaller experiment is more feasible. A well-supported negative verdict is useful.

Deliver an evidence review, a reproducible search register and a ranked feasibility assessment. Do not design a new architecture, train models, run simulations, launch paid compute, conduct wet-lab work or modify any GitHub repository. You may inspect source code, read metadata, check access, sample small data files and calculate descriptive coverage and overlap. No bulk downloads are needed to establish that a particular file and schema exist.

## 2. Establish what CHARITH already knows

Read the [project](https://github.com/CharithL/VIRTUAL_EMBRYO), [chronological journey](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/JOURNEY.md), [existing interfaces](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/FINDINGS.md), [learning evidence](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/research/gpt-charith-2026-12-28/validation/learning) and [R002 fly forecasting experiment](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/experiments/r002_fly_forecast), including its input manifest and results. Record the commit read.

R002 concerns cross-sectional anatomical overlap. Verify its time origin, cell types and endpoint before using it. Keep neurite overlap, actual synapse count and physiological efficacy separate. Check the earlier 2017 larval mushroom-body work, the 2023 whole-brain reference, subsequent adult learning manipulations and the 2025 spatial wiring studies for reuse of specimens and differences in developmental stage.

For every result, identify whether it confirms, revises, contradicts or extends the prior work. The previous zebrafish assessment motivates the emphasis on experimentally measured relationships between biological levels. Do not import its parameters into a fly model without supporting data.

## 3. Define the target before ranking models

Use the [Winding et al. larval brain](https://doi.org/10.1126/science.add9330) as the primary anatomical reference. The paper reports 3,016 neurons and approximately 548,000 synapses. [Virtual Fly Brain L1EM](https://www.virtualflybrain.org/docs/data/em/l1em/) describes a first-instar female six hours after hatching. Confirm the specimen, strain, age, acquisition, annotation version and inclusion rules from primary sources. Resolve discrepancies explicitly.

Report results at three separate endpoints.

| Endpoint | What to establish |
|---|---|
| Hatching | What is already assembled before post-hatching feeding and sensory experience? |
| Early first instar, matched to the EM specimen | What changes between hatching and the actual reference age? Which external inputs were present or unknown? |
| Later L1, L2 and L3 | Which additional observations test scaling, stability, rewiring and learning? |

Treat the larval brain, ventral nerve cord (VNC), peripheral sensory organs, muscles and whole animal as distinct scopes. Verify the boundaries of the imaged volume and reconstructed graph. Audit fragmented neurons, developing neurons, excluded cells, weak edges, electrical synapses and unresolved labels. Reconcile counts of neurons, pre- and postsynaptic sites, polyadic contacts, directed edges and weighted edges. State what a zero means in each table.

Use pupal and adult data only as explicitly labeled comparisons. [Metamorphosis remodels memory circuits](https://pubmed.ncbi.nlm.nih.gov/36695420/). Never treat a larval and an adult connectome as successive measurements of one animal.

## 4. Research the developmental sequence

Build a timeline aligned to morphological stage, temperature and age. Keep fertilization, egg laying, hatching and pupariation as distinct time origins. For uncertain conversions give ranges and cite the source. Separate observed time, inferred pseudotime, and the age implied by an atlas registration.

At every transition, ask what is measured **before** the event and which subsequent outcome is measured in the same specimen, lineage, cell or synapse. Record paired observations separately from associations between atlases.

| ID | Search independently | Quantitative relationship to locate |
|---|---|---|
| F01 | Maternal and initial conditions | Maternal RNA, proteins, egg geometry, polarity and local gradients → early nuclear states. Determine how much information the genome alone lacks. |
| F02 | Syncytial development and patterning | Nuclear movements and divisions, zygotic activation, cellularization and patterning → spatial identities. |
| F03 | Gastrulation and mechanics | Tissue flows, deformation, adhesion and signaling → future neural tissue geometry. |
| F04 | Neuroblast specification | Position, proneural signaling and lateral inhibition → neuroblast identity, delamination and timing. |
| F05 | Lineage and neuronal fate | Division asymmetry, temporal transcription factors, Notch state and birth order → neurons, glia, cell death and quiescence. |
| F06 | Molecular competence | RNA, translation, localization, transport and degradation → growth-cone proteins, receptors and surface molecules. |
| F07 | Axon navigation | Guidance cues, geometry, pioneer axons, glia, fasciculation and midline crossing → speed, direction, pausing and tract selection. |
| F08 | Dendritic development | Local geometry, branching, pruning, tiling, competition and stabilization → arbor morphology and accessible partners. |
| F09 | Partner choice | Opportunity for contact, identity, molecular recognition and timing → directed partner probability. Distinguish partner selection from contact opportunity. |
| F10 | Synaptic development | Contact, activity and competition → formation, multiplicity, stabilization, removal and distributions of synaptic input. |
| F11 | Electrical maturation | Channels, transmitters, receptor state and morphology → excitability, synaptic efficacy and spontaneous activity. |
| F12 | Feedback during development | Spontaneous activity, hatching, movement, sensory feedback and experience → subsequent wiring and behavior. |
| F13 | Learning readiness | Pretraining organization → acquisition, discrimination, retention, reversal and transfer. Require stage-matched behavior. |
| F14 | Rule discovery and identifiability | Which generative rules can be recovered, falsified or transferred? What observations distinguish alternatives? |

For every proposed link extract the actual input, output, units, temporal lag, experimental intervention, effect size, uncertainty, biological sample size, figure or table, and accessible data. Distinguish a fitted response function from a group difference. Mark quantities that would need to be assumed, borrowed from another stage or measured in a future study.

## 5. Datasets to investigate first

Treat this list as seeds. Find direct downloads, newer versions, annotation tools, original publications and independent datasets. Check whether databases index the same underlying material.

| Seed | What to inspect |
|---|---|
| [FlyBase](https://flybase.org/), [BDGP expression patterns](https://insitu.fruitfly.org/), [Fly-FISH](https://fly-fish.ccbr.utoronto.ca/) | Maternal localization, expression patterns, mutants, rescue, penetrance and developmental annotations. Verify archived access where necessary. |
| [Calderon et al. embryogenesis atlas](https://pmc.ncbi.nlm.nih.gov/articles/PMC9371440/) · [GSE190149](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE190149) | RNA and chromatin time windows. Verify whether modalities were collected from the same nuclei and how developmental time was assigned. |
| [Flysta3D](https://db.cngb.org/stomics/flysta3d/) · [Flysta3D 2.0](https://db.cngb.org/stomics/flysta3d-v2/resource/) | Spatial expression, developmental coverage, imputation, registration uncertainty and ability to resolve individual precursors. |
| [Janelia Digital Embryo](https://digital-embryo.janelia.org/digitalembryo.html) · [DynamicAtlas](https://doi.org/10.1038/s41592-025-02897-8) · [Dryad data](https://doi.org/10.25349/D9WW43) | Live nuclear tracks, morphogenetic flow and neuronal imaging. Distinguish raw volumes, tracked cells, lineage trees and illustrative videos. |
| [Larval brain single-cell atlas](https://elifesciences.org/articles/50354) · [Virtual Fly Brain](https://www.virtualflybrain.org/) | Brain lineage, stage-specific cell types and possible correspondences between molecular profiles and reconstructed neurons. |
| [L1EM](https://www.virtualflybrain.org/docs/data/em/l1em/) · [Winding et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7614541/) | Skeletons, soma coordinates, cell identities, synapse coordinates, edge tables, confidence, pair annotations and compartment definitions. |
| [Eichler et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC5806122/) · [Pauls et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC6634688/) | Larval mushroom body, embryonic-born Kenyon cells, immature versus mature neurons and behavioral evidence. Check for shared EM material and age mismatch. |
| [Gerhard et al.](https://elifesciences.org/articles/29089) · [Valdes-Aleman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7837116/) | Stage comparisons and experimentally displaced or silenced partners in sensory circuits. Check cell identity, specimen independence and availability of mutant reconstructions. |
| [Larval dendrite growth](https://pmc.ncbi.nlm.nih.gov/articles/PMC9242452/) · [Dryad](https://doi.org/10.5061/dryad.djh9w0w2r) | Dynamic tips, growth, retraction and branch statistics. Evaluate transfer from peripheral neurons to brain neurons separately. |
| [Spontaneous activity during circuit formation](https://pmc.ncbi.nlm.nih.gov/articles/PMC8665011/) · [Larval reversal learning](https://pubmed.ncbi.nlm.nih.gov/31615854/) | Timing of initial activity, role of sensory feedback, and age-specific behavioral protocols. |
| [FlyWire](https://flywire.ai/) · [adult female wiring diagram](https://doi.org/10.1038/s41586-024-07558-y) · [hemibrain](https://neuprint.janelia.org/) | Alternative brains, conservation and variability. Keep these outside the larval ground truth. Search for additional independent larval specimens first. |

For each dataset capture accession, release, specimen IDs, stage, dimensions, spatial and temporal resolution, number of animals, region, labels, coordinate frame, format, file sizes, access status, license, checksum where available and direct file URL. Label access as metadata only, file listed, sample opened, or full data verified. An atlas browse page cannot establish downloadable access.

**Mandatory compatibility audit.** Trace at least one candidate neuron class from its embryonic lineage through its molecular profile to its L1 skeleton, synaptic partners and physiological or behavioral assay. For each mapping report the key, uncertainty, one-to-many ambiguity, percentage matched and what information was unavailable at prediction time. If the path breaks, document the exact break. Do not invent a correspondence from similar labels.

## 6. Find models and inspect their implementations

Search for existing integrated attempts before assessing components. Include *in silico* embryogenesis, digital embryos, artificial development, generative connectomics, neurite growth, developmental robotics, graph rewriting, stochastic branching, inverse morphogenesis, inference of dynamical systems and differentiable simulators. Search outside fly biology for transferable methods. Report where each has actually been validated.

1. **Embryo and fate.** Evaluate quantitative segmentation gene networks, morphogen transport, cell division models, vertex mechanics, cellular Potts models, gene regulatory network inference, CellOracle, RegVelo, STORIES, scNODE, Devo and spatial transport methods. Establish which advance from earlier inputs without the target atlas.
2. **Physical neural development.** Examine [Langen et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC4646663/), dynamic dendritic-tip models, NeuroDevSim, CX3D, NETMORPH, BioDynaMo and agent-based growth. Separate pupal visual-system evidence from embryonic central-brain evidence.
3. **Circuit generation.** Investigate the [C. elegans developmental model](https://doi.org/10.1073/pnas.2504913122), lineage-based generative models, stochastic block models, spatial random graphs, synaptic competition and mechanisms of cell-surface recognition. Check every reported score against its exact variant, parameter count, supplied node attributes and test split.
4. **Learning circuit.** Compare [developmental compensation](https://pubmed.ncbi.nlm.nih.gov/31913123/), [input density](https://pubmed.ncbi.nlm.nih.gov/37348501/) and [spatially constrained partner choice](https://pubmed.ncbi.nlm.nih.gov/40578357/). Determine which measurements apply to L1. Examine physiological and behavioral models, including Brian2, NEURON and larval sensorimotor simulations.
5. **Already wired simulations.** Evaluate fixed-connectome models as functional comparators. Document whether connections are measured, learned directly, optimized to match the target, sampled statistically or generated by local development.

### GitHub starting repositories

Inspect the actual code and data paths. These projects serve different roles. A registration tool, a connectivity library and a growth simulator answer different parts of the question.

| Role | Repositories |
|---|---|
| Embryo alignment and spatial omics | [npmitchell/dynamicAtlas](https://github.com/npmitchell/dynamicAtlas), [Flysta3D/multi_omics_atlas](https://github.com/Flysta3D/multi_omics_atlas), [shendurelab/fly-atac](https://github.com/shendurelab/fly-atac) |
| Larval brain matrices and analysis | [mwinding/connectome_analysis](https://github.com/mwinding/connectome_analysis), [mwinding/connectome_tools](https://github.com/mwinding/connectome_tools), [brain-networks/larval-drosophila-connectome](https://github.com/brain-networks/larval-drosophila-connectome) |
| Skeletons, synapses and registration | [CATMAID](https://github.com/catmaid/CATMAID), [pymaid](https://github.com/navis-org/pymaid), [navis](https://github.com/navis-org/navis) |
| Developmental measurements and comparative analyses | [AltschulerWu-Lab/nsp_extension](https://github.com/AltschulerWu-Lab/nsp_extension), [FlyNeuroAtlas/DevSeqVNC](https://github.com/FlyNeuroAtlas/DevSeqVNC), [oliviertrottier/neuron-stitch](https://github.com/oliviertrottier/neuron-stitch). Verify age, tissue and available data before reuse. |
| Tissue and neurite growth platforms | [CompuCell3D](https://github.com/CompuCell3D/CompuCell3D), [NeuroDevSim](https://github.com/CNS-OIST/NeuroDevSim), [BioDynaMo](https://github.com/BioDynaMo/biodynamo) |
| Odor coding, plasticity and learning | [DrosophilaOlfactorySparseCoding](https://github.com/NawrotLab/DrosophilaOlfactorySparseCoding), [exploring_SOC_circuits](https://github.com/NawrotLab/exploring_SOC_circuits), [PEcodingDosophilaMB](https://github.com/NawrotLab/PEcodingDosophilaMB), [CompensatoryVariability](https://github.com/aclinlab/CompensatoryVariability) |
| Functional simulation and behavior | [Brian2](https://github.com/brian-team/brian2), [larvaworld-move](https://github.com/NawrotLab/larvaworld-move) |

For each priority repository record owner, URL, linked paper, release and commit SHA, relevant files and functions, input and output formats, hard-coded anatomy, use of future data, datasets, weights, dependencies, license, maintenance, published scale and reproducibility. Link to commit-pinned source lines. Mark code reviewed separately from code executed. Find the original implementation behind every important paper, including supplementary software, archived releases and author repositories.

## 7. Make discovery of wiring rules the central investigation

For each candidate rule state what a developing cell can sense locally at time t, what it does next, the delay, and the predicted distribution of outcomes. Extract the published equation or algorithm where available, units, parameter sources, adjustable quantities and domain of validity. Label any new interpretation as a hypothesis. Include failed predictions and evidence against the preferred explanation.

Distinguish five achievements in every model assessment.

1. Reconstructing a graph using final anatomy or known edges.
2. Generating a graph using a rule specified by researchers.
3. Recovering an imposed rule from simulated observations with known ground truth.
4. Inferring a rule from ordinary biological development alone, then testing it on a separate specimen or intervention.
5. Inferring a rule with intervention data, then forecasting a different intervention.

**Give special priority to 4.** Search for discoveries whose biological predictions were subsequently checked. Determine whether the rule was already present in curated databases, training data, model constraints or researcher-selected features. Explain which information the algorithm actually discovered.

For each paper classify its starting information. Separate DNA sequence alone, fertilized egg including maternal spatial state and environmental inputs, observed embryonic snapshots, known cell lineages and fates, final neuron positions, mature arbors and the final graph. Record every later observation supplied during the rollout. Identify the earliest defensible start for each forecast. A cell identifier can reveal its future fate if its name was assigned from mature anatomy.

### Discriminating tests to investigate

These are competing hypotheses to evaluate against existing data. For each, derive the predictions before extracting the reported intervention outcome where possible. Label this exercise retrospective.

| Competing explanations | Evidence that could distinguish them |
|---|---|
| Spatial encounter versus molecular partner recognition | When a partner is displaced, does the axon follow it, connect to a nearer alternative, or lose synapses? Condition on opportunities for contact. |
| Birth order versus lineage identity versus location | Identify cases where one factor varies while the others remain comparable. Determine whether partner preference follows the changed factor. |
| Fixed synapse budget versus competition and compensation | When the number of projection neurons or Kenyon cells changes, compare convergence per cell, divergence, bouton number and total synaptic input. |
| Activity selects partners versus activity adjusts connection strength | After developmental silencing, examine partner identity, edge multiplicity and physiological efficacy independently. Check for developmental delay. |
| Independent growth versus preservation of input fractions | Across larval growth, assess whether a neuron's share of incoming synapses is conserved beyond what size and contact area predict. |
| Synapse formation stabilizes branches versus stable branches attract synapses | Seek repeated imaging of the same branch before and after synapse appearance, controlling for branch age, position and prior stability. |

Address **identifiability** explicitly. Could two biologically distinct mechanisms generate the same observed brain even with perfect measurement? Would actual sample sizes and noise distinguish them? Report plausible families of rules, remaining ambiguities and the smallest additional observation that could resolve each important ambiguity. Separate population-level regularities from predictions about unique synapses in an individual larva.

## 8. Compare candidate systems for a first test

Rank the following independently for developmental coverage, ability to distinguish rules, independent validation, relevance to learning, code availability and practical cost. Explain any weighting. Leave missing evidence visible.

- **Larval mushroom body.** Trace olfactory projection neurons → Kenyon cells → output neurons, plus dopaminergic modulation. Can embryonic development explain convergence, sensory selectivity and subsequent learning? Which neurons are functional at the target age?
- **Larval antennal lobe.** Can receptor identity, timing, spatial constraints and molecular cues explain glomerular targeting and projection-neuron partners?
- **VNC sensory pathways.** Examine chordotonal afferents, Basin interneurons and nociceptive circuits for displacement, growth and silencing evidence. Identify which experiments cover different circuits. Label any result confined to the VNC.
- **Embryonic motor pathways and neuromuscular junctions.** Assess lineage, route choice and target recognition where trajectories can be followed directly.
- **Whole L1 brain.** Estimate what fraction of neurons, tracts and directed connections each evidence-backed approach could address. Give denominators and mark unknown coverage.

Select the strongest system for discovering a rule and the strongest system for connecting development to learning. They may differ. For learning, distinguish an innate response from contingency-specific improvement, delayed retention, reversal and generalization. Check sensory and motor controls. Establish whether behavior was actually tested at the reconstructed age. Avoid interpreting adult learning results as evidence of L1 capability.

## 9. Evaluate predictive validity and computational feasibility

Create a benchmark specification from available evidence. Do not run it. Separate evaluation of cell production, migration, trajectories, partner selection, synapse counts, timing, physiology and behavior. Give the starting information, prediction horizon, comparison data, biological unit and failure condition for each proposed test.

- Hold out whole animals, lineages, developmental stages or intervention classes as appropriate. Explain what each split can establish. Track shared EM volumes across publications, database releases and mirrored hemispheres. A withheld edge in one animal provides limited evidence for generalization to another animal.
- Audit leakage through registration, cell names, connectivity-derived types, imputation, feature selection, mature coordinates, normalization and checkpoint selection. Separate retrospective tests from predictions frozen before new observations. Check whether repeated tuning consumed the test set.
- Compare against prevalence, developmental timetable, distance, contact, cell type, lineage and simple combinations. Keep target-derived degree-preserving nulls for descriptive comparisons. Quantify the advantage supplied by measured final anatomy.
- Report tract and target errors, partner precision–recall against prevalence, probability calibration, synapse-count error and input-fraction error as appropriate. Include sensitivity to weak-edge thresholds, untraced contacts and uncertain cell matching. Report animal-level uncertainty when estimable. Explain limits when only one specimen exists.
- Test the logic of composing stages. For each interface specify compatible variables, units, time step, anatomical frame, uncertainty and required conversions. Identify where a downstream model needs a measurement the upstream model cannot produce. Distinguish performance with measured intermediate states from performance with predicted states.
- Extract published runtimes, hardware, memory, data size and bottlenecks. Estimate costs separately for one circuit and the full brain, with explicit assumptions and ranges. Include CPU and single H200/B200 feasibility where evidence permits. Identify which limitations would remain with unlimited compute.

Use separate evidence columns. **Biology** uses A observation, B manipulation, C selective necessity, D conditional rescue, E reduced preparation, F systematically demonstrated minimum. **Model validation** uses M0 proposal, M1 implementation, M2 fitted reproduction, M3 held-out forecast, M4 experimentally tested intervention prediction, M5 independent prospective test. Record all applicable labels, validation unit and justification. A rescue need not establish sufficiency. Add separate fields for quantitative response functions and independent replication.

## 10. Search recursively and save after every round

Search PubMed, Europe PMC, bioRxiv, arXiv, OpenAlex, Crossref and accessible citation indexes. Search FlyBase, Virtual Fly Brain, CATMAID instances, GEO, SRA, BioStudies, BioImage Archive, Dryad, Zenodo, Figshare, institutional archives, GitHub, GitLab and Hugging Face. Record denied access. Use searches independent of the starting papers to offset citation bias.

Example queries to adapt for each index and developmental stage

- Drosophila AND (embryonic OR first instar OR L1) AND (neuroblast OR hemilineage OR temporal identity) AND (connectivity OR synaptic partners)
- Drosophila AND (partner choice OR synaptic specificity OR fasciculation) AND (displacement OR silencing OR misexpression OR rescue)
- (larva OR embryo) AND (mushroom body OR antennal lobe OR Basin) AND (development OR convergence OR compensation) AND (reconstruction OR physiology OR learning)
- (generative connectome OR developmental wiring OR axon guidance simulation) AND (prediction OR held out OR intervention OR parameter recovery)
- (inverse developmental biology OR rule inference OR system identification) AND (neurite OR morphogenesis OR synaptogenesis)
- Search repositories by exact paper titles, authors, DOIs, accession numbers, software names, organism aliases and filenames cited in supplements.

Round 0 inventories prior work and seeds. Round 1 runs independent searches for all 14 topics. In subsequent rounds follow similar papers, references, forward citations, competing explanations, authors' code, dataset reuse and associated experiments. Expand every eligible high-priority lead. Deduplicate preprints and publications while retaining version differences. Assign a separate specimen or cohort identifier. Check corrections, retractions, withdrawn versions and overlapping samples.

Read methods, results, figures and supplements for decisive claims. Give page, figure or source-code locations. Mark abstract-only and inaccessible work. Audit exclusions using a documented sample from every topic. Log disagreements and reopen topics if missed evidence changes the decision.

**Stop separately for each F01–F14** only after three consecutive expansion rounds each yield fewer than three newly eligible independent studies for that topic and no new result, dataset or implementation changes its verdict. Require at least two alternate terminology searches, review of all priority trails, and an exclusion audit. Record the counts and remaining gaps. A blocked decisive paper or inaccessible citation route warrants an access-limited verdict. An empty search queue alone does not establish saturation.

Update cumulative CSVs and save a numbered snapshot after every round. If interrupted, preserve the last complete state, pending identifiers, exact next queries, unscreened counts and which topics remain open. Never claim completion solely because time or resources ran out.

## 11. Required handoff package and final answer

Use the prefix **CHARITH-FLY-**. Include stable study, dataset, specimen, rule and repository IDs so the tables can be joined. Link each important assertion to its source.

| Deliverable | Required content |
|---|---|
| Review.md | Executive verdict, chronological evidence, competing explanations, ranked systems and limitations |
| Papers.csv, Datasets.csv, Connectomes.csv | Publication versions, specimen crosswalk, access, coverage, links and evidence grades |
| Timeline.csv, Cell-Mappings.csv, Interfaces.csv | Developmental timing, identities, measured transformations, missing links and uncertainty |
| Rules.csv | Local inputs, predicted event, mathematical form, parameters, alternatives, falsifying evidence and identification status |
| Models.csv, GitHub.csv | Inputs, assumptions, validation, exact implementation, dependencies, data, license and feasibility |
| Validation.csv, Contradictions.csv | Baselines, outcome metrics, test independence, evidence conflicts and resolution |
| Search-Log.csv, Citation-Trails.csv, Saturation.csv | Reproducible queries, parent–child links, screening decisions, yields and stopping criteria by topic |
| Recovery.md and cumulative ZIP | Files, completed and pending work, round snapshots and exact resume instructions |

Finish with separate verdicts for growth from fertilization to hatching, growth to the age of the L1 reference, prediction from a measured intermediate stage, generation of one circuit, discovery of a biological rule, simulation of already established wiring, learning readiness and transfer to zebrafish. Use supported, partially supported, unsupported or unknown. Give the strongest evidence, principal blocker and observation that could change each verdict.

**End with one recommended first falsifiable test for CHARITH.** State the earliest supported starting point, inputs available then, predicted outcome, independent dataset or intervention to withhold, strongest simple baseline and what result would make us reject the rule. If no existing data permit that test, identify the missing measurement. Rank the most useful papers, datasets and repositories by how much they change this decision.
