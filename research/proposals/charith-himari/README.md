# CHARITH research proposal · From papers to developmental predictions

**19 December 2026 · Proposed design · No agents or experiments are active under this proposal**

**Recommendation.** Start with one supervised exchange between ChatGPT and Claude Code through GitHub. Ask them to find out whether existing human spinal cord data can support a prediction at a later developmental stage. The first deliverable is an evidence review, including a clear account of any data gaps. A simulation would require a separate, published protocol.

[GitHub handoff and example task](github-handoff.md) · [Original CHARITH assessment](../../CHARITH-Assessment.md) · [Current atlas comparison](../../../experiments/hosta_hesta/RESULTS.md)

## What we want to learn

CHARITH aims to model human development from fertilization through **day 56 after fertilization**. The long-term question is how inherited processes, physical growth and emerging neural function interact. We can make progress by answering a smaller question repeatedly.

> Given what was observable at the starting stage, does adding a specific biological mechanism improve a later prediction on an independent specimen? When does the simpler model still win?

A forecast for one tracked embryo, a forecast for a later population of different embryos and a reconstruction between two known stages are three different results. Each needs its own evidence and score.

## How the three systems work together

```mermaid
flowchart TD
    Q[Research question] --> R[Research engine]
    R --> E[Evidence with sources]
    E --> C{Suitable data and method?}
    C -->|Missing evidence| G[Record the gap]
    C -->|Yes| P[Publish a comparison plan]
    P --> S[Developmental simulator]
    P --> B[Simple baseline]
    S --> V[Compare on development data]
    B --> V
    V --> M[Model selection and meta-learning]
    M -->|Suggest next question| Q
    M -->|Freeze candidate| H[Independent evaluation]
    H --> D[Report result and limits]
    G --> Q
```

The arrows describe decisions. For example, if mouse data help with cell identity but timing errors increase, the next search should look for independently measured human developmental timing. A maintainer releases each new task. Independent evaluation ends a comparison. Once its results have been seen, the same specimens cannot serve as fresh confirmation of a revision.

### 1. Research engine

Start with a missing observation or competing explanations. Search PubMed, Europe PMC, bioRxiv, computational biology journals and linked data repositories. Follow citations in both directions. Record the query, search date, accessible sections and exclusions. Group a preprint and its journal version together. Check whether apparently independent papers reuse specimens.

Extract one claim per record. Keep the source location, species, tissue, developmental clock, observed variables, units, uncertainty and relevant model assumptions. Distinguish **measured**, **inferred**, **assumed** and **simulated** quantities. Preserve conflicting estimates. A missing parameter stays unknown. A reviewer checks the cited table, figure or methods passage before the claim informs a model.

This extends a real precedent. [Barham and colleagues](https://pubmed.ncbi.nlm.nih.gov/38857815/) modeled epiblast development in CompuCell3D. Their [methods, section 2.3](https://www.preprints.org/manuscript/202309.2097) describe using Abstract Sifter to mine PubMed and consulting Mouse Genome Informatics and Reactome. [INDRA](https://doi.org/10.15252/msb.202211325) provides a second precedent for converting research claims into structured statements and resolving duplicates. Neither step by itself establishes predictive value.

### 2. Developmental simulator

Use the smallest representation that can predict the chosen observation. Keep the biological state separate from what a particular assay can measure.

| Layer | State carried forward when evidence permits | Observable comparison |
|---|---|---|
| Molecular | Cell identity, regulatory state and local signals | Expression distributions or marker prevalence |
| Anatomical | Cell count, size, position, neighbors and lineage | Tissue extent, cell proportions or spatial domains |
| Functional | Excitability, connectivity and recent activity | Onset distributions, burst timing or recorded movement |

An implementation specifies its initial conditions, clock, update rule, uncertain parameters and outputs. Record whether divisions, movements or identities were supplied or emerged. Translate predictions to the same measurement units as the observations. A spatial bin may contain several cells. A culture day does not imply a human Carnegie stage.

A published method can enter through a reviewed software interface that receives permitted early inputs and returns predictions plus uncertainty. Record the code revision, license, dependencies and any changes from the paper. If code or parameters are missing, label the work as a proposed adaptation. Keep downloaded code outside the execution path until reviewed.

Each run would save the input record IDs, model and data versions, random seed, predictions and measured errors. This makes it possible to trace a poor forecast back to an assumption or a missing measurement.

For a later neural study, let anatomy constrain activity and test one proposed effect of activity on subsequent structure. Compare the coupled version with a version that disables that effect while keeping starting conditions fixed. Require time-linked measurements before making an individual developmental claim. The system choosing a model and the neurons learning within a model operate on separate clocks.

### 3. Model selection and meta-learning

Borrow the research register and trial history from [HIMARI Core](https://github.com/CharithL/HIMARI_CORE/blob/master/docs/BUILD_GUIDE.md#12-research-and-validation-engine) and its [registered comparisons](https://github.com/CharithL/HIMARI_CORE/blob/master/research/register.yaml). Replace proposed trading strategies with candidate methods found in papers. Keep every eligible comparison, including failures.

Initially, use explicit rules. Match the target, available measurements, species, starting stage and forecast horizon. Rank candidates by improvement over the strongest eligible baseline on development data, uncertainty, reproducibility and cost. Allow **no improvement** and **insufficient evidence** as results.

Only train a meta-learner once the register contains enough independent tasks to reserve entire studies for evaluation. Give it task characteristics available before evaluation and prior development scores. Ask it to predict which method family to try next. Compare that choice against always using the same simple method and always using the strongest historical method. If it cannot improve selection on new studies, retain the explicit rules.

## First proposed research task

**Can we forecast the distribution of human spinal progenitor identities at a separately labeled later Carnegie stage?**

| Evidence to inspect | Useful contribution | Limit to preserve |
|---|---|---|
| [HOSTA](https://www.nature.com/articles/s41556-026-02128-y) | Early human cell identities and spatial context across CS7–13 | Verify specimen counts and assay access for each stage. Published figures and raw matrices support different claims. |
| [HESTA](https://www.nature.com/articles/s41586-026-10545-0) | Spatial localization in early human organs | Our early specimens share the label CS12–13. Treat this as one group. Section depth is spatial. |
| [Rayon et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8353162/) and [HCA catalogue](https://explore.data.humancellatlas.org/projects/6621c827-b57a-4268-bc80-df4049140193) | A human spinal series with CS12, CS14, CS17 and CS19 samples in Figure 1 | Check biological replication, anatomical coverage, labels and access before selecting a target. |

The [existing marker comparison](../../../experiments/hosta_hesta/RESULTS.md) passed its threshold in only one of two primary specimens. The [CS13 interpolation pilot](../../../experiments/organoid/RESULTS.md) improved over human-plus-mouse when extra sources were included, yet human-only interpolation remained best. The [organoid activity study](../../../experiments/virtual_organoid/v03/RESULTS.md) also found a strong age-only baseline. All three are prior exploratory evidence. None is an untouched final evaluation for this proposal.

**A useful first outcome may be a gap.** If no compatible later sample exists, identify exactly which stage, tissue, assay or identifier is missing. If one later donor is available, an exploratory prediction is possible. It cannot estimate between-donor variation.

## Conditions for a later comparison

1. **Commit before running.** Pin the data manifest, code revision, eligible models, baseline choice, target, scoring rule, exclusions, tuning budget and decision threshold on GitHub. Require separate authorization to run. Commit results separately, including unsuccessful runs.
2. **Keep time and specimens intact.** Split by donor or embryo, keeping sections, cells and images together. Freeze label mapping and preprocessing using training data only. Use earlier stages alone for forecasting. If later anchors enter, report interpolation separately.
3. **Compare like with like.** For composition, compare the last observed proportions, a simple trend where stages permit one, and one literature-derived candidate. Start with human-only inputs. Add mouse or organoid evidence separately. Model developmental timing explicitly when transferring across species.
4. **Score at the biological unit.** For a fixed list of mutually exclusive cell classes, use half the sum of absolute differences between predicted and observed fractions, including an agreed residual class for unassigned cells. Zero means identical composition. Report each donor equally, per-class errors and uncertainty across donors where estimable. Keep spatial and functional scores separate.
5. **Make a decision.** Before evaluation, specify the smallest meaningful improvement using measurement repeatability and the intended use. Promote a candidate for independent replication only if the paired improvement clears that threshold with adequate uncertainty bounds. Otherwise report a loss or an inconclusive result. Forecast accuracy alone cannot establish a causal mechanism.

## Rollout and stop conditions

| Phase | Deliverable | When to stop |
|---|---|---|
| 1 · Supervised handoff | One request, one evidence PR, one independent review | Unsupported claims, inaccessible data or unresolved stage labels |
| 2 · Optional automation | Two separately authorized GitHub triggers with a manual fallback | Duplicate dispatch, unexpected write or missing provenance |
| 3 · Approved benchmark | A frozen protocol and a separate results record | Leakage, incompatible measurements or too few independent units for the planned claim |
| 4 · Adaptive selection | A comparison of method selection on previously unseen studies | No improvement over simple selection rules |

No account connection, schedule, GitHub Action, model training or GPU rental is part of adopting this document. The [handoff proposal](github-handoff.md) specifies what would need to be enabled later.
