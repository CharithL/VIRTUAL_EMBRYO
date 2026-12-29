# CHARITH | How little circuitry can support adaptive learning?

**Interim review · 29 December 2026 · All 14 searches remain open**

The best evidence supports task-specific sufficiency and partial substitution. A reduced molluscan preparation can learn a cue, two cellular sites can restore the same fly reward-memory phenotype, and a loss of inhibition can selectively compromise fine discrimination. None establishes a set of components sufficient for acquisition, retention, generalization, reversal and transfer together. The evidence also cannot exclude shared underlying computations.

## Ranked experiments

Ranking favors direct tests of a biological boundary, controls for alternative explanations and a behavioral readout. Numbers in parentheses throughout are PubMed IDs linked in the evidence table.

1. **Reduced Aplysia reflex** (17790542, 9676979, E). The isolated preparation retained an observable response. Backward pairing, cue alone and random timing failed in the earlier experiment. The later work extended this to discrimination and second-order conditioning. Residual local circuitry remains uncounted. The results give an upper bound on what suffices.
2. **Fly lineage reduction** (37348501, E). With artificial reward, the one-clone group improved on distinct odors and the zero-clone group failed. The 51% to 59% change belongs to controls. This is a candidate F result only along the clone-count axis. Stochastic lineage survival, compensatory changes and the absence of individual cell titration prevent identifying a minimal circuit.
3. **Alternative rescue** (17928455, D). Either of two sites of molecular restoration supported reward memory in an otherwise connected animal. The substitution failed for punishment. Rescue to a behavioral criterion does not show statistically equivalent speed or precision.
4. **Worm memory duration** (21688885, D). Short-term habituation persisted without normal CRH-1. Interneuron rescue restored 24-hour memory where sensory rescue failed. Baseline reversal amplitude differed, so the rescue comparison carries more weight than the mutant deficit alone.
5. **Fly inhibitory feedback** (24561998, C). The spared easy discrimination is an internal check on motor capacity and motivation. The difficult pair remains vulnerable to a sensory encoding explanation.
6. **Larval reversal** (31615854, B). The critical evidence is residual influence of both training phases. A final preference switch by itself is compatible with forgetting followed by new acquisition.

## What has been demonstrated by capability?

|Dimension|Smallest or most informative example reviewed|Unresolved boundary|
|---|---|---|
|L1 Habituation and sensitization|Tap habituation and its 24-hour persistence dissociate (21688885).|Separate minimum for sensitization unresolved.|
|L2 Association|Reduced Aplysia and lineage-reduced fly both learn (17790542, 37348501).|No common neuron count or transmitter established.|
|L3 Discrimination|Isolated mantle preparation supports differential conditioning (9676979). Fly inhibition matters for similar odors (24561998).|Dependence on stimulus separation.|
|L4 Generalization|Odor overlap predicts spread of plasticity (26637800). Prenatal exposure generalizes neurally (23980148).|Neural spread alone does not establish useful behavior.|
|L5 Retention|Worm molecular rescue at 24 h and molluscan sleep benefit at 17–34 h (21688885, 28507034).|Different mechanisms and delays. Sleep benefit alone cannot establish necessity.|
|L6 Reversal|Larvae can update after one trial under selected schedules. Earlier behavior resurged in 10/13 fish under extinction (28633953).|No reduced learner with the necessary components isolated. Color bias can dominate choice (31601932).|
|L7 Action–outcome|Yoked shock controls in Aplysia (16510722) and pitch-contingent reinforcement in birds (29551492).|Instrumental adjustment falls short of proof of explicit outcome knowledge. Delay tolerance and outcome devaluation remain open.|
|L8 Transfer|Human rule learners showed novel categorization transfer (23750912). Capuchin matching transferred across features (20574839).|The latter retains the same task. Neither isolates a minimum circuit.|

## Development, experience and substitution

Embryonic birth of participating fly neurons (20702697) identifies when cells arose. It cannot establish that their mature properties were fully inherited. Developmental loss can allow compensation, unlike acute silencing. Changing input density can impair discrimination even when large cell losses spare an easy task. This extends the Round 30 warning to distinguish neural representation from behavioral output. At the physiological level, the developmental switch in timing-dependent plasticity (23100422) cautions against projecting mature rules backward.

Brief training favors activity patterns already accessible to monkeys (25164754). Longer practice with shaping lets animals acquire previously difficult patterns (31182595). This is a constraint on speed under specific training conditions. The animals' prior experience is part of their starting state.

A single dopaminergic cell type can provide a teaching signal and suppress learned search at recall (32586949). This is a direct reason to distinguish acquisition from expression. Similarly, inducing mouse amygdala potentiation can elicit a learned-like fear response (40467858) without isolating a standalone learner.

## Comparative limits

Cnidarian results (36940325, 37741280) weaken the case for a centralized brain as a universal prerequisite for simple conditioning. They cannot establish a single evolutionary origin. Posterior planarian fragments expressed a preference acquired before amputation (42194000). Automated failures with other protocols (42776996) qualify the wider literature but do not replicate the sucrose experiment. Xenopus visuomotor changes (36630455) are difficult to separate from impaired baseline function.

**Exploratory non-neural evidence.** Physarum avoidance declines with repeated stimulation (27122563). Chemical uptake itself can change subsequent behavior (31006372). Neither result establishes associative learning without neurons.

## Computational evidence

The larval spiking model (38292165) uses feedback to subtract expected from delivered reinforcement and combines this difference with homeostasis. Its 72 modeled Kenyon cells are a design choice. It reproduces aspects of learning and loss, without showing that the same parameters explain the one-clone result. Alternative second-order conditioning motifs (38269060) can produce similar simulated behavior. The evidence file links code. The Aplysia model (34992131) is held out pending verification of [erratum 37722851](https://pubmed.ncbi.nlm.nih.gov/37722851/). The correction record was located but its body could not be verified. Culture and organoid systems (36228614, 42780126) include external feedback or decoding. Their performance cannot be attributed entirely to tissue.

## Human development

Prenatal sound exposure and newborn responses (23980148) support experience-sensitive representation before birth. Paired versus unpaired neonatal conditioning (20479232, 27753460) provides stronger evidence for association, including during sleep. By three months, retrieval can depend on expected cue order in a kicking task (6734328). These are different samples and measures. They establish neither a developmental sequence nor a fetal minimum for credit assignment. Fly clone counts and worm rescue sites do not specify human fetal circuitry.

## Search audit and limitations

Read-only baseline from [CHARITH Round 30](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/main/research/gpt-charith-2026-12-28/validation/ROUND-30.md). Three all-year PubMed formulations per topic used ESearch with relevance ranking, plus 37 follow-ups, ELink neighbors and Europe PMC references and citations. Pass numbers describe retrieval routes, not completed saturation rounds. The log records raw query strings, overlapping counts and retrieved IDs. Initial q routes requested the first 60 IDs per query for metadata. Follow-ups sampled up to 40–50 per route. Zero retrieved can reflect zero hits, overlapping records or missing metadata. Search results were not rejected by title alone.

2,636 unique PMIDs were indexed with 2,575 abstracts available. These are retrieval counts. Only 43 papers received structured extraction, including all nine seeds. Selected passages were checked for 13 papers. Remaining evidence rows are abstract-level, with methods, prior experience, statistical uncertainty and competing explanations incompletely verified. Unreported values are unknown. Grade B includes null and proxy experiments flagged in the limits column. L codes denote the dimension examined, including partial tests and failures. Model rows are separate from biological grades.

The cumulative 169-study table matched Ahmed and the larval prediction-error model by DOI. Publication lineage and earlier registers still need independent reconciliation. Linked correction metadata were inspected for selected papers. Retraction and challenge searches are incomplete. No comprehensive round or saturation threshold is claimed. The three passes were consolidated into this checkpoint without separate historical snapshots. Priority gaps are recorded by concept in the saturation table.
