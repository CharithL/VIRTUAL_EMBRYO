# From model discovery to validation

> [Adaptive learning · Current verdict and four reports](ADAPTIVE-LEARNING.md)

> [Round 30 · Revised verdict, papers, repositories and datasets](ROUND-30.md) · [Seven-paper report](reports/CHARITH-Review-30.md) · [Round 29 findings](ROUND-29.md)

**GPT revised verdict · 28 December 2026** · [Research journey](../JOURNEY.md) · [Five assignments](HANDOFF.md)

> December 29 update — [Read the revised priorities after the five-study audit and eight literature rounds](VERDICT-2026-12-29.md). The December 28 assessment below remains available for comparison.

**Prioritize STORIES for the first forecast audit.** The question is whether measurements at an earlier stage add predictive information about a later stage. CytoBridge remains important for a separate question about recovering interactions. KIF1A is the first archive to check for linked human neuronal measurements. These are proposed priorities. No new simulation or independent numerical reproduction was performed.

## Four reports returned from the platform searches

| Original report | Decision it informs | Main reservation |
|---|---|---|
| [bioRxiv and papers](reports/bioRxiv.md) · [20 models, 19 fields](reports/evidence.csv) | Distinguish later-stage prediction, interpolation and perturbation response. | The review reports 17 full-text assessments, two abstract-level leads and one developer summary. Evidence depth varies by version. |
| [GitHub implementation audit](reports/GitHub.md) | Devo has a separate experimental pipeline. Check how the predicted state and its age are advanced. | A possible source-time inconsistency is an audit lead. Its effect on the reported configuration remains unknown. |
| [Zenodo dataset audit](reports/Zenodo.md) | KIF1A assays span molecular state, transport, growth, synapses and activity. | Matching genotype across assays alone supplies group-level comparisons. Check whether the same biological replicates can be followed. |
| [Hugging Face checkpoint review](reports/Hugging-Face.md) | PerturbGen leads the supplied shortlist for downloadable trajectory models. | Availability, input compatibility and performance under a future-only split are separate checks. The open GB.Cell encoder and the newer AIDO Cell simulator are distinct. |

The five files above preserve the supplied contents under descriptive filenames. Their rankings reflect different tasks. Treat reported numbers as source claims and check access at the time of reuse. The previous [model register](../models/CHARITH-Virtual-Cell-Models-R2.csv) remains a historical snapshot.

## What changed

- **STORIES moves ahead of CytoBridge for forecasting.** The [STORIES paper](https://doi.org/10.1038/s41592-025-02855-4) compares RNA distributions at later ages. Three of the six reviewed comparisons go beyond the training period. The scope of feature selection, alignment and tuning needs verification. A later RNA distribution is different from predicting absolute coordinates or following one axon.
- **CytoBridge remains a test of mechanism.** The [spatial benchmark S8](https://cytobridge-spatial.readthedocs.io/en/latest/tutorials/paper_figures/loto_benchmark.html) omits internal stages while retaining later observations. For six MOSTA comparisons the mean of the paired linear optimal transport to CytoBridge error ratios was 0.866870, about 13.3% lower on average. This is a dataset-specific relative error result. An interaction term improving fit does not establish that it recovers the biological cause.
- **Keep developmental history visible.** [Dynamic Landscape Analysis](https://doi.org/10.1371/journal.pbio.3003953.g012) captured delayed signal activation but initially missed commitment after withdrawal. Keep that initial prediction distinct from subsequent fitting. Compare [scNODE](https://github.com/rsinghlab/scNODE) as an RNA-only forecasting reference where populations and scoring match.
- **Tighten model selection.** The supplied paper review reports [Telen-NOCAP](https://doi.org/10.64898/2026.08.22.746387) selected a checkpoint across ten seeds using held-out responses. Its top-20 gene evaluation also depends on the observed response. Reserve separate validation and test groups, report all seeds and measure discovery of responsive genes separately.
- **The local protein gap remains.** [SR2P](https://doi.org/10.64898/2026.03.04.709692) estimates a surface-protein panel in tissue at the same time. Testing transport to a developing axon tip requires a matched compartment and a time delay. [KIF1A](https://zenodo.org/records/22150245) is a promising archive to audit for this purpose.

## Revised review order

The earlier GPT shortlist, in order of scientific relevance, was STORIES, Devo, Dynamic Landscape Analysis, RegVelo, spatial CytoBridge, the neuroepithelial cellular automaton, scNODE, PerturbGen, hh_sbi, the Ferrario tadpole model, SR2P and CITE-VAE. The [five assignments](HANDOFF.md) use a different order because each resolves a specific uncertainty before architecture design. A successful result in one test cannot validate the entire chain from expression to learning.
