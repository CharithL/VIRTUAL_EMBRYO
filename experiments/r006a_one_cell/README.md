# CHARITH R006A | From one recorded nucleus to 50, then 350

22 December 2026 · *C. elegans* · independent execution requested · exploratory

**Can a simulation that starts each cell's clock at its predicted birth and moves it relative to its predicted parent outperform a fixed wild-type atlas?** The primary forecast runs from the first recorded P0 nucleus through the first frame with at least 50 nuclei. A prespecified continuation tests accumulated drift through at least 350. Both come from one uninterrupted simulation.

- [Opus execution guide](OPUS.md) has the complete procedure for a new operator. Use the exact commit supplied with the assignment.
- [Data audit](DATA.md) records which real embryos qualify, how the six were identified, and the nine unresolved records.
- [Protocol](PROTOCOL.md) fixes the comparison, clocks, outcome definitions, failure rules and interpretation.

The input is a single tracked nuclear position. After centering it is one point at the origin. It carries no orientation, scale, cell-cycle phase or genotype information. All three mutant cases receive the same forecast trained on wild types. This experiment tests whether a learned population model can reproduce a developmental sequence and transfer to a small mutant sample. It cannot establish individual prediction, genotype effects, cell fate specification or nervous-system development.

No code from earlier CHARITH experiments, private credentials for the data, GPU or external weights are required. Only the compressed wild-type archive is used for fitting. The other six pinned archives are opened after an external prediction commitment. Keep all tracks, forecasts and individual scores private. This directory contains no scientific results.
