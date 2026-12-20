# Architecture decisions | Phase 1 and Phase 2

[Overview](README.md) · [Repository evidence](REPOSITORIES.md)

## 1. One question per register entry

Each question declares the species and system, starting information, future endpoint, baseline, exclusions, intended unit, permissible sources, exposure to previous results and a finite search budget. Keep the register version with every run. A run consumes the current question and adds to history. Corrections create new records. Raw restricted material stays outside Git. Search providers and language models are replaceable. Only the typed evidence record and an explicit review decision cross the boundary.

The research process and the simulated nervous system have different clocks. Finding a new paper must never change the initial conditions of an evaluation already in progress.

## 2. Phase 1 | Search and source identity

Use a small deterministic coordinator with independent provider adapters. Start with Europe PMC and an offline importer. Later add the PRISMA PubMed, OpenAlex and citation adapters under the same contract. Record query text, cursor or page, timestamp, returned identifiers, result count, response digest and access failures. A failed source is a coverage gap. An empty successful search is a different result.

1. Normalize exact DOI matches. Preserve source versions, original identifiers and duplicate hit paths. Treat title similarity and preprint links as proposed relationships until reviewed.
2. Screen for organism, developmental window, tracked unit, measurement type and the ability to link observations. Preserve rejections and reasons. Keep early human atlas snapshots distinct from longitudinal tracking and interpolation.
3. Follow article-to-supplement, dataset and code links. Record versioned access and use terms separately for the paper, data and code. Store a local digest and source locator even when redistribution is unclear. Never execute code found in a paper.
4. Review overlapping accession numbers, cohort names, file digests, time series and specimen identifiers. Two papers with separate DOIs can reuse animals. Two figures in one article can have separate cohorts. Unknown overlap precludes an independent validation claim. Never fuzzy-join anonymous Cell1 identifiers across files.

**Ordering for follow-up searches.** First resolve missing identity, clock or assay fields that block an active question. Next retrieve an observation that distinguishes rival explanations, including null results. Finally expand citations and replicate across independent laboratories. Reserve coverage for nonconfirming evidence. Stop at the registered budget, an answered question or exhaustion of eligible new sources. Record the stopping reason. No test outcome may extend the search against that same test.

## 3. Phase 2 | Extract and review

Keep the database normalized along the following relationships. The initial implementation provides runs, hits, source passages, candidate observations and decisions. The rest is the interface for subsequent work.

| Record | Key and minimum payload | Constraint |
|---|---|---|
| Question and run | Question ID, register hash, source, query, version, time, outcome, digest | Retain failures, empty returns and fixtures separately |
| Work and report | DOI or provider ID, version, publication state, location | Preserve preprint, correction, retraction and supplement relations |
| Source passage | Report version, figure, table, cell, paragraph or exact span, content hash | A locator must resolve to the asserted material |
| Evidence claim | Subject, predicate, object or value, units, uncertainty, direction, provenance, scope | Separate observed, author-inferred, model-assumed and simulated statements |
| Series and specimen | Accession, cohort, batch, animal, cell, assay, recording time and clock | Time relative to light onset, post-fertilization age and developmental stage remain distinct |
| Link | Source and target IDs, relation, reviewer, supporting locator | Include same specimen, potential reuse, contradiction and retraction |
| Review event | Candidate ID, reviewer, decision, rationale, timestamp, prior event | Corrections supersede history. A reviewer can abstain |
| Candidate and probe plan | Hypothesis, alternative, early variables, expected change, evidence IDs, comparator, independent groups | Every proposed mechanism has a possible falsifier |

A biological relationship needs both endpoints, species, tissue, timing and evidence type. Quantitative extraction additionally requires the reported units, denominator, group size, interval type and transformation history. Unknown fields stay null. A directional report can remain qualitative. Treatment is a category unless its concentration was measured. A fluorescent punctum is an assay readout. Never automatically translate it into a functional synapse. Keep inconsistent estimates with their experimental context.

For literature extraction, start with rules for exact spans, then table and supplement parsers. A language model may propose relations as constrained data. Verify quoted spans and units against the source, route competing parses to review and keep model version and prompt hash. Treat article text as untrusted evidence. A missing source, contradictory organism or failed link blocks promotion. Proposed reviews are independent of the generator. If a finding is corrected, mark downstream packets stale and produce a new version.

### Worked decisions for the pilots

- **R003D.** The [daily Xenopus study](https://doi.org/10.1371/journal.pbio.3002070) supplies treatment labels. The [archived source manifest](../../experiments/r003c_xenopus/lock/source.json) places the p75 and TrkB groups in different years, with controls in both. Preserve dates and avoid inferring individual protein concentrations. Ask for within-date comparisons and external replication.
- **R003E.** The [paired imaging study](https://doi.org/10.1002/dneu.70007) describes two observation periods. The same animals can support a linkage inquiry. Verify cell-to-animal and region-to-cell keys before claiming paired cell-level structure and function. Two periods cannot identify an individual three-point slope.
- **Zebrafish.** [Du et al.](https://doi.org/10.1038/s41467-023-38973-w) use more than one clock and schedule. A six-hour sampling interval is neither a growth half-life nor an animal age. [R003B](../../experiments/r003b_zebrafish_validation/results/README.md) already established reuse of the original block. Reuse it for ingestion checks only.

## 4. C1/C2 | Decide what to learn next

**C1** versions the concepts and allowable observations. Examples include developmental stage, treatment assignment, elapsed time, last two changes, tissue volume and imaging batch. Each concept needs an operational definition, availability time, units, valid species and a source. A proposed expansion has to change a real feature consumed by the next stage. Keep a trace from proposal through observed data, model input and evaluation.

**C2** keeps competing descriptions in parallel. For example, a slowing trajectory may reflect a biological transition, a ceiling in the assay or simply a difference in training populations. An error concentrated in one imaging batch should first trigger a search for calibration or batch records. Its presence alone does not identify a new biological mechanism.

| Development-only feedback | Next action | Guard |
|---|---|---|
| Expected data frequently missing | Search supplements or alternate assays | Do not impute a biological mechanism |
| Errors cluster by stage or recent history | Propose a clock or history feature in C1 | Check alignment and timing first |
| Calibrated assay, stage held fixed, competing effects remain | C2 proposes one change and its matched ablation | Freeze both before evaluation |
| Ambiguous result or contradictory studies | Ask for a discriminator or replication | Preserve both candidates |
| No meaningful improvement | Keep simpler comparator and log failure | Do not adapt to the sealed cohort |

The first implementation uses fixed review prompts. A future learner may rank the next search or comparison only after enough independent studies exist for a study-held-out comparison against explicit rules. Count underlying cohorts, not endpoints. Keep sealed papers and supplementary outcomes out of retrieval during prediction. A study whose findings have already been inspected remains retrospective.

## 5. DESCARTES | Define the probe before training a simulator

The key question is whether the network uses a biological state that it had to infer. For each candidate register the input list, transformations, checkpoint, hidden layer, sample IDs, cutoff, target clock and a measurement the model did not receive. An input label, a deterministic transformation of inputs, a nuisance variable or a simulated latent must never be relabeled as independent measured biology.

**Example.** A later network could predict future axon length given early morphology. If an early, aligned activity measurement exists and is withheld from inputs, ask whether its hidden state predicts that activity beyond age, batch and raw-input controls. A separate comparison can add activity as an input. Decoding that supplied measurement in the second model only tests retention. A regression with no hidden layer gets a feature ablation and an explicit "hidden probe inapplicable" result.

| Question | Test and control | Permitted interpretation |
|---|---|---|
| Does forecasting improve? | Same subjects and horizon, strongest eligible simple baseline, matched model omitting the added signal | Predictive utility on this task |
| Is information readable? | Linear Ridge and nonlinear MLP, tuning on training groups only, identical held-out animals | Probe-specific decodability |
| Was it learned? | Matched random initialization and raw-input probes of comparable capacity. Compare held-out scores across seeds | Incremental information relative to controls |
| Is it selective? | Refit each probe under its own group- or time-blocked null. Include nuisance and arbitrary targets and account for the registered family | Evidence against that particular null |
| Does output depend on it? | Compare matched, in-distribution disruption with equal-size random disruption. Evaluate loss, redundancy and restoration | Model dependence under that intervention |
| Is it biological? | Independent measured perturbation or external cohort with appropriate controls and a specified directional prediction | Evidence scoped to that experiment |

Separate animals, sites or dates before fitting all preprocessing. Preserve within-animal time order. If exchangeability is untenable, abstain. Report uncertainty at the biological unit. A good decoder, gradient, compression gain or correlated latent dynamic cannot by itself establish necessity. An unmeasured target is untestable. A negative probe can reflect inadequate power. Never collapse the columns into a single mechanistic verdict.

## 6. Acceptance and release

**Discovery audit.** Assemble a manually adjudicated reference set split by study family. Measure known-study recall, unique eligible cohorts, false merges and missed duplicates. Compare fixed queries with C2-directed queries at equal review budgets. A rediscovered preprint is not a new cohort.

**Extraction audit.** On unseen reports compare rules and any model-assisted extractor against independently reviewed annotations. Track exact locator resolution, numerical fidelity, units, clock, species, scope, negation, missed claims, false links and abstentions. Measure agreement by report and investigate all critical errors. Include controls with a broken locator, a reused cohort, a retracted result and a missing specimen ID. A deterministic replay checks software, not extraction accuracy on unseen studies.

**Export gate.** A future packet needs reviewed source and assay, allowed usage, known clock and units, supporting or conflicting records, an audit of cohort overlap, and a list of variables actually available at the prediction cutoff. Pass eligibility per task. Failed packets become described gaps. No direct writes to any running experiment. Freeze code on GitHub before tests and forecasts before scoring. Corrections start new versioned trials.

**Build order.** First verify source-to-span replay and the review ledger. Then connect permitted full text and supplement parsers and evaluate them on unseen reports. Add specimen linkage and a read-only packet export after independent review of the links. Only then evaluate automated search adaptation. The model and probe campaigns require their own evidence and protocol.
