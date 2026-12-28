# CHARITH — Find existing implementations of virtual cells and developing nervous systems

Search public GitHub repositories for implementations that predict cellular development, tissue organization, neural wiring or sensorimotor learning. Use [CHARITH’s repository](https://github.com/CharithL/VIRTUAL_EMBRYO) as a read-only comparator. Keep our own work separate from independent implementations.

Start with AIDO Cell, Looped X-Cell, CytoBridge, Devo, CITE-VAE, Dynamic Landscape Analysis, stVCR, veloAgent, GeneMorphGen, MGRD, RiboNN, hh_sbi and UCE. Search repository descriptions, READMEs, code, releases, linked GitHub projects, related organizations and meaningful forks. Expand beyond these names to mechanistic simulators, stochastic developmental models, neural cellular automata, graph dynamics and hybrid statistical models.

For each serious candidate, inspect the model definition, state variables, training code, data loaders, evaluation scripts and example configurations. Trace what one computational step changes and whether that step corresponds to measured biological time. Check whether predicted outputs actually feed subsequent steps, whether the model receives future anatomy or known lineage labels, and whether hidden states can be inspected or ablated.

Prioritize repositories combining multiple biological processes, supporting unseen developmental stages or perturbations, or directly connecting measured molecular state to later physical or electrical behavior. Include simple baselines that compete with foundation models.

Return a ranked table with repository URL, commit SHA, paper DOI, licence, biological scope, inputs, outputs, time horizon, validation design, reported performance, datasets, checkpoints and missing dependencies. Cite exact source paths for major implementation claims. Separate runnable candidates, partial implementations, analysis-only repositories and placeholders. Identify the five strongest candidates for independent testing. Do not execute code, modify repositories or launch compute jobs.
