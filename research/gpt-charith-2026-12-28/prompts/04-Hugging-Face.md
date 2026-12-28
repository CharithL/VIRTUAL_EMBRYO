# CHARITH — Find accessible virtual-cell foundation models, checkpoints and evaluation datasets

Search Hugging Face Models, Datasets and Spaces for systems that predict cellular responses, developmental trajectories, spatial interactions, protein abundance, neuronal morphology or electrical activity. Look for both general-purpose and specialist models, including smaller models that could outperform large foundation models on narrow biological tasks.

Start with AIDO Cell, X-Cell, Looped X-Cell, Lingshu-Cell, Arc State, UCE, Geneformer, scGPT, Nicheformer, CellGemma, CAPTAIN, PUPS and relevant successors. Search by author organization, aliases, collections, linked GitHub projects, fine-tunes, adapters and related datasets. Identify proprietary alternatives separately when a public model card points to restricted access.

Inspect model cards and actual repository files. Verify the presence of weight shards, configuration, gene vocabulary, tokenizer, preprocessing requirements and inference code. Distinguish complete checkpoints, adapters requiring a base model, Git LFS pointers, gated files and demonstration-only Spaces. Record licence restrictions and whether access requires approval.

Determine whether each model predicts an endpoint, a future state at a measured time, a distribution of cell states, or an individual trajectory. Check species coverage, developmental training data, support for unseen perturbations, access to hidden representations and evidence for causal ablation. Examine whether RNA localization, protein quantity and protein localization are separate outputs.

Return a ranked table with model ID, revision, direct links, parameter count, weight size, licence, biological inputs and outputs, training data, test split, numerical performance, strongest baseline, hardware requirements and missing files. Recommend the five most useful downloadable candidates and explain what each could establish for CHARITH. Do not execute remote code or rent GPUs.
