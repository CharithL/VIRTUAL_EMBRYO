# CHARITH design assessment

17 December 2026 · Project owner's assessment, edited for Markdown with the proposed feedback paths made explicit

The evidence supports beginning a prototype. Use the [standalone review](sources/CHARITH-Review.md) as the primary architectural reference and the [longer report](sources/supplement/charith-from-one-cell-to-neural-circuits.md) as supplementary research.

## What to learn from existing models

| Model | Contribution to investigate |
| --- | --- |
| Cang et al. | A mouse zygote representation through a 128-cell late blastocyst |
| SimuCell3D | Physical growth, deformation and division |
| MG# | Implantation and tissue remodeling |
| Berkhout | Neural tube closure through genetic and mechanical interactions |
| NeuroDevSim | Neuronal migration, neurite growth and target contact |
| Ferrario et al. | Connectivity from sampled axon and dendrite geometry, neural activity and swimming |
| Roussel et al. | Spontaneous motor activity and movement in zebrafish models |
| Yamada et al. | How the physical environment changes sensory experience and cortical organization |
| CE_locomotion | A closed loop linking movement, sensory information, neurons and muscles |

## Why start with the tadpole?

[Ferrario et al.](https://doi.org/10.1371/journal.pcbi.1009654) trace a route from anatomy to a functional circuit and swimming. Skin stimulation starts activity. The resulting movement does not continuously feed back to grow or prune the circuit. The authors discuss the limits of evidence for proprioception in newly hatched tadpoles. A feedback extension would be an experimental hypothesis.

[Yamada et al.](https://doi.org/10.1038/srep27893) show how movement and the surrounding environment shape sensory patterns that influence a model cortex. Combining these principles raises a more specific question. Can feedback influence the construction of the nervous system itself, including neuronal growth and connectivity, alongside changes in existing synaptic weights?

## Proposed experiment

```mermaid
flowchart TD
    P["Virtual progenitor cells"] --> D["Cell differentiation"]
    D --> G["Neuronal growth and target selection"]
    D --> M["Muscle development"]
    G --> S["Synapse formation and removal"]
    S --> A["Neural activity, including spontaneous firing"]
    A --> C["Muscle contraction"]
    M --> C
    C --> B["Physical movement"]
    E["External environment"] --> B
    E --> R["Sensory receptor activation"]
    B --> R
    R --> A
    A -.->|Test growth effects| G
    A -.->|Test contact survival| S
```

The dashed arrows are hypotheses. Track the birth and loss of individual synapses separately from strength changes at surviving synapses. Compare a body receiving its own feedback with a paired body receiving recorded sensations and a third with sensory input disconnected. Perturb the paired body's motor output independently so replay cannot simply recreate the live trajectory. Freeze learning before testing each circuit under the same unfamiliar conditions.

## Evidence limits and source correction

- In the [evidence table](sources/CHARITH-Evidence.csv), 22 of 26 license fields contain a question mark, one more says “Pending”, and nine code fields are blank. A filled code field can still be a lead.
- Neither review supplies a completed numerical comparison of the feedback conditions.
- The supplementary report labels the Cang implementation C++. Use **C and OpenCL** per the [cited source tree](https://github.com/yangyaw1/embryo-rule-based/tree/c6164184bea99070b2703914efb5bd61c9d2cba2) and the evidence table. The archived report remains unchanged.
- No model in these reviews demonstrates continuous development from fertilization to functional neural learning.

**Next priority** is computational neuronal self-construction, from virtual neural progenitors through differentiation, axonal growth, target selection and synapse formation to activity-dependent changes in developing connectivity.
