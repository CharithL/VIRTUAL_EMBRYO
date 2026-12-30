# CHARITH–FLY | Can early developmental signals predict the first brain compartments and major axon tracts?

**Independent research assignment • 29 December 2026 • Copy this entire document to the research agent**

## Mission

Act as an independent reviewer with expertise in fly developmental genetics, neuroanatomy, microscopy, computational modelling and causal inference. Execute the investigation through your actual search date. Report that date. Continue recursive discovery until each of the four questions meets the stopping rule below or a documented constraint prevents completion. Deliver the evidence and search records. A search plan alone is insufficient.

> Given early spatial expression, cell ancestry and locally available cues, can we predict where Drosophila melanogaster brain compartments and their connecting pathways will form without supplying the final arrangement?

Decide which specific **named lineage, compartment and pathway** offers CHARITH its strongest first test. Find the earliest defensible starting time and the latest independently measurable outcome. If no single system spans all four questions, show the longest supported chain, identify the exact broken link and rank smaller tests. Do not assume that mature compartments predate axons. Investigate whether lineages, glia, tissue movements and nascent tracts jointly establish boundaries.

This is an evidence and feasibility review. Inspect papers, supplements, metadata, code and small data samples. Calculate descriptive coverage and overlap where feasible. Do not train models, run simulations, propose a new architecture, launch paid compute, modify repositories or perform laboratory work.

## Start with the existing evidence

Read these sources at a recorded commit of [CharithL/VIRTUAL_EMBRYO](https://github.com/CharithL/VIRTUAL_EMBRYO).

- [Research journey](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/JOURNEY.md)
- [Fly research directory](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/research/gpt-charith-2026-12-28/validation/fly)
- [Original handoff](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/validation/fly/CHARITH-FLY-Research-Handoff.md)
- [Prior leads](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/validation/fly/fly-leads.csv)
- [R002](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/main/experiments/r002_fly_forecast) and the R005A experiment located by repository search. Verify organism, stage, forecast target, split and limitations before reusing a conclusion.

This assignment narrows F04–F07 and their immediate dependencies. Use this scope if the earlier assignment is broader. Re-screen earlier exclusions for anatomy, lineage tracing, older names and figure-only data. If supplied, reconcile Drosophila-Evidence.xlsx and the four earlier audits. List missing inputs and continue independently. Preserve original record identifiers. Mark each finding as previously known, newly relevant, new, revised or contradictory. Count unique studies, datasets, biological specimens and implementations separately.

## Define the forecast before reviewing performance

Treat fertilization, measured embryonic neuroectoderm, identified neuroblasts and observed pioneer scaffolds as four separate starting conditions. State everything supplied at each start and what must still be predicted. A measured embryonic expression field is an additional observation for a fertilization-start claim. An observed pioneer path is an additional input for a follower forecast.

Keep embryonic central brain evidence primary. Report protocerebral, deutocerebral and tritocerebral coverage, including ambiguous boundaries. Separate optic regions, subesophageal territory, ventral nerve cord, peripheral nerves and neuromuscular junctions. Distinguish late embryo, hatching, the exact early L1 reference age, later larvae, pupa and adult. Record stage, time origin, temperature, strain and uncertainty. Keep real time, pseudotime and inferred atlas age separate. Distinguish embryonic primary neurons from secondary cohorts, later remodelling and mature structures.

## Investigate four relationships independently

### A. Spatial patterning → neuroblast specification

Can observations made before selection identify which neuroectodermal cells become particular brain neuroblasts, where and when? Separate acquisition of neural competence, selection, delamination, identity, proliferation and survival.

- Seek prior spatial coordinates in moving tissue, neighbourhoods, proneural domains, expression combinations and signalling states. Search achaete–scute, lethal of scute, Notch/Delta, EGFR, BMP/Dpp, Wingless, Hedgehog, orthodenticle, empty spiracles, tailless, vnd, ind and msh. Verify relevance by region.
- Trace [neuroblast formation](https://pubmed.ncbi.nlm.nih.gov/12835378/), [segmental patterning](https://pubmed.ncbi.nlm.nih.gov/12835379/) and [identified markers](https://pubmed.ncbi.nlm.nih.gov/12835380/). Search “procephalic neuroectoderm”, “head neuroectoderm”, “proneural clusters”, “mitotic domains”, “delamination waves” and individual neuroblast aliases.
- Extract precursor denominators, alternative fates, identity confusion, missing or ectopic neuroblasts, timing distributions and spatial errors. Distinguish markers used to define identity from earlier independent predictors. Check whether expression adds predictive value beyond stage and position.
- Deliver a precursor-to-neuroblast table with observation times, marker panel, coordinate system, fate evidence, biological replication and experimentally observed exceptions.

### B. Neuroblast ancestry → brain compartment formation

Can a lineage's starting position, division history, temporal programme and local environment predict the location, shape and composition of a nascent compartment? Can several lineages converge on one compartment or one lineage populate several?

- Search “primary neuronal clusters”, “primary axon tract”, “neuropile”, “neuropil compartments”, “lineage-associated tracts”, “clonal unit”, “hemilineage”, “birth order”, “neuroblast clone”, “embryonic brain atlas”, “glial boundaries”, MARCM, twin-spot and lineage tracing. Follow Urbach, Technau, Hartenstein, Younossi-Hartenstein, Cardona, Lovick and cited groups. Start with [first-instar lineage-associated tracts](https://www.sciencedirect.com/science/article/pii/S0012160615300270).
- Trace neuroblast → progeny → soma cluster → entry location → arbor territory → independently defined compartment. Record migration, tissue displacement, cell death, quiescence, temporal factors and glial contributions. Distinguish cell-body position, axons passing through and terminal arbor occupancy.
- Find spatial masks, cell counts, clone variability, centroid distances, volumes, boundary onset, overlap and lineage contribution fractions. If diagrams are the only evidence, say what could be digitized and what cannot be inferred.
- Deliver a many-to-many lineage–compartment matrix with uncertainty, unassigned cells and source-specific names. Flag circular validation wherever a tract defined the compartment used to evaluate that same tract.

### C. Early neuronal identity and local cues → pioneer axons

Which identified neurons extend first, when and along what trajectory? What evidence establishes that later axons depend on them? Separate first labelled, first observed, first to traverse a route and experimentally necessary pioneer.

- Start with [pattern of pioneer tracts](https://pubmed.ncbi.nlm.nih.gov/9831043/) and [commissural and descending pathways](https://pubmed.ncbi.nlm.nih.gov/8582294/). Search “brain primordium”, “supraoesophageal commissure”, “supraesophageal commissure”, “circumoesophageal connective”, “primary axon scaffold”, “founder neuron”, “growth cone”, “guidepost glia”, “pioneer ablation” and individual bundle names.
- Seek paired lineage, birth time, polarity, receptor localization, substrate and cue geometry, first extension, turns, pauses, crossing and arrival. Extract path coordinates, speed, angle, timing resolution and uncertainty when measured. Check detection limits and incomplete marker coverage.
- Compare published evidence for pioneers directing followers, shared cues independently directing both, glial guidance, redundancy and compensation. Look for selective disruption, rescue, delayed pioneers, intact alternative paths and developmental delay controls.
- Deliver a pioneer register with neuron identity, ancestry, stage, ordered landmarks, following cohorts and separate temporal and causal verdicts.

### D. Pioneers and local interactions → major interregional tracts

Can observed local choices explain how follower axons join, leave, cross, split and stabilize into reproducible pathways? Which region pairs, trajectories and bundle properties were actually predicted?

- Search “brain commissure”, “longitudinal fascicle”, “descending tract”, “ascending projection”, “interneuromeric”, “fasciculation”, “defasciculation”, “choice point”, “midline crossing”, “tract switching”, “neuropil entry” and “axon sorting”. Trace Slit/Robo, Netrin/Frazzled, Commissureless, Semaphorin/Plexin, Dscam, Fasciclin II, Neuroglian, cadherins and Beat–Side families. Verify each candidate's stage, anatomical scope and measured role.
- Compare proximity, shortest feasible routes, common guidance fields, selective adhesion, pioneer following, axon–axon self-organization and tissue deformation. Seek cases where alternatives predict different routes. Check whether altered neuron number, survival, regional identity or global deformation explains apparent routing defects.
- Extract source and destination, crossing side, choice-point probabilities, tract membership, path length, bundle width, axon counts, onset, penetrance, rerouting and rescue. Separate a bundle reaching a territory from synaptic targeting and physiological function.
- Deliver a stage-indexed tract graph and route table. Identify which nodes, landmarks and edges were supplied, inferred, independently observed or still unknown. Include absent and ectopic routes with observation quality.

## Find usable datasets and test whether they connect

These are leads to verify. Search beyond them, including old supplements, image stacks, laboratory archives, annotations and newer releases.

| Resource | What to verify |
|---|---|
| [FlyBase](https://flybase.org/), [BDGP](https://insitu.fruitfly.org/), [Fly-FISH](https://fly-fish.ccbr.utoronto.ca/), [Flysta3D v2](https://db.cngb.org/stomics/flysta3d-v2/resource/), [GSE190149](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE190149) | Region coverage, true resolution, measured versus imputed expression, embryo IDs, cell labels, ages, spatial transforms and co-measured modalities |
| [Digital Embryo](https://digital-embryo.janelia.org/digitalembryo.html), [DynamicAtlas data](https://doi.org/10.25349/D9WW43), BioImage Archive, IDR, CELLxGENE, GEO, SRA, BioStudies, Dryad, Zenodo and Figshare | Whether movies or tracks cover the relevant head tissue and time interval, retain identities across divisions and include usable neuronal labels |
| [Virtual Fly Brain](https://www.virtualflybrain.org/), [larval single-cell atlas](https://elifesciences.org/articles/50354), published clone maps, embryonic brain reconstructions and lineage atlases | Anatomy identifiers, clone origins, masks, coordinate frames, primary tract annotations and mappings between historical and modern names |
| [L1EM](https://www.virtualflybrain.org/docs/data/em/l1em/), [Winding et al.](https://doi.org/10.1126/science.add9330), [Eichler et al.](https://doi.org/10.1038/nature23455), CATMAID and associated deposits | Specimen overlap, age, volume boundaries, skeletons, tract labels, unsampled tissue and access to underlying coordinates. Treat these as possible endpoints. |

For each dataset record accession, release, paper, stable landing and direct file links, access date, licence, size, format, example file and fields, units, specimen counts, real biological replicates, condition, stage, region, resolution, missingness, registration error and applicable questions. Distinguish metadata verified, files listed, sample inspected, restricted, missing and obsolete. Never equate the existence of a portal with usable data.

**Mandatory integration audit.** For each adjacent pair of questions and for any direct shortcut, show the actual output field, required downstream field, matching key, units, stage offset, spatial transform and uncertainty. Work through at least one named example using real record IDs where available. Report matched/eligible counts, one-to-many matches, ambiguous cases and unmatched records. If a join fails, show the first missing field. Grade links as same cell tracked, same clone, same specimen, matched independent specimens, atlas correspondence, or analogy. Do not turn cross-sectional atlases into a longitudinal animal. Check whether a downstream label was used to assign its proposed predictor. Identify what remains usable without that label.

## Find computational models and inspect GitHub

Search independently for published models with and without code, and implementations without papers. Cover quantitative fate maps, gene regulatory dynamics, stochastic lateral inhibition, lineage trees, temporal fate models, tissue mechanics, cell sorting, agent-based growth cones, chemotaxis, axon bundling, graph growth, inverse modelling and uncertainty estimation. Include simple statistical forecasts. Prefer models that actually generate the missing variable.

Inspect these starting repositories and trace their papers, input files, forks, cited tools and successor projects.

- [Shen regulatory RNN](https://github.com/sjx93/rnn_for_gene_network_2020), [fly-atac](https://github.com/shendurelab/fly-atac), [Flysta3D](https://github.com/Flysta3D/multi_omics_atlas) and [DynamicAtlas](https://github.com/npmitchell/dynamicAtlas).
- [NeuroDevSim](https://github.com/CNS-OIST/NeuroDevSim), [Encoding Neuronal Shape](https://github.com/MarcEricP/EncodingNeuronalShape), [nsp_extension](https://github.com/AltschulerWu-Lab/nsp_extension), [Yoo 2023](https://github.com/kurmangaliyev-lab/Yoo_2023) and [SBI for Connectomics](https://github.com/mackelab/sbi-for-connectomics).
- [CATMAID](https://github.com/catmaid/CATMAID), [navis](https://github.com/navis-org/navis), [pymaid](https://github.com/navis-org/pymaid), [connectome_analysis](https://github.com/mwinding/connectome_analysis) and [larval connectome](https://github.com/brain-networks/larval-drosophila-connectome).
- Trace [Ftz autoregulation](https://doi.org/10.1101/2022.10.31.514335), [Multicell-Fold](https://arxiv.org/abs/2407.07055), [neuroectoderm mechanics](https://arxiv.org/abs/2405.18382) and [scNODE](https://doi.org/10.1093/bioinformatics/btae393) to current publications, data and code. Determine how far each applies.

Search GitHub repositories **and code**, GitLab, Software Heritage, Zenodo and laboratory pages using exact titles, DOIs, accessions, author handles, marker combinations, lineage aliases and tract names. Try queries such as `"Drosophila" "neuroblast" lineage in:readme`, `"primary axon tract" Drosophila`, `"pioneer" "fasciculation"` and exact filenames found in supplements. Follow historical MATLAB, R, Fiji, C++ and Python implementations. Search outside Drosophila only for explicit transfer gaps.

For each serious candidate record repository URL, commit, release, licence, dependencies, example inputs, actual entry point and source file/function links, outputs, tests, data availability and missing components. Identify the equation or decision rule, fitted versus fixed inputs, spatial and temporal units, supervised labels, validation split, reported errors and evidence of reuse. Classify as direct embryonic brain model, other fly system, transferable method, or measurement/analysis utility. Separate source inspection from successful execution. Flag hard-coded paths, target coordinates, future landmarks, mature graph constraints and final masks. Do not count an atlas viewer or skeleton reader as a developmental simulator.

## Assess prediction, causality and identifiability separately

Revisit [whole-embryo segmentation](https://pmc.ncbi.nlm.nih.gov/articles/PMC3136765/). Verify the reported 21 fits and mutant outcomes against original criteria. Use it to motivate searching for competing explanations. Check [motor neurons](https://pubmed.ncbi.nlm.nih.gov/35225419/), [Even-skipped](https://pubmed.ncbi.nlm.nih.gov/24560702/), [Beat–Side](https://doi.org/10.1371/journal.pbio.3003955), [Langen](https://pubmed.ncbi.nlm.nih.gov/26119341/) and [Agi](https://pubmed.ncbi.nlm.nih.gov/38452066/) for transferable principles. Verify stage and region before assigning direct relevance.

For each relationship give three independent judgments.

1. **Measurements** — Are earlier inputs and later outputs measured together, indirectly aligned, or only qualitatively described?
2. **Prediction** — Was the result fitted retrospectively, forecast in held-out normal specimens, or forecast under a genuinely unseen perturbation? Report independent units, baselines, uncertainty and whether any tuning followed outcome access.
3. **Mechanism** — What supports necessity, sufficiency, rescue or compensation? Which alternatives remain observationally equivalent? Does the existing evidence discriminate them? A published manipulation can support causation without having been predicted.

Check identity leakage, repeated cells from one embryo, bilateral pseudoreplication, reused EM volumes, batch effects, registration to final anatomy and developmental delay. Separate individual forecasts from population averages. Compare reported performance against stage/position alone, lineage lookup, atlas average, nearest feasible path or common cue fields as appropriate. Seek fate accuracy and calibration, onset error, boundary overlap, centroid displacement, trajectory distance, crossing accuracy and tract precision/recall. Label unevaluated baselines and metrics as proposed. Never invent results or pool incompatible endpoints.

## Recursive search and stopping rule

1. **Round 0.** Inventory prior evidence and seeds. Build four separate queues. Include studies with negative findings, supplementary data and historical terminology. Record all access limits.
2. **Round 1.** Independently search PubMed, Europe PMC full text, OpenAlex, Semantic Scholar, Crossref, FlyBase, Virtual Fly Brain, preprints, dataset archives and code hosts. Use citation indexes and Google Scholar where accessible. Search from inception without initial year limits. Combine organism and anatomical synonyms with each question’s terms. Run separate searches without “model”, “machine learning”, “brain” or “embryo” when those filters obscure older work.
3. **Every expansion round.** For each newly eligible high-priority paper retrieve PubMed Similar Articles via ELink where indexed, backward references and forward citations. Paginate and log truncation. Use alternative indexes for missing routes. Follow authors, exact anatomical names, studies reusing data, corrections, critiques, code and deposits. Search from datasets and repositories back to papers. Track parent ID, relation, query, date, source, records returned, screened, excluded and retained. Check preprint–journal duplicates, retractions and shared cohorts.
4. **Challenge the shortlist.** Run at least two independent alternate terminology searches per question. Recheck every borderline exclusion and audit a reproducible sample of at least 10% of other exclusions per question, or all if fewer than 30. Record the selection method. Reopen affected branches when relevant omissions appear.
5. **Stop separately for A, B, C and D.** Require three consecutive completed expansion rounds each yielding fewer than three new eligible independent studies for that question and no new result, dataset or implementation changing its verdict, feasibility ranking or available linkage. Complete all priority trails and the exclusion audit first. Reset the count when a condition fails. A round must include fresh search or citation work across literature, data and code. Repeated empty queries, rate limits and failed calls do not count. Reopen a closed question if another branch reveals consequential evidence.
6. Save progress after every round. Report operational saturation only within the documented search coverage. If blocked by access, time or tool limits, mark the affected question access-limited or incomplete and provide exact remaining IDs, queries and next actions. Do not claim exhaustive absence.

## Deliverables

Provide a concise decision report and downloadable, machine-readable evidence files with a data dictionary. Use stable IDs across files.

- **Report.md** — Start with a four-row verdict table. Give the strongest quantitative finding, strongest counterexample, best usable dataset, best applicable model, missing variable and saturation status for each question. Cite primary figures, tables, supplements and source code directly. Distinguish measured values, digitized estimates, author interpretations and your inference.
- **Evidence.csv** — One row per claim with source ID, question, stage, region, specimen, predictor, outcome, times, units, sample size, effect, uncertainty, controls, validation, alternatives and precise citation. Include negative evidence.
- **Datasets.csv**, **Models.csv**, **Repositories.csv** — Include the audit fields specified above and cross-links to claims.
- **Neuroblasts.csv**, **LineageCompartments.csv**, **Pioneers.csv**, **Tracts.csv**, **Crosswalk.csv** — Supply the four biological tables and the worked integration audit. Distinguish unknown, unmeasured, absent and inaccessible values.
- **SearchLog.csv**, **Exclusions.csv**, **Saturation.csv**, **Frontier.csv** — Preserve executable queries, deduplication decisions, exclusion reasons, round-by-round yields by question and source class, unexpanded leads and reproducible stopping decisions.

Finish by ranking up to three concrete systems by early input availability, paired outcome coverage, independent specimens, perturbation evidence, leakage risk and access. State whether each supports a direct forecast, descriptive reconstruction, or only a mechanistic hypothesis. Give the strongest reason the top choice might fail.

**End with a direct answer.** What can CHARITH predict from fertilization, what becomes possible only after supplying a later observation, and which single missing measurement would most improve the ability to distinguish competing developmental rules?

