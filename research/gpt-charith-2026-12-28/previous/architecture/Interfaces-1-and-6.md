# Experimental Evidence for Two Missing Interfaces in a Developmental Neural Model Cascade: mRNA → Local Protein (Interface 1) and Experience Dose → Durable Connectivity or Learning (Interface 6)

Neither interface has grade-(d) evidence in the developmental literature I could reach. Interface 1 has only a handful of grade-(c) kinetic parameters and no empirical transfer function from transcript level to local protein output. The most direct developmental test (growth cones of P3 mouse callosal axons) found that mRNA enrichment does not predict protein enrichment (r = 0.014). Interface 6 has real grade-(c) dose–response functions, but almost all of them measure visual acuity or map shift. None measures synapse number or arbor size as a function of experience dose. Anatomical connectivity data exist only as coarse two- or three-level duration comparisons, which is grade (b).

## TL;DR
- **Interface 1 (mRNA → local protein):** I found no developmental paper that fits a dose–response between local transcript copy number and local protein copy number. The best usable numbers are kinetic constants from cultured neurons (P0–1 rat). Examples: a translation rate of 0.021 proteins/s per CaMKIIα mRNA; dendritic mRNAs that yield about 1.22× as much protein as somatic mRNAs; elongation of about 4 codons/s; and 10–20 β-actin translation events/min per Xenopus growth cone. The one direct developmental test (Poulopoulos 2019) found essentially zero correlation between growth-cone mRNA enrichment and protein enrichment. BICCN/BCDC and Allen hold no paired expression-and-protein data. Their Patch-seq (expression + physiology) data come from adult mice (P45–P70) and adult human tissue.
- **Interface 6 (experience → durable change):** Grade-(c) functions exist, but they measure function rather than wiring. They include a linear occlusion dose–response in amblyopic children (0.1 logMAR per 120 h of patching; MOTAS), a bilinear critical-period function for congenital cataract (breakpoint 5.6 weeks), dose series of daily binocular exposure in kittens (2 h/day is protective), and an age-dependent decline in prism-induced map shifts in barn owls (≈43 µs in juveniles → 1–6 µs after 1 year). Anatomical outcomes (geniculocortical arbor length, map area) are available only at 2–4 duration or age levels.
- **Decision:** No paper I found reaches grade (d) for either interface. In my judgement, Interface 1 can be parameterised only as a mechanistic kinetic model with borrowed rate constants, not as an empirical mRNA→protein transfer function, and the growth-cone data argue against a simple proportional link. Interface 6 can be parameterised for function-level outputs (acuity, map shift) but not for synapse-level connectivity. Any synapse-level response function in the cascade would be an assumption rather than a fit to data.

## Key Findings

1. **Interface 1, no grade (d):** None of the papers examined tests a prediction against data collected afterwards. Fonkeu et al. 2019 describes itself as testing model predictions with new experiments. However, its "predictions" are bounds spanning roughly two orders of magnitude, taken from the literature. Its time-course prediction was compared with previously published data.\[1\] I do not award (d).
2. **Interface 1, grade (c) exists only as kinetic constants:**
   - per-mRNA translation rates
   - soma-vs-dendrite translation ratios
   - elongation rates
   - mRNA/protein half-lives
   - translation-event rates per growth cone

   None of these is a fitted function of local mRNA copy number in a developing axon or growth cone.
3. **Interface 1, a key negative result:** In developing (P3) mouse callosal growth cones, the growth-cone/soma enrichment of an mRNA does not predict the enrichment of its protein (r = 0.014 across 955 genes).\[2\] In my judgement, this is direct evidence against assuming that local protein scales with local mRNA during axon growth.
4. **Interface 1, BICCN/BCDC/Allen:**
   - No public BICCN/Allen dataset pairs transcript and protein measurements in the same neurons.\[3\]
   - Allen mouse Patch-seq (transcript + electrophysiology + morphology) comes from P45–P70 animals.\[4\]
   - Human Patch-seq comes from adult neurosurgical tissue.\[5\]
   - BICCN's developmental datasets are transcriptomic or epigenomic only.\[6\]

   The only developmental Patch-seq dataset I found (fetal macaque prefrontal cortex) is correlational (grade a) and links transcript levels to physiology, not to protein.\[7\]
5. **Interface 6, grade (c) exists but outputs are functional:** The best dose–response curves come from human children (occlusion hours → acuity; age at surgery → acuity), kittens (hours/day of binocular exposure → acuity), and barn owls (age at prism onset → map shift in µs).
6. **Interface 6, connectivity outputs reach only grade (b):** Geniculocortical arbor shrinkage after 4 d, 6–7 d and >5 weeks of monocular deprivation (MD) in kittens is the closest anatomical duration series. Deprived-eye arbors shrink similarly at all durations, and open-eye arbors expand mainly after prolonged MD.\[8\] Three levels cannot support a fitted time constant.
7. **Interface 6, no grade (d):** Several papers explicitly test prior theory (BCM predictions in kitten and mouse visual cortex). The predictions are qualitative and directional, and the timing of prediction relative to data is not cleanly established. I do not award (d).

## Details — Interface 1: mRNA level → local protein abundance

### Grade (c): quantitative rate constants (none is a transfer function from local mRNA copy number)

**Fonkeu Y, Kraynyukova N, Hafner AS, Kochen L, Sartori F, Schuman EM, Tchumatchenko T. How mRNA localization and protein synthesis sites influence dendritic protein distribution and dynamics. Neuron 2019;103(6):1109–1122.e7. DOI 10.1016/j.neuron.2019.06.022; PMID 31350097.**\[9\]
- *Species/stage:* Dissociated hippocampal neurons from postnatal day 0–1 Sprague-Dawley rats, imaged at DIV 18–21.\[1\] The 3′UTR-mutant data they re-analyse (Miller et al. 2002) come from mice, and I did not verify those animals' age.
- *Input:* Endogenous CaMKIIα mRNA puncta (FISH; 483 puncta on dendrites ≥100 µm, 21 neurons) as a function of dendritic distance, plus soma/dendrite mRNA fractions inferred from Miller et al.\[1\]
- *Output:* Endogenous CaMKIIα protein immunofluorescence along dendrites (20 neurons).\[1\]
- *Numbers:*
  - Fitted mRNA spatial decay constant λR = 0.0018 µm⁻¹ (95% CI 0.0008–0.0028), giving a derived mRNA transport velocity of 6.7 × 10⁻³ µm/s. Since moving granules travel at 4.0 × 10⁻² µm/s, this implies about 14% of mRNA is mobile at any time.\[1\]
  - Protein decay constant λP = 0.00223 µm⁻¹, giving a derived protein diffusion coefficient D = 0.24 µm²/s (range 0.09–1.63).\[1\]
  - Inputs taken from other papers: translation rate βP = 0.021 proteins/s per mRNA (from Wu et al. 2016); mRNA half-life 16 h; protein half-life 6.64 days; transcription rate 0.001 mRNA/s.\[1\]
  - Inferred from the Miller et al. data: 44.3% of CaMKIIα mRNA is dendritic but 60.6% of protein is dendritic. The dendritic-to-somatic translation ratio is TR = 1.22, i.e. each dendritic mRNA yields about 20% more protein than a somatic one.\[1\]
  - The model predicts the mRNA distribution equilibrates in about 20 h and the protein distribution in about 30 days. Shortening mRNA half-life from 16 h to 4 h cuts distal protein by about 50%.\[1\]
- *Grade:* **(c).** Fitted decay constants and derived rate parameters, with confidence intervals. **Not (d):** the "predictions" tested against the new FISH/immunofluorescence data were bounds computed from literature values. The translational-burst prediction was compared with already-published data (Zhang et al. 2008).\[1\] The TR = 1.22 figure is an algebraic inference from someone else's group-level data, not a direct measurement.
- *Verification:* Full text verified (author manuscript, including STAR Methods).
- *Relevance:* This is the closest thing to a usable Interface-1 module. It is a mechanistic PDE with measured or borrowed constants that maps a local mRNA distribution onto a local protein distribution.\[9\]\[10\] It covers one protein, in dendrites rather than growth cones, in mature cultures (DIV 18–21).

**Wu B, Eliscovich C, Yoon YJ, Singer RH. Translation dynamics of single mRNAs in live cells and neurons. Science 2016;352(6292):1430–1435. DOI 10.1126/science.aaf1084; PMID 27313041.**
- *Species/stage:* The Science author PDF describes "cultured primary hippocampal neurons by dual lentiviral infection"; the snippets I saw do not state the donor species or age. U2OS cells were also used. Reporter mRNA carries the β-actin 3′UTR, imaged with SINAPS (single-molecule imaging of nascent peptides).
- *Input:* A single reporter mRNA and its position in the dendrite.
- *Output:* Nascent-peptide signal per mRNA (initiation, elongation, bursting).
- *Numbers:*
  - In neurons, about 40% of mRNAs in proximal dendrites (<30 µm from soma) were translating, similar to glia. Significantly fewer were translating in distal dendrites (>100 µm); data from 53 dendrites in 19 neurons.\[11\]\[12\]
  - Fitted parameters reported in the paper: elongation 4.7 ± 0.6 amino acids/s; initiation rates of 1.3–2.9/min. The neuron live-imaging figure legend gives "T = 164 ± 24, initiation rate = 2.9/min" (T = ribosome residence time in seconds). Translation bursts lasted about 13 min in one condition and >120 min (constitutive) in another, and I could not confirm which cell type each burst figure comes from.
- *Grade:* **(c)** for per-mRNA rate constants. **(b)** for the proximal-vs-distal difference.
- *Verification:* Abstract and PubMed figure legends only.

**Glock C, Biever A, Tushev G, Nassim-Assir B, Kao A, Bartnik I, tom Dieck S, Schuman EM. The translatome of neuronal cell bodies, dendrites, and axons. PNAS 2021;118(43):e2113929118. DOI 10.1073/pnas.2113929118.**\[13\]
- *Species/stage:* Microdissected hippocampal CA1 somata vs neuropil from rodent slices. The companion paper (Biever et al. 2020, Science, DOI 10.1126/science.aay4991) states it used the adult rodent brain.\[14\] I could not confirm the age in Glock's Methods and believe it is adult, so treat the in vivo data as **probably out of scope**. Elongation rates were measured in hippocampal cultures from P0 rats, which are in scope.
- *Input:* mRNA abundance (RNA-seq) per compartment.
- *Output:* Ribosome footprints (Ribo-seq) and translational efficiency (TE) per compartment.
- *Numbers:*
  - More than 800 mRNAs have the neuropil (dendrites/axons) as their dominant source of translation.\[15\]
  - TE in neuropil vs somata: R² = 0.92 (P < 2.2e-16).\[15\]
  - The authors state that "most translational changes between compartments could be accounted for by differences in RNA abundance."\[15\]
  - Camk2a is translated with high efficiency and Syngap1 with low efficiency in both compartments.\[16\]
  - Neuropil-up and soma-up transcript sets share "a similar elongation rate of ∼4 codons per second," which the authors note is "within the range measured in other cell types (3 to 10 codons per second)" (harringtonine run-off in P0-derived cultures).
- *Grade:* **(a)** for the in vivo mRNA–footprint relationship (a correlation across genes). **(c)** for the elongation rate constant in culture.
- *Verification:* Partial full text, via my subagent up to Fig. 4 plus snippets. Methods (animal age) not verified.

**Ströhl F, Lin JQ, Laine RF, Wong HH, Urbančič V, Cagnetta R, Holt CE, Kaminski CF. Single molecule translation imaging visualizes the dynamics of local β-actin synthesis in retinal axons. Sci Rep 2017;7:709. DOI 10.1038/s41598-017-00695-7; PMID 28386060.**\[17\]
- *Species/stage:* Xenopus laevis retinal ganglion cell growth cones (eye primordia electroporated at stage 32–35), cultured.\[18\]\[19\]
- *Input:* Netrin-1 cue (no measured variation in mRNA dose). The reporter is Venus-β-actin with β-actin UTRs.\[18\]
- *Output:* Single-molecule translation events per growth cone.
- *Numbers:*
  - Baseline of 10–20 events/min per growth cone (about 15/min), with local event rates of 0–0.15 events/s.\[18\]
  - Netrin-1 roughly doubled the event number within the first minute, with a burst starting about 20 s after application and lasting about 30 s. Events shifted from the central domain to the periphery.\[18\]\[20\]
  - n = 16 growth cones per group; puromycin-sensitive.\[18\]
- *Grade:* **(c)** for the event rate, but **(b)** with respect to Interface 1. The rate is not normalised to mRNA copy number and comes from an over-expressed reporter, so it gives protein output per growth cone, not per transcript.
- *Verification:* Full text (via subagent).

### Grade (a)/(b): correlational or group-level only (reported because no (c) exists for these sub-questions)

**Poulopoulos A, Murphy AJ, Ozkan A, et al. Subcellular transcriptomes and proteomes of developing axon projections in the cerebral cortex. Nature 2019;565:356–360. DOI 10.1038/s41586-018-0847-y; PMID 30626971.**\[21\]
- *Species/stage:* Mouse callosal projection neurons labelled in utero at E15, with growth cones and somata sorted at P3.\[2\]
- *Input:* Growth-cone/soma mRNA enrichment (ΛR, RNA-seq).
- *Output:* Growth-cone/soma protein enrichment (ΛP, mass spectrometry), for 955 genes.\[2\]
- *Numbers:* The supplementary discussion states that the "correlation coefficient of ΛR to ΛP across the dataset is near zero (0.014)." TOP-motif transcripts make up about 80% of significantly growth-cone-enriched transcripts.\[2\]
- *Caveat:* The 0.014 compares enrichment ratios, not absolute copy numbers. An Extended Data figure plots absolute TPM vs LFQ within growth cones without giving a coefficient, and one main-figure legend says ΛR and ΛP "correlate."\[2\] The paper is therefore internally inconsistent in wording, though the numerical value is explicit.
- *Grade:* **(a)**, with a near-null result.
- *Verification:* Full text of the NIH author manuscript (via subagent).
- *My judgement:* This is the single most important Interface-1 finding for the user. It is developmental, it is in growth cones, and it argues that mRNA localisation is a poor proxy for local protein.

**Zappulo A, van den Bruck D, Ciolli Mattioli C, et al. RNA localization is a key determinant of neurite-enriched proteome. Nat Commun 2017;8:583. DOI 10.1038/s41467-017-00690-6; PMID 28928394.**\[22\]
- *Species/stage:* Neurons differentiated from mouse embryonic stem cells, separated into neurite and soma compartments.\[23\]
- *Input:* Neurite/soma mRNA enrichment (RNA-seq) and Ribo-seq.
- *Output:* Neurite/soma protein enrichment (mass spectrometry; pulsed-SILAC/QuaNCAT for new synthesis).
- *Numbers:* 303 of 661 neurite-enriched proteins (log2FC > 1, P < 0.05) are encoded by neurite-enriched mRNAs. This is roughly half, and the authors call it a "key determinant."\[24\]
- *Grade:* **(a)**.
- *Verification:* Abstract and full-text snippets.
- *Note:* This conflicts in emphasis with Poulopoulos (r ≈ 0). The difference may reflect the cell system (ESC-derived neurites vs in vivo growth cones) and the analysis (overlap of thresholded gene sets vs a genome-wide correlation). I could not reconcile them further.

**Shigeoka T, Jung H, Jung J, et al. Dynamic axonal translation in developing and mature visual circuits. Cell 2016;166(1):181–192. DOI 10.1016/j.cell.2016.05.029; PMID 27321671.**\[25\]
- *Species/stage:* Mouse retinal ganglion cell axons in the superior colliculus at E17.5, P0.5, P7.5 and adult (axon-TRAP-RiboTag). This study explicitly spans development into adulthood.\[26\]
- *Input/output:* Developmental stage → set of ribosome-bound axonal mRNAs.
- *Numbers:*
  - About 40% of HA-tagged ribosomes were recoverable.\[26\]
  - 85% of TRAPed adult axonal mRNAs were actively translated by run-off control.\[26\]
  - Only 694 of 2,576 mRNAs (27%) were translated at all stages, with axonal translatome size peaking at P0.5.\[26\]
  - No per-transcript ribosome occupancy or mRNA-vs-occupancy relationship was reported.
- *Grade:* **(b)** (stage comparison).
- *Verification:* Full text through Results (via subagent).

**Cagnetta R, Frese CK, Shigeoka T, Krijgsveld J, Holt CE. Rapid cue-specific remodeling of the nascent axonal proteome. Neuron 2018;99(1):29–46.e4. DOI 10.1016/j.neuron.2018.06.004; PMID 30008298.**
- *Species/stage:* Xenopus laevis retinal axons from cultured eye primordia, with somas removed (pSILAC-SP3).\[27\]
- *Input:* Guidance cue (Netrin-1, BDNF, Sema3A) for 5 min or more.\[28\]
- *Output:* Newly synthesised axonal proteins.
- *Numbers:* About 350 basally translated axonal proteins detected on average, and more than 100 significant cue-induced changes in newly synthesised proteins after 5 min. Cue-specific signatures include down-regulation as well as up-regulation.\[29\]\[30\]
- *Grade:* **(b)**. There is no mRNA-level input variable.
- *Verification:* Abstract and preview text only.

### BICCN / BCDC / Allen Institute: what is actually available (checked against portal and paper descriptions)
- **Paired expression and protein in the same cells:** Not available in any BICCN/BCDC or Allen resource I found. BICCN archives route transcriptomic/epigenomic data to NeMO, imaging to the Brain Image Library, and physiology to DANDI.\[3\]\[31\] None pairs single-cell mRNA with single-cell protein quantity.
- **Paired expression and physiology (Patch-seq):** Available, but for adults.
  - Allen mouse visual cortex Patch-seq: Gouwens et al. 2020, Cell 183:935–953, DOI 10.1016/j.cell.2020.09.057; about 4,284 cells, DANDI:000020. It used mice aged P45–P70, and the Allen protocol paper reports over 7,000 publicly available Patch-seq neurons.\[4\]\[32\]
  - BICCN motor-cortex Patch-seq: Scala et al., 500+ neurons, adult.\[31\]
  - Human Patch-seq comes from neurosurgically resected adult cortex.\[5\]
  - All of this is out of scope under the user's developmental rule. It also maps mRNA to electrophysiology, not to protein.
- **Developmental BICCN data:** Listed releases include 10x v3 data for postnatal mouse brain development (RF1 Nowakowski), single-cell isoform expression across mouse brain development (RF1 Tilgner) and scATAC-seq of developing human brain (U01 Kriegstein).\[6\] These are expression or chromatin only, with no protein and no physiology readout.
- **Developmental Patch-seq outside BICCN:**
  - Fetal macaque dorsolateral prefrontal cortex: bioRxiv 10.1101/2023.06.02.543460 (**preprint**; a later version is indexed in PMC as PMC12331439). It has 256 Patch-seq cells across midfetal and late-fetal stages and identifies genes (e.g., RAPGEF4) associated with electrophysiological maturation.\[7\]\[33\]
  - Human iPSC-derived neurons: Bardy et al. 2016, re-analysed in Tripathy et al. 2018, Front Mol Neurosci, DOI 10.3389/fnmol.2018.00363.\[34\]
  - Both are grade **(a)** (transcript–physiology correlations) and are relevant to an mRNA→excitability link, not to mRNA→protein.
  - Verification: snippets and abstracts only.
- **Bottom line on the BICCN lead (my judgement):** It will not fill Interface 1 as defined (mRNA → local protein). At most, developmental Patch-seq could support a separate, correlational mRNA→excitability interface.

## Details — Interface 6: amount of experience → durable change in connectivity or later learning

### Grade (c): quantitative response functions with numbers

**Stewart CE, Moseley MJ, Stephens DA, Fielder AR; MOTAS Cooperative. Treatment dose–response in amblyopia therapy: the Monitored Occlusion Treatment of Amblyopia Study (MOTAS). Invest Ophthalmol Vis Sci 2004;45(9):3048–3054. DOI 10.1167/iovs.04-0250; PMID 15326120.**
- *Species/stage:* Humans aged 3–8 years (mean 5.1–5.2 years) with strabismic, anisometropic or mixed amblyopia; 94 enrolled, 72 with complete occlusion data.\[35\]
- *Input:* Objectively monitored cumulative occlusion dose (patch-sensor logger, recorded to the nearest minute), plus dose rate.\[35\]
- *Output:* Gain in logMAR visual acuity of the amblyopic eye.
- *Numbers:*
  - Monotonic, approximately linear dose–response of about 0.1 logMAR (1 chart line) per 120 h of occlusion, with no difference between amblyopia types (P = 0.1).\[35\]
  - Dose rates of 2 h/day or more gave similar final outcomes, although higher rates reached them faster.\[35\]
  - 46% of improvement came by week 2, 65% by week 4, 82% by week 6 and 93% by week 8.\[35\]
  - Mean concordance was 2.8 h/day (48% of the prescribed 6 h).\[35\]
  - Multiple regression (age, starting acuity, total dose) R² = 0.87.\[35\]
  - Total dose over 200 h was associated with residual amblyopia below 0.2 logMAR.\[35\]
  - Younger children improved more: <4 years 0.43 ± 0.25 vs >6 years 0.19 ± 0.12 logMAR (P = 0.0014).\[35\]
- *Grade:* **(c)**, a fitted dose–response with numbers.
- *Verification:* Full text verified.
- *Caveats:*
  - The output is acuity, a functional proxy for cortical connectivity, not a connectivity measure.
  - The "experience" is deprivation of the fellow eye combined with forced use of the amblyopic eye.
  - Durability after treatment ends is not measured in this paper.
  - Linearity conflicts across the group's own papers. The 2007 modelling paper (Stewart et al., IOVS 2007;48(6):2589; median cumulative dose 205.2 h) describes a roughly linear relationship up to 400 h. A companion "factors influencing outcome" paper states that dose–response appears to plateau beyond 100 cumulative hours.\[36\]\[37\]\[38\] I cannot resolve this from what I read.
- *On (d):* The 2007 child-specific model was built on MOTAS data. The randomised ROTAS trial (6 vs 12 h/day prescribed; similar outcomes) is a natural held-out test.\[39\]\[40\] I could not establish that the model was used to make prospective predictions for ROTAS, so **no (d)**.

**Birch EE, Stager DR. The critical period for surgical treatment of dense congenital unilateral cataract. Invest Ophthalmol Vis Sci 1996;37(8):1532–1538. PMID 8675395.**
- *Species/stage:* 45 children with dense congenital unilateral cataract diagnosed at 1–10 days of age; outcomes assessed at 5–8 years.\[41\]
- *Input:* Duration of deprivation, i.e. age at surgery.
- *Output:* Long-term visual acuity of the treated eye.
- *Numbers:*
  - A bilinear model fit significantly better than a linear one.\[41\]
  - The initial segment's slope was not significantly different from 0.\[42\]
  - Breakpoint at 5.6 weeks, followed by a steep decline in acuity outcome.\[41\]
- *Grade:* **(c)**, a fitted piecewise-linear response function with an estimated breakpoint.
- *Verification:* Abstract only.
- *Caveat:* The output is acuity, not connectivity.
- *Related bilateral-cataract data (primary source verified in enrichment):* Birch EE, Cheng C, Stager DR Jr, Weakley DR Jr, Stager DR Sr. J AAPOS 2009; PMID 19084444; PMC3310432. In 37 infants with dense bilateral cataract, "a bilinear model with a critical age of 14 weeks fit the data better than a linear model (chi(2) = 14.7; p < 0.0006). During weeks 0-14, mean visual acuity decreased by 1 line with each 3 weeks' delay in surgery." Acuity went from 0.2 logMAR at 1 week to 0.6 logMAR at 14 weeks, and the slope after 14 weeks was −0.0001 logMAR/week. This is grade **(c)**; verified via abstract quotation only.

**Mitchell DE, Kind PC, Sengpiel F, Murphy K. Brief daily periods of binocular vision prevent deprivation-induced acuity loss. Curr Biol 2003;13(19):1704–1708. DOI 10.1016/j.cub.2003.09.026; PMID 14521836.** Together with the follow-up: Mitchell DE, Sengpiel F, Hamilton DC, Schwarzkopf DS, Kennie J. Protection against deprivation amblyopia depends on relative not absolute daily binocular exposure. J Vis 2011;11(7):13. DOI 10.1167/11.7.13; PMID 21680647.
- *Species/stage:* Kittens from about 4 weeks of age. Visual experience was limited to 7 h/day, otherwise in darkness, with adjacent daily periods of monocular and binocular exposure.\[43\]
- *Input:* Hours per day of concordant binocular exposure (0.5, 1 or 2 h within the 7 h day). In the follow-up, 16 kittens received total daily exposures of 3.5, 7 or 12 h.
- *Output:* Grating acuity of each eye.
- *Numbers:*
  - 2 h/day of binocular exposure was sufficient for normal acuity in both eyes despite 5 h/day of monocular exposure.\[44\]\[45\]
  - In the follow-up (daily exposures of 3.5, 7 or 12 h), deprived-eye acuity "developed to normal values so long as the proportion of the total exposure that was binocular was 30% or more."
  - A later citing study states that kittens require only 0.5 or 0.25 h of binocular experience per day for normal acuity under some conditions; this is secondhand and inconsistent with the 2 h figure.\[46\]
- *Grade:* **(c)-borderline.** It is a genuine dose series with numeric levels, but I did not verify whether a fitted function was reported. If only level-wise comparisons were reported, it is high-quality (b).
- *Verification:* Abstract, a conference-poster PDF snippet and figure captions only.
- *Anatomical companion:* Schwarzkopf DS, Vorobyov V, Mitchell DE, Sengpiel F. Brief daily binocular vision prevents monocular deprivation effects in visual cortex (Eur J Neurosci, 2007). Optical imaging shows daily binocular exposure preserves equal-sized ocular-dominance domains.\[46\]\[47\] Grade **(b)**; abstract only.

**Brainard MS, Knudsen EI. Sensitive periods for visual calibration of the auditory space map in the barn owl optic tectum. J Neurosci 1998;18(10):3929–3942. DOI 10.1523/JNEUROSCI.18-10-03929.1998.**
- *Species/stage:* Barn owls given 23° prisms at ages from about 10 days to more than 3 years. This explicitly spans juvenile to adult.
- *Input:* Age at prism onset and duration of prism experience.
- *Output:* Shift in interaural-time-difference (ITD) tuning of the optic tectum auditory map (µs), i.e. a change in effective connectivity of the auditory space map.
- *Numbers:*
  - Juveniles: full shifts of about 43 µs.\[48\]
  - Owl fitted at 197 d: about 23 µs within 30 days, with no further increase over 2 months.\[49\]
  - Owl fitted at 230 d: 9 µs.\[50\]
  - Four owls fitted after 365 d: 1–6 µs.\[50\]
  - In one owl recorded from 68 d, the shift progressed at about 1 µs/day.\[49\]
  - Owls prism-reared from 60 d shifted 43 ± 15 µs vs 43 ± 14 µs for those reared from eye opening (Brainard & Knudsen 1997, J Neurosci 17:6820).\[51\]
- *Grade:* **(c)** for the age-dependence of capacity and the shift rate (individual-animal numbers, not a single fitted curve). It is not a dose function of hours of experience.
- *Verification:* Abstract and full-text snippets.
- *Later learning capacity:* Knudsen EI. Capacity for plasticity in the adult owl auditory system expanded by juvenile experience. Science 1998;279:1531–1533. Owls that had adapted to prisms as juveniles could re-adapt as adults, while naive adults could not.\[52\] Grade **(b)**; abstract and secondary sources only.

### Grade (b): group-level differences with coarse duration or age series (reported because no (c) exists for synapse/arbor-level outputs)

**Antonini A, Stryker MP. Plasticity of geniculocortical afferents following brief or prolonged monocular occlusion in the cat. J Comp Neurol 1996;369:64–82.** Also **Antonini A, Stryker MP. Rapid remodeling of axonal arbors in the visual cortex. Science 1993;260:1819–1821.**
- *Species/stage:* Kittens during the critical period.
- *Input:* Monocular deprivation of 4 d, 6–7 d or more than 5 weeks.\[8\]
- *Output:* Reconstructed single geniculocortical arbor length and branch points in layer IV, plus transneuronal labelling.\[8\]
- *Numbers:*
  - Deprived-eye arbors were "similarly shrunken after short or long periods of deprivation." Seven days of MD cut deprived-arbor total length by about 50% (as quoted by Silver & Stryker 1999, J Neurosci 19:10829).\[8\]\[53\]
  - Open-eye arbor expansion was evident mainly after prolonged deprivation.\[8\]
  - Silver & Stryker add that physiological ocular-dominance plasticity appears maximal after 2 d of MD, while arbor shrinkage at that point is less than half complete.\[54\] This is a time-course dissociation between function and anatomy.
  - A mouse comparison (Antonini, Fagiolini & Stryker 1999, J Neurosci 19:4388) reports total-length changes of about 2× in cat vs 1.7× in mouse, and branch-point changes of 2.8× vs 1.68×.\[55\]
- *Grade:* **(b)**. Three duration levels cannot support a fitted time constant.
- *Verification:* Abstracts and secondary quotations only.
- *My judgement:* This is the best anatomical anchor for Interface 6. It shows that functional and anatomical time constants differ, which matters if the cascade uses acuity-derived functions as proxies for connectivity.

**de Villers-Sidani E, Chang EF, Bao S, Merzenich MM. Critical period window for spectral tuning defined in the primary auditory cortex (A1) in the rat. J Neurosci 2007;27(1):180–189. DOI 10.1523/JNEUROSCI.3227-06.2007; PMID 17202485.**
- *Species/stage:* Rat pups exposed to pulsed 7 kHz tones in 3-day windows (P8–P10, P9–P11, P11–P13), then mapped 7 days after the end of exposure.\[56\]\[57\]
- *Input:* Timing of a fixed-duration exposure.
- *Output:* Percentage of A1 area tuned to 7 kHz ± 0.3 octave (a map-area measure).\[58\]
- *Numbers:*
  - Only P11–P13 exposure produced expansion: 30.0 ± 1.3% of A1, n = 6, more than twice controls.\[56\]\[59\]
  - Exposure during the critical period or up to P30 did not change tuning bandwidth, thresholds or latencies.\[56\]
  - n = 4–6 per group.\[57\]
- *Grade:* **(b)**. It is a window series that defines a 3-day critical period, not a dose–response in hours.
- *Verification:* Abstract and full-text snippets.

**Tchernichovski O, Lints T, Mitra PP, Nottebohm F. Vocal imitation in zebra finches is inversely related to model abundance. PNAS 1999;96(22):12901–12904. DOI 10.1073/pnas.96.22.12901; PMID 10536020.**
- *Species/stage:* Juvenile male zebra finches in the sensory-learning period, isolated and given operant key-peck access to song playback under daily quotas.\[60\]
- *Input:* Number of song playbacks allowed per day.\[60\]
- *Output:* Similarity of adult song to the model (automated score), a measure of later learning outcome.
- *Numbers:* In the full text, the 40 motifs/day quota amounted to "a total of 30 sec" of song, while birds with unlimited access heard 621 ± 164 presentations/day. The authors report that "the resulting regression curve showed a negative correlation between the number of times the song model was heard per day and the similarity," and that "even 2 min of song exposure per day (≈160 repetitions of the motif) reduced imitation."
- *Grade:* **(c)-borderline.** A regression of song similarity on playbacks per day is reported (a negative correlation), but I did not see its slope or fit statistics.
- *Verification:* Abstract plus full-text quotations supplied during enrichment.
- *My judgement:* This is the only dose series I found where *more* experience yields *less* later learning. Any monotonic dose–response assumed in the cascade should allow for non-monotonicity.

**Critical-period time course for mouse ocular-dominance plasticity (secondhand only):** Antonini et al. 1999 (J Neurosci 19:4388) summarise that a 4-day MD has its maximal effect at about P26 (Gordon & Stryker 1996, J Neurosci 16:3274) and almost no effect after P40 (Fagiolini et al. 1998).\[55\] I did not verify these against the primary papers in this search.

### Tests of prior theory (closest to (d), but not awarded)

**Rittenhouse CD, Shouval HZ, Paradiso MA, Bear MF. Monocular deprivation induces homosynaptic long-term depression in visual cortex. Nature 1999;397:347–350. DOI 10.1038/16922.**\[61\]
- *Species/stage:* Kittens with brief MD.
- *Input:* Lid suture (retina spontaneously active) vs intraocular tetrodotoxin (retina silenced).\[62\]
- *Output:* Depression of deprived-eye responses in visual cortex.
- *Result:* Lid suture caused significantly greater depression than TTX. The paper frames this as "in agreement with the BCM theory," i.e. that residual noisy activity drives depression.\[63\]
- *Grade:* **(b)**. The prediction was qualitative and directional. The specific noise-driven formulation (Blais, Shouval & Cooper, PNAS 1999;96:1083) was published the same year, so I cannot establish that the prediction preceded the data. **Not (d).**
- *Verification:* Abstract and first page only.

**Blais BS, Frenkel MY, Kuindersma SR, Muhammad R, Shouval HZ, Cooper LN, Bear MF. Recovery from monocular deprivation using binocular deprivation. J Neurophysiol 2008;100(4):2217–2224. DOI 10.1152/jn.90411.2008; PMID 18650311.**
- *Species/stage:* Young mice.
- *Input:* Binocular lid suture vs dark exposure after MD.
- *Output:* Recovery of ocular dominance.
- *Result:* Recovery occurred with binocular lid suture but not with dark rearing.\[64\] A BCM model was then used to explain the result. It generates a *new, untested* prediction: LGN activity is more correlated under lid suture than in darkness.\[65\]
- *Grade:* **(b)**, with a post hoc model. **Not (d)**.
- *Verification:* Abstract and snippets.

## Recommendations

1. **Do not parameterise Interface 1 as "local protein ∝ local mRNA."** The only direct developmental test (Poulopoulos 2019, r = 0.014 for enrichment) contradicts it. If a link is required, use a Fonkeu-type mechanistic model (transport + translation + degradation). Populate it with these constants: translation of about 0.021 proteins/s per mRNA, elongation of about 4 codons/s, mRNA half-life of about 16 h, protein half-life of about 6.6 days, and a dendrite/soma TR of about 1.2. Label the model as borrowed-constant and mature-culture-derived.
2. **Treat any growth-cone-specific mRNA→protein gain as a free parameter.** In my judgement, no published developmental dataset constrains it. Sensitivity analysis over it is mandatory, because a false value would propagate silently.
3. **Drop BICCN/BCDC as a source for Interface 1.** Consider developmental Patch-seq (fetal macaque, **preprint** plus PMC version) only if the user adds a separate mRNA→excitability interface. Even then it is correlational.
4. **For Interface 6, use functional dose–response curves explicitly as functional.** The usable curves are: MOTAS (0.1 logMAR/120 h, saturating with daily dose rate above 2 h/day); the Birch bilinear function (5.6-week breakpoint); the Mitchell binocular-exposure series (2 h of a 7 h day protective; normal deprived-eye acuity whenever ≥30% of daily exposure is binocular, across 3.5–12 h/day); and the Brainard–Knudsen age decline of map-shift capacity. Do not relabel them as synapse-number functions.
5. **For connectivity outputs, encode the Antonini–Stryker dissociation.** Physiological shift is near maximal by about 2 d of MD. Deprived-arbor length falls about 50% by about 7 d. Open-eye arbor growth requires weeks. Treat the anatomical time constant as an assumption bounded by these three points.
6. **If grade (d) is essential**, my judgement is that none currently exists for either interface. The most tractable route to one, without new lab work, is a pre-registered analysis that tests the MOTAS-derived model against the ROTAS randomised data. That would be a retrospective test, which the user's rules already classify as not (d). The honest status is therefore "no (d) available."

## Caveats

- **Verification status:**
  - Verified against full text: Fonkeu 2019 and MOTAS 2004 (by me); Poulopoulos 2019, Ströhl 2017, Shigeoka 2016 (through Results) and Glock 2021 (through Fig. 4), via my subagent.
  - Everything else rests on abstracts, figure legends, snippets or secondary quotations, as marked per paper.
- **Search limits:** My web-search budget ran out before I could search Europe PMC or bioRxiv directly for newer (2023–2026) axonal SunTag studies. My subagent found none reporting per-mRNA translation rates in developing axons, but flagged one lead to check: a PMC article on local translation of endosome-associated lc3b mRNA in Xenopus axons using SunTag (PMC13601600).\[66\] Enrichment dose series in developing animals and spine-density-vs-deprivation-duration series (e.g., whisker trimming) were not searched, so my negative statement for synapse-level (c) evidence is weaker for somatosensory cortex than for visual cortex.
- **Retractions/corrections:** I encountered no retraction or correction notices for any paper listed. Neither I nor my subagent ran a dedicated retraction-database check, so verify on PubMed/Retraction Watch before use.
- **Scope judgements:**
  - The in vivo Glock 2021/Biever 2020 data are probably adult and thus out of scope; only their P0-derived culture measurements qualify.
  - The Allen/BICCN Patch-seq data are adult and out of scope.
  - The human clinical studies (MOTAS, Birch) are developmental (infants and children) and in scope, but their outputs are visual function, not anatomy.
- **Internal inconsistencies flagged:**
  - Poulopoulos 2019: a near-zero coefficient vs a legend saying "correlate."
  - The MOTAS group: linear to 400 h vs a plateau beyond 100 h.
  - The Mitchell kitten series: 2 h/day vs a secondhand 0.25–0.5 h/day.

## Sources

1. <https://tchumatchenko.de/PDF/FonkeuEtAlManuscriptWebsite.pdf>
2. <https://pmc.ncbi.nlm.nih.gov/articles/PMC6484835>
3. [BICCN Staging](https://biccn.org/)
4. [Patch-seq analysis reveals transcriptomic correlates of neuronal firing rate adaptation across subtypes and species - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13676982)
5. [BICCN Staging](https://biccn.org/teams/u01-lein)
6. [Data Releases](https://biccn.org/updates/data-releases)
7. [Multimodal analyses reveal genes driving electrophysiological maturation of neurons in the primate prefrontal cortex - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12331439/)
8. [Plasticity of geniculocortical afferents following brief or prolonged monocular occlusion in the cat](<https://onlinelibrary.wiley.com/doi/10.1002/(SICI)1096-9861(19960520)369:1%3C64::AID-CNE5%3E3.0.CO;2-I>)
9. [How mRNA Localization and Protein Synthesis Sites Influence Dendritic Protein Distribution and Dynamics - PubMed](https://pubmed.ncbi.nlm.nih.gov/31350097/)
10. [Simplicity, Flexibility, and Interpretability in a Model of Dendritic Protein Distributions - ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0896627319307834)
11. [Translation dynamics of single mRNAs in live cells and neurons](https://www.science.org/doi/10.1126/science.aaf1084)
12. [RESEARCH ARTICLES Cite as: B. Wu et al., Science](https://www.science.org/cms/asset/d9c9665f-b3d8-4516-88b4-ce91f6f6fd56/pap.pdf)
13. [Brain cells work remotely](https://www.mpg.de/17726880/brain-cells-work-remotely)
14. [Monosomes actively translate synaptic mRNAs in neuronal processes](https://science.sciencemag.org/content/367/6477/eaay4991/tab-article-info)
15. <https://pure.mpg.de/rest/items/item_3347515/component/file_3347516/content>
16. [The translatome of neuronal cell bodies, dendrites, and axons](https://www.pnas.org/doi/10.1073/pnas.2113929118)
17. [Dr Florian Ströhl](https://laser.ceb.cam.ac.uk/directory/florian-stroehl)
18. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5428787/>
19. [Single Molecule Translation Imaging Visualizes the Dynamics of Local β-Actin Synthesis in Retinal Axons](https://www.nature.com/articles/s41598-017-00695-7)
20. [Single Molecule Translation Imaging Visualizes the Dynamics of Local β-Actin Synthesis in Retinal Axons - PubMed](https://pubmed.ncbi.nlm.nih.gov/28386060/)
21. [Subcellular transcriptomes and proteomes of developing axon projections in the cerebral cortex](https://dash.harvard.edu/entities/publication/822daa45-bf78-492c-b850-6aa8f51b73f6)
22. [The travels of mRNAs in neurons: do they know where they are going? - PubMed](https://pubmed.ncbi.nlm.nih.gov/30784978/)
23. [S-EPMC5605627 - RNA localization is a key determinant of neurite-enriched proteome. - OmicsDI](https://www.omicsdi.org/dataset/biostudies-literature/S-EPMC5605627)
24. [RNA localization is a key determinant of neurite-enriched proteome](https://www.nature.com/articles/s41467-017-00690-6)
25. [Dynamic Axonal Translation in Developing and Mature Visual Circuits - PubMed](https://pubmed.ncbi.nlm.nih.gov/27321671/)
26. [Dynamic Axonal Translation in Developing and Mature Visual Circuits - PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4930487/)
27. [ProteomeXchange Dataset PXD005469](https://proteomecentral.proteomexchange.org/cgi/GetDataset?ID=PXD005469)
28. [Axon Guidance: Gained in Translation - ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0896627318305361)
29. [Axon Guidance: Gained in Translation: Neuron](<https://www.cell.com/neuron/fulltext/S0896-6273(18)30536-1>)
30. [Google Scholar](https://scholar.google.com/scholar_lookup?doi=10.1016/j.neuron.2018.06.004&amp=&pmid=30008298)
31. [BRAIN Initiative Cell Census Network—Motor Cortex](https://www.nature.com/immersive/d42859-021-00067-2/index.html)
32. [Scaled, high fidelity electrophysiological, morphological, and](https://www.biorxiv.org/content/10.1101/2020.11.04.369082v2.full.pdf)
33. [Multimodal analyses reveal genes driving electrophysiological maturation of neurons in the primate prefrontal cortex](https://www.biorxiv.org/content/10.1101/2023.06.02.543460v4.full)
34. [Assessing Transcriptome Quality in Patch-Seq Datasets](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6187980/)
35. <https://escholarship.mcgill.ca/downloads/sf268b37t>
36. [Treatment of Unilateral Amblyopia: Factors Inﬂuencing Visual Outcome](https://escholarship.mcgill.ca/downloads/00000493t)
37. [Modeling Dose-Response in Amblyopia: Toward a Child-Specific Treatment Plan](https://iovs.arvojournals.org/article.aspx?articleid=2164052)
38. [Modeling Dose-Response in Amblyopia: Toward a Child-Specific Treatment Plan in: Investigative Ophthalmology & Visual Science Volume 48: Issue 6 (2007)](https://iovs.arvojournals.org/view/journals/iovs/48/6/article-p2589.xml)
39. [\[PDF\] Objectively monitored patching regimens for treatment of amblyopia: randomised trial](https://www.semanticscholar.org/paper/Objectively-monitored-patching-regimens-for-of-Stewart-Stephens/f6562557570fd43188a907cbff0e77c96d97bdef)
40. [1 Compliance with Occlusion Therapy for Childhood Amblyopia](https://escholarship.mcgill.ca/downloads/kp78gn471)
41. [The critical period for surgical treatment of dense congenital unilateral cataract - PubMed](https://pubmed.ncbi.nlm.nih.gov/8675395/)
42. [Unilateral Congenital Cataracts](https://www.researchgate.net/publication/341920856_Unilateral_Congenital_Cataracts)
43. [D.E. Mitchell , J. Wynberg , F. Sengpiel , J. Kennie](https://studylib.net/doc/18595508/d.e.-mitchell---j.-wynberg---f.-sengpiel---j.-kennie)
44. [Cell](<https://www.cell.com/current-biology/pdf/S0960-9822(03)00695-X.pdf>)
45. [Brief daily periods of binocular vision prevent deprivation-induced acuity loss - PubMed](https://pubmed.ncbi.nlm.nih.gov/14521836/)
46. [Brief daily binocular vision prevents monocular deprivation effects in visual cortex](https://www.researchgate.net/publication/6562359_Brief_daily_binocular_vision_prevents_monocular_deprivation_effects_in_visual_cortex)
47. [\[PDF\] Brief daily binocular vision prevents monocular deprivation effects in visual cortex](https://www.semanticscholar.org/paper/Brief-daily-binocular-vision-prevents-monocular-in-Schwarzkopf-Vorobyov/d9527ef9c1aa0d9e285b609b65080d18306da154)
48. [Incremental training increases the plasticity of the auditory space map in adult barn owls - Document - Gale Academic OneFile](https://go.gale.com/ps/i.do?aty=open-web-entry&id=GALE%7CA187554511&issn=00280836&it=r&linkaccess=abs&p=AONE&sid=googleScholar&sw=w&userGroupName=anon%7E84e1f2de&v=2.1)
49. [Sensitive Periods for Visual Calibration of the Auditory Space Map in the Barn Owl Optic Tectum](https://www.jneurosci.org/content/18/10/3929)
50. [(PDF) Sensitive Periods for Visual Calibration of the Auditory Space Map in the Barn Owl Optic Tectum](https://www.researchgate.net/publication/13709338_Sensitive_Periods_for_Visual_Calibration_of_the_Auditory_Space_Map_in_the_Barn_Owl_Optic_Tectum)
51. [An Anatomical Basis for Visual Calibration of the Auditory Space Map in the Barn Owl’s Midbrain](https://www.jneurosci.org/content/17/17/6820)
52. [Throwing light on plasticity, with shades: Trends in Cognitive Sciences](<https://www.cell.com/trends/cognitive-sciences/abstract/S1364-6613(98)01163-2>)
53. [Synaptic Density in Geniculocortical Afferents Remains Constant after Monocular Deprivation in the Cat](https://www.jneurosci.org/content/19/24/10829)
54. [(PDF) Synaptic density in geniculocortical afferents remains constant after monocular deprivation in the cat](https://www.academia.edu/67139412/Synaptic_density_in_geniculocortical_afferents_remains_constant_after_monocular_deprivation_in_the_cat)
55. [Anatomical Correlates of Functional Plasticity in Mouse Visual Cortex](https://www.jneurosci.org/content/19/11/4388)
56. [Critical period window for spectral tuning defined in the primary auditory cortex (A1) in the rat](https://escholarship.org/content/qt20p2h3wt/qt20p2h3wt.pdf)
57. [Critical Period Window for Spectral Tuning Defined in the Primary Auditory Cortex (A1) in the Rat](https://www.jneurosci.org/content/27/1/180)
58. [Critical period window for spectral tuning defined in the primary auditory cortex (A1) in the rat - PubMed](https://www.ncbi.nlm.nih.gov/pubmed/17202485)
59. [Development/Plasticity/Repair](https://escholarship.org/content/qt20p2h3wt/qt20p2h3wt_noSplash_6729b64fbd1c7615f5d04c71c1eeaf4f.pdf)
60. [(PDF) Vocal imitation in zebra finches is inversely related to model abundance](https://www.researchgate.net/publication/12764672_Vocal_imitation_in_zebra_finches_is_inversely_related_to_model_abundance)
61. [Monocular deprivation induces homosynaptic long-term depression in visual cortex](https://scite.ai/reports/monocular-deprivation-induces-homosynaptic-long-term-MvO0kE)
62. [Monocular deprivation induces homosynaptic long-term depression in visual cortex](https://www.nature.com/articles/16922)
63. [© 1999 Macmillan Magazines Ltd letters to nature 344](https://arep.med.harvard.edu/pdf/Eyer99.pdf)
64. [Publications · bblais on the web](https://bblais.github.io/pages/publications.html)
65. [Recovery From Monocular Deprivation Using Binocular Deprivation: Experimental Observations and Theoretical Analysis](https://digitalcommons.bryant.edu/cgi/viewcontent.cgi?params=%2Fcontext%2Fsci_jou%2Farticle%2F1019%2F&path_info=Recoveryfrommonoculardeprivation.pdf)
66. [Local translation of endosome-associated lc3b mRNA in axons contributes to endosomal clearance - PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13601600)
