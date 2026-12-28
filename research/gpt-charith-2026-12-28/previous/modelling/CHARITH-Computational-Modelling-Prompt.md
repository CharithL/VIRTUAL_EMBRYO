# CHARITH | Computational models of developing nervous systems

## Assignment

Conduct a separate, reproducible computational modelling review. Find existing algorithms, equations, simulators, source code and validation datasets that could let CHARITH simulate human development continuously from the zygote to approximately day 56 after fertilization, then extend toward birth and early learning. Start with PubMed. Aim for at least **100 distinct eligible primary computational articles**. Keep separate counts of papers, model families, codebases, biological datasets and independent tests. Include negative results. This is a research assignment only. Do not run models, change repositories or design laboratory interventions.

**Central question** — Which published models can predict the next developmental state from the current state, and which can couple anatomical growth and neural activity so that each changes the other over time?

Ask what must be supplied initially, what emerges, and what is silently provided by the desired endpoint. Distinguish a reconstructed trajectory between known endpoints, a forecast without the destination, and a mechanistic simulation. A model can qualify for a single component. Do not require a complete embryo simulator for inclusion.

## 1. Search PubMed reproducibly

Record the date, exact submitted query, PubMed Search Details translation, warnings, filters, hit count, sort order, retrieved PMIDs and screened ranges for every search. Begin without language, date, species or free-text access restrictions. Repair unmapped terms visibly. Add MeSH terms and author vocabulary from hits. Search across journals.

Run the following block as PubMed Advanced Search history item #1 in a fresh history. Replace #1 with the actual history number if necessary. Run each subsequent line separately. Save the fully expanded queries for reuse outside that session.

```text
("Computer Simulation"[mh] OR "Models, Biological"[mh] OR simulat*[tiab] OR "computational model"[tiab] OR "computational models"[tiab] OR "mathematical model"[tiab] OR "agent-based"[tiab] OR "generative model"[tiab] OR "mechanistic model"[tiab] OR "in silico"[tiab])
```

```text
#1 AND (zygote[tiab] OR blastocyst[tiab] OR implantation[tiab] OR gastrulation[tiab] OR epiblast[tiab]) AND (lineage[tiab] OR division[tiab] OR morphogenesis[tiab])
#1 AND (neurulation[tiab] OR "neural tube"[tiab] OR neuroepithelium[tiab]) AND (closure[tiab] OR folding[tiab] OR mechanics[tiab] OR patterning[tiab])
#1 AND (embryo*[tiab] OR organoid*[tiab] OR gastruloid*[tiab]) AND ("gene regulatory network"[tiab] OR morphogen*[tiab] OR "cell fate"[tiab] OR "reaction diffusion"[tiab])
(development*[tiab] OR embryo*[tiab]) AND ("optimal transport"[tiab] OR "neural ODE"[tiab] OR "RNA velocity"[tiab] OR "state space model"[tiab]) AND (spatial[tiab] OR lineage[tiab] OR transcriptom*[tiab])
#1 AND (cortical[tiab] OR neocortex[tiab]) AND (lamination[tiab] OR subplate[tiab] OR "radial migration"[tiab] OR gyrification[tiab] OR "differential growth"[tiab])
#1 AND (axon*[tiab] OR dendrit*[tiab]) AND (fasciculation[tiab] OR pathfinding[tiab] OR "growth cone"[tiab] OR branching[tiab] OR "target selection"[tiab])
#1 AND (synaptogenesis[tiab] OR "structural plasticity"[tiab] OR pruning[tiab]) AND (Hebbian[tiab] OR homeosta*[tiab] OR "spontaneous activity"[tiab] OR "retinal waves"[tiab] OR STDP[tiab])
#1 AND (development*[tiab] OR embryonic[tiab]) AND (connectome[tiab] OR retinotop*[tiab] OR thalamocortical[tiab]) AND (growth[tiab] OR wiring[tiab] OR refinement[tiab])
#1 AND (tadpole*[tiab] OR zebrafish[tiab] OR fetal[tiab] OR neonatal[tiab] OR Drosophila[tiab]) AND (sensorimotor[tiab] OR locomotion[tiab] OR propriocept*[tiab] OR "closed loop"[tiab])
#1 AND (infant*[tiab] OR prenatal[tiab] OR developmental[tiab]) AND ("contingency learning"[tiab] OR "action outcome"[tiab] OR "sensory prediction"[tiab] OR "associative learning"[tiab] OR "sensitive period"[tiab])
#1 AND (neurodevelopment*[tiab] OR embryogenesis[tiab]) AND (multiscale[tiab] OR hybrid[tiab] OR "co-simulation"[tiab] OR "model coupling"[tiab])
#1 AND (neurodevelopment*[tiab] OR embryogenesis[tiab]) AND (benchmark*[tiab] OR identifiability[tiab] OR ablation[tiab] OR "out of sample"[tiab] OR "external validation"[tiab])
```

Search named methods separately, including SimuCell3D, MG#, NeuroDevSim, Cx3D, moscot, Ferrario, Berkhout, Yamada and relevant predecessors. Resolve ambiguous names using authors and DOI. For missing methods, search Europe PMC, arXiv, bioRxiv and scholarly citation indexes. Trace official repositories via paper links, GitHub, ModelDB and Zenodo. Log these routes separately. Keep non-PubMed discoveries in a companion list outside the 100-PMID target.

## 2. Verify and expand ten starting records

Open every PMID, confirm identity and model scope, and record corrections or retractions. These are discovery leads. Assess eligibility independently.

1. [38594592](https://pubmed.ncbi.nlm.nih.gov/38594592/) — SimuCell3D — cell polarity and tissue mechanics
2. [39843746](https://pubmed.ncbi.nlm.nih.gov/39843746/) — moscot — cell mapping across time and space
3. [41459648](https://pubmed.ncbi.nlm.nih.gov/41459648/) — Ferret and human folding — differential growth
4. [19949465](https://pubmed.ncbi.nlm.nih.gov/19949465/) — Cx3D — neuron and network development
5. [37547492](https://pubmed.ncbi.nlm.nih.gov/37547492/) — NeuroDevSim — parallel neural growth simulation
6. [38452066](https://pubmed.ncbi.nlm.nih.gov/38452066/) — Fly visual wiring — axon interactions and self-sorting
7. [25122119](https://pubmed.ncbi.nlm.nih.gov/25122119/) — Retinal afferents — molecular guidance and spontaneous activity
8. [15007830](https://pubmed.ncbi.nlm.nih.gov/15007830/) — Retinotopic mapping — branching and refinement
9. [29051550](https://pubmed.ncbi.nlm.nih.gov/29051550/) — Xenopus — axon bundling and swimming robustness
10. [34898604](https://pubmed.ncbi.nlm.nih.gov/34898604/) — Tadpole — sensory input, decisions and movement

## Step 3 — Follow PubMed Similar Articles recursively

1. **First round.** For each of the ten PMIDs separately, open its record and select **See all similar articles**. Save each ordered result list before deduplication. If the direct Expand link fails, start on the individual abstract page. Confirm the page corresponds to the intended PMID. Similar Articles uses textual similarity and is distinct from references and cited-by records. Clear or check filters explicitly.
2. **Programmatic option.** Use NCBI ELink with `dbfrom=pubmed`, `db=pubmed`, `linkname=pubmed_pubmed`, `cmd=neighbor_score` and one parent PMID per request. Retain the source PMID, linked PMID, returned score when available, rank and retrieval date. Exclude self-links. If a tool cannot retrieve Similar Articles, disclose the limitation and preserve the unexpanded queue. A keyword search alone cannot be reported as a completed link search.
3. **Screen once, preserve every route.** Keep a row for every parent–child link even when a child occurs on several lists. Merge records by PMID, then check DOI and title for duplicate publications. Give shared cohorts a common study ID. Do not treat follow-up reports from one cohort as independent replications.
4. **Individual review.** Screen unique records in batches of up to 100, interleaving the parent lists so one topic cannot dominate. Read each available abstract individually. Seek full text for a promising title without an abstract. Record a brief inclusion or exclusion reason per screened record. Distinguish title-only, abstract-read, full-text-read and supplement-read. Never infer reading completion from a search hit or exported metadata.
5. **Next rounds.** Put every newly relevant, previously unexpanded PMID into a queue, retaining parent PMID and generation. Include relevant leads found through the direct searches. Expand in groups of ten parents, oldest generation first, rotating among underrepresented topics. Never expand the same parent twice. Repeat the screening and queue process for the new discoveries. Complete all ten original expansions and at least one subsequent group of newly discovered parents where available, even if the first round already supplies 100 candidates.
6. **Find missing evidence.** After each round, inspect gaps by mechanism, age, species, outcome and contrary findings. Search PubMed using new MeSH terms, author keywords and terms such as deprivation, preserved function, compensation, null findings or failed replication. Use PubMed references and cited-by links as separate discovery paths. Add eligible new PMIDs to the same queue. Keep a separate list of relevant non-PubMed references.
7. **Stopping rule.** Aim for at least 100 unique eligible primary articles including qualifying seeds, after exclusions and deduplication. Complete the active screening batch and minimum expansion above. Preserve overflow and note which branches remain open. If the threshold has not been met, continue with new parents and gap searches. If the queue is empty and two documented rounds of gap searches yield no additional eligible studies, report the true shortfall. Do not weaken eligibility, fill quotas with background material or describe a numerical target as exhaustive coverage.
8. **Checkpoints.** After each batch, save counts for retrieved links, unique records, duplicates, abstracts read, full texts read, inclusions, exclusions, unread records and parents pending. Give the next parent PMIDs and resume automatically while access permits. If interrupted, resume from this log.

Method references: [PubMed Help](https://pubmed.ncbi.nlm.nih.gov/help/), [NCBI link types](https://www.ncbi.nlm.nih.gov/corehtml/query/static/entrezlinks.html), [ELink parameters](https://www.ncbi.nlm.nih.gov/books/NBK25499/).


Automated tools may order the queue. Never count a keyword match, classifier score or abstract fragment as an individual reading. Save a specific reason tied to the model for each decision. Recheck earlier biological review hits for computational content. Flag rediscoveries separately from new PMIDs. An unfinished queue means partial coverage.

## 4. Select original computational contributions

Count a primary paper when it introduces, adapts or evaluates a defined computational method with a developmental input, an identifiable operation, a relevant output and reported results. Include failed tests and models without public code. Classify each as a forward simulator, inference or interpolation method, predictive model, or measurement and validation tool. Count segmentation only in a separate methods appendix unless it also models development. Exclude reviews, purely descriptive atlases, generic adult classifiers, unsupported proposals and duplicate versions from the target. Use empirical papers as biological constraints. Link preprints, conference and journal versions, shared model descendants and reused datasets.

## 5. Extract a reusable specification

For every included paper record PMID, DOI, year, species, anatomical region, developmental interval, biological question, method class, model family, validation status and exact source section. For each promising implementation inspect full text, supplements and source if accessible. Provide the following.

- List state variables and units, initial geometry, lineage, molecular fields, boundary conditions, external inputs, time step, stochastic terms and outputs. Identify any final map, target wiring or future measurements supplied to the algorithm.
- Extract the governing equations or summarize the update algorithm in concise pseudocode. Cite equation, figure, table and source file or function. Separate fitted, measured, borrowed and assumed parameters. Mark unavailable details explicitly. Label any proposed extension as a CHARITH hypothesis.
- Explain how cells divide, differentiate, migrate and deform, how neurites grow and make contacts, and how circuits become active where covered. Distinguish physical proximity, anatomical contacts, silent synapses and functional transmission.
- Determine whether growth changes activity, activity changes growth, both occur in the same run, or an external step connects them. Identify how milliseconds of firing influence hours or days of growth. Record whether state persists across stages or is reset.
- Verify code URL, release or commit, license, dependencies, example input, data access, hardware and reported runtime. Separate accessible source, permission to reuse, reported execution and independently reproduced results. Do not claim reproduction during this review.
- Extract donor and sample counts, baseline, withheld data, error and uncertainty, negative results, sensitivity, parameter identifiability and transfer limits. Check whether the same donor, future scan, spatial template or fitted endpoint entered both training and evaluation.

## 6. Test relevance against CHARITH’s evidence

Prioritize human measurements for timing. Keep postconceptional age, gestational age, Carnegie stage, crown-rump length (CRL) and postnatal age separate. Justify animal comparisons by mechanism and milestone. Do not infer day-56 human learning from animal activity.

**Human geometry.** Use [Terashima et al., PMID 34142368](https://pubmed.ncbi.nlm.nih.gov/34142368/) and the six JOA-239-1039 EPS supplements if available. File s004 is Supplementary Table 1. It contains two specimens each at CS21, CS22 and CS23 and two later specimens at CRL 39 and 64 mm. The two uploaded s004 copies are identical. CS20 appears in the paper but has no quantitative row here. Preserve hemispheres under the same specimen ID. Keep combined presubplate–intermediate zone labels and distinguish maximum from median thickness. Check s001–s003 and s005–s006 against their captions for regional, spatial and bilateral checks. Never treat derived figures as independent samples.

Ask whether a model fitted only to earlier specimens could predict CS23 cortical plate area, thickness, volume and distribution. Compare with simple linear growth and CRL scaling, including square-root area and cube-root volume regressed on CRL. Report a supplied future CRL as conditional prediction. Preserve later specimens for a separate extrapolation check. With two CS23 specimens this is an exploratory test. No claim of population validation.

**Function and wiring.** Compare candidate models with [human synapse localization, PMID 39102068](https://pubmed.ncbi.nlm.nih.gov/39102068/) and [Matsumoto et al., mouse retinal waves](https://doi.org/10.1126/science.adh7814). Ask whether local correlation predicts branch addition, retention or removal beyond distance and firing rate. Separate evoked transmission from spontaneous release. Look for cases where wiring develops despite disrupted activity.

**Movement and learning.** Seek published comparisons of bundled versus independent axons at matched synapse counts, growth with and without activity feedback, and contingent versus time-shuffled sensory input. Separate spontaneous movement, reflexes, association, retention, transfer and agency. Ask whether birth time, distance or simple interpolation performs as well as the proposed mechanism. Record absent comparisons as proposed tests.

## 7. Deliverables

1. Give a short verdict on the strongest end-to-end model and the smallest plausible combination of components. Identify missing transitions and unsupported human translations.
2. Provide the complete search log, parent–child edges, screening register, duplicate and dataset map, inaccessible records, generation yields and resumable pending queue.
3. Deliver a paper-level table in batches of ten with direct links. List empirical benchmarks separately.
4. Rank up to 15 reusable models by developmental relevance, actual predictive evidence, access and compatibility. Grade these dimensions separately. Include the best rival, main failure mode and reason for each rank.
5. Give implementation cards for the strongest five where evidence permits. Specify equations, parameter sources, files, inputs, outputs, coupling schedule and what would falsify the proposed use.
6. Draw a component diagram from zygote through neurulation, day 56, fetal circuits and early learning. Mark every connection as demonstrated in one model, supported separately, proposed or missing. Specify what information would pass between components.
7. Recommend one next benchmark, with the smallest real dataset, simple baseline, held-out unit, primary metric and explicit failure criterion. End with three unresolved questions. State whether the evidence supports continuous prediction or only separate stage-specific simulations.
