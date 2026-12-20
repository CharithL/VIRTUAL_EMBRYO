# CHARITH–HIMARI | From journal findings to testable mechanisms

**Phase 1 discovers reports. Phase 2 extracts evidence that a reviewer can trace to a source.** The first question is whether early molecular condition, anatomy and activity can be linked to later development in the same animal. The long-term goal remains a human day-56 simulator. A result from a developing animal circuit is a lead for that goal, never an automatic human parameter.

[Run the intake tool](INTAKE.md) · [Source review with pinned code](REPOSITORIES.md) · [Architecture and decision rules](DESIGN.md) · [Earlier project proposal](../proposals/charith-himari/README.md)

## First run

[View the audit and review queue](checks/README.md). The bounded live Europe PMC search retrieved **50 reports**, including 49 abstracts. The parser flagged 10 mentions and a potential preprint/journal pair. The separate three-excerpt check yielded 12 mentions. All are provisional. All 15 software checks passed.

## The decision that drives the design

Use C1 to describe **what we can observe**, C2 to propose **what could explain it** and DESCARTES to test **what a model actually learned**. HIMARI records each attempted comparison. The research agent can ask for evidence that would change a decision. It cannot award itself a better score by choosing an easier endpoint.

```mermaid
flowchart TD
  R[Registered question] --> Q[Phase 1 search]
  Q --> P[Reports and versions]
  P --> E[Phase 2 extraction]
  E --> C[Claim with source location]
  E --> S[Specimen and assay links]
  C --> V{Review}
  S --> V
  V -->|Gap or conflict| G[Targeted evidence request]
  G -->|Budget remains| Q
  V -->|Supported| K[C1 vocabulary]
  K --> H[C2 competing hypotheses]
  H --> B[Candidate proposal]
  B --> I[Independent evaluation]
  I --> T[HIMARI trial history]
  I --> D[DESCARTES probe record]
  D --> T
  T -->|Development feedback only| G
```

**Current boundary.** The prototype stops at located candidate evidence and review decisions. The diagram also shows planned interfaces. C1 concepts can be proposed in Phase 2. Automatic vocabulary changes, C2 model generation, hidden-state analysis, simulation, meta-learning and Phase 3 evaluation remain outside this release. No background worker is scheduled.

## What the system should ask next

| Observation | Competing explanations | Discriminating evidence to retrieve |
|---|---|---|
| A treatment label appears useful | Treatment predicts growth, or recording conditions identify the batch | Within-batch controls, identifiers and an independently recorded cohort |
| A count stops increasing | Maturation, measurement ceiling or balanced turnover | Assay range and individual appearance and disappearance records at the same age |
| Calcium and anatomy appear in one study | Same animal observed twice, or different cells pooled by stage | Subject, cell and session join keys plus their time offsets |
| A latent state predicts a growth variable | The network learned it, was given it, or can reconstruct it from age | An independently measured target, time-only and raw-input controls, and matched random networks |

## Readiness

1. **Discovery** preserves the query, provider, run and source identifiers. Duplicate hits do not become independent studies.
2. **Extraction** preserves the source passage and typed candidate. A measured interval, a treatment name and an inferred rate are different data.
3. **Review** can accept the transcription, reject it or flag uncertainty. A supported transcription alone never enrolls a specimen.
4. **Future evaluation** requires documented sampling units, eligible clocks, access, overlap screening and a separate frozen protocol. Current R003D and R003E remain under their original owner.

The phase numbers here follow the current project plan of discovery, extraction and prediction pilots. The earlier proposal used a different rollout numbering.
