# CHARITH-ZF Review — Computational Growth of a Zebrafish Nervous System from Fertilization to 5 Days Post-Fertilization

**Status:** interim, resource-interrupted cumulative assessment. Not a completed systematic review.
**Compiled:** 2026-12-29 (America/Toronto)
**Author role:** independent multidisciplinary review (developmental neurobiology, computational neuroscience, developmental genetics, connectomics, biophysics, mathematical modelling, machine learning)
**Companion files:** 12 CSVs (papers, datasets, connectomes, models, GitHub, interfaces, timeline, validation, contradictions, search log, citation trails, saturation) + CHARITH-ZF-Recovery.md

> **Read this first.** This review answers the assignment's questions from evidence actually inspected. Roughly seven search rounds were completed before resource limits interrupted the investigation. Categories R01, R04, R06, R07, R12 and R14 remain thin (see CHARITH-ZF-Saturation.csv). Conclusions about the *absence* of a resource or model are therefore provisional: absence of evidence after a bounded search is not evidence of absence. Every verdict below is stated with the confidence the search depth supports, and no verdict is stated more strongly than its evidence.

---

## 1. The question, restated precisely

Can a biologically realistic zebrafish nervous system be grown computationally from fertilization to 120 hpf using experimentally established developmental mechanisms, existing computational models, and public datasets — with neural organization *emerging* from developmental processes rather than being hand-specified — and does current evidence support that objective?

Two sub-questions carry most of the difficulty and are treated separately throughout:

1. **The emergence question.** Can final connectivity be generated from local biological information rather than supplied, sampled from a known connectome, or optimised against ground truth?
2. **The composition question.** Do the outputs of each process model contain the biological information that the next process requires? A model per process is insufficient if the interfaces do not carry the necessary state.

---

## 2. Evidence grading

**Biological evidence (A–F)**

| Grade | Meaning |
|---|---|
| A | Direct zebrafish measurement, independently replicated |
| B | Direct zebrafish measurement, single study, methodologically sound |
| C | Inference assembled across multiple studies or preparations |
| D | Direct measurement in another species, transferred by assumption |
| E | Model assumption or parameter with no direct biological measurement |
| F | Tested and failed, or asserted without support |

**Computational maturity (M0–M5)**

| Grade | Meaning |
|---|---|
| M0 | No computational model located |
| M1 | Retrospective reconstruction of an observed structure |
| M2 | Descriptive fit to observed data, no out-of-sample test |
| M3 | Predictive within the fitted condition |
| M4 | Predictive on held-out data or unseen perturbation |
| M5 | Prospective forecast of an unobserved developmental state, subsequently confirmed |

The distinction between M1/M2 and M3–M5 is the distinction the assignment demands between reconstructing observations retrospectively and genuinely predicting subsequent developmental states. Almost all developmental models located sit at M1–M2.

---

## 3. Answer in one page

**Current evidence does not support growing a complete, biologically realistic zebrafish nervous system from fertilization to 120 hpf.** The obstacle is not compute and not goodwill — it is missing biological information at the interfaces between processes, and the absence of any 5 dpf ground truth against which such a simulation could be validated.

What the evidence *does* support:

- **The emergence hypothesis has a strong proof of principle, in the wrong organism.** A nine-parameter stochastic developmental model predicts held-out *C. elegans* connectivity at AUROC ≈ 0.78–0.81, retaining ≈0.77 with nine parameters, and reproduces motif structure [PNAS 2025](https://www.pnas.org/doi/full/10.1073/pnas.2504913122). This is the single most important result in the entire investigation: final connectome is predictable from simple developmental rules. It has not been demonstrated in any vertebrate.
- **Extraordinary structural resources now exist, but not at day 5.** Fish1 provides a whole-brain 7 dpf electron-microscopy dataset with 187,053 cell bodies and programmatic access [Fish1 release](https://fish1-release.storage.googleapis.com/index.html); Fish1.5 adds functional imaging in registered anatomy [Fish1.5](https://jboulanger91.github.io/fish1.5-release/); Fish-X reports 176,810 brain cells and 25,250,468 synapses at 6 dpf [bioRxiv](https://doi.org/10.1101/2025.06.12.659365). The only 5 dpf synapse-resolution reconstruction located covers 208 motion-sensitive neurons and 1,079 synapses — targeted, not dense [PMC9636024](https://pmc.ncbi.nlm.nih.gov/articles/PMC9636024/).
- **No integrated zebrafish developmental simulator exists.** Each platform covers one scale: NeuroDevSim grows emergent circuits from local rules but is not zebrafish-validated [PMC10400717](https://pmc.ncbi.nlm.nih.gov/articles/PMC10400717/); MecaGen simulates zebrafish epiboly but not neural development [Nat Commun](https://doi.org/10.1038/ncomms13929); simZFish closes the sensory-motor loop with a supplied architecture [PMC13077711](https://pmc.ncbi.nlm.nih.gov/articles/PMC13077711/); the individualized digital zebrafish brain fits one larva and generalises to withheld phototaxis but models no development [2026 preprint](https://doi.org/10.64898/2026.12.20.775679).
- **Exact reproduction is probably not required for equivalent function**, which is the assignment's final principle and is supported by the reduction of Kenyon cell number with preserved plasticity (see CHARITH-ZF-Contradictions.csv CX09). But no study demonstrates the required equivalence for a zebrafish learning circuit.

**The most defensible near-term target** is not fertilization-to-day-5. It is a *constrained, partial* reconstruction: seed a growth-rule simulator with measured anatomy at a mid-developmental timepoint, let local rules generate connectivity, and score the result against Fish1/Fish1.5 at 7 dpf and against the C. elegans AUROC bar. That is achievable with today's data. The full trajectory is not.

---

## 4. The fifteen verdict questions

Classification key: 🟢 supported by current evidence · 🟡 partially supported / conditionally achievable · 🟠 weak or heavily qualified · 🔴 not supported · ⚪ genuinely unknown, evidence insufficient or conflicting.

### V1. Does a complete synapse-resolution connectome of the 5 dpf zebrafish exist? 🔴
**No.** A complete imaging volume at 5 dpf exists (Svara et al., SBEM at 14×14×25 nm, 121,956 putative nuclei), but reconstruction was targeted to 208 motion neurons with 1,079 synapses [PMC9636024](https://pmc.ncbi.nlm.nih.gov/articles/PMC9636024/). Dense resources are 6 dpf (Fish-X, 25.25M synapses) and 7 dpf (Fish1). **Biological grade B; the negative is robust because this was the most thoroughly searched category (R08, 5 rounds).** Consequence: a 5 dpf simulation cannot be validated at connectome level. This single fact reshapes the entire feasibility picture and is the most consequential finding of the review.

### V2. Can developmental state — lineage, transcriptional identity, position, and eventual connectivity — be resolved within one individual? 🔴
**No.** The resources are individually excellent and collectively misaligned. Zebrahub provides 120,444 cells across 10 stages from 10 hpf to 10 dpf but pools 40 embryos [Cell 2024](https://doi.org/10.1016/j.cell.2024.09.047); ZSCAPE covers 1,812 embryos and 3.2M cells across 23 perturbations [Nature 2023](https://doi.org/10.1038/s41586-023-06720-2); Fish1 gives connectivity in one specimen but at 7 dpf. Lineage tracing and sequencing come from different animals. **Grade C.** A simulator seeded from population statistics will produce a plausible average fish, not a real one — which is acceptable only if the target is statistical realism rather than individual prediction.

### V3. Can neural organization emerge computationally without manually specifying the final connectome? 🟡
**Demonstrated in principle, unproven in vertebrates.** The *C. elegans* generative model produces held-out connectivity from developmental rules at AUROC 0.78–0.81 [PNAS 2025](https://www.pnas.org/doi/full/10.1073/pnas.2504913122). Kerstjens' constructive connectomics derives axon guidance from lineage-encoded nested expression addresses and reports qualitative connectome emergence, without ground-truth validation [PLoS Comput Biol](https://doi.org/10.1371/journal.pcbi.1010382). NeuroDevSim generates emergent circuits from growth rules and apposition in a non-zebrafish setting [PMC10400717](https://pmc.ncbi.nlm.nih.gov/articles/PMC10400717/). **Grade C for the principle, M4 for the worm, M1–M2 for the vertebrate cases.** The concept is sound. No vertebrate demonstration exists.

### V4. Do generative developmental models of connectivity exist for vertebrates? 🟠
**Only partially, and none validated.** Constructive connectomics is mouse-atlas-based and qualitative. NeuroDevSim is generic. No zebrafish generative-connectome model was located in 20 GitHub searches or the literature rounds. **This is the largest single gap relative to CHARITH's thesis** (category R12, only 3 rounds — under-searched, so treat as provisional).

### V5. Do existing models predict subsequent developmental states, or reconstruct observations retrospectively? 🟠
**Overwhelmingly retrospective.** Sorting the model inventory by the M-scale: the great majority are M1 (retrospective reconstruction) or M2 (descriptive fit). Only a handful reach M3–M4, and those predict *activity* or *perturbation response*, not developmental trajectory: ZAPBench provides a forecasting framework with baselines for whole-brain activity [zapbench](https://github.com/google-research/zapbench); ZSCAPE-type models can be tested on unseen perturbations. Nothing located reaches M5 for morphological or connectomic development in zebrafish. **Grade B.** This directly answers the assignment's demand to separate genuine forecasting from retrospective reconstruction: the field is almost entirely retrospective.

### V6. Is a complete fertilization-to-120 hpf biologically realistic simulation achievable with current evidence? 🔴
**No.** Three independent blockers, any one sufficient: (i) no quantitative coupled mechanics-to-neural-induction model (R04 essentially unsearched, 1 round); (ii) interface incompatibility — outputs of one process model routinely lack variables the next requires (CX10); (iii) no 5 dpf ground truth (V1). See §5.1.

### V7. Is a simulation from a measured early embryo (e.g., 24 hpf) achievable? 🟠
**Not with biological realism, but a coarse version is conceivable.** By 24 hpf the embryo has ~50,000 cells and neurulation is complete; the neural tube is patterned. The missing information is quantitative: per-region neural progenitor counts, division schedules, and migration rules at the resolution a simulator needs. **Grade C–D.** A defensible reduced model could seed progenitors from atlas statistics and apply growth rules, but it would be a statistical caricature, not a reconstruction, and could not be validated at 5 dpf.

### V8. Is a simulation from an established neural tube (~10–24 hpf) achievable? 🟠
**Same blockers, slightly less severe.** At this stage the problem is more tractable because patterning is largely determined and the numbers are smaller, but the guidance-rule parameters remain underdetermined (R06: quantitative cue-response parameters sparse, mostly non-zebrafish, and one CHARITH attribution failed verification — CX02). **Grade C.**

### V9. Is a simulation from a partially formed nervous system achievable? 🟡
**Yes, in a constrained form — this is the realistic frontier.** Given measured anatomy at, say, 3 dpf, a growth-rule simulator can plausibly generate subsequent local connectivity and morphology, scored statistically against 6–7 dpf atlases. Precedent exists at the component level (NeuroDevSim's emergent circuits; constructive connectomics' address-guided guidance). **Grade C, M1–M2 achievable, M4 aspirational.** The honest framing: this is "developmentally constrained reconstruction", not "growth from fertilization".

### V10. Can learning-relevant circuits at 5 dpf be simulated? 🟠
**Behaviour can be targeted; mechanism cannot yet be asserted.** Zocchi et al. demonstrated threat-recognition learning at 5 dpf and provide a public dataset [Mendeley](https://data.mendeley.com/datasets/wkxwggvfbx/1) [Curr Biol](https://pubmed.ncbi.nlm.nih.gov/39719697/). But the circuit-necessity experiments (noradrenergic disruption abolishing learning, habenula nearly abolishing it, dopaminergic and dorsal-raphe circuits spared) were performed in 9–13 dpf larvae. **Grade B for the behavioural fact, F for transferring the mechanism to day 5** (CX04). A model could reproduce the 5 dpf behaviour without implementing the correct circuit — which would be a false success.

### V11. Can an existing day-5 nervous system be reconstructed and simulated (no development)? 🟡
**Most achievable of the six assessments, with a hard ceiling.** Reconstruction is feasible in principle from atlas-registered morphology (mapZebrain, 6 dpf, >2000 neurons [mapzebrain.org](https://mapzebrain.org/)) plus the 5 dpf targeted EM. Simulation of the resulting network is feasible: the individualized digital zebrafish brain demonstrates whole-brain-level simulation fitted to one larva that generalises to withheld phototaxis data [2026 preprint](https://doi.org/10.64898/2026.12.20.775679); *Drosophila* whole-brain simulation is established. **Grade B, M3.** The ceiling: synapse-level functional prediction is blocked because synapse count does not determine release properties — two release-site classes differ >60-fold in reloading rate [PNAS 2016](https://pubmed.ncbi.nlm.nih.gov/26715759/) (CX06).

### V12. Are the mechanisms of 5 dpf learning the same as those established at 9–13 dpf? ⚪
**Unknown, and no located study resolves it.** This is the assignment's own qualification, and the literature search confirms it is a genuine open question rather than an oversight. Noradrenergic, habenular, dopaminergic and raphe maturation spans this window, so the default assumption should be *different*, not *same*. **Grade F for assuming identity; ⚪ for the underlying fact.** Any model claiming day-5 mechanism must generate a testable prediction that distinguishes the two ages.

### V13. Are the key datasets actually downloadable? 🟡
**Access routes verified; bulk downloads not executed.** This distinction matters and is preserved deliberately. Verified as openly accessible with documented programmatic access: Fish1 (CAVE + Python clients + VAST) [Fish1](https://fish1-release.storage.googleapis.com/index.html), Fish1.5 [Fish1.5](https://jboulanger91.github.io/fish1.5-release/), Zebrahub portal [zebrahub](https://zebrahub.sf.czbiohub.org/), ZSCAPE [zscape](https://cole-trapnell-lab.github.io/zscape/), ZAPBench [github](https://github.com/google-research/zapbench), mapZebrain [mapzebrain.org](https://mapzebrain.org/). Not verified by download: Svara 5 dpf EM annotations, Fish-X deposition, several ModelDB entries. Per the assignment's rule, a dataset mentioned in a paper remains unverified until its repository is inspected — those are marked accordingly in CHARITH-ZF-Datasets.csv.

### V14. Is compute the binding constraint? 🟡
**No — biological information is.** Order-of-magnitude evidence: GeNN achieves ~200-fold speedup over a single CPU core for one million conductance-based Hodgkin–Huxley neurons [Sci Rep](https://www.nature.com/articles/srep18854); Arbor is compute-bound and suited to accelerators [Springer](https://link.springer.com/content/pdf/10.1007/978-3-030-82427-3_5); spiking networks now scale to thousands of GPUs [arXiv](https://arxiv.org/html/2512.09502); 100-trillion-synapse whole-brain simulation has been demonstrated on a supercomputer [arXiv](https://arxiv.org/pdf/2609.27482). A 100,000-neuron larval zebrafish brain with ~10⁷–10⁸ synapses is far inside these envelopes. **Grade C.** The assignment's warning is correct: unlimited GPU capacity does not resolve missing biological information. Compute buys scale, not the unknown guidance parameters or the absent day-5 ground truth.

### V15. Would exact reproduction of every neuron and synapse be necessary for equivalent functional capability? 🟡
**Evidence suggests not — but the specific case is unproven.** Supporting: expressing rutabaga in mushroom bodies rescued plasticity and learning while Kenyon cell number remained substantially reduced (CX09), showing function can survive large reductions in cell number; the *C. elegans* result shows connectivity is predictable in distribution from simple rules rather than requiring exact specification [PNAS 2025](https://www.pnas.org/doi/full/10.1073/pnas.2504913122); tectal spontaneous activity develops normal spatial structure without visual input [PMID 28467907](https://pubmed.ncbi.nlm.nih.gov/28467907/), indicating intrinsic self-organisation. Against: no study demonstrates functional equivalence for a zebrafish learning circuit under reduced or altered wiring. **Grade C.** The principle is defensible; its application to this target is an open empirical question, and it is the right question to test.

---

## 5. The six feasibility assessments

### 5.1 Complete trajectory, fertilization → 120 hpf
**Verdict: not achievable today. 🔴**
Blockers, in order of severity:
1. No 5 dpf connectome or functional ground truth (V1) — the endpoint cannot be scored.
2. Interface incompatibility across process models (CX10) — the composition problem CHARITH identified is confirmed and is the binding constraint, not per-process accuracy.
3. Mechanics-to-neural coupling is absent: MecaGen simulates epiboly [Nat Commun](https://doi.org/10.1038/ncomms13929) but no located work carries tissue mechanics into neural induction quantitatively.
4. Guidance-rule parameters are underdetermined and partly non-zebrafish (R06).
An honest full-trajectory effort would produce a visually plausible embryo with unvalidated internal wiring. It would not answer the scientific question.

### 5.2 From a measured early embryo
**Verdict: not with biological realism; a coarse statistical model is conceivable. 🟠**
Requires per-region progenitor counts, division schedules and migration rules at simulator resolution — none located at that fidelity. Would be a caricature. Achievable as a demonstration of method, not as a reconstruction.

### 5.3 From an established neural tube
**Verdict: marginally more tractable, same fundamental blockers. 🟠**
Patterning is largely determined, numbers are smaller, but quantitative guidance parameters and the day-5 validation endpoint are still missing.

### 5.4 From a partially formed nervous system
**Verdict: the realistic frontier. 🟡**
Seed from measured anatomy at ~3 dpf; apply local growth and activity-dependent rules; score statistically against 6–7 dpf atlases. This is where a genuine, publishable, falsifiable test of the emergence hypothesis becomes possible. It is not "growth from fertilization" and should not be described as such.

### 5.5 Selected learning-relevant circuits
**Verdict: behaviour targetable, mechanism not yet assertable. 🟠**
The 5 dpf behavioural benchmark exists and is public. The circuit account is from older larvae (V10, V12). A model reproducing day-5 behaviour via the wrong circuit would be a false positive — so the success criterion must include a mechanistic prediction that discriminates 5 dpf from 9–13 dpf.

### 5.6 Reconstruction and simulation of an existing day-5 system
**Verdict: most achievable. 🟡** Ceiling set by synapse-level functional indeterminacy (CX06) and the targeted-only 5 dpf EM. Feasible as M3: reproduce measured activity and simple behaviours; not feasible as M4–M5 connectome-level prediction at day 5.

---

## 6. Emergence: does connectivity actually emerge?

The assignment's central question deserves a direct answer rather than a hedge.

**The strongest available evidence says yes, in principle.** The *C. elegans* generative model is the decisive precedent: a small set of developmental rules predicts held-out connectivity well above chance and reproduces higher-order motif statistics, with performance retained when the parameter count is reduced to nine [PNAS 2025](https://www.pnas.org/doi/full/10.1073/pnas.2504913122). That is emergence in the strict sense — the final connectome is an output, not an input.

**Three qualifications prevent direct transfer to zebrafish:**

1. **Stereotypy.** The 2026 connectomics review identifies weaker stereotypy and larger arbors in vertebrates as particular challenges [Sci Adv](https://www.science.org/doi/10.1126/sciadv.aeg8814). *C. elegans* has 180 neurons and near-invariant wiring; a larval zebrafish has ~100,000 neurons with substantial individual variation. Rules that predict an invariant connectome may predict only a distribution in a variable one — still valuable, but a different claim (CX11).
2. **Scale of the rule set.** Nine parameters sufficed for 180 neurons. Whether a comparable rule set scales to 100,000 neurons and ~10⁷ synapses without adding biological information that is itself unknown is untested.
3. **Validation target.** The worm result was validated against measured connectivity. No 5 dpf zebrafish connectome exists to validate against; the nearest targets are 6–7 dpf.

**Assessment: emergence is the right hypothesis and has real support, but the vertebrate demonstration does not exist. It is testable within a few years and should be the organising goal.**

---

## 7. The age problem

Three distinct age facts must be kept separate, and conflating them is the most likely source of a false positive in this programme.

1. **Structural resources are 6–7 dpf, not 5.** Fish-X at 6 dpf, Fish1 and Fish1.5 at 7 dpf. The 5 dpf EM volume is imaged but only sparsely reconstructed.
2. **Learning is demonstrated at 5 dpf** in a large arena after 45 s of pursuit over 90 s, with no conditioned avoidance detected at 5–6 dpf in a small arena [Curr Biol](https://pubmed.ncbi.nlm.nih.gov/39719697/) (CX12). Learning onset is protocol-dependent, so a benchmark must reproduce the specific assay.
3. **Circuit necessity is established at 9–13 dpf.** Assuming the same mechanism at day 5 is unsupported (CX04, V12).

Practical consequence: a simulation validated structurally at 7 dpf and behaviourally at 5 dpf is validating two different things at two different ages. That gap must be modelled explicitly or the result is uninterpretable.

---

## 8. Negative results and demonstrated failures preserved

Per the assignment's requirement, these are retained rather than smoothed over:

1. **RNA enrichment is not a usable proxy for local protein abundance.** Correlation of 0.014 across 955 genes between RNA and protein enrichment ratios in growth cones [Nat Neurosci 2019](https://pubmed.ncbi.nlm.nih.gov/30626971/) (CX03). Naive transcriptome-to-proteome coupling in a simulator is unsupported.
2. **Synapse count does not determine synaptic function.** Two release-site classes differing >60-fold in reloading rate; fast sites in the tens of milliseconds, slow sites in seconds [PNAS 2016](https://pubmed.ncbi.nlm.nih.gov/26715759/) (CX06).
3. **A complete imaging volume is not a connectome.** Hildebrand et al. 2017 provides a whole-brain ssEM volume with proof-of-principle detection, not a segmented connectome [PMC5594570](https://pmc.ncbi.nlm.nih.gov/articles/PMC5594570/) (CX05).
4. **One CHARITH attribution failed verification.** The chondrolectin study reports knockdown-induced arrest/stalling at the horizontal myoseptum and rescue by overexpression — not the quantitative growth-cone pause, resumption and speed values attributed to it in CHARITH FINDINGS (B02–B08) [PMID 22457492](https://pubmed.ncbi.nlm.nih.gov/22457492/) (CX02). Those values require figure-level re-verification before use as simulator calibration.
5. **One species transfer was misapplied.** The activity-dependent branch stabilisation result is *Xenopus laevis* tadpole retinotectal axon work, not zebrafish [PMID 16571768](https://pubmed.ncbi.nlm.nih.gov/16571768/) (CX07).
6. **Per-process models do not compose.** Adjacent relationships frequently derive from different animals, ages and preparations, and model outputs often lack the variables the next model requires (CX10). This is CHARITH's own finding, and this review independently confirms its significance.
7. **Small-arena learning failure at 5–6 dpf** is preserved as a protocol-dependence result, not discarded as noise (CX12).

---

## 9. What remains unknown

Stated plainly, because the assignment asks for precision about ignorance:

1. **Whether any vertebrate connectome is predictable from developmental rules at all.** The *C. elegans* result may be a worm-specific consequence of near-invariant wiring.
2. **The quantitative guidance-rule parameter set for zebrafish.** Turn rates, adaptation, cue-response curves, and how lineage-encoded addresses map to guidance decisions — none located at calibration fidelity.
3. **The day-5 circuit basis of learning.** Unresolved by any located study.
4. **Whether functional equivalence survives altered wiring in a zebrafish learning circuit.** The principle is supported; the case is not tested.
5. **The actual downloadability and internal structure of several key datasets** (Svara 5 dpf annotations, Fish-X deposition), which remain provisional per the repository-inspection rule.
6. **Whether a coupled mechanics-to-neural pipeline is even the right architecture** — untested, and outside this investigation's scope by design.

---

## 10. Verification status of this review

- Primary sources were fetched and read for the load-bearing quantitative claims: Fish1 and Fish1.5 release pages, PubMed abstracts for 26715759, 22457492, 16571768, 26946992, 30626971, and the *C. elegans* generative-connectome paper.
- DOIs were checked against Crossref; one error was found and corrected: the DOI initially recorded for BioDynaMo resolved to an unrelated article, and the correct record is [10.1093/bioinformatics/btab649](https://doi.org/10.1093/bioinformatics/btab649), and the Zebrahub Cell DOI was confirmed as [10.1016/j.cell.2024.09.047](https://doi.org/10.1016/j.cell.2024.09.047).
- GitHub repositories were inspected via README and API rather than trusted from search snippets; the GitHub CLI was unauthenticated, so the public REST API was used.
- **Not done, and this limits confidence:** bulk dataset downloads and reanalysis; systematic forward/backward citation chaining beyond the trails recorded; figure-level verification of most quantitative parameters; replication of any computational result. No simulation was run, no model trained, no repository modified — consistent with the assignment's scope.
- **Under-searched categories** that most affect the verdicts: R01, R04, R06, R07, R12, R14. If resources resume, R12 should be searched first, because a vertebrate generative-connectome result published outside the sources reached here would materially change V3, V4 and V9. See CHARITH-ZF-Recovery.md.

---

## 11. Final statement

The objective is scientifically well-posed and the emergence hypothesis is the right one. Current evidence does not support executing it end to end from fertilization to 120 hpf, and the reason is specific: the biological information needed at the interfaces between developmental processes is not measured, no 5 dpf connectome exists to validate against, and no integrated zebrafish developmental simulator has been built. Compute is not the obstacle.

What is achievable today is narrower and still valuable: a developmentally constrained, growth-rule-driven reconstruction seeded from measured mid-developmental anatomy, validated statistically against 6–7 dpf structural resources, judged against the *C. elegans* quantitative bar, and tested for whether connectivity emerges rather than being supplied. That experiment would directly address the question the assignment actually cares about, and it can be run now.

The gap between that and a fertilized-egg-to-day-5 virtual zebrafish is not a gap of engineering effort. It is a gap of missing measurements.
