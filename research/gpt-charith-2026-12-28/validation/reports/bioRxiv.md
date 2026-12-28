# CHARITH | What can be predicted before day 56?

**Evidence review · 28 December 2026**  
20 ranked models or model families · 17 assessed using methods and results from full texts · 2 abstract-level leads · 1 developer summary. Two additional experimental constraints appear below. The companion CSV gives each split, score, comparison, limitation and resource separately.

**The strongest transferable finding is about time.** A later tissue section, an omitted internal section and a new perturbation at a known age answer different questions. Only STORIES, scNODE and FramePredictor among the reviewed full texts earned the “Later” label for the specific developmental benchmarks tabulated. None demonstrated a continuous, independent human forecast from fertilization through day 56. This is a finding within this search, not a proof of absence.

Human IVF imaging covers hours. Human stem cell and organoid findings constrain responses and tissue organization. Culture days, embryo ages, aligned stages and days after injury are separate clocks. No cross-species age conversions were assumed. A full developmental forecast would need independent later observations in humans. A low distance between cell populations does not identify which individual progenitor produced which descendant.

## Ten most useful additions to the evidence base

Rank reflects relevance to early development, independence of measurement, clarity of the split, incremental evidence over a comparator and coverage of missing links. It is an editorial judgment. The tenth slot reserves evidence for the longer-term neural goal. Effect sizes from unrelated tasks cannot be ranked on a shared numerical scale.

|Rank and source|Assumption to examine|Most useful evidence|
|---|---|---|
|1. [STORIES](https://doi.org/10.1038/s41592-025-02855-4)|Does local geometry improve later cell-state prediction beyond expression alone? Strongest direct comparison with a later tissue section.|Fig 2, lower Wasserstein distance on 6/6 early and late comparisons vs PRESCIENT. Three are late. Exact distances unverified.|
|2. [Dynamic Landscape Analysis](https://doi.org/10.1371/journal.pbio.3003953)|Can a cell’s current signal explain fate without its exposure history? The failed withdrawal prediction directly challenges that assumption.|Fig 5 floor plate 12% predicted vs 7% measured D6 at 500 nM, cross-assay check. Fig 12 delayed onset gave pMN majority as predicted. Withdrawal failed.|
|3. [scNODE](https://doi.org/10.1093/bioinformatics)|How much future population structure can RNA alone explain? This gives the reference point for spatial claims.|Wasserstein ↓ 652.36 and 707.10 at 10 and 11. About 2.8% and 3.7% lower than MIOFlow.|
|4. [RegVelo](https://doi.org/10.1016/j.cell.2026.04.022)|Can inferred regulation anticipate which neural crest descendants disappear after a perturbation?|Fig 4i single knockout mean Spearman 0.35.|
|5. [Neuroepithelial cellular automaton](https://doi.org/10.1016/j.celrep.2023.113334)|Can local inhibition organize a floor-plate domain, and does stronger signaling always improve patterning?|Fig 4 pattern frequency rose through 2 µM then fell by 4 µM. This is an observed turning point, no error estimate.|
|6. [CytoBridge](https://doi.org/10.64898/2026.11.04.764438)|Does adding ligand–receptor information improve reconstruction beyond spatial proximity? Distinguish interpolation from forward evidence.|Lines 168–183, lowest sliced W2 in 12/33 stage × space comparisons. Removing interactions worsened mean error in 5/5 datasets.|
|7. [CITE-VAE](https://doi.org/10.48550/arXiv.2605.25581)|Can a response transfer to an unobserved gene perturbation across familiar times?|Main real-data table, Δ Pearson 0.691 ± 0.007, AUPRC 0.617.|
|8. [FramePredictor](https://doi.org/10.1371/journal.pone.0330924)|How far can direct human observations constrain the early morphology forecast? The evidence covers hours.|v1 Table 1 independent transfer cleavage SSIM 0.93 cropped vs 0.83 uncropped. Blastocyst 0.95 vs 0.86. Per-frame scores.|
|9. [SR2P](https://doi.org/10.64898/2026.03.04.709692)|How reliably can local protein be inferred when only RNA is measured? The tissue shift makes direct embryonic substitution risky.|Cross-tissue tonsil comparison reports typical median Spearman ~0.45–0.55 for SR2P.|
|10. [Connectome-constrained LDS](https://doi.org/10.1101/2024.09.22.614271)|Does anatomical wiring constrain causal activity in another animal? This directly tests one link beyond structural connectivity.|v2 Fig 1F raw r 0.15 vs 0.16 train–test repeatability. v4 abstract 92% relative.|

## Findings that change interpretation

- **Timing and memory.** [DLA, Fig 12](https://doi.org/10.1371/journal.pbio.3003953) predicted a motor-neuron progenitor majority after delayed signal onset. Following withdrawal the rapid-response assumption predicted a return toward more dorsal identities. The cells retained mostly pMN-like identity. This supports history dependence, without identifying the physical storage mechanism. The 12% versus 7% comparison concerns a separate constant-dose assay.
- **Simple methods still matter.** The [CytoBridge S8 numerical tables](https://cytobridge-spatial.readthedocs.io/en/latest/tutorials/paper_figures/loto_benchmark.html) report a mean error ratio of 0.866870 for linear optimal transport relative to CytoBridge across six paired mouse comparisons. Lower is better. For mouse target 1, stVCR beat CytoBridge in joint and state space but lost in position space. The 33 comparisons share datasets and stages. Treating them as 33 independent replications would exaggerate precision.
- **Withholding an age does not isolate preprocessing.** [STORIES v2](https://doi.org/10.1101/2024.07.26.605241) identifies test slices precisely. It describes batch-merged feature selection, PCA and Harmony without establishing training-only fitting in the passages reviewed. Its [reproducibility repository](https://github.com/cantinilab/stories_reproducibility) is a useful audit source. [Published scNODE](https://doi.org/10.1093/bioinformatics/btae393) explicitly uses training times for gene selection. At the last two fish stages its improvements over MIOFlow were modest. Neither finding establishes an unseen-donor human forecast.
- **Confirmed selection on the holdout.** [Telen-NOCAP](https://doi.org/10.64898/2026.08.22.746387), Methods lines 838–841, chose the checkpoint maximizing held-out ΔDE correlation across ten seeds. Reported performance uses that checkpoint. This compromises independence even if feature selection was clean. Using test effects to calculate a prespecified evaluation metric alone is different from using the metric to choose a model.
- **Molecular gaps.** [SR2P](https://doi.org/10.64898/2026.03.04.709692) evaluates proteins at sampled locations. [veloAgent](https://doi.org/10.64898/2026.01.09.698589) evaluates direction against state boundaries. Neither supplies measured, time-resolved extracellular ligand concentrations around a growing human axon. No audited result establishes longitudinal RNA → local protein → gradient → growth-cone displacement.
- **Most important unresolved lead.** [Devo](https://doi.org/10.64898/2026.12.13.773672) is especially relevant because it includes human embryonic data. The [author summary](https://arcinstitute.org/news/devo) and [repository](https://github.com/siyuh/Devo) do not establish from the material reviewed which human donors and ages were excluded from representation learning, context construction and scoring. Eighteen rollout stages do not guarantee eighteen unseen ages. Its low evidence rank reflects incomplete verification.

## From wiring to retained learning

The clearest separation is between a structural prior, evoked activity, movement and later retention. [Worm wiring](https://doi.org/10.1101/2024.07.01.601562) gives an adult-to-adult reference. For CHARITH R005A, an adult used to fit probabilities cannot also count as an independently predicted adult. The [stimulus-response model](https://doi.org/10.1101/2024.09.22.614271) tests other animals, but a large fraction of reproducibility still corresponds to low absolute correlation. Calcium is an indirect activity measure. [Markov et al.](https://doi.org/10.1038/s41467-021-26988-0) connect changed feedback to swim adaptation. One imaging subgroup contrast failed against normal feedback. Durable retention after an extended delay remains open.

Two full-text experimental studies provide constraints without adequate evidence for ranking as predictors.

- [Axonal tension](https://doi.org/10.1101/2022.01.09.475560), [journal](https://doi.org/10.1126/sciadv.abo1297). Cultured rat hippocampal axons showed tension propagation of 22 ± 6 µm/s across 31 tethers from 30 neurons. This is a mechanical propagation speed, not a growth-cone speed. The work links growth and branch competition without forecasting individual branch survival.
- [Visual plasticity](https://doi.org/10.1101/2021.10.07.463583), [journal](https://doi.org/10.1371/journal.pbio.3002070). Stage 47–48 Xenopus imaging links visual stimulation and disrupted BDNF signaling to branch loss. The experiment constrains activity-dependent stabilization. It does not establish an out-of-sample branch predictor or retained behavior.

## Search and version log

Search date and cutoff were 28 December 2026. Targeted searches of indexed bioRxiv records and PDFs, publisher sites, PubMed records, arXiv, author sites, GitHub and documentation were supplemented by the saved CytoBridge manuscript. This was a targeted review. Index lags and inaccessible full texts prevent a complete census. The log records query families and follow-up paths, not unique database hit counts.

|Pass|Queries or links followed|Disposition|
|---|---|---|
|Seed search|Each of the ten supplied names plus bioRxiv, virtual cell, perturbation, protein, development, PDF, DOI, GitHub|All ten resolved. PING identified as Oakes and Pachter, Perturbation Inference via Networked Gaussians. CITE-VAE and Looped X-Cell retained from arXiv. AIDO simulator separated from earlier encoder.|
|Spatial citation chain|CytoBridge references and S8 → stVCR, STORIES, MIOFlow 2.0, Spateo, MOSCOT, PASTE2, SpaTrack, linear OT. Searched combinations of model names and later benchmark titles.|STORIES had a later-section test. Others were retained as comparisons where appropriate. CytoBridge serves as a later evaluation of earlier methods.|
|Dynamic RNA|site:biorxiv.org future time points extrapolation embryonic scNODE PRESCIENT zebrafish MIOFlow, forecasting cell state futures, RNA velocity, RegVelo CellOracle neural crest|Separated real terminal timepoints, inferred paths and independent perturbations. Traced scNODE from CITE-VAE comparisons and original publication.|
|Patterning and human data|human embryo forecasting time-lapse, neural tube organoids patterning gradients, Wnt Turing, Briscoe landscape cell fate, spatial RNA protein prediction|Matched revised journal titles and tissue-specific baselines. Examined mouse DLA and related human reanalysis separately.|
|Neural extension|growth cone axonal branching model live imaging, branch stabilization tadpole, C. elegans connectome development, calcium optogenetic propagation, zebrafish motor learning feedback aftereffect retention|Separated anatomical, evoked and behavioral targets. [Bout detection](https://doi.org/10.64898/2026.01.11.698899) excluded from ranking because its held-out fish outcome was annotation, not learned behavior.|
|Groups and versions|Zhang’s CytoBridge documentation, Arc and Qiu Devo leads, Briscoe group, Schneidman lab, Portugues analyses, Pachter PING, GenBio and Xaira releases. Title and DOI searches plus correction, withdrawn, erratum, revised.|Citation following was selective. No confirmed correction or withdrawal surfaced for the ranked claims. No comprehensive Crossmark or citation-index clearance. See row-specific versions below.|

**Reading the records.** F means methods and results were examined from full text, sometimes only in the named preprint. A means abstract or indexed synopsis. R means a developer report. Arrows indicate a linked publication, without assuming the numbers persisted through revision. A question mark means unverified, not unavailable. Code and checkpoint entries describe reported resources, without downloading or executing them. Weights are distinguished from predictions. Exact strongest comparators are given where identifiable. Where no score could be verified, sample counts or observed trends are labeled accordingly.

## Record-level audit

### 1. STORIES

[Primary record](https://doi.org/10.1101/2024.07.26.605241) · v2 F → 10.1038/s41592-025-02855-4 · [Journal](https://doi.org/10.1038/s41592-025-02855-4) · **Later**

Mouse E9.5–16.5, zebrafish 3.3–24 hpf, axolotl regeneration. Spatial RNA sections, relative distances → Later RNA distribution and spatially consistent cell matches. Horizon — 1 day, 6 h, 10 days.

- **Split.** Mouse trained to E15.5 E1S1, test E15.5 E1S2 → E16.5 E1S1. Fish through 18 hpf slice 8, test 18 slice 11 → 24 slice 4. Axolotl 20 rep3 → 30 rep2. Early tests reuse ages.
- **Evidence.** Fig 2, lower Wasserstein distance on 6/6 early and late comparisons vs PRESCIENT. Three are late. Exact distances unverified. PRESCIENT. Same model with spatial weight zero isolates geometry.
- **Outcome access.** 10k variable genes merged across batches, PCA and Harmony described for whole datasets. Training-only fit unclear. Spatial weight examined against measured matches.
- **Limit.** No free prediction of absolute coordinates. Different slices need not be independent animals.
- **Resources.** [Code or analysis archive](https://github.com/cantinilab/stories). Data — Stereo-seq MOSTA, zebrafish and axolotl atlases. Weights — ?.

### 2. Dynamic Landscape Analysis

[Primary record](https://doi.org/10.1101/2025.05.28.656648) · v2 located, journal F 10.1371/journal.pbio.3003953 · [Journal](https://doi.org/10.1371/journal.pbio.3003953) · **Intervention**

Mouse embryonic stem cell neural differentiation D3–7. Human notoroid reanalysis separate. Flow markers or RNA, signal history → Neural progenitor fractions and paths. Horizon — 24–72 h.

- **Split.** Constant conditions used for fitting. Delayed onset and withdrawal compared with new cultures, no independent human embryo split.
- **Evidence.** Fig 5 floor plate 12% predicted vs 7% measured D6 at 500 nM, cross-assay check. Fig 12 delayed onset gave pMN majority as predicted. Withdrawal failed. Instantaneous response versus persistent response. No ranked external baseline.
- **Outcome access.** Markers and landscape chosen with developmental data. Persistence interpretation followed failed withdrawal.
- **Limit.** Cross-assay number is not a blind pulse score. Mouse timing cannot be relabelled human.
- **Resources.** [Code or analysis archive](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-). Data — GSE236520, GSE255338, Figshare 250460, Zenodo 15584010. Weights — Parameter archive status unclear.

### 3. scNODE

[Primary record](https://doi.org/10.1101/2023.11.22.568346) · v1 and journal F 10.1093/bioinformatics/btae393 · [Journal](https://doi.org/10.1093/bioinformatics) · **Later**

Zebrafish embryo, 12 sampled stages indexed 0–11. Earlier single-cell RNA distributions and time → Population RNA distribution. Horizon — Last two stages.

- **Split.** Journal Table 2 hard task hides indices 2,4,6,8 internally and 10,11 at end. No donor or knockout holdout shown.
- **Evidence.** Wasserstein ↓ 652.36 and 707.10 at 10 and 11. About 2.8% and 3.7% lower than MIOFlow. MIOFlow 671.23 and 734.42. PRESCIENT 916.51 and 973.17.
- **Outcome access.** Journal explicitly limits 2,000 variable genes to training times. Pre-existing batch correction scope unclear. Three-fold tuning.
- **Limit.** Error grows with horizon. No spatial readout or individual tracking. Preprint uses a different split and gives different scores.
- **Resources.** [Code or analysis archive](https://github.com/rsinghlab/scNODE). Data — Broad SCP162, repo. Weights — ?.

### 4. RegVelo

[Primary record](https://doi.org/10.1101/2024.12.11.627935) · v1 F → 10.1016/j.cell.2026.04.022 · [Journal](https://doi.org/10.1016/j.cell.2026.04.022) · **Intervention**

Zebrafish embryonic neural crest, seven sampled stages, 36 hpf phenotype example. Spliced and unspliced RNA, regulatory prior → Fate probabilities and depletion after TF loss. Horizon — Developmental endpoint, no fixed forecast interval.

- **Split.** 1,180 cells for inference. Seven-factor experiment plus complementary screen, 14 single and 8 multiple knockouts. No later-stage split.
- **Evidence.** Fig 4i single knockout mean Spearman 0.35. CellOracle and dynamo each below 0.17, ordering unresolved.
- **Outcome access.** Matched multiome prior and known fates used. Targets informed by predictions. Independent perturbation readouts, no verified blind selection.
- **Limit.** Moderate ranking even when outperforming comparators. Cannot infer absolute effect size.
- **Resources.** [Code or analysis archive](https://github.com/theislab/regvelo). Data — theislab/regvelo_reproducibility, Smart-seq3 and Perturb-seq. Weights — ?.

### 5. Neuroepithelial cellular automaton

[Primary record](https://doi.org/10.1101/2021.01.11.426254) · v1 F → 10.1016/j.celrep.2023.113334 A · [Journal](https://doi.org/10.1016/j.celrep.2023.113334) · **Intervention**

Human neural tube organoids D7–11. Local activation and inhibition, spatial neighbors → FOXA2 domain organization and pattern frequency. Horizon — 4 culture days.

- **Split.** Model trend tested in new treated organoids. No frozen donor or stage split documented.
- **Evidence.** Fig 4 pattern frequency rose through 2 µM then fell by 4 µM. This is an observed turning point, no error estimate. Untreated organoids. No ranked computational competitor.
- **Outcome access.** RNA interaction analysis nominated pathways. Mapping model inhibition to experimental dose was fitted.
- **Limit.** Journal reframes Turing explanation as neighborhood watch and includes BMP. Nonunique mechanism.
- **Resources.** Code unverified. Data — Figures and organoid RNA in study. Weights — N/A rule model.

### 6. CytoBridge

[Primary record](https://doi.org/10.64898/2026.11.04.764438) · v1 F, saved PDF pp 1–20 and repo · **Between**

Mouse E12.5–15.5 example, fish, chick heart, axolotl, mouse disease. Spatial RNA, time, ligand–receptor prior → Position, RNA, growth and interaction components. Horizon — Interior stages only in main spatial benchmark.

- **Split.** One internal stage removed per fit across five series. Later sections retained. Separate metabolically labelled RNA check.
- **Evidence.** Lines 168–183, lowest sliced W2 in 12/33 stage × space comparisons. Removing interactions worsened mean error in 5/5 datasets. MOSTA S8 mean paired error ratio vs CytoBridge, linear OT 0.867 (better), stVCR 1.046. Six comparisons each.
- **Outcome access.** Normalization and variable genes described. Coordinates globally rescaled across times (lines 513–516). Whether held-out snapshots participated in alignment or variable-gene selection unresolved.
- **Limit.** 21/33 without a win. Generated half-days are illustrations. Interaction decomposition is not direct causal measurement.
- **Resources.** [Code or analysis archive](https://github.com/zhenyiizhang/cytobridge-spatial). Data — Aligned AnnData via repository download guide. Weights — Trained models listed in guide.

### 7. CITE-VAE

[Primary record](https://doi.org/10.48550/arXiv.2605.25581) · arXiv v1 F · **Intervention**

Human induced pluripotent cells, t = 2,3,4,5. RNA snapshots, time, intervention label → Knockout-specific RNA response. Horizon — Four sampled times shared across conditions.

- **Split.** Leave one of 23 single-gene interventions out. No withheld future time or donor established.
- **Evidence.** Main real-data table, Δ Pearson 0.691 ± 0.007, AUPRC 0.617. SAMS-VAE Δ Pearson 0.621. RENGE AUPRC 0.970. UCE lower RMSE 0.056 vs 0.086.
- **Outcome access.** Authors specify training-fold DE and variable genes. Appendix describes both default 1,000 and expanded 2,003 panel. Implementation unverified.
- **Limit.** Metric ranking reverses. No paired trajectories or local protein outcome.
- **Resources.** [Code or analysis archive](https://github.com/week3ndzZ/CITEVAE). Data — Ishikawa et al. hiPSC time course. Weights — ?.

### 8. FramePredictor

[Primary record](https://doi.org/10.1101/2024.03.04.583269) · v1 and journal F 10.1371/journal.pone.0330924 · [Journal](https://doi.org/10.1371/journal.pone.0330924) · **Later**

Human IVF, 31–43 and 90–113 hours post-insemination. Seven earlier video frames → Later morphology frames. Horizon — About 2 h for seven frames, recursive longer sequences.

- **Split.** Separate videos, 100 train and 10 independent per cleavage category. Patient separation unclear.
- **Evidence.** v1 Table 1 independent transfer cleavage SSIM 0.93 cropped vs 0.83 uncropped. Blastocyst 0.95 vs 0.86. Per-frame scores. Uncropped ablation. Last-frame persistence comparison unverified.
- **Outcome access.** Cropper uses 1,994 frames from pool of 365 videos. Independence from evaluation videos unclear.
- **Limit.** Image similarity can reward still backgrounds. No direct division timing, lineage or day-56 outcome.
- **Resources.** Code unverified. Data — Norwegian patient data restricted per journal. Weights — ?.

### 9. SR2P

[Primary record](https://doi.org/10.64898/2026.03.04.709692) · v1 F · **Same time**

Human tonsil and tumor sections, no embryonic validation. Spatial RNA and neighborhood features → Local surface protein panel. Horizon — Zero.

- **Split.** Tonsil 1 → another sample, HNSCC sample transfers and tissue holdouts. No time axis.
- **Evidence.** Cross-tissue tonsil comparison reports typical median Spearman ~0.45–0.55 for SR2P. Spatial CatBoost and LightGBM ~0.50–0.60 in that comparison.
- **Outcome access.** RNA quality filters and protein normalization. Training-only transformations unclear. Measured range used for visual scaling.
- **Limit.** Protein-specific transfer varies. Surface abundance does not establish secretion or gradient kinetics.
- **Resources.** [Code or analysis archive](https://github.com/Qingyueee/SR2P). Data — Paired spatial RNA/protein datasets in Methods. Weights — ?.

### 10. Connectome-constrained LDS

[Primary record](https://doi.org/10.1101/2024.09.22.614271) · v2 F, v4 A · **Response**

C. elegans head neurons, 3 adult and 1 L4 anatomical references, recording age unresolved. Connectome, calcium recordings and optical stimulus → Evoked calcium and pairwise effects. Horizon — 30 seconds.

- **Split.** 80 animals fit, 30 different test animals. Stimulated identities need not be novel.
- **Evidence.** v2 Fig 1F raw r 0.15 vs 0.16 train–test repeatability. v4 abstract 92% relative. Repeatability reference, unrestricted network did not improve. Shuffled wiring worse.
- **Outcome access.** Fixed identities and shared anatomical reference. No gene selection. Trace preprocessing isolation unclear.
- **Limit.** Low absolute correlation. Functional response differs from synapse count, retention untested.
- **Resources.** [Code or analysis archive](https://github.com/Nondairy-Creamer/Creamer_LDS_2024). Data — Published worm optogenetic atlas, 110 animals. Weights — ?.

### 11. Markov feedback controller

[Primary record](https://doi.org/10.1101/2020.02.12.945956) · v2 F → 10.1038/s41467-021-26988-0 · [Journal](https://doi.org/10.1038/s41467-021-26988-0) · **Adaptation**

Zebrafish 6–8 dpf. Visual feedback and swim history → Bout and interbout duration, cerebellar comparison. Horizon — Trials after lag removal.

- **Split.** Per-larva fitting. Separate ablation, imaging and lag conditions. No unseen-fish forecast shown.
- **Evidence.** Fig 5 and extended imaging cohort, after-effect p=0.03 vs nonadapters but p=0.24 vs normal controls. Behavioral evidence only. Normal feedback, Purkinje ablation. No predictive leaderboard.
- **Outcome access.** Adapters defined by ≥40 ms decrease during training in imaging analysis. Outcome-dependent subgroup.
- **Limit.** Immediate after-effect is weaker evidence than delayed retention. Neural recordings do not constitute a learned neural decoder.
- **Resources.** [Code or analysis archive](https://doi.org/10.5281/zenodo.5147934). Data — Study resources Zenodo 5052785 and 5044041. Weights — N/A fitted parameters.

### 12. Stochastic nerve-ring growth

[Primary record](https://doi.org/10.1101/2024.07.01.601562) · v1 F · **Other animal**

C. elegans development to adult. Neuron birth, position, class and fitted wiring probabilities → Probability of directed anatomical connection. Horizon — Adult endpoint.

- **Split.** Fig 1 one adult train, second adult test. Separate epochs analysis fits datasets 2,6,8 with random pair split.
- **Evidence.** 13 classes AUROC 0.78. Comparable adult-only generative methods per authors. Simpler type ablations.
- **Outcome access.** Class and geometry inputs supplied. Adult outcome used in fitting one animal.
- **Limit.** No early-only forecast to both adults. No inferred synaptic strength.
- **Resources.** [Code or analysis archive](https://github.com/schneidmanlab/BrainBuildingPaper). Data — Witvliet reconstructions. Weights — ?.

### 13. veloAgent

[Primary record](https://doi.org/10.64898/2026.01.09.698589) · v1 F → 10.1038/s44320-026-00213-w · [Journal](https://doi.org/10.1038/s44320-026-00213-w) · **Direction**

Developing chicken heart, age unresolved. Mouse brain and cancer comparisons. Spliced and unspliced RNA, coordinates, neighbors → Spatially informed RNA direction and fate scores. Horizon — Local, uncalibrated.

- **Split.** Same tissue graph and annotated transitions. No withheld future heart, donor or intervention established for this score.
- **Evidence.** Fig 3 chicken spatial cross-boundary score 0.5744. DeepVelo 0.4714, SIRV 0.4511.
- **Outcome access.** 2,000 variable genes and graph from analyzed data. Tissue labels inform assessment.
- **Limit.** RNA direction does not directly measure migration. Mouse Stereo-seq comparison with veloVI nonsignificant.
- **Resources.** [Code or analysis archive](https://github.com/mcgilldinglab/veloAgent). Data — Chicken heart, Stereo-seq, HybISS and breast datasets. Weights — ?.

### 14. stVCR

[Primary record](https://doi.org/10.1101/2024.06.02.596937) · v2 F → 10.1038/s41592-026-03010-3 · [Journal](https://doi.org/10.1038/s41592-026-03010-3) · **Between**

Axolotl brain 2–60 days post-injury, fly embryogenesis. Spatial RNA, times and population size → Aligned positions, RNA and growth. Horizon — Interior 5 and 15 days post-injury.

- **Split.** Fig 2H omits an internal time at a time, future sections retained. No direct trajectory truth for animal samples.
- **Evidence.** Two biological holdouts plotted, exact W2 not verified. External CytoBridge S8 mouse target 1 joint sliced W2 0.047729 vs CytoBridge 0.051437. See supplements S4–5, S8–11 for distance tables. TIGON, SF2M and alignment/growth ablations. Joint spatial comparison restricted to capable variants.
- **Outcome access.** 2,000 variable genes, autoencoder and alignment. Fold isolation unclear.
- **Limit.** True velocity and growth validated mainly synthetically. Regeneration does not calibrate embryonic time.
- **Resources.** [Code or analysis archive](https://github.com/QiangweiPeng/stVCR). Data — CNP0002068, ARTISTA and tutorial. Weights — ?.

### 15. Telen-NOCAP

[Primary record](https://doi.org/10.64898/2026.08.22.746387) · v1 F · **Intervention**

Human telencephalic organoids, atlas 4–300 culture days, most 30–90. Exact test ages unclear. Control RNA, neural context and target → Perturbed expression and embedding. Horizon — Endpoint, no age forecast.

- **Split.** 75/25 perturbation conditions. No donor separation confirmed. Methods lines 838–841 reuse held-out set for checkpoint choice.
- **Evidence.** Fig 2 ΔDE Pearson 0.901, RMSE 0.081, centroid accuracy 0.772. Telen-scFoundation 0.985 and 0.341 respectively for ΔDE and centroid accuracy.
- **Outcome access.** Best ΔDE across ten seeds selected on held-out responses. Top-20 DE score, gene ranking fit scope unclear. Atlas preprocessing pooled.
- **Limit.** Selection bias. Better discrimination despite lower correlation. No proof of future circuit phenotype.
- **Resources.** [Code or analysis archive](https://github.com/joonan-lab/Brain-Organoid-AIVC). Data — Zenodo 17104715, 17106100. Preprint also lists 20077911.. Weights — Git LFS pointers listed.

### 16. CellTempo

[Primary record](https://doi.org/10.64898/2026.02.08.704720) · v2 F · **Direction**

Mixed single-cell datasets, includes mouse pancreas and human blood. Snapshot RNA and inferred training trajectories → Multistep RNA and pseudotime. Horizon — Inferred steps.

- **Split.** 100 datasets withheld. Reference sequences constructed using velocity, trajectory inference and pseudotime.
- **Evidence.** Fig 3F mean pseudotime Pearson 0.74 ± 0.35. Delta baseline 0.63 ± 0.33.
- **Outcome access.** Derived targets share computational assumptions. Gene harmonization isolation unclear.
- **Limit.** New dataset is a meaningful split, but the target here is inferred time.
- **Resources.** [Code or analysis archive](https://github.com/EperLuo/CellTempo). Data — Hugging Face datasets EperLuo/scBaseTraj. Weights — ?.

### 17. Looped X-Cell

[Primary record](https://doi.org/10.48550/arXiv.2612.33491) · arXiv v1 F · **Intervention**

Human cell lines, example HepG2. Baseline RNA context and perturbation → Endpoint expression shift. Horizon — No biological time per loop.

- **Split.** 380 HepG2 targets withheld within context, other lines used, five seeds. Separate donor analysis.
- **Evidence.** Table 1 HepG2 Pearson Δ 0.6838 ± 0.0033. X-Cell 0.6604 ± 0.0031.
- **Outcome access.** Benchmark 2,000 variable genes restricted to 1,898 shared coding genes. Training-only construction unclear. DE metrics use observed effects.
- **Limit.** Refinement passes cannot be interpreted as developmental steps. Same gene may appear in other contexts.
- **Resources.** Code unverified. Data — Hugging Face arcinstitute/Replogle-Nadig-Preprint. Weights — ?.

### 18. Devo

[Primary record](https://doi.org/10.64898/2026.12.13.773672) · A plus Arc report and code, version unresolved · **Rollout claim**

Human, mouse and zebrafish embryos, organoids. Initial cell and starting/target context → Successive cell-state distributions. Horizon — Up to 18 stages per Arc.

- **Split.** Withheld cell types reported. Unseen patients concern disease. Human age, donor, terminal-stage and perturbation partitions not verified.
- **Evidence.** 1.76 million embryonic cells and 18 stages describe scale, not error. ?
- **Outcome access.** Stage alignment via shared morphology. Test participation in alignment and gene choice unknown.
- **Limit.** Highest priority for further full-text verification. Target context may supply information unavailable at origin.
- **Resources.** [Code or analysis archive](https://github.com/siyuh/Devo). Data — Arc report, source atlases unresolved. Weights — ?.

### 19. PING

[Primary record](https://doi.org/10.64898/2026.12.18.775337) · A via indexed record, version unresolved · **Intervention**

Single-cell screens, ages and organisms unverified. Programs, perturbation responses and noise → Shrunken responses including combinations. Horizon — Endpoint.

- **Split.** Novel combination versus novel component split unverified.
- **Evidence.** No verified numerical result. Foundation models mentioned, ranking unclear.
- **Outcome access.** Program discovery fit scope unknown.
- **Limit.** Oakes and Pachter pooled Gaussian method. No evidence here for developmental time.
- **Resources.** Code unverified. Data — ?. Weights — ?.

### 20. AIDO Cell 1.0

[Primary record](https://genbio.ai/aido-cell-simulator/) · R, simulator DOI unresolved · **Mixed endpoints**

Human cell-line examples including K-562 and Hep-G2. Sequence, cellular context and intervention → Molecular and perturbation endpoints. Horizon — No verified developmental horizon.

- **Split.** Public atlas benchmark. Specimen and stage withholding unresolved.
- **Evidence.** Developer reports leading 24/31 metrics spanning five task families. No single comparable baseline verified.
- **Outcome access.** Pretraining overlap and feature selection unknown.
- **Limit.** Report offered by request. Distinct from earlier AIDO.Cell transcriptome encoder. No verified local protein dynamics.
- **Resources.** Code unverified. Data — Virtual Cell Benchmark 1.0 described. Weights — ?.

