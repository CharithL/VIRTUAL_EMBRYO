# CHARITH R004B | Can early motion predict where a nucleus will go?

**Model design v0.2 · 20 December 2026 · C. elegans**  
Design only. No implementation, data split, model fit, locked predictions or experimental results. Independent evaluation depends on an acquisition and provenance audit.

At the first observed crossing of 50 nuclei, predict a 3D destination **five minutes later** for every nucleus visible at the cutoff. The question is whether the history of this embryo adds information beyond the usual path of a cell that occupies the same place in a typical embryo.

**[Architecture and controls](MODEL.md) · [Study protocol](PROTOCOL.md) · [Wang comparison](VELOCITY.md) · [Source decisions](EVIDENCE.md) · [Design settings](design.json)**

## How R004B works

```mermaid
flowchart TD
    A["First crossing of 50 nuclei"] --> B["Current 3D geometry and pace"]
    A --> C["Anonymous tracks over the last 10 minutes"]
    B --> D["M3 estimates identities and looks up motion"]
    B --> E["M7 reads spatial neighbours"]
    C --> E
    E --> F["M7 learns motion from each history"]
    D --> G["Lock destinations at 300 seconds"]
    F --> G
    G --> H["Independent scorer opens later tracks"]
    H --> I["Compare errors within each embryo"]
```

The ten minutes describe the **input history**. The five minutes describe the **forecast horizon**. At a verified 75-second cadence, this gives up to nine observed frames and a target four intervals ahead. Neither the actual future count nor intervening images enter the predictors.

## What counts as the destination?

Freeze one output slot per starting nucleus. If it stays intact, score its future nuclear centre. If it divides, score the midpoint of its daughters, applying the same rule recursively down each branch. Only the scorer sees future links. This avoids selecting easy cases by asking which cells survived undivided. The endpoint measures movement of a lineage centre. It does not recover daughter separation, division axes, cell counts or physical centres of mass. Those require the joint model in R004C.

## The main comparison

| Model | Forecast |
| --- | --- |
| M0 / M1 | Stay at the last position or extrapolate recent motion. |
| M2 | Use the normal motion around this location and stage in training embryos. |
| M3 | Infer current cell identities from geometry, then look up pace-adjusted motions in a training-only atlas. |
| M4 | Evaluate the Wang ancestor-velocity rule at its own generational time scale. Keep any five-minute adaptation separate. |
| M5 / M6 | Compare a local mechanical approximation and a spatial graph network. |
| M7 | Learn a displacement from anonymous tracks using temporal attention and spatial neighbours. Supply neither names nor an atlas. |
| M8 | Add a learned residual to the mechanical forecast and measure the incremental value. |

**M7 versus M3** asks whether a learned predictor beats recognition followed by lookup. Also compare against a recent-motion correction to M3, a snapshot-only network and an atlas supplied with verified prefix names. A win over a weak identifier alone cannot establish embryo-specific dynamics.

The most informative check asks whether each prediction fits **its own embryo** better than another. For the same named nucleus in two embryos at a similar pace, exchange the predicted deviations from the normal path. If the swapped deviations do just as well, the apparent gain may be an improvement to the average path. [The paired diagnostic](PROTOCOL.md#does-the-forecast-belong-to-this-embryo) specifies how to match embryos before looking at outcomes.

## Boundaries

- R004A addresses division timing. R004B addresses movement. R004C will need to generate divisions and both daughter positions without a future schedule.
- Only frames available through the cutoff may define coordinates, tracking, stage, pace, neighbourhoods and identity estimates. Learn population quantities inside training folds.
- Keep EPIC sealed. Keep the 105 previously examined controls in development. Resolve aliases, physical calibration, timestamps, mounting, session groups and previous exposure before assigning any independent test set.
- Keep molecular reporters, unseen perturbations and mechanistic claims separate. Position prediction alone cannot demonstrate active error correction.
- Preserve the [CHARITH verification sequence](../r003d_molecular_prediction/README.md). Verify the implementation on GitHub before execution. Commit and verify predictions before the scorer can read outcomes.
