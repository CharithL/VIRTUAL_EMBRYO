# When is a developing circuit ready to learn?

**GPT revised verdict · 29 December 2026** · [Journey](../JOURNEY.md) · [Round 30](ROUND-30.md) · [Interim review](reports/CHARITH-Adaptive-Learning-Review.md)

**Simple associations can emerge while a circuit is still developing. The minimum requirements depend on what we ask the animal to learn and how long it must remember.** The strongest examples establish what a reduced preparation can do. They leave open whether a smaller or differently organized circuit could do the same.

## What the experiments establish

| Question | Evidence | Boundary |
|---|---|---|
| How early can learning start? | [Pauls et al.](https://pubmed.ncbi.nlm.nih.gov/20702697/) found odor–reward learning in fly larvae whose Kenyon cells were all born during embryogenesis. [Ahmed et al.](https://pubmed.ncbi.nlm.nih.gov/37348501/) found that one surviving Kenyon-cell lineage supported an easy adult task with artificial reward. | A lineage contains many neurons. Other circuits remained available. Birth date alone cannot establish how experience shaped the cells. |
| How much tissue suffices? | An isolated Aplysia preparation with mantle organs and abdominal ganglion supported [classical conditioning](https://pubmed.ncbi.nlm.nih.gov/17790542/) and [second-order conditioning](https://pubmed.ncbi.nlm.nih.gov/9676979/). | The remaining circuitry was not counted or systematically reduced to a minimum. |
| Can different pathways support the same outcome? | [Thum et al.](https://pubmed.ncbi.nlm.nih.gov/17928455/) restored reward memory by restoring Rutabaga in either projection neurons or Kenyon cells. Only the Kenyon-cell intervention restored punishment memory among the two tested sites. | The rest of the animal was intact. Rescue does not establish that either site can learn independently. |
| Does learning imply lasting memory? | [Worm habituation](https://pubmed.ncbi.nlm.nih.gov/21688885/) survived a CRH-1 defect at short delays and 12 hours, but the 24-hour memory was impaired. | Retention needs an explicit delay and controls for changes in baseline movement. |
| Can a learner adapt to a changed reward? | [Mancini et al.](https://pubmed.ncbi.nlm.nih.gov/31615854/) found one-trial updating under selected larval training schedules. Earlier and later associations both influenced choice. | Whether a lineage-reduced circuit supports reversal and delayed retention together remains open. |

## Next decision

Prioritize studies measuring acquisition, delayed retention and reversal in the **same reduced circuit** at a specified developmental stage. Compare intact controls, selective loss and rescue. Check sensory detection, movement, motivation and retrieval. A preference switch after forgetting the original association is ambiguous. Separate compensation during development from the immediate effects of silencing a mature circuit.

The evidence supplies no universal neuron count or human gestational threshold. [Newborn conditioning](https://pubmed.ncbi.nlm.nih.gov/27753460/) and [prenatal sound exposure](https://pubmed.ncbi.nlm.nih.gov/23980148/) measure different outcomes. Neither establishes the earliest human capacity for flexible learning.

## Models and data for follow-up

- [Larval prediction-error model](https://pubmed.ncbi.nlm.nih.gov/38292165/) · [Code and parameters](https://github.com/nawrotlab/PEcodingDosophilaMB). The 72 simulated Kenyon cells are a modeling choice.
- [Second-order conditioning models](https://pubmed.ncbi.nlm.nih.gov/38269060/) · [Five alternative circuit models](https://github.com/nawrotlab/exploring_SOC_circuits). Similar simulated behavior leaves multiple mechanisms plausible.
- Related Round 30 datasets include [fly odor responses](https://zenodo.org/records/8166598) and [subtype imaging and code](https://zenodo.org/records/21821328). These support sensory comparisons. Neither supplies the combined reduced-circuit behavioral test.

## Search status

[Evidence](reports/CHARITH-Adaptive-Learning-Evidence.csv) · [Search log](reports/CHARITH-Adaptive-Learning-Search-Log.csv) · [Open questions by topic](reports/CHARITH-Adaptive-Learning-Saturation.csv)

The log contains 2,636 unique retrieved PMIDs. The review reports 2,575 abstracts available. Structured extraction covers 43 papers and 44 findings, including two Ahmed findings. Selected full-text passages were checked for 13 papers. Three rows concern models and no finding received grade F for systematic minimization. All 14 topics remain open with zero qualifying comprehensive rounds. These papers overlap the 169-entry Round 30 register. Keep the counts separate. No models were run for this update.
