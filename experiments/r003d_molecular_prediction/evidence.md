# Evidence inventory and design rationale

Reviewed on 20 December 2026. Repository revisions fix the background as it stood before Phase 3.

| Evidence | Exact locator and decision |
|---|---|
| [Project proposal](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/f2f4f2afafcb0d5c9c634eb786a3939ceb2cee07/research/proposals/charith-himari) | Retain the separation between measurements, inferred features and assumptions. Require replication for promotion. This pilot makes no autonomous changes. |
| [R003A](../r003a_zebrafish/results/README.md) | Hour 36 daily rhythm underperformed. The four-horizon slowing observation is exploratory and cannot establish transfer. |
| [R003B](../r003b_zebrafish_validation) | No qualified independent validation of larval puncta. Keep the endpoint separate. |
| [R003C](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/f2f4f2afafcb0d5c9c634eb786a3939ceb2cee07/experiments/r003c_xenopus) | PROTOCOL.md, geometry.py, forecast.py, lock/source.json, lock/predictions.json and results/README.md. Known day-four cable length scores. Slowing vs line inconclusive. The same 37 trajectories are reused. |
| [Duet rounds 1–14](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/7d2ca97fbcc9877d00abbe291c374a8938285e6d/experiments/claude_duet_loop/LOG.md) | Worm results across related tasks share specimens. The Xenopus D-serine and zebrafish myelin results limit generalization. Infant length is a separate non-neural endpoint. No pooling across rounds. |
| [Duet candidate inventory](https://github.com/CharithL/VIRTUAL_EMBRYO/blob/7d2ca97fbcc9877d00abbe291c374a8938285e6d/experiments/claude_duet_loop/notes/DATA_QUEUE.md) | Li morphology and function prioritized in R003E. Drosophila arbor datasets are anatomy leads. Reusing Kutsarova cannot count as new animals. |
| [Kutsarova et al., PLOS Biology](https://doi.org/10.1371/journal.pbio.3002070) | Daily imaging and image analysis methods. Stage 45–46, contralateral RGC, one labeled axon selected. Our full cable includes terminals and differs from the paper's restricted skeleton. |
| [Figshare 22184155.v1](https://doi.org/10.6084/m9.figshare.22184155.v1) | Project 160870. Mastersheet_contra_daily.xlsx, Conversions_all, CellNames/Day/Group as mapped in R003C. Select records[kind=daily].frames[1..4] and sources[file_id].name/sha256. SWC columns 1, 3–5, 7 are node, XYZ µm, parent. File provenance in lock/sources.csv. Raw files from prior verified cache. No separate redistribution license verified here. |
| Exclusions | Fast ipsilateral series (22184212, 22183486, 22186087), unmatched Jacob and all non-daily entries. Retain and flag two spelling repairs and one 840-nm filename. No universal animal or clutch ID. |

Both studies are from published data. Neither treatment assignments nor spine densities identify a molecular mechanism. Molecular concentrations, synaptic partners and per-synapse function are unavailable in the R003D input.
