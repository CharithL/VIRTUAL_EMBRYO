# Which features of a developing circuit shape learning?

**GPT revised verdict · 29 December 2026** · [Chronology](../JOURNEY.md) · [Previous verdict](ROUND-29.md) · [Round 30 report](reports/CHARITH-Review-30.md) · [Evidence](reports/CHARITH-Evidence-30.csv) · [Queries](reports/CHARITH-Log-30.csv)

**Test the intervening neural response as well as the final behavior.** The clearest reason is an odor that flies learned poorly despite a broad sensory response. A model could anticipate the behavioral difficulty and still give the wrong explanation. The next question for CHARITH is which properties established during development are sufficient for a defined learning task, and which simply improve speed or precision.

## What changed after Round 29

The [Zavitz model, version 2, Figures 4 and 6](https://www.biorxiv.org/content/10.1101/2021.02.10.430647v2.full.pdf) attributed poor recall of pyrrolidine in its biased network to very sparse recruitment of Kenyon cells. [MacKenzie and colleagues, version 2, Figures 4–5 and Table S3](https://www.biorxiv.org/content/10.1101/2025.10.29.684686v2.full.pdf) later reported broad recruitment and no detectable conditioning to this odor in their reward and punishment assays.

| Fraction of Kenyon cells responding | Farnesol | Pyrrolidine |
|---|---:|---:|
| Zavitz, bias only (B₁G₀) | 5.3% | 0.004% |
| Zavitz, connectome variant (C) | 5.4% | 0.06% |
| MacKenzie, average across imaging samples | 6.7% | 17.4% |

**Pyrrolidine recruited a larger fraction than farnesol in 17 of 19 sample rows.** In the [calculation table](Round-30-odor-comparison.csv), subtract each reported non-responder percentage from 100 and compare the two odors within the same row. The median paired difference was +9.6 percentage points. We counted each sample once. This descriptive check uses rounded values from the published supplement. The animals in the separate behavioral assays cannot be linked to these imaging rows.

The two studies share a senior author and use different definitions of activity. Zavitz represented pyrrolidine with one sensory channel. MacKenzie assigned two channels, VL1 and VM5d, and measured calcium responses. Direct stimulation of VL1 also evoked broad responses. The authors found little support for repeated VL1 inputs to the same cells or an unusually high number of synapses per connection. A downstream restriction on plasticity remains a hypothesis. The studies therefore offer a useful comparison with no controlled replication of the model.

In MacKenzie Figure 5, all eight associations between recruitment or connectivity and behavior across the full six-odor panel had reported p-values of at least 0.08. Excluding pyrrolidine left five odors and raised both 24-hour punishment fits to R² = 0.88, p = 0.02. Keep the full panel primary and report exclusions separately. The 30-minute and 24-hour group scores cannot establish individual rates of forgetting.

## Revised order for the seven additions

| Priority | Evidence | Decision for CHARITH |
|---|---|---|
| 1 · [Ahmed et al.](https://doi.org/10.1016/j.cub.2023.05.064) | Developmental manipulation, Figures 2, 6 and 7. A small remaining population supported simple odor associations. Expanding the population improved two-choice learning. Extra dendritic claws accompanied poorer fine discrimination. | Separate population size from inputs per cell. The Tao intervention increased claw number by about 50%, reduced cell count by 25% and altered some axons. It cannot isolate a single causal variable. |
| 2 · [Zavitz et al.](https://www.biorxiv.org/content/10.1101/2021.02.10.430647v2) | The modeled capacity at 75% recall was about 280 arbitrary associations with random wiring, 240 with biases or the connectome, 140 with grouping and 100 with both biases and grouping. | Compare recall with generalization on the same prespecified odor pairs. The study selected the closest pairs separately for each network. Its capacities are simulation results. |
| 3 · [Abdelrahman et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8670477/) | Figure 6 links each additional projection neuron to about 6–15% fewer synapses per input connection, depending on cell subtype. Coordinated variation improved simulated performance. | Compare input count alone with count, synapses per connection and inhibition together. The estimates come from one adult hemisphere and use anatomy as a proxy for physiological strength. |
| 4 · [Manoim et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC9613607/) | Reducing muscarinic signaling preserved aversion to the paired odor but increased aversion to a novel odor. An adult-only intervention reproduced the learning deficit. | Measure each odor separately. A poor choice score can reflect inappropriate generalization. A physiological effect in adults leaves its developmental origin open. |
| 5 · [Srinivasan et al.](https://doi.org/10.1371/journal.pbio.3002206) | Repeated odor responses in flies and mice varied across trials. In the main fly example around 5% of cells responded reliably and another 7% variably on an average trial. | Evaluate trial reliability. The reported decoder masks cells by odor before splitting trials. Test a version in which the true test odor and held-out trials are unavailable to preprocessing. |
| 6 · [Jacob et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8409488/) | Prior exposure temporarily suppressed reward-memory expression. Context changes or a four-hour delay could remove the impairment. | Separate acquisition, competing memories and retrieval. |
| 7 · [Wong et al.](https://doi.org/10.1101/lm.052159.120) | Activating octopaminergic neurons during testing alone disrupted fine odor discrimination in larvae. | Control for the animal’s state at test and for its ability to detect and choose between the stimuli. |

The initial report ranked compensation fifth. It moves up because input count and per-connection strength may compensate for one another. Lateral signaling remains essential to interpreting a behavioral score. These effects make the combination of early anatomy, physiology and learning history more informative to test than a single count.

## Papers, code and datasets

| Use | Resources | What is available |
|---|---|---|
| Reproduce compensation analyses | [PNAS article](https://doi.org/10.1073/pnas.2102158118) · [MATLAB repository](https://github.com/aclinlab/CompensatoryVariability) · [Connectome instructions](https://github.com/aclinlab/CompensatoryVariability/tree/main/connectome) | Repository and instructions inspected. The anatomy workflow calls for hemibrain v1.1 inputs. The article links simulation results in Dataset S1. |
| Compare wiring assumptions | [Zheng et al., Round 27](https://doi.org/10.1016/j.cub.2022.06.031) · [Python repository](https://github.com/bocklab/pn_kc) · [Figshare inputs](https://doi.org/10.6084/m9.figshare.19092242.v1) | The repository README links the inputs. This is a related implementation. An original Zavitz code release remains unconfirmed. |
| Study repeated sensory responses | [Fly recordings](https://zenodo.org/records/8166598) · [Mouse recordings](https://doi.org/10.48324/dandi.000167/0.220928.1306) · [Analysis software](https://doi.org/10.6084/m9.figshare.23994708) | The fly record was inspected. The other two identifiers come from the PLOS Biology data statement. Their file contents remain unchecked. |
| Check whether categorization preserves discrimination | [Chan et al.](https://doi.org/10.1016/j.celrep.2026.117911) · [Imaging, traces and code](https://zenodo.org/records/21821328) | A separate comparison outside the seven additions. The models showed a categorization advantage for one cell subtype while maintaining over 96% discrimination among the tested food odors. Classifier scores leave behavioral transfer unresolved. |

## Decisions and remaining work

1. Retain the [matched RNA and chromatin study](VERDICT-2026-12-29.md#first-decision) as the first molecular test. In parallel, test how much information the initial circuit supplies about learning.
2. Compare random input selection, local access and added preference for particular input types. Match cell subtype and input count. Test whether compensating synapse counts add predictive value. Hold out entire animals and, separately, previously unseen odors.
3. Score recruitment, response overlap, learned preference, transfer to a different odor and delayed performance separately. Require paired measurements before interpreting a sequence of population results as an individual forecast.
4. Define the task and acceptable performance before claiming a minimum. Look for preserved ability after removal, loss under selective disruption and restoration with rescue. Test alternative biological routes to the same behavior.

The evidence supports task-specific developmental constraints in flies. It leaves the smallest sufficient set, prediction of lasting learning in individuals and transfer to human prenatal development unresolved.

## Record integrity

Round 30 adds seven evidence rows and 23 query records. Its cumulative CSVs preserve all 162 earlier evidence rows and 186 earlier queries. Ahmed, Zavitz and Abdelrahman had already appeared in the earlier discovery queue. They are new to the reviewed table. The search remains open. The supplied CSVs retain the initial resource labels and ranks. This assessment records the subsequent checks separately. No model training, simulations or raw imaging reanalysis were performed.
