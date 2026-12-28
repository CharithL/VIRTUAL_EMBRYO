# CHARITH | Has anyone already implemented this developmental architecture?

## Assignment

Act as an independent research team covering developmental neuroscience, computational biology, scientific software and model validation. Search published and unpublished research, GitHub repositories and model archives through the date you conduct the review. Report that date and the resources you could actually access.

**Find the strongest existing implementation that could make developing our own system unnecessary.** Look for functionally equivalent designs under other names. Give equal attention to work that contradicts our assumptions. This is a research and source-code audit. Do not build a simulator, change repositories, run model training, launch experiments or publish predictions.

## The questions to answer

1. Has anyone implemented an uninterrupted simulation in which regulatory or molecular state affects neural growth, growing connections affect electrical activity, and activity or sensory experience changes subsequent wiring?
2. Has anyone gone further by coupling the developing network to a moving body, returning the resulting sensory input and measuring a lasting change in connectivity or later learning?
3. Which system comes closest to CHARITH’s specific six biological interfaces and software safeguards below? Which distinct components have already been integrated in one run?
4. Has anyone actually coupled GRNvelo, stVCR and veloAgent, any pair of them, or equivalent methods for regulation, tissue motion and local interaction? What information did they exchange?
5. Which public implementations can be reused under their licenses? For restricted systems, what is independently documented, externally testable or only claimed?

Answer each question separately. An animal model can be a strong architectural precedent even if its parameters cannot be transferred to humans.

## What CHARITH is trying to explain

CHARITH asks how inherited developmental mechanisms, spontaneous neural activity and prenatal sensory experience shape the organization present at birth and its capacity for later learning. Human development to day 56 after fertilization is an intermediate anatomical milestone. Do not require a day-56 embryo to display infant learning.

Use developing zebrafish spinal motor neurons, especially the caudal primary motor neuron and its muscle targets, as a concrete comparison. Search across species and brain regions. Include invertebrates, vertebrates, organoids, developmental robotics and abstract models. Record the starting state explicitly. Distinguish starting from a fertilized egg, progenitors, specified neurons, extended axons or a supplied connectome.

Use [CHARITH’s VIRTUAL_EMBRYO repository](https://github.com/CharithL/VIRTUAL_EMBRYO) as a read-only internal comparator. Keep our own work separate from independent precedents. If available, read the CHARITH architecture PDF, research handoff, model decisions, six-interface sweep, evidence grades report and screening criteria. This prompt is sufficient if those files are unavailable.

## The six interfaces

Use this numbering even if earlier reviews used different labels. Score partial links separately.

| ID | Biological input | Required later output | Common source of overstatement |
|---|---|---|---|
| 1 | Local RNA abundance, transport and translation state | Protein abundance in the specified neurite or growth cone | Whole-cell expression, enrichment ratios or translation events alone |
| 2 | Receptor state, cue concentration, gradient and geometry | Growth-cone turning, speed, pausing or stopping | Reconstructed path or destination supplied in advance |
| 3 | Synaptic maturity, release or relative activity | Later extension, branch addition, stabilization or withdrawal | Simultaneous colocalization or a common mutant effect |
| 4 | Ion-channel expression, density or subtype | Conductance, firing and transmitter release | Starting from a prescribed conductance or directly supplied spike train |
| 5 | Motor-neuron or muscle electrical activity | Contraction, force, body motion and sensory return | Supplying recorded motion to a mechanical simulation |
| 6 | Repeated sensorimotor experience with measured dose and timing | Durable structural change or later learning after a delay | Immediate adaptation, acuity or performance without retention |

For each interface, record the actual unit of observation, compartment, age, species, units, time horizon, model inputs and outputs, and whether measurements were paired in the same cell, animal, group or different cohorts. Preserve distinctions between current, shortening, force, motion, retained behavior and structure.

## Search for the architecture at three levels

- **Biological mechanism.** Search both serial and recurrent systems. Include simpler integrated models where activity changes topology, even if they lack gene expression, and models that represent feedback without an explicit network graph.
- **Implementation.** Look for shared state or explicit messages, persistent cell and branch identities, multirate scheduling, updates in both directions, and preservation of developmental history across stage transitions. Record every place an atlas, target map, fitted parameter, recorded stimulus, pretrained network or new initialization enters.
- **Scientific safeguards.** Separately search for variable-level evidence provenance, restrictions on propagating unsupported magnitudes, uncertainty propagation, separate functional and structural time scales, regulated local translation, flexible experience-dose curves, and frozen prediction registries. Treat these as proposed design choices. A prior biological implementation can qualify without any of these safeguards.

For the revised CHARITH proposal, check whether the system tracks each variable’s source and evidence grade through composition. Look for rules that restrict a chain containing a group-level effect to a direction or bounded range, or mark outputs unsupported when a required input is unmeasured. Record whether local translation is separately regulated, whether activity and anatomy update on different clocks, whether more experience can impair learning and whether predictions are frozen before comparison. Score these features individually. A chain of fitted components needs its own validation.

Do not assume a universal RNA-to-protein multiplier works. Conversely, a near-zero cross-gene enrichment correlation does not establish that every molecular handoff is impossible. Ask what alternatives were tested. A simulator may implement a biologically incorrect mechanism, and a useful biological study may supply no software.

## Starting articles

Follow the references, citing papers, similar articles, supplements, data statements and code links of the strongest leads. These are starting points and comparators. Verify their scope from the original sources.

| Search branch | Papers to start with | Question to resolve |
|---|---|---|
| Self-constructing neural circuits | [Bauer et al.](https://pubmed.ncbi.nlm.nih.gov/25474693/), [Cx3D](https://pubmed.ncbi.nlm.nih.gov/19949465/), [NeuroDevSim](https://pubmed.ncbi.nlm.nih.gov/37547492/) | What is prescribed at initialization, and what emerges through growth? |
| Activity and structural feedback | [Godfrey](https://pubmed.ncbi.nlm.nih.gov/25122119/), [Gallinaro et al.](https://pubmed.ncbi.nlm.nih.gov/29491474/), [Matsumoto et al.](https://pubmed.ncbi.nlm.nih.gov/39146415/), [Chalmers et al.](https://pubmed.ncbi.nlm.nih.gov/26998842/) | Does activity change subsequent branches in the same run? What observation tests that rule? |
| Growth to swimming | [Davis et al.](https://pubmed.ncbi.nlm.nih.gov/29051550/), [Ferrario et al.](https://pubmed.ncbi.nlm.nih.gov/34898604/), [Roussel et al.](https://pubmed.ncbi.nlm.nih.gov/34473059/) | Does swimming feed back into growth or only follow circuit construction? |
| Embodiment and learning | [Yamada et al.](https://pubmed.ncbi.nlm.nih.gov/27302194/), [NeuroMechFly v2](https://pubmed.ncbi.nlm.nih.gov/39533006/), [Shiu et al.](https://pubmed.ncbi.nlm.nih.gov/39358519/) | Which structures are imported, what changes through experience and what persists? |
| Molecular and spatial dynamics | [GRNvelo](https://pubmed.ncbi.nlm.nih.gov/42249125/), [stVCR](https://pubmed.ncbi.nlm.nih.gov/41820580/), [veloAgent](https://pubmed.ncbi.nlm.nih.gov/42092184/), [CardamomOT](https://pubmed.ncbi.nlm.nih.gov/42837408/) | Do learned states transfer between tools without future observations or double-counting growth? |
| Physical embryogenesis | [Cang et al.](https://pubmed.ncbi.nlm.nih.gov/33684098/), [MG#](https://pubmed.ncbi.nlm.nih.gov/34320001/), [Berkhout et al.](https://pubmed.ncbi.nlm.nih.gov/40034255/) | Do identity, geometry, molecular state and time persist across developmental stages? |
| Local protein and guidance | [Fonkeu](https://pubmed.ncbi.nlm.nih.gov/31350097/), [Poulopoulos](https://pubmed.ncbi.nlm.nih.gov/30626971/), [Fallini](https://pubmed.ncbi.nlm.nih.gov/27030765/), [Mortimer](https://pubmed.ncbi.nlm.nih.gov/19541606/), [Yuan](https://pubmed.ncbi.nlm.nih.gov/23339614/) | Which measured molecular quantities constrain a subsequent local response? |
| Zebrafish synapses and movement | [Chondrolectin](https://pubmed.ncbi.nlm.nih.gov/31665626/), [Wen 2016](https://pubmed.ncbi.nlm.nih.gov/26715759/), [Wen 2020](https://pubmed.ncbi.nlm.nih.gov/33020266/), [Wang and Brehm](https://pubmed.ncbi.nlm.nih.gov/28111148/), [spinal feedback](https://pubmed.ncbi.nlm.nih.gov/26946992/) | Can the measured output of one study actually supply the input of another? |
| Durable outcomes | [Antonini and Stryker](https://pubmed.ncbi.nlm.nih.gov/8723703/), [Roberts et al.](https://pubmed.ncbi.nlm.nih.gov/20164928/), [Hamaide et al.](https://pubmed.ncbi.nlm.nih.gov/32196456/) | Are experience, initial wiring and later learning measured in the necessary temporal order? |
| General integration methods | [Vivarium](https://pubmed.ncbi.nlm.nih.gov/35134830/), [BioDynaMo](https://pubmed.ncbi.nlm.nih.gov/34529036/), [Karr et al.](https://pubmed.ncbi.nlm.nih.gov/22817898/), [connectomics inference](https://pubmed.ncbi.nlm.nih.gov/37738260/) | What can be transferred from other fields about shared state, scheduling and identifiability? |

## GitHub starting repositories

Inspect the actual source, examples, configurations, release history and tests. Verify paper-to-code matches. A later port, generic engine, fork or companion repository may implement only part of a cited paper.

| Area | Starting repositories |
|---|---|
| Molecular and spatial | [SunXQlab/GRNvelo](https://github.com/SunXQlab/GRNvelo), [QiangweiPeng/stVCR](https://github.com/QiangweiPeng/stVCR), [mcgilldinglab/veloAgent](https://github.com/mcgilldinglab/veloAgent) |
| Physical growth | [yangyaw1/embryo-rule-based](https://github.com/yangyaw1/embryo-rule-based), [BioDynaMo/biodynamo](https://github.com/BioDynaMo/biodynamo), [MathCancer/PhysiCell](https://github.com/MathCancer/PhysiCell) |
| Neural growth and activity | [CNS-OIST/NeuroDevSim](https://github.com/CNS-OIST/NeuroDevSim), [SENeC-Initiative/DeNSE](https://github.com/SENeC-Initiative/DeNSE), [morphonets/cx3d](https://github.com/morphonets/cx3d), [nest/nest-simulator](https://github.com/nest/nest-simulator) |
| Spinal models | [Bui-lab/Code](https://github.com/Bui-lab/Code), [Ferrario CNS archive](https://github.com/ModelDBRepository/267146). Locate and verify the separate body implementation and its coupling code. |
| Embodied simulation | [openworm/c302](https://github.com/openworm/c302), [openworm/sibernetic](https://github.com/openworm/sibernetic), [openworm/CE_locomotion](https://github.com/openworm/CE_locomotion), [NeLy-EPFL/flygym](https://github.com/NeLy-EPFL/flygym) |
| Multiscale integration | [vivarium-core](https://github.com/vivarium-collective/vivarium-core), [process-bigraph](https://github.com/vivarium-collective/process-bigraph), [CovertLab/vEcoli](https://github.com/CovertLab/vEcoli) |

Search beyond the supplied names. Check ModelDB, Open Source Brain, NeuroML, BioModels, Zenodo, OSF, Software Heritage, GitLab, institutional download pages, supplementary archives and author organizations. Search GitHub repository names, descriptions, README files, source code, dependency manifests, forks and archived releases independently. Search engine names in pairs, such as a growth simulator with NEURON, Brian2 or NEST. Follow code back to its papers and check whether the most complete example lives outside the main repository.

## Reproducible search strategy

Search PubMed, Europe PMC, OpenAlex, Semantic Scholar, Google Scholar where available, arXiv, bioRxiv, conference proceedings, dissertations and relevant robotics and artificial-life literature. Record exact queries, dates, filters, retrieved counts and access limitations. Begin without species, year or human-only restrictions. Adapt these expressions to each database and run them as separate searches.

```text
("neural development" OR neurogenesis OR "neural morphogenesis") AND ("computational model" OR simulator) AND ("neural activity" OR electrophysiology)
("axon growth" OR neurite OR arborization) AND (spiking OR "activity-dependent") AND (feedback OR remodeling OR stabilization)
("gene regulatory network" OR morphogen OR "local translation") AND ("neurite outgrowth" OR "neuron growth" OR synaptogenesis) AND (simulation OR "agent-based")
("structural plasticity" OR synaptogenesis) AND (embodied OR sensorimotor OR "closed loop" OR reafference)
("developmental robotics" OR neuroevolution OR "artificial embryogeny" OR "generative encoding") AND (wiring OR plasticity OR growth) AND (body OR environment)
("virtual embryo" OR "virtual organism" OR "whole organism" OR "digital twin") AND (multiscale OR "co-simulation" OR coupling)
("multirate simulation" OR "model composition" OR "model coupling") AND (biology OR neural) AND (uncertainty OR provenance OR validation)
("GRNvelo" AND "stVCR") OR ("GRNvelo" AND "veloAgent") OR ("stVCR" AND "veloAgent")
```

Run GitHub searches independently. Start with repositories and then use code search for evidence of integration. Check dependency imports, time-step functions and example scripts behind hits. Try related spellings, dependency names and archived versions.

```text
"axon growth" "neural activity" in:readme
"synaptogenesis" "simulation" in:readme
"developmental robotics" "plasticity" in:readme
"neurite" "structural plasticity" in:readme
"GRNvelo" "stVCR" in:readme
"veloAgent" "GRNvelo" in:readme
"stVCR" "veloAgent" in:readme
```

Also search for alternatives described as developmental connectomics, synaptotropic growth, generative wiring, gradient-guided growth, developmental Braitenberg vehicles, growth cones, activity-driven rewiring, embodied neurogenesis and sensorimotor contingency. Search for adverse findings, failed replications, corrections and retractions.

Expand by references, forward citations, related articles, authors, forks and dependent projects. Deduplicate papers by DOI or PMID and group related versions, shared datasets and code lineages. Record new qualifying integrated systems per branch and round. If two successive rounds across independent routes produce no new qualifying implementation, mark that branch provisionally exhausted and list remaining access gaps. An empty keyword queue alone cannot establish saturation. Do not repeat the old 6,571-abstract screen or the 185-candidate review wholesale.

## What counts as implemented?

For each candidate, grade each biological connection independently along three axes.

1. **Software evidence** — proposed only, reported simulation with inaccessible code, public source located, or integration traced in source. Record separately whether a reproducible example or an independently reproduced result exists. Do not claim execution from reading code.
2. **Coupling** — absent, output exported once to another stage, recurrent one-way updates, or reciprocal feedback changing later anatomy. Record whether the loop includes the body and environment. A shared framework or compatible file format alone establishes no exchange.
3. **Experimental evidence** — none, (a) measured association, (b) intervention or group effect, (c) numerical response function or kinetic fit, (d) documented prediction made before testing against outcomes withheld in advance. Record retrospective holdouts, temporal order, later publication, independent testing and prospective registration separately. Publication date alone cannot prove data were unseen. Grade the exact endpoint, not the entire paper.

For the five closest systems, or all if fewer qualify, trace one concrete path through the source. Record the repository URL, commit or release, license, path, function, permanent line link, state variable, units, update interval and where that value is read next. Show the return path as well. If source is unavailable, cite the exact Methods passage or equation and leave the software claim unverified.

For example, follow a branch identifier through contact formation, synaptic conductance, spikes, activity-dependent feedback and the next survival decision. Identify the first missing operation. Check whether the published example actually enables the relevant modules together. Flag manual restarts, fixed wiring, target leakage, prerecorded movement, shared data and any conversion whose scale was chosen without experimental support.

## Deliverables

1. **One-page verdict.** Answer the five questions first. Identify the strongest independent precedent, the longest verified biological sequence, the first unsupported transition, and any architecture that achieves the same objective by different means.
2. **Ranked table of integrated systems.** Use columns for system, paper, code, organism and stage, starting state, generated state, feedback, measured outputs, tests, omissions and relevance to CHARITH. Separate working biological applications from software frameworks and purely conceptual proposals.
3. **Six-interface matrix.** Give separate software, coupling and biological evidence assessments per connection. Make clear which interfaces coexist in a single implementation. Never construct an apparent complete system by combining unrelated papers.
4. **Repository audit.** Include commit-linked evidence and a compact diagram for each of the strongest systems. Explain whether it could be reused unchanged, adapted with defined work, used as a baseline, or only cited as a precedent.
5. **Original three-model assessment.** Check shared gene identifiers, coordinates, timestamps, lineage, units, population growth, neighborhood effects and reliance on future observations. Distinguish actual integrations from hypothetical compatibility.
6. **Search and exclusion records.** Save a deduplicated article CSV, repository CSV and search log after each round. Include the closest rejected systems and the evidence that ruled them out. Supply DOI, PMID, repository or archive URLs for all consequential conclusions.

End by answering **“What has already been implemented, what remains experimentally unsupported, and what could CHARITH reasonably claim as a contribution?”** Distinguish architectural novelty, software availability, biological validity and predictive performance. If no equivalent is verified, report the search boundaries and what evidence could change that conclusion. Do not declare a world-first result from an incomplete search.
