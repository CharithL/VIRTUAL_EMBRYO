# CHARITH | When can a developing circuit learn?

**29 December 2026 · Focused review of PubMed R2, Batch 025 and bioRxiv Round 26**

**A developing zebrafish can learn to avoid a particular threat by five days after fertilization under the tested conditions.** The earliest positive test provides an upper bound on when this ability is possible. The circuit manipulations took place in older larvae. We still lack a minimum list of properties that must be present before the first successful trial.

## The result that most changes the assessment

The 17,859-record PubMed inventory includes a [commentary](https://pubmed.ncbi.nlm.nih.gov/39765212/) and omits the [original Zocchi study](https://pubmed.ncbi.nlm.nih.gov/39719697/). The original separates two questions that CHARITH must keep distinct.

| Question | Evidence and limit |
| --- | --- |
| At what age can learning be expressed? | In a small arena, the researchers detected no conditioned robot avoidance in 5–6-day-old fish. In a larger setup, the 5–7-day group learned following 45 seconds of pursuit spread over 90 seconds. Learning was detectable at day 5. The change in setup prevents a conclusion about the specific cause of the earlier failure. [Results and Figure S2 discussion](https://ahrenslab.org/pubs/zocchi_etal_curr_biol_2025.pdf#page=6) |
| Which systems support performance? | The paper tested noradrenergic and forebrain disruptions in fish aged 9–13 days. Noradrenergic disruption abolished learned avoidance and habenula disruption nearly abolished it. The tested dopaminergic and dorsal raphe disruptions spared performance. An effect at day 5 remains unverified. [Figures 2 and 4](https://ahrenslab.org/pubs/zocchi_etal_curr_biol_2025.pdf#page=9) |

The authors list behavioral data, example imaging and code in [Mendeley Data](https://data.mendeley.com/datasets/wkxwggvfbx/1). I checked the deposit record and the paper’s availability statement. I did not run the code or reanalyze the files.

## What CHARITH can conclude by capability

| Capability | Best inference from this check | What remains open |
| --- | --- | --- |
| Acquisition | Embryonically born Kenyon cells support odor–reward conditioning during [fly larval life](https://pmc.ncbi.nlm.nih.gov/articles/PMC6634688/). | Birth date of a neuron cannot establish when its learning function matured. The animal retained other circuits. |
| Delayed retention | In a separate zebrafish paradigm, [Hinz et al., Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6618464/) found a conditioned preference through 36 hours. The 48-hour group result was inconclusive. | Different fish were tested across delays. The five-day robot study cannot inherit the 36-hour result. |
| Alternative circuits | In [Chandra et al., Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10354834/), worms learned after either AIY or AIB loss alone. Loss of both impaired acquisition. AIY loss caused more consistent memory deficits after 16 hours. | A route that compensates for immediate performance can fall short at delayed testing. |
| Reversal | In [Palumbo et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7479510/), juvenile zebrafish with a dorsolateral habenula lesion showed stronger initial avoidance and impaired reversal. | Persisting with an old response can inflate initial scores. This lesion was more restricted than in the robot study. The age, task and stimulus contingencies differed. |
| Retention after reduction | In the [adult mouse spinal study](https://pubmed.ncbi.nlm.nih.gov/38603479/), acquisition and later expression depended on distinct inhibitory populations. The [preprint](https://doi.org/10.1101/2022.03.30.486422) reports 24-hour persistence after one session. | Earlier development occurred in an intact animal. The limb and peripheral feedback remained. The three grade E findings describe one study. |
| Human relevance | [Sleeping full-term newborns](https://pubmed.ncbi.nlm.nih.gov/27753460/) showed conditioned eye responses after paired training. | This demonstrates a narrow association by birth. It supplies no human embryonic day-56 estimate or test of flexible updating. |

### Why neuron counts can mislead

The [original fly study](https://pubmed.ncbi.nlm.nih.gov/22342328/) linked a developmental gene defect to fewer mushroom-body neurons and weaker learning. Its [2016 follow-up](https://pmc.ncbi.nlm.nih.gov/articles/PMC4822261/) appeared in five unresolved citation links from four seeds, outside the inventory. Expressing *rutabaga* in the mushroom bodies rescued synaptic plasticity and three-minute odor learning while Kenyon cell numbers remained reduced. Adult-only expression partially rescued performance. These are distinct comparisons in Figures 4–6. A normal cell count was dispensable for this particular rescue. The result leaves a lower limit on cell number and the capacity for flexible behavior unresolved.

### Why the protocol matters

The published version of [B029](https://pubmed.ncbi.nlm.nih.gov/35573200/) reported visual food learning at ten days after two days of group training. In a [different laboratory with overlapping authors](https://www.mdpi.com/2076-2615/14/24/3684), half of 48 fish died during experiment 1. At the original movement cutoff, eight remained and preference was inconclusive. A stricter cutoff retained five and produced a significant result. This limits the use of day 10 as a benchmark for individual onset.

### The bridge to computational models

[Meier et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC13345342/) is the most relevant developmental modeling lead in this check. The authors measured how early activity shaped cerebellar projections. The proposed benefit for directing subsequent learning to the right connections came from modeling. The project still needs a test of whether a neural measurement made **before training** predicts acquisition, delayed recall and reversal in previously unseen animals. Report sensory access, movement, motivation and cue exposure separately. Keep the initial circuit, spontaneous activity and earlier experience distinct when deciding what had to be inherited.

## Audit and handoff

- The three ZIPs passed integrity checks. The standalone Round 26 review, studies and findings match their archived copies byte for byte.
- PubMed R2 contains 162 entries for 156 PMIDs. Batch 025 contains 530 separately assessed PMIDs, including 13 reviews of selected full-text sections, and 95 provisional screens. Another 270 priority records remain pending starting with position 626. The 156 and 530 sets share no PMID. The 686 records include contextual and excluded items.
- Across 253 preprint DOIs and 281 findings, 22 grade C findings represent 20 manuscripts, eight D findings represent seven, and three E findings represent one. Grades can overlap within a manuscript. No grade F minimum was established in the supplied reviews. Both reviews label all 14 topics open.
- The crosswalk has one row per preprint. Of 253, 53 link to the inventory through identifiers, PubMed version relationships or prior Round 30 DOI pairs. Eleven more are probable matches based on title and author overlap. The remaining 189 have no identified match under these rules. Among the 53 linked, **21** appear in the two assessed PubMed sets, five are pending and 27 appear only in the inventory. Two additional probable matches appear in R2 evidence. Treat links as publication relationships. Shared data across differently titled papers could remain undetected.
- An empty match does not establish novelty. The search used exact IDs, normalized titles and selected similar titles. When two PMIDs relate to one preprint the higher review status appears first. A correction alone does not count as a paper. Check the correction flags for B039, B144 and B254 before reuse.
- The supplemental evidence table reports 11 comparisons from 10 papers and identifies the passages checked. These checks do not amount to 10 new studies or a saturation round. The original inventories and queue positions remain intact. No simulation or repository update was performed.

**Highest-priority open question.** In the youngest animals that acquire a response, which measured circuit properties predict who can retain it and then reverse it after the contingency changes? A matched comparison in the same task would be more informative than combining successful results across ages and preparations.
