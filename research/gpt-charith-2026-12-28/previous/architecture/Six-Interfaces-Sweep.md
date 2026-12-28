# Targeted Literature Sweep, Six Quantitative Interfaces in Neural Development: Results, Grades and Gaps

This sweep does not change the grade of any of the six interfaces. Shiu et al. 2024 is still the only grade (d) result, and its predictions have still only been tested by the same consortium. The most important corrections are to items you listed as known. The Avitan et al. 2020 erratum is irrelevant to the individual-differences claim.\[1\] But the published version of that claim rests on n = 9 fish, and the authors themselves attribute it largely to abort rate; with aborts excluded, the hit-ratio trend is not significant.\[2\] Matsumoto et al. 2024 is a mouse retinocollicular study whose "prediction" is a difference in group means across 7 axons, not a fitted branch-fate rule.

## TL;DR
- **No grade changes.** Under your scheme, no new paper reaches (d) or even retrospective held-out testing at any developmental interface. The only near-miss is a 2026 preprint on Purkinje cells in a mouse SCA1 model. It set conductances from measured transcript ratios and then tested the model, which was your B1(iii) request, and the test failed: simulated firing was 1.88× wild type, unlike the real knock-in cells.
- **The Avitan erratum is harmless, but the claim is weaker than you recorded.** The erratum only fixes a missing panel in Figure 2. The individual-differences result (Figure 4J) uses n = 9 fish at 5 dpf. Hit ratio with aborts excluded gives r² = 0.19, p = 0.13, and the authors attribute the link "largely" to abort rate. Treat it as grade (a) and fragile.
- **Saturation was not reached in any area.** I ran 18 web searches in total; the search budget ran out at 18 calls, and a 19th was refused. Almost every search still returned at least one new relevant primary paper. The conclusions below are therefore lower bounds on what exists, not a census.

## 1. Saturation statement (per area)

| Area | Searches run | Did returns go to zero? | Judgement |
|---|---|---|---|
| Part A (forward citations) | 4 web searches (Shiu; Mortimer; Wen; connectome-model follow-ups), plus PubMed metadata and full text for Matsumoto | No. Each search surfaced at least one citing paper not on your list. | **Not saturated.** I had no true forward-citation index (Scopus, WoS or Google Scholar "cited by" were not available to me). I found citing papers through topic searches that quote the seed. Ruthazer 2006 got no dedicated search, only indirect coverage. |
| Part B1 (patch-seq) | 3 | No. The 2025–2026 preprints were still turning up new items. | **Not saturated.** |
| Part B2 (muscle models) | 3 | No. | **Not saturated.** |
| Part B3 (learning cohorts) | 5 (2 on the erratum) plus 1 subagent | No. The infant-EEG literature is large and I sampled only its surface. | **Not saturated.** |
| Part C1 (pruning vs elaboration) | 1 succeeded; 1 (human spines) refused by the budget | No. | **Not saturated.** The human spine question is unanswered in this sweep. |
| Part C2 (local translation) | 1 | No. | **Not saturated**, but the pattern below was consistent within what I found. |
| Part C3 (myoseptum) | 1 | No. | **Not saturated.** |

**Read in full text:** Matsumoto et al. 2024 (full PMC text). The Avitan 2020 erratum and the corrected Avitan PDF were read in full by my subagent; the Figure 4 graphic itself was not text-extracted. **Everything else was read as abstracts or search-result extracts only.** That includes every paper in the table except those three.

## 2. New primary papers found

Grades follow your scheme: (a) correlation; (b) group effect of a manipulation; (c) quantitative response function; RHO = retrospective held-out; (d) prospective. Interfaces: I1 expression → intrinsic electrophysiology; I2 spike train → synaptic transmission; I3 activity/synapse state → axon branch fate; I4 cue/gradient → growth-cone guidance; I5 motor-neuron activity → force/movement; I6 circuit → behaviour/learning. This mapping of your "six interfaces" is my reading of the brief.

| Citation | DOI / PMID | Species, age | Sample size | Quantitative relationship (as reported) | Grade | Interface |
|---|---|---|---|---|---|---|
| Matsumoto, Barson, Liang & Crair 2024 Science 385:eadh7814 (full text read) | 10.1126/science.adh7814 / 39146415 | Mouse, P8–9, retinocollicular axons in superior colliculus\[3\] | 7 axons from 7 animals (axon–wave correlation); 6 from 6 (postsynaptic); 4 from 4 (iGluSnFR3); 2-h windows | Mean correlation between axon firing and retinal waves: added branches 0.42 ± 0.01, stable 0.34 ± 0.01, eliminated 0.26 ± 0.03. Post-synaptic version: 0.57 / 0.52 / 0.44. 100% of new branch points sit at glutamate release sites, but only 7.7 ± 3.8% of release sites sprout. Sparse β2 knockout: synchrony 0.14 vs 0.91; arbor ellipse 0.037 vs 0.023 mm² (n = 6 vs 5); elimination up, addition unchanged. MK-801 abolishes the correlation–fate relation.\[3\]\[4\]\[5\] | (a) + (b); no fitted fate probability, no held-out test | I3 |
| Meyer & Smith 2006 J Neurosci 26:3604–3614 | J Neurosci 26(13):3604 | Zebrafish, 3 dpf RGC axons in tectum | Abstract-level; n not extracted | Nascent branch lifetimes fit a single exponential, mean 19 min. Only 17% of new branches persist ≥ 3 h. Branches without Syp:GFP puncta are almost all eliminated within ~1 h.\[6\]\[7\] | (a), plus a descriptive rate fit | I3 |
| Alsina, Vu & Cohen-Cory 2001 Nat Neurosci (synaptobrevin-GFP, BDNF) | not extracted | Xenopus tadpole RGC axons | not extracted | Eliminated branches: 9.18 ± 1.0% with clusters vs 14.96 ± 1.0% without; most new branches arise at sites with synaptic clusters\[8\] | (a); BDNF arm (b) | I3 |
| Chalmers, Kita, Scott & Goodhill 2016 PLoS Comput Biol (quantitative analysis of axonal branch dynamics) | 10.1371/journal.pcbi.1004813 / 26998842 | Zebrafish RGC axons | not extracted | Birth–death (continuous-time Markov) model: branch birth rate rose over time as the axon neared its termination zone, with "no significant change in the death rate". TTX "slightly increased the death rate, without a detectable change in the birth rate". Simulations from the fitted rates "closely match the data", but these are in-sample matches, not held-out tests. | (c)-like descriptive rate model; not an input–output function | I3 |
| Mortimer et al. (Goodhill lab) "Optimality and saturation in axonal chemotaxis", Neural Comput 2013 | PMID 23339614 | Rat DRG explants (NGF), in vitro | not extracted | Response rose linearly with gradient steepness for very shallow gradients, as the 2009 Bayesian model predicts, **but saturated for steeper gradients**.\[9\] This is a limit on the 2009 function from the same lab. | (c); partial contradiction | I4 |
| Mortimer et al. 2010 PNAS "Axon guidance by growth-rate modulation" | PNAS 107:5202 | Rat DRG, in vitro | not extracted | Extends the 2009 SNR model into a biased random walk; guided growth without immediate biased turning\[10\] | (c), same lab, model extension | I4 |
| Wong et al. 2017 Neuron "RNA docking and local translation regulate site-specific axon remodeling in vivo" | not extracted | Xenopus RGC axons in vivo | not extracted | Acute translation inhibition (CHX, anisomycin) does **not** affect optic-tract navigation. Axonal β-actin morpholino reduces new-branch emergence in the tectum.\[11\]\[12\] | (b) | I4 / I3 |
| Yoon et al. 2012 Cell (local Lamin B2 synthesis) | Cell S0092-8674(12)00080-3 | Xenopus RGC axons in vivo | not extracted | Axon-specific lb2 morpholino: **no guidance defect**, but axon degeneration within 2 days\[13\] | (b), negative for guidance | I4 |
| Gaynes et al. 2015 PLoS One (Igf2bp1) | PMC4556669 | Zebrafish RGCs in vivo | not extracted | The β-actin 3′UTR drives local Kaede translation in growth cones in vivo. Igf2bp1 knockdown reduces outgrowth and tectal coverage.\[14\] **Not acute and not axon-specific.** | (b) | I4 |
| Zhong et al. 2012 J Neurosci 32:4426–4439 (chodl) and Sleigh et al. 2019 Cell Rep (chodl–ColXIXa1) | 10.1523/JNEUROSCI.5179-11.2012 / 22457492 | Zebrafish embryo CaP | not extracted | Knockdown "induces arrest or stalling of motor axon growth at the horizontal myoseptum", and chodl overexpression rescues it. The one-third figure is in the J Neurosci full text, not the abstract: "almost one-third of the CaP motor axons appear to be completely arrested" in morphants. Approach velocity is normal; stall duration is prolonged. | (b) | I4 |
| Jing et al. 2009 Neuron (Wnt11r–unplugged/MuSK) | PMID 19285469 | Zebrafish embryo | not extracted | wnt11r morpholino phenocopies unplugged (stall, branching, loss of AChR prepattern). Dominant-negative Dsh in adaxial fibres dorsal to the choice point causes unplugged-like defects.\[15\] | (b) | I4 |
| Zhang et al. 2004 (unplugged = MuSK); "Temporal and spatial requirements of unplugged/MuSK", PLoS One 2010 | PMID 15543140; PLoS One e8843 | Zebrafish embryo | not extracted | The SV1 isoform drives pathfinding **independently of rapsyn**. Heat-shock rescue works only at or before the 15-somite stage; at ≥ 20 somites it fails.\[16\]\[17\] | (b), with a temporal window | I4 |
| Schweitzer et al. 2005 Dev Dyn (tenascin-C) | Dev Dyn 2005 | Zebrafish embryo | not extracted | Tenascin-C immunoreactivity at the myoseptum is absent in unplugged but present in stumpy/topped, where axons stall\[18\] | (a)/(b) | I4 |
| Hamaide et al. 2020 eLife 9:e49941 | 10.7554/eLife.49941 / 32196456 | Zebra finch; MRI at 20, 30, 40, 65, 90, 120, 200 dph | 14 juvenile males (longitudinal) | Structural MRI properties of a left secondary auditory area at 20 dph, before vocal practice, correlate with later song-copy accuracy. Effect sizes not extracted. Data on Dryad.\[19\]\[20\]\[21\] | (a), prospective correlation; not RHO | I6 |
| Vallentin et al. 2016 Science (inhibition protects song segments) | 10.1126/science.aad3023 | Zebra finch juveniles | not extracted | Maturation of tutor-song-evoked inhibition onto HVC premotor neurons correlates with learning progress, not age\[22\] | (a), concurrent not prospective | I6 |
| Caillet et al. 2023 PLoS Comput Biol (motor-neuron-driven model) | 10.1371/journal.pcbi.1011606 | Adult human tibialis anterior | not extracted | HD-EMG-decoded motor-neuron spike trains drive a population of Hill-type motor-unit actuators. Predicted force is compared with force estimated from joint torque plus bipolar EMG. Accuracy depends on decomposition quality.\[23\]\[24\] | (c) / RHO-like; validation target not fully independent | I5 |
| Caillet et al. 2022 PLoS Comput Biol (complete motor-neuron pool) | 10.1371/journal.pcbi.1010556 | Adult human TA | datasets DTA35 etc. | Force from reconstructed pool spike trains vs measured: r² = 0.95, nRMSE = 11% (DTA35)\[25\] | (c) / RHO-like | I5 |
| "JiSuJi" virtual muscle, bioRxiv 2025 | 10.1101/2025.06.16.659528 | "Small animal" (species not confirmed in what I read) | not extracted | A chemomechanical finite-element model predicts isometric force from naturalistic spike trains; the authors say it outperforms existing models. **Preprint.**\[26\] | (c) | I5 |
| Zebrafish escape-swim model, iScience 2025 | 10.1016/j.isci.2025.112056 | Zebrafish 5 dpf | not extracted | Simulations driven by **recorded body kinematics** match measured distance and velocity across 0.83–15 mPa·s.\[27\] It is not driven by neural activity. | Consistency check; does not meet B2(iii) | I5 |
| "Ion-channel transcript loss and variable firing in SCA1 Purkinje cells", bioRxiv 2026 | 10.64898/2026.11.22.768239 | Mouse SCA1 knock-in | 200 parameter sets | KI/WT transcript ratios applied as conductance scalings in a published Purkinje model gave median firing 1.88× WT, **unlike real KI cells**.\[28\] Expression-set model **failed**. | Forward test on existing data, negative | I1 |
| Nandi et al. (Allen) single-neuron models | bioRxiv 2020.04.09.030239 | Adult mouse cortex | > 230 cells | Conductance differences between model classes correlate with scRNA-seq differences (Pvalb, Sst, Htr3a; Nr5a1, Rbp4)\[29\] | (a), class-level | I1 |
| Human DRG patch-seq, bioRxiv 2025 | 10.1101/2025.03.25.645367 | Adult human DRG | 228 cells recorded; 139 pass seq QC; 56 pass both | 3 E-types mapped to T-types (C-PEP etc.)\[30\] | (a) | I1 |
| Trpc4 lumbosacral spinal neurons (bladder gating) | PMC12425005 | Mouse spinal interneurons (not motor neurons) | 122 recorded; patch-seq subset | Patch-seq used only for transmitter identity\[31\] | (a) | I1 |
| Human neocortical glutamatergic multimodal profiling, bioRxiv 2026 | 10.64898/2026.01.08.698257 | Adult human cortex | > 650 L2/3 IT patch-seq cells | Supertype ↔ laminar/morphoelectric features\[32\] | (a) | I1 |
| scRNA-seq of larval zebrafish spinal cord (Brehm lab), eLife 2023 | 10.7554/eLife.89338 | Zebrafish 4 dpf | dissociated cells (not patch-seq) | PMn vs SMn transcriptome differences in channel and release genes, consistent with known electrophysiology\[33\]\[34\] | (a), qualitative | I1 / I2 |
| Infant visual statistical learning, longitudinal EEG (Dev Cogn Neurosci 2026) | ScienceDirect S187892932600040X | Human infants 3, 6, 9 months (postnatal) | 30 / 27 / 23 | Frequency-tagging learning index rises by 9 months and becomes "predictive of behaviour" (looking time)\[35\] | (a), concurrent; not a later learning rate | I6 |
| HL/LL-autism infant EEG statistical learning, eLife (reviewed preprint) | elifesciences 109901 | Human infants, first 2 years | not extracted | Entrainment and word-segmentation indices associate with verbal outcomes at 18–20 months in LL infants\[36\]\[37\] | (a); outcome is vocabulary, not learning rate | I6 |
| Forest et al. 2025 Dev Sci | 10.1111/desc.13570 | Human infants (African cohort) | 183 at EEG visit | Caregiver vocal predictability predicts the infant's EEG statistical-learning index ~5 months later\[38\] | (a); here the brain measure is the *outcome* | I6 |

## 3. Does this sweep change each interface's grade?

**I1 Expression → electrophysiology: stays at (c) / retrospective held-out.** Ceilings remain cross-validated R² ≈ 0.17–0.38 in adult mouse cortex.
- I found no patch-seq in spinal motor neurons, none in zebrafish, and none in developing tissue beyond Gao 2025.
- The only B1(iii)-type test I found (expression set → conductance model → tested) is the 2026 SCA1 preprint, and it failed. This favours the view that degenerate conductance combinations make "set from expression" unreliable.
- I found no prospective test.

**I2 Spike train → synaptic transmission: stays at (c) at one age.**
- Papers citing Wen 2016 that I found extend the framework to the rapsyn-deficient *twister* fish (slowed reloading, more depression; Wen et al. 2016 J Neurosci) and to PMn vs SMn release (PNAS 2020; SMn facilitate, low and variable quantal content).\[39\]\[40\]
- I found none that used the 43.1 ms / 2.65 s recovery and Hill slope 2.6 to predict responses to arbitrary spike trains, and none that remeasured them at other ages.

**I3 Activity/synapse → branch fate: stays at (a) + (b).**
- Matsumoto 2024 is the strongest mammalian in vivo evidence: correlation plus three manipulations.\[3\] But n = 7 axons over 2 h, and it reports differences in group means, not a per-branch probability.
- No study turned Ruthazer-type punctum state into a fitted fate probability tested on held-out axons. Not found.

**I4 Cue → guidance: stays at (c), in vitro only.**
- Mortimer 2009 has been extended and partly bounded by its own lab: it saturates at steeper gradients.\[9\]
- I found no independent lab, new cue or in vivo single-growth-cone test.
- The local-translation literature (C2) weakens any claim that cue-triggered synthesis is needed for guidance in vivo.

**I5 Neural activity → force: stays at (c) / retrospective held-out, adult only.**
- The Caillet models add human motor-unit-resolution forward simulations (r² = 0.95, nRMSE 11% in one dataset). Their validation force is partly EMG-derived, so the test is not fully independent.\[25\]\[41\]
- Developing animal: not found.
- Zebrafish model driven by neural activity and validated on swimming: not found. The 2025 iScience model is driven by kinematics.
- 76 vs 300 mN/mm²: I found no reconciliation (see section 4).

**I6 Circuit → behaviour/learning: Shiu stays the only (d); the developmental-learning arm stays (a) and gets weaker.**
- Every Shiu follow-up I found reproduces the model computationally or modifies it: a sparsification study, a fit to spontaneous activity, and an odour-learning extension that reproduced 8 of 13 benchmarks fully, 3 partly and failed 2.\[42\] All are 2025–2026 preprints.\[43\]\[44\]\[45\]\[46\]
- The tested companion predictions (Sapkal et al. 2024) come from the same consortium.\[47\]
- I found no independent experimental test of a Shiu prediction and no vertebrate or developing-brain equivalent.
- For learning cohorts: no replication of Roberts 2010. Hamaide 2020 is a new prospective correlation (n = 14).\[20\] For human infants, I found no study where an early brain measure predicts an individually measured later learning *rate*; studies predict vocabulary, IQ or Bayley scores instead. Not found.

## 4. Contradictions and downgrades of items listed as "known"

1. **Avitan et al. 2020 (I6), downgraded.**
   - The erratum (DOI 10.1016/j.cub.2020.08.009) reads in full: Figure 2 "panel I was inadvertently omitted… original panel J was then labeled as panel I, original panel K as panel J, and there was no panel K… This error has now been corrected online." Nothing else changed.\[48\] It **does not touch** the individual-differences claim.
   - That claim is Figure 4J. In the published version it uses **n = 9** fish at 5 dpf, not the n = 7 of the preprint.\[2\]
   - The text gives no r or p for 4J; they are only in the figure graphic, which I could not verify.
   - Abort ratio correlates significantly (negatively) with decoding.\[2\]
   - Hit ratio with aborts excluded is **non-significant** (Fig. S3C: r² = 0.19, p = 0.13). The authors write that the link "could largely be attributed to changes in the abort rate". It holds only for prey at ≥ 45°, and causality is not shown.\[2\]
   - The abstract's "individual differences in decoding can predict each fish's hunting success" overstates its own data.\[49\]
2. **Matsumoto 2024 (I3), corrected.**
   - It is mouse **retinocollicular**, not thalamocortical or retinotectal.\[3\]
   - The abstract's "predicts whether the branch will be added, stabilized, or eliminated" means mean correlations differ across categories (0.42 / 0.34 / 0.26).\[3\] Extended and retracted branches did not differ from stable ones.\[3\]
   - There is no per-branch classifier and no held-out test, and the authors call the model untested ("Further experiments are required").\[3\]
3. **Mortimer 2009 (I4), bounded.** The same lab found responses saturate for steeper gradients, so the fitted function is valid only in the shallow-gradient regime.\[9\]
4. **Roberts 2010 (I6), citation drift.** A 2025 J Neurosci paper on Area X spiny neurons cites Roberts as showing "a higher number of spines and larger spine size correlate with a greater capacity for song learning". The Roberts abstract says pre-tutoring spine *turnover* correlated.\[50\]\[51\] Treat secondary paraphrases with caution.
5. **Shiu 2024 (I6), scope.** All 164 tests were run by the authoring consortium.\[52\] A 2025 review calls the model's success "chiefly a statement about signal routing" because neuron parameters are uniform with one global synaptic scale.\[53\] The 91% figure still stands.\[47\]\[52\]
6. **Muscle stress (I5).**
   - Martin et al. 2015 (J Appl Physiol 119:799–806): whole-body tetanic force at 180 Hz was 9.1 mN at 4 dpf and 10.8 mN at 5 dpf. Divided by an immunohistologically estimated area, it gives "∼300 mN/mm²", which the authors call "similar to fully developed adult mammalian skeletal muscle".
   - Mead et al. 2020 (Biophys J 119:806–820), 5-dpf intact tails: 76 ± 3 mN/mm², with sarcomere-length control and a CSA of 2.18 × 10⁻² mm². The authors note that "contractile stress is relatively low".
   - No paper I found reconciles them. Your "normalization artefact" reading is plausible but untested in the literature I reached.
7. **C3 and the Panzer r = 0.91.** The unplugged SV1 pathfinding function is rapsyn-independent, and sofa potato fish (no AChR) pathfind normally.\[15\]\[17\] Together these suggest AChR prepattern clusters are a *co-output* of MuSK signalling, not the guidance cue. The bearing–turn correlation is then real but non-causal, which is consistent with your dispensability finding.

## 5. Answers to Part C questions

**C1 Pruning vs elaboration.**
- The in vivo single-arbor data I found support **continuous high turnover with selective stabilization**, not global exuberance followed by pruning:
  - Xenopus: "average lifetime of branches was about 10 min", and "an average of 50% of the total branch length in the arbor was remodeled within 8 h" (Witte, Stier & Cline 1996, J Neurobiol 31:219–234).
  - Zebrafish: lifetime 19 min, 17% of branches persist ≥ 3 h (Meyer & Smith 2006).\[7\]
  - Mouse: ongoing addition and elimination in 2-h windows (Matsumoto 2024).\[3\]\[4\]
- Matsumoto's sparse β2 knockout *raised* elimination with unchanged addition, giving fewer branches but a *larger* arbor area.\[3\] Branch number and arbor spread therefore come apart, which matches Dhande 2011 (larger β2⁻/⁻ arbors).
- Rates were measured, but no study fitted a model that predicts final arbor shape from those rates and tested it.
- Dendritic spines and human cortex: **not found in this sweep** (search refused by budget). The human spine-overproduction claim (Petanjek et al. 2011 PNAS) was not verified here.

**C2 Local translation needed in vivo.**

| Result | Study | System and manipulation | Outcome |
|---|---|---|---|
| Negative | van Horck 2018 | Tctp, acute | No effect on guidance in vivo\[12\] |
| Negative | Yoon 2012 | Lamin B2, axon-specific morpholino | No guidance defect, but degeneration\[54\] |
| Negative | Wong 2017 | Global acute CHX/anisomycin, Xenopus | No effect on optic-tract navigation\[11\] |
| Positive, for branching | Wong 2017 | Axonal β-actin knockdown | Reduced terminal branching\[12\] |
| Positive, for branching | Shigeoka 2019; Cagnetta 2019 (via a 2023 J Neurosci review) | Ribosomal-protein (CUIC) and PERK/eIF2α pathways | Required for terminal branching, not guidance\[55\] |
| Positive, not axon-specific | Gaynes 2015 | Igf2bp1 knockdown | Reduced outgrowth\[56\] |
| Positive, secondary citation only | Brittis et al. 2002, cited by Yoon 2012 | Local EphA2 translation, chick commissural axons | Midline crossing\[57\] |
| Positive, not verified | Bellon 2017 | miR-182 | Guidance (not checked here)\[55\] |
| Not a local product | Poulopoulos 2019 | mTOR, a regulator rather than a locally synthesized protein | Callosal extension\[55\] |

The balance: acute, specific, axon-local inhibition has repeatedly **failed** to disrupt long-range guidance in vivo, while terminal **branching** depends on it reproducibly. Given the r = 0.014 RNA–protein decoupling, treat "local translation drives guidance" as unsupported in vivo.

**C3 Myoseptum.**
- Besides chodl, removing these blocks or derails CaP passage at the choice point:
  - **unplugged/MuSK** acting in adaxial cells (shown by chimeras);\[17\]\[58\]
  - **Wnt11r**;\[15\]
  - dominant-negative Dsh in adaxial fibres dorsal to the choice point;\[15\]
  - the **stumpy** and **topped** mutants (stall at the myoseptum).\[18\]
- What MuSK quantitatively sets in muscle:
  - a central AChR prepattern, which is dispensable for guidance;\[15\]
  - a myoseptal ECM change, with tenascin-C lost in unplugged;\[18\]
  - a required time window between the 15- and 20-somite stages.\[16\]
- No dose-response or spatial profile of the guidance-relevant MuSK output was found.

## 6. Highest-value next step per interface

- **I1:** Patch-seq of zebrafish primary vs secondary motor neurons at 3–5 dpf, with a preregistered expression → conductance model scored on newly recorded cells. This would be the first developmental, spinal and prospective test.
- **I2:** Paired CaP–muscle recordings at several ages (e.g., 2, 3, 5, 7 dpf). Drive them with naturalistic and Poisson spike trains and score the Wen two-site model's predictions, preregistered.
- **I3:** Reanalyse Matsumoto's single-axon data, or collect longer in vivo imaging. Fit a logistic branch-fate model (local wave correlation plus nearby release-site density) and score it on held-out axons and animals.
- **I4:** Test the Mortimer function in vivo by measuring endogenous gradient steepness and concentration around single zebrafish or Xenopus growth cones, against turning bias.
- **I5:** Record motor-neuron or ventral-root activity and tail force from the same larvae under Mead's sarcomere-controlled preparation and under Martin's whole-larva preparation. This directly resolves 76 vs 300 mN/mm² and gives a developmental neural → force dataset.
- **I6:** Reanalyse the Hamaide 2020 Dryad MRI/song dataset with held-out birds now.\[59\] Then run a preregistered, adequately powered (n ≫ 14) zebra finch replication of Roberts 2010 using pre-tutoring spine turnover. An independent lab's test of Shiu-model predictions is the other highest-value item.

## Caveats
- Many 2025–2026 items are preprints (bioRxiv or arXiv) and are not peer-reviewed.
- Sample sizes for most table entries were not available from abstracts and are marked "not extracted" rather than guessed.
- Human ages: Hamaide, the infant EEG studies and Forest 2025 report postnatal ages, so no conversion applies. No human fetal patch-seq study was found.
- My lack of a citation index means "not found" in Part A is weaker evidence than in Parts B and C.

## Sources

1. <https://profiles.wustl.edu/en/publications/erratum-behavioral-signatures-of-a-developing-neural-code-current>
2. <https://www.goodhill.org/pub/avitan20.pdf>
3. PubMed
4. [Hebbian instruction of axonal connectivity by endogenous correlated spontaneous activity - PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12148345)
5. [Hebbian instruction of axonal connectivity by endogenous correlated spontaneous activity](https://www.science.org/doi/10.1126/science.adh7814)
6. [Evidence from In Vivo Imaging That Synaptogenesis Guides the Growth and Branching of Axonal Arbors by Two Distinct Mechanisms](https://www.jneurosci.org/content/26/13/3604)
7. [Cellular/Molecular Evidence from In Vivo Imaging That Synaptogenesis](https://www.jneurosci.org/content/jneuro/26/13/3604.full.pdf)
8. [(PDF) Visualizing synapse formation in arborizing optic axons in vivo: dynamics and modulation by BDNF](https://www.researchgate.net/publication/11757195_Visualizing_synapse_formation_in_arborizing_optic_axons_in_vivo_dynamics_and_modulation_by_BDNF)
9. [Optimality and saturation in axonal chemotaxis - PubMed](https://pubmed.ncbi.nlm.nih.gov/23339614/)
10. [Axon guidance by growth-rate modulation](https://pnas.org/content/107/11/5202)
11. [Article RNA Docking and Local Translation Regulate Site-](<https://www.cell.com/neuron/pdf/S0896-6273(17)30638-4.pdf>)
12. [RNA Docking and Local Translation Regulate Site-Specific Axon Remodeling In Vivo](https://www.researchgate.net/publication/318772705_RNA_Docking_and_Local_Translation_Regulate_Site-Specific_Axon_Remodeling_In_Vivo)
13. [Local Translation of Extranuclear Lamin B Promotes Axon Maintenance: Cell](<https://www.cell.com/fulltext/S0092-8674(12)00080-3>)
14. [The RNA Binding Protein Igf2bp1 Is Required for Zebrafish RGC Axon Outgrowth In Vivo](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4556669/)
15. [Wnt signals organize synaptic prepattern and axon guidance through the zebrafish unplugged/MuSK receptor - PubMed](https://pubmed.ncbi.nlm.nih.gov/19285469/?dopt=Abstract)
16. [Temporal and Spatial Requirements of unplugged/MuSK](https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0008843&type=printable)
17. [Zebrafish unplugged reveals a role for muscle-specific kinase homologs in axonal pathway choice - PubMed](https://pubmed.ncbi.nlm.nih.gov/15543140/)
18. [Tenascin‐C is involved in motor axon outgrowth in the trunk of developing zebrafish - Schweitzer - 2005 - Developmental Dynamics - Wiley Online Library](https://anatomypubs.onlinelibrary.wiley.com/doi/10.1002/dvdy.20525)
19. [In vivo assessment of the neural substrate linked with vocal imitation accuracy](https://elifesciences.org/articles/49941)
20. [In vivo assessment of the neural substrate linked with vocal imitation accuracy - PubMed](https://pubmed.ncbi.nlm.nih.gov/32196456/)
21. [In vivo assessment of the neural substrate linked with vocal imitation accuracy](https://zenodo.org/records/5035898)
22. [Inhibition protects acquired song segments during vocal learning in zebra finches](https://www.science.org/doi/10.1126/science.aad3023)
23. [Motoneuron-driven computational muscle modelling with motor unit resolution and subject-specific musculoskeletal anatomy - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10729998/)
24. [Motoneuron-driven computational muscle modelling with motor unit resolution and subject-specific musculoskeletal anatomy](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011606)
25. [Estimation of the firing behaviour of a complete motoneuron ...](https://journals.plos.org/ploscompbiol/article/file?id=10.1371/journal.pcbi.1010556&type=printable)
26. [JiSuJi, a virtual muscle for small animal simulations, accurately predicts force from naturalistic spike trains](https://www.biorxiv.org/content/10.1101/2025.06.16.659528.full.pdf)
27. [Modeling zebrafish escape swim reveals maximum neuromuscular power output and efficient body movement adaptation to increased water viscosity: iScience](<https://www.cell.com/iscience/fulltext/S2589-0042(25)00316-5>)
28. [Ion-channel transcript loss and variable firing in SCA1 Purkinje cells: a modelling test](https://www.biorxiv.org/content/10.64898/2026.11.22.768239v1.full.pdf)
29. [Single-neuron models linking electrophysiology, morphology and transcriptomics across cortical cell types](https://www.biorxiv.org/content/10.1101/2020.04.09.030239v1.full)
30. [1 Multimodal profiling of human sensory neurons links electrical 1](https://www.biorxiv.org/content/10.1101/2025.03.25.645367v2.full.pdf)
31. [A Spinal Circuit for Modular Gating of Organ Somatosensation - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12425005/)
32. [Human Neocortical Glutamatergic Neurons Revealed Through Multimodal Profiling](https://www.biorxiv.org/content/10.64898/2026.01.08.698257v2.full)
33. [Single cell RNA-seq analysis of spinal locomotor circuitry in larval zebrafish](https://elifesciences.org/reviewed-preprints/89338v2/reviews)
34. [Single-cell RNAseq analysis of spinal locomotor circuitry in larval zebrafish](https://elifesciences.org/articles/89338)
35. [Untangling brain and behavioural measures of visual statistical learning: A longitudinal study in infancy - ScienceDirect](https://www.sciencedirect.com/science/article/pii/S187892932600040X)
36. [Infants at high and low likelihood for autism show different EEG developmental trajectories in speech tracking and statistical learning - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13592813/)
37. [Infants at high and low likelihood for autism show different EEG developmental trajectories in speech tracking and statistical learning](https://elifesciences.org/articles/109901v1)
38. [Early Caregiver Predictability Shapes Neural Indices of Statistical Learning Later in Infancy - Forest - 2025 - Developmental Science - Wiley Online Library](https://onlinelibrary.wiley.com/doi/10.1111/desc.13570)
39. [Fatigue in Rapsyn-Deficient Zebrafish Reflects Defective Transmitter Release](https://www.jneurosci.org/content/36/42/10870)
40. [Primary and secondary motoneurons use different calcium channel types to control escape and swimming behaviors in zebrafish](https://www.pnas.org/doi/abs/10.1073/pnas.2015866117)
41. [Motoneuron-driven computational muscle modelling with motor unit resolution and subject-specific musculoskeletal anatomy](https://www.biorxiv.org/content/10.1101/2023.06.03.543552v2.full.pdf)
42. [How sparse can a fly-brain model be? Connection strength, wiring placement, network state and task jointly determine function-preserving compression of the Drosophila connectome](https://www.biorxiv.org/content/10.64898/2026.09.19.752860v2.full.pdf)
43. [Connectome-constrained modeling identifies neurons and synapses that sustain spontaneous activity in Drosophila](https://www.biorxiv.org/content/10.64898/2026.08.21.745055v1.full)
44. [GitHub - Bediiss/drosophila: A virtual Drosophila driven by a leaky integrate-and-fire model of the MaleCNS v1.0 connectome (escape circuit: LC4/LPLC2 -\> Giant Fiber -\> motor) · GitHub](https://github.com/Bediiss/drosophila)
45. [GitHub - Kisame76/drosophila-brain-mlx: Shiu et al.'s Drosophila brain model (leaky integrate-and-fire) on Apple Silicon with MLX and Metal: FlyWire v630 and MaleCNS v1.0 connectomes, upstream-compatible run\_exp, checked against Brian2, 0.29 s per biological second on an M4 Pro, and a degree-preserving shuffled-connectome control. · GitHub](https://github.com/Kisame76/drosophila-brain-mlx)
46. [Specific, cumulative and reversible odour learning in a whole-brain connectome model of Drosophila](https://arxiv.org/pdf/2611.09930)
47. [State of Brain Emulation Report 2025](https://arxiv.org/pdf/2510.15745)
48. [Behavioral Signatures of a Developing Neural Code](https://sciencedirect.com/science/article/pii/S0960982220311635)
49. [Behavioral Signatures of a Developing Neural Code - PubMed](https://pubmed.ncbi.nlm.nih.gov/32710821/)
50. [Rapid spine stabilization and synaptic enhancement at the onset of behavioural learning - PubMed](https://pubmed.ncbi.nlm.nih.gov/20164928)
51. [Change of Spiny Neuron Structure in the Basal Ganglia Song Circuit and Its Regulation by miR-9 during Song Development - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12268974/)
52. [A leaky integrate-and-fire computational model based on the connectome of the entire adult Drosophila brain reveals insights into sensorimotor processing - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC10187186/)
53. [Connectomes as Structural Priors for Embodied Control: Lessons from Digital Drosophila](https://www.mdpi.com/2313-7673/11/11/835)
54. [Local Translation of Extranuclear Lamin B Promotes Axon Maintenance](<https://www.cell.com/cell/pdf/S0092-8674(12)00080-3.pdf>)
55. [Control of Selective mRNA Translation in Neuronal Subcellular Compartments in Health and Disease](https://www.jneurosci.org/content/43/44/7247)
56. [The RNA Binding Protein Igf2bp1 Is Required for Zebrafish RGC Axon Outgrowth In Vivo](https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0134751)
57. [Local Translation of Extranuclear Lamin B Promotes Axon Maintenance](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC3314965/)
58. [Zebrafish topped is required for ventral motor axon guidance](https://www.researchgate.net/publication/8384178_Zebrafish_topped_is_required_for_ventral_motor_axon_guidance)
59. [In vivo assessment of the neural substrate linked with vocal imitation accuracy - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7083600/)
