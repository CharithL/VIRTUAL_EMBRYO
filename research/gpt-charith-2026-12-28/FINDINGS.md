# What can the next model use?

**GPT synthesis · 28 December 2026**  
The best measured local connection in this review is the effect of a motor neuron's spike history on the current recorded in a target muscle cell. The evidence gets weaker when a model needs to predict force, the motion of the animal, or the sensory consequences of that motion in the same specimen. None of the reviewed results establishes a continuous forecast from gene expression to durable learning.

## Experimental evidence

The row identifiers below refer to the [measurement table](interfaces/CHARITH-Relationships.csv). They identify the conditions, figure and source for each result. A prediction must preserve compartment, age, units, organism and sampling interval. Even adjacent results often come from different animals.

| Interface | What the measurements support | What a downstream model would still need |
|---|---|---|
| 1 · Neuronal RNA → local protein | A02 and the [detailed evidence review](previous/architecture/Interfaces-1-and-6.md) report a correlation of 0.014 between RNA and protein enrichment ratios across 955 genes in P3 mouse callosal growth cones. [Study](https://pubmed.ncbi.nlm.nih.gov/30626971/) | Local copy numbers and their changes over time, including transport, synthesis and loss. The enrichment result weakens a single-ratio proxy. It leaves open models using additional variables. |
| 2 · Signal and tissue → movement of the growth cone | B02–B08 distinguish cue orientation, initial pause, resumption and speed. In B07 the resuming groups had similar speeds despite different delays. [Study](https://pubmed.ncbi.nlm.nih.gov/22457492/) | A direction and speed measured after receptor state, local signal and geometry are measured together. Treat still-stalled axons separately from those that resumed. |
| 3 · Synaptic state → branch fate | In B17, 10.6% of the brightest tip puncta and 37.9% of the faintest disappeared within four hours. Brightness at the base did not predict survival of the associated new branch. [Study](https://pubmed.ncbi.nlm.nih.gov/16571768/) | Compare branch fate with and without earlier synaptic measurements, controlling for position and age. A punctum disappearing and a branch retracting are separate events. |
| 4 · Channel expression → conductance and release | C02–C10 provide downstream measurements. C03 reports a mean evoked endplate current magnitude of 18.1 nA at 0.2 Hz across 17 recordings. The recovery fit in C05 includes time constants of 43.1 ms and 2.65 s. [Study](https://pubmed.ncbi.nlm.nih.gov/26715759/) | Measure how expression constrains functional channel density and release within the relevant developmental stage and motor subtype. |
| 5 · Activity → force and feedback | C12–C15 connect activity, bending and spinal sensory responses under distinct conditions. [Study](https://pubmed.ncbi.nlm.nih.gov/26946992/) | A paired relation between electrical current, force and body motion, then the sensory response to that motion. |
| 6 · Experience → persistent neural change | C16–C17 demonstrate short-lived changes in motor drive after visual feedback. [Study](https://pubmed.ncbi.nlm.nih.gov/27881303/) | Delayed retention, a relevant structural measure and transfer to a subsequent task. Adaptation lasting seconds cannot answer the question about lasting learning ability. |

## How the model priorities changed

1. **CytoBridge** is the strongest new spatial lead in the [ten-paper follow-up](models/ten-paper-review.csv). It uses spatial proximity and ligand–receptor information while reconstructing cell states, positions and population size. Check whether withholding a future age and removing neighbor information changes performance relative to stVCR and veloAgent. The existing evidence does not establish that CytoBridge can replace those methods.
2. **Devo** merits review for population forecasts over developmental stages. The earlier decision to hold it as a full simulator still applies. A population distribution at a later age does not recover the trajectory of one neuron. [Zebrafish evaluation](https://github.com/zhoujt1994/devo_paper/blob/main/methods/4b_04_zebrafish_later_stages.md)
3. **Dynamic Landscape Analysis** supplies an experimental test of developmental history. Delayed signaling favored the predicted motor neuron lineage. On withdrawal the model initially expected more cells to return to another state than observed. Keep the subsequent fit separate from that prediction. [Figure 12](https://doi.org/10.1371/journal.pbio.3003953.g012)
4. **UCE** is a candidate for comparing developmental ordering across species. Transfer of perturbation responses requires its own evidence. **PING** and linear regressions offer statistical comparisons for perturbation models. **CITE-VAE** is relevant when the prediction includes biological time. See [R2](models/CHARITH-Virtual-Cell-Models-R2.csv) and the [follow-up](models/ten-paper-review.csv).
5. **Telen-NOCAP** targets human forebrain organoid gene responses. The reported ΔDE correlation of 0.901 uses the 20 genes most changed in the measured test response. Also score discovery of responding genes without that information. [Methods](https://doi.org/10.64898/2026.08.22.746387)
6. **GeneMorphGen** asks how much RNA adds when some anatomy is supplied. **MGRD** predicts future images using earlier images. A comparison of those papers cannot tell us whether measured RNA adds to an image-based forecast of branch survival. That requires the two inputs in the same experiment.

## Access and interpretation

The [historical decisions](models/CHARITH-Model-Decisions.csv) preserve the reasons for holding AIDO Cell and Looped X-Cell and stopping the CellGemma test. There is no CHARITH result from that unrun test. Computation steps inside a network need independent calibration to represent elapsed biological time. An accessible alternative for perturbation output comparisons is [Lingshu-Cell](https://huggingface.co/bibona/lingshu-cell/tree/main). A filename confirms a listing. It does not establish that a downloaded model works.

The [WARP study](https://doi.org/10.64898/2026.02.07.704095) and [analysis repository](https://github.com/Zebrafish-WARP/WARP) allow a distinct question. Does marker expression help explain calcium activity beyond position and stimulus when an entire fish is left out? The main cohort has three fish. Report each separately. The 41-gene panel was measured after imaging. Activity-responsive markers can encode the outcome. This comparison can test cross-modal information, while a baseline RNA forecast needs expression measured earlier.

## How to read the evidence grades

The [screening criteria](previous/architecture/CHARITH-6571-screen-criteria.md) use a for association, b for experimental effects, c for a numerical response function and d for a prediction made before its test on withheld data. The supplied abstract labels are provisional. Preserve the time at which a prediction was made, what was withheld, who evaluated it and whether the result was later refitted. A retrospective held-out split, a prospective experiment and independent replication answer different questions.

The [older architecture proposal](previous/architecture/CHARITH-Proposed-Architecture.pdf) presents one possible design. Its conclusions and any borrowed parameters remain attributed to that proposal. In particular, the evidence does not rule out every RNA-to-protein model. No parameter transfer to a human embryo is authorized by a similarity in terminology alone.
