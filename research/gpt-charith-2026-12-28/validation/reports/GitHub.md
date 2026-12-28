# CHARITH — Virtual cells and developing nervous systems

**Research review · 28 December 2026**

The most promising discovery is **Devo**, particularly its separately published experimental and evaluation repository. It contains an implementation that repeatedly predicts developmental cell states from its own previous predictions, with experiments withholding developmental stages.

However, for CHARITH's ultimate objective, I would prioritize five complementary implementations.

| Priority | Implementation | What it contributes |
|---:|---|---|
| 1 | **Devo** | Recursive prediction of developing cell populations |
| 2 | **stVCR** | Joint prediction of molecular state, spatial migration and population growth |
| 3 | **hh_sbi** | Experimentally grounded connection between gene expression and electrical properties |
| 4 | **Ferrario tadpole model** | Anatomical development, connectivity and functional neural activity |
| 5 | **CytoBridge** | Stochastic cell transitions, proliferation and cell–cell interactions |

**I did not identify a verified independent implementation that combines all five capabilities into a continuously developing nervous system.** That remains the principal integration problem for CHARITH.

This was a read-only investigation. I inspected public source files, repository metadata and papers without executing models, modifying repositories or launching compute jobs.

---

# 1. CHARITH as the comparator

**Repository:** [CharithL/VIRTUAL_EMBRYO](https://github.com/CharithL/VIRTUAL_EMBRYO)

**Inspected commit:** [`4c3e3a684038201f85479e58e9665e3d8597d8a0`](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/4c3e3a684038201f85479e58e9665e3d8597d8a0)

Your repository identifies the central research question as whether the sensory consequences of movement can change which neural connections form and survive.

Its organoid v0.3 investigation also reports an important negative result. In a preliminary comparison involving three study averages, age alone predicted later firing better than age combined with tissue area and NTRK2 expression.

That result makes simple baselines particularly important in this investigation.

I have therefore ranked independent repositories according to the following criteria.

- Prediction of previously unseen biological states.
- Recursive use of predicted states.
- Integration of multiple biological processes.
- Correspondence between simulation time and biological time.
- Experimental validation and perturbation evidence.
- Accessibility of intermediate states and mechanisms.
- Availability of source code, data and pretrained parameters.
- Relevance to developing functional neural circuits.

CHARITH itself is excluded from the independent rankings.

---

# 2. Ranked independent implementations

## 2.1 Repository and publication register

Commit identifiers below are abbreviated clickable links to the complete inspected SHA.

**Implementation classifications**

- 🟢 **Runnable candidate** — substantive implementation and an identifiable execution pathway exist, subject to dependencies.
- 🟡 **Partial** — important components exist, but reproduction requires additional material or substantial verification.
- 🔵 **Analysis or baseline** — useful for evaluation, representation or comparison.
- 🔴 **Placeholder** — advertised functionality is explicitly unimplemented in the inspected release.

These classifications reflect static inspection. Runtime compatibility remains untested.

| Rank | Repository | Commit | Paper DOI or identifier | Licence | Status |
|---:|---|---|---|---|---|
| 1 | [Devo](https://github.com/siyuh/Devo) | [73c5521](https://github.com/siyuh/Devo/tree/73c55218d143b5a271d628fce44335ef36e7827f) | [10.64898/2026.12.13.773672](https://doi.org/10.64898/2026.12.13.773672) | MIT | 🟢 |
| 2 | [stVCR](https://github.com/QiangweiPeng/stVCR) | [26aa79a](https://github.com/QiangweiPeng/stVCR/tree/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699) | [10.1038/s41592-026-03010-3](https://doi.org/10.1038/s41592-026-03010-3) | GPL-3.0 / commercial | 🟢 |
| 3 | [hh_sbi](https://github.com/berenslab/hh_sbi) | [6f53c95](https://github.com/berenslab/hh_sbi/tree/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad) | [10.1016/j.patter.2025.101323](https://doi.org/10.1016/j.patter.2025.101323) | GPL-3.0 | 🟢 |
| 4 | [Ferrario tadpole model](https://github.com/ModelDBRepository/267146) | [b096112](https://github.com/ModelDBRepository/267146/tree/b096112c79cc284c3e9c820bc1fdc16f50f08815) | [10.1371/journal.pcbi.1009654](https://doi.org/10.1371/journal.pcbi.1009654) | Unverified | 🟢 |
| 5 | [CytoBridge-NeurIPS](https://github.com/zhenyiizhang/CytoBridge-NeurIPS) | [2cb7e82](https://github.com/zhenyiizhang/CytoBridge-NeurIPS/tree/2cb7e8284d213e3da0e2daa268b7af7ee8ca67c5) | [10.52202/085713-4659](https://doi.org/10.52202/085713-4659) | MIT | 🟢 |
| 6 | [veloAgent](https://github.com/mcgilldinglab/veloAgent) | [1924929](https://github.com/mcgilldinglab/veloAgent/tree/1924929faca34067185eee8a382fb42acd953a81) | [10.1038/s44320-026-00213-w](https://doi.org/10.1038/s44320-026-00213-w) | Noncommercial / commercial | 🟢 |
| 7 | [Dynamic Landscape Analysis](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-) | [6ea1fc4](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-/tree/6ea1fc4905ebf4f9244ac39adc1823c0b6a550ce) | [10.1371/journal.pbio.3003953](https://doi.org/10.1371/journal.pbio.3003953) | Unverified | 🟡 |
| 8 | [DeNSE](https://github.com/SENeC-Initiative/DeNSE) | [574e731](https://github.com/SENeC-Initiative/DeNSE/tree/574e731dfce0a42fc4f03341b4cb5f4cc7463544) | Unverified | GPL-2.0 | 🟢 |
| 9 | [CITEVAE](https://github.com/week3ndzZ/CITEVAE) | [a96badf](https://github.com/week3ndzZ/CITEVAE/tree/a96badf99d13aee3dc32099011ace44a98381ab5) | [arXiv:2605.25581](https://arxiv.org/abs/2605.25581) | Unverified | 🟡 |
| 10 | [BioDynaMo](https://github.com/BioDynaMo/biodynamo) | [b015747](https://github.com/BioDynaMo/biodynamo/tree/b01574776a2d7f00d348321c487007949f637be3) | Unverified in this audit | Apache-2.0 | 🟢 |
| 11 | [NeuroMechFly / FlyGym](https://github.com/NeLy-EPFL/flygym) | [a63dc91](https://github.com/NeLy-EPFL/flygym/tree/a63dc91a7ce432452e6521c2f3dcc1a7c2c7c6bc) | [10.1038/s41592-024-02497-y](https://doi.org/10.1038/s41592-024-02497-y) | Apache-2.0 | 🟢 |
| 12 | [NetPyNE-STDP](https://github.com/NathanKlineInstitute/netpyne-STDP) | [c6e9705](https://github.com/NathanKlineInstitute/netpyne-STDP/tree/c6e97052f4e4854e67dcea08339b6c38b307c9e3) | [10.3389/fncom.2022.1017284](https://doi.org/10.3389/fncom.2022.1017284) | Unverified | 🟢 |
| 13 | [Simfish2.0](https://github.com/azylbertal/Simfish2.0) | [0b1b047](https://github.com/azylbertal/Simfish2.0/tree/0b1b047da0b1a2e6dc1b745d4366dd56c9cdcf37) | Unverified | Unverified | 🟡 |
| 14 | [DevoGraph](https://github.com/LspongebobJH/DevoGraph) | [b8272b2](https://github.com/LspongebobJH/DevoGraph/tree/b8272b2f26a96b43c1cf5e5870144528f8622afc) | GSoC project | Unverified | 🟡 |
| 15 | [Growing Neural Cellular Automata](https://github.com/google-research/self-organising-systems) | [3d5547c](https://github.com/google-research/self-organising-systems/tree/3d5547ca48b60ecac459834e2c05c9ff5df87991) | [Distill article](https://distill.pub/2020/growing-ca/) | Apache-2.0 | 🟢 |
| 16 | [RiboNN](https://github.com/Sanofi-Public/RiboNN) | [dc896e1](https://github.com/Sanofi-Public/RiboNN/tree/dc896e1d1f78bf6b4e9bb7525c7852fcf25532e8) | [10.1038/s41587-025-02712-x](https://doi.org/10.1038/s41587-025-02712-x) | Noncommercial | 🟢 |
| 17 | [Linear perturbation benchmark](https://github.com/const-ae/linear_perturbation_prediction-Paper) | [bfa6eee](https://github.com/const-ae/linear_perturbation_prediction-Paper/tree/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9) | [10.1038/s41592-025-02772-6](https://doi.org/10.1038/s41592-025-02772-6) | Unverified | 🔵 |
| 18 | [UCE](https://github.com/snap-stanford/UCE) | [9c41600](https://github.com/snap-stanford/UCE/tree/9c416007be15ad6753dc84af4468c1dc10421ab9) | [10.1038/s41586-026-10689-z](https://doi.org/10.1038/s41586-026-10689-z) | MIT | 🔵 |

Unverified licences should be checked before incorporating source code into CHARITH.

---

# 3. What each model actually predicts

This is the most important distinction in the investigation. A model can perform thousands of internal computational operations without advancing biological development by a single minute.

| Rank | Implementation | Inputs | Predicted outputs | Meaning of one step | Recursive? |
|---:|---|---|---|---|---|
| 1 | Devo | Cell expression, species, stage, conditions | Subsequent expression distribution | Transition between specified stages | Yes |
| 2 | stVCR | Expression, coordinates, collection times | Gene state, position, population weight | Numerical integration of learned dynamics | Yes |
| 3 | hh_sbi | Gene expression, electrophysiological recordings and stimuli | Conductance parameters, voltage and spikes | Biophysical integration in milliseconds | Yes, electrically |
| 4 | Tadpole | Cell classes, anatomy, connectivity rules, sensory stimulation | Axons, synapses, membrane activity, swimming patterns | Anatomical construction followed by electrical integration | Yes, within modules |
| 5 | CytoBridge | Molecular snapshots, time and optional position | Transition trajectories, growth and interactions | Numerical evolution of a learned stochastic process | Yes |
| 6 | veloAgent | Spliced/unspliced RNA, spatial coordinates | RNA velocities and modified velocity fields | RNA kinetics estimation and neighbour updates | Velocity only |
| 7 | DLA | Single-cell states, signalling conditions | Fate distributions and landscape transitions | Stochastic state transition | Yes, according to paper |
| 8 | DeNSE | Growth cones, soma positions, environment and growth parameters | Neurite geometry and connectivity | Physical growth over simulated time | Yes |
| 9 | CITEVAE | Expression and perturbation encoding | Subsequent latent state and gene expression | Learned discrete transition | Yes |
| 10 | BioDynaMo | Agent positions, geometry, rules | Agent movement, growth and branching | Configured agent update | Yes |
| 11 | FlyGym | Contact forces, proprioception and controller state | Motor commands, body position, sensory feedback | Physical simulation step | Yes |
| 12 | NetPyNE-STDP | Sensory observations, spikes and rewards | Motor output and synaptic weights | Neural integration and plasticity update | Yes |
| 13 | Simfish2.0 | Simulated sensory environment and internal state | Behaviour and learned action values | Environment interaction | Yes |
| 14 | DevoGraph | Recorded cell positions and temporal relationships | Graph representations and predictions | Observed developmental frame | Conditional |
| 15 | Growing NCA | Local cell channels and neighbours | Updated cell states and morphology | Learned artificial update | Yes |
| 16 | RiboNN | mRNA sequence | Translation efficiency | Static inference | No |
| 17 | Linear benchmark | Control expression and perturbation information | Expected expression change | Static statistical prediction | No |
| 18 | UCE | Single-cell transcriptome | Cell embedding | Static representation | No |

---

# 4. Detailed investigation of the strongest candidates

## 4.1 Devo — strongest developmental prediction candidate

**Primary implementation:** [siyuh/Devo](https://github.com/siyuh/Devo)

**Experimental implementation:** [zhoujt1994/devo_paper](https://github.com/zhoujt1994/devo_paper)

**Experimental commit:** [`790935fe247cf9d0a7b78b08cf7bcd685d022672`](https://github.com/zhoujt1994/devo_paper/tree/790935fe247cf9d0a7b78b08cf7bcd685d022672)

The second repository materially changes the assessment. It contains the experimental procedures needed to investigate what the primary model is actually learning.

The Arc Institute describes Devo as a model capable of repeatedly generating developmental trajectories, including embryogenesis, organoid development, perturbations and brain ageing. [Arc Institute](https://arcinstitute.org/news/devo?utm_source=chatgpt.com)

### Computational mechanism

At a conceptual level, Devo computes

\[
\hat X_{t+1}=F_\theta(\hat X_t,C_t,C_{t+1},\epsilon)
\]

where \(X_t\) represents cellular expression and \(C_t\) represents supplied biological context.

The actual sampler updates its source expression with the newly generated expression.

```python
start_scvideo = generated
```

This is a genuine recursive prediction mechanism.

### Inspected source

| Component | Exact source |
|---|---|
| Transformer and condition embeddings | [devo/model/vioModel.py](https://github.com/siyuh/Devo/blob/73c55218d143b5a271d628fce44335ef36e7827f/devo/model/vioModel.py) |
| Data loading | [devo/dataset.py](https://github.com/siyuh/Devo/blob/73c55218d143b5a271d628fce44335ef36e7827f/devo/dataset.py) |
| Training | [devo/train_utils.py](https://github.com/siyuh/Devo/blob/73c55218d143b5a271d628fce44335ef36e7827f/devo/train_utils.py) |
| Recursive sampling | [devo/sample_utils.py, lines 321–361](https://github.com/siyuh/Devo/blob/73c55218d143b5a271d628fce44335ef36e7827f/devo/sample_utils.py#L321-L361) |
| Embryo rollout | [pipeline/embryo/inference/run_inference_rollout.py](https://github.com/zhoujt1994/devo_paper/blob/790935fe247cf9d0a7b78b08cf7bcd685d022672/pipeline/embryo/inference/run_inference_rollout.py) |
| Benchmark configuration | [run_benchmark_inference.sh](https://github.com/zhoujt1994/devo_paper/blob/790935fe247cf9d0a7b78b08cf7bcd685d022672/pipeline/embryo/inference/run_benchmark_inference.sh) |
| Evaluation | [compute_ranksum_degs.py](https://github.com/zhoujt1994/devo_paper/blob/790935fe247cf9d0a7b78b08cf7bcd685d022672/pipeline/embryo/scoring/t12/compute_ranksum_degs.py) |

### Validation design

The [published benchmark instructions](https://github.com/zhoujt1994/devo_paper/blob/790935fe247cf9d0a7b78b08cf7bcd685d022672/methods/2_05_embryo_benchmark_inference.md) specify the following experiments.

| Property | Mouse | Zebrafish |
|---|---|---|
| Initial stage | E3.5 | 3.3 hours post-fertilization |
| Final stage | E13.5 | 24 hours post-fertilization |
| Recursive transitions | 18 | 14 |
| Withheld target stages | 6 | 5 |
| Generated cells per stage | 2,500 | 2,500 |
| Target cell-type condition | Unknown | Unknown |

This is considerably more relevant to CHARITH than an ordinary cell-type classifier.

### Does it receive future information?

Yes, selectively.

- Future developmental stages are specified.
- Species and experimental conditions are supplied.
- The standard embryo rollout marks the cell-type condition as unknown.
- Later expression frames are intended to be overwritten by generated predictions.
- Other experimental configurations can supply additional context, including spatial information.

Consequently, this is a conditional developmental predictor. Autonomous discovery of developmental timing, anatomical structure and complete lineage remains unestablished.

### Important source-level finding

I identified a potential inconsistency in the rollout implementation.

The sampler constructs a continuous developmental-stage condition using `start_stage_u`. At the end of each transition, the code visibly updates `start_stage` and several other source conditions, but I did not find a corresponding update to `start_stage_u` in that loop.

The model consumes the continuous source-stage value in [vioModel.py, lines 544–550](https://github.com/siyuh/Devo/blob/73c55218d143b5a271d628fce44335ef36e7827f/devo/model/vioModel.py#L544-L550).

**This warrants independent investigation.** Depending on the active model configuration, a continuous source-time value could remain anchored to the initial stage during later transitions. I have not established whether this affects the published results.

### Performance and reproducibility

The authors report competitive one-step prediction and better preservation of performance over repeated transitions than several comparison models. The public experimental repository includes methods for copy, mean, nearest-neighbour, linear, CellFlow and STATE comparisons.

I have not independently verified the numerical manuscript scores.

**Dependencies:** CUDA, PyTorch, expression atlases, prepared condition embeddings, experimental data stores and appropriate checkpoints.

**Verdict:** Highest-priority independent test.

---

## 4.2 stVCR — strongest joint molecular and physical dynamics candidate

[Repository](https://github.com/QiangweiPeng/stVCR) · [Nature Methods paper](https://doi.org/10.1038/s41592-026-03010-3)

stVCR integrates four processes.

1. Cellular differentiation.
2. Spatial migration.
3. Population growth.
4. Registration of spatial measurements across developmental samples.

The publication applies the framework to axolotl brain regeneration and three-dimensional Drosophila embryogenesis. [nature.com](https://www.nature.com/articles/s41592-026-03010-3?utm_source=chatgpt.com)

### Computational state

The model contains an evolving state of the form

\[
z_i(t)=(x_i(t),q_i(t))
\]

where \(x_i\) represents spatial position and \(q_i\) represents molecular phenotype.

It learns coupled differential equations.

\[
\frac{dx_i}{dt}=v_x(z_i,t)
\]

\[
\frac{dq_i}{dt}=v_q(z_i,t)
\]

\[
\frac{d\log w_i}{dt}=g(z_i,t)
\]

The source explicitly computes separate spatial velocity, molecular velocity and growth rate.

### Inspected source

| Component | Exact source |
|---|---|
| Coupled state equations | [training/model.py, lines 28–50](https://github.com/QiangweiPeng/stVCR/blob/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699/src/stvcr/training/model.py#L28-L50) |
| Time and expression loaders | [training/data.py](https://github.com/QiangweiPeng/stVCR/blob/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699/src/stvcr/training/data.py) |
| Numerical integration and training | [training/train.py](https://github.com/QiangweiPeng/stVCR/blob/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699/src/stvcr/training/train.py) |
| Lineage analysis | [downstream/lineage.py](https://github.com/QiangweiPeng/stVCR/blob/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699/src/stvcr/downstream/lineage.py) |
| Experiments | [Tutorial directory](https://github.com/QiangweiPeng/stVCR/tree/26aa79a63eba7a5e21726b1eb95bf6bb61cfe699/tutorial) |

### Biological interpretation

This is a particularly valuable implementation because molecular and spatial states participate in the same dynamical system.

There are three limitations.

- Population weights approximate growth and loss. They do not necessarily represent individual mitotic events.
- Training uses measured distributions from multiple time points, including later samples.
- An inferred trajectory between destructive measurements does not establish that a particular cell followed that trajectory.

### Can internal mechanisms be ablated?

Yes. The model contains separate spatial, molecular and growth networks. The source also exposes switches controlling whether gene and spatial information are used.

This makes it suitable for determining whether molecular information improves predictions of physical migration beyond position and age alone.

**Dependencies:** spatial transcriptomics datasets, AnnData-compatible preprocessing, PyTorch, differential-equation solver and optimal-transport components.

**Release:** A public `v0.1.0-alpha` release was located. [GitHub](https://github.com/QiangweiPeng/stVCR/releases?utm_source=chatgpt.com)

**Verdict:** Strongest candidate for jointly modelling molecular differentiation and tissue organization.

---

## 4.3 hh_sbi — most important experimentally grounded biological connection

[Repository](https://github.com/berenslab/hh_sbi) · [Patterns paper](https://doi.org/10.1016/j.patter.2025.101323)

This repository is particularly relevant to your earlier request to identify experimentally validated relationships that allow different computational models to exchange biological information.

It investigates the relationship between measured gene expression and neuronal electrophysiology.

### Biological connection

```mermaid
flowchart TD
    A["Measured neuronal gene expression"] --> B["Statistical regression"]
    B --> C["Ion-channel model parameters"]
    C --> D["Hodgkin–Huxley simulation"]
    E["Injected electrical current"] --> D
    D --> F["Membrane voltage and spikes"]
    F --> G["Comparison with recorded physiology"]
```

### How one step works

The electrical simulator evolves membrane voltage and ion-channel gating variables.

\[
C_m\frac{dV}{dt}
=
I_{\mathrm{ext}}-\sum_k I_k
\]

The implementation uses physical electrical units and Brian2 integration.

Unlike an abstract generative transition, its hidden state has an interpretable biophysical meaning.

### Inspected source

| Component | Exact source |
|---|---|
| Membrane and gating equations | [code/simulator.py, lines 294–370](https://github.com/berenslab/hh_sbi/blob/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad/code/simulator.py#L294-L370) |
| Simulation generation | [build_simulations.ipynb](https://github.com/berenslab/hh_sbi/blob/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad/code/build_simulations.ipynb) |
| Posterior training | [build_amortized_posteriors.ipynb](https://github.com/berenslab/hh_sbi/blob/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad/code/build_amortized_posteriors.ipynb) |
| Performance evaluation | [report_performances.ipynb](https://github.com/berenslab/hh_sbi/blob/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad/code/report_performances.ipynb) |
| Gene-to-parameter prediction | [cross-validation.ipynb](https://github.com/berenslab/hh_sbi/blob/6f53c95f0ae2a1fec363e7c83a7dcf77915aa8ad/code/deploy_sRRR_and_sBNN/cross-validation.ipynb) |

### Reported experimental performance

| Model | Prediction of fitted biophysical parameters |
|---|---:|
| Sparse reduced-rank regression | \(R^2=0.17\pm0.03\) |
| Sparse bottleneck neural network | Approximately \(R^2=0.17\) |

The nonlinear model did not substantially improve on the linear model. The study also discusses discrepancies between simulated and experimental electrophysiology. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC12546760/?utm_source=chatgpt.com)

This is an important finding for CHARITH.

**Gene expression contains useful information about electrical characteristics, but substantial uncertainty remains.**

The result concerns predictions of inferred model parameters in measured cortical neurons. It does not establish accurate prediction of future embryonic electrical maturation.

### Available data

- [Experimental data — Zenodo 5118962](https://zenodo.org/records/5118962)
- [Synthetic simulations — Zenodo 7716391](https://zenodo.org/records/7716391)
- [Archived software release](https://zenodo.org/records/15463046)

**Dependencies:** Brian2, SBI, scientific Python packages, experimental recordings and synthetic simulation files.

**Verdict:** Essential for investigating the molecular-to-electrical connection, with uncertainty explicitly retained.

---

## 4.4 Ferrario tadpole model — closest independent example of anatomical wiring producing behaviour

[Repository](https://github.com/ModelDBRepository/267146) · [PLOS Computational Biology paper](https://doi.org/10.1371/journal.pcbi.1009654)

This is the implementation associated with a paper already referenced by CHARITH.

It contains three substantial modelling components.

| Component | Function |
|---|---|
| Anatomical model | Generates axonal pathways and synaptic connectivity |
| Probabilistic model | Estimates connection probabilities from anatomical realizations |
| Functional model | Simulates neuronal electrical activity and swimming-related responses |

### Inspected source

| Mechanism | Exact source |
|---|---|
| Axon and synapse generation | [generate_axons_and_make_synapses_L.m](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/anatomical%20model/generate_axons_and_make_synapses_L.m) |
| Probabilistic connectivity | [build_probabilistic_model.py](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/probabilistic%20model/build_probabilistic_model.py) |
| Synaptic connection construction | [functional model/main.py, lines 113–185](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/functional%20model/main.py#L113-L185) |
| Swimming simulation | [functional model/main.py, lines 202–230](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/functional%20model/main.py#L202-L230) |
| Biological parameters | [functional model/param.py](https://github.com/ModelDBRepository/267146/blob/b096112c79cc284c3e9c820bc1fdc16f50f08815/functional%20model/param.py) |

### What is genuinely connected?

The generated anatomical or probabilistic network becomes the connectivity of the electrical simulation.

The functional implementation supports sensory stimulation and neural responses associated with starting, maintaining, accelerating and terminating swimming.

A documented example simulates 300 milliseconds of electrical activity.

### What remains missing for CHARITH?

The inspected repository does not demonstrate the complete developmental feedback loop below.

```mermaid
flowchart TD
    A["Developing anatomy"] --> B["Synaptic connectivity"]
    B --> C["Electrical activity"]
    C --> D["Motor output"]
    D --> E["Body movement"]
    E --> F["Sensory reafference"]
    F -. "Developmental effect unverified" .-> B
```

The anatomical and electrical connection is implemented. I could not verify a mechanism through which the sensory consequences of movement subsequently change axonal growth or synapse survival.

The complete biomechanical component discussed in the publication was also not established from this repository alone.

**Dependencies:** MATLAB, Python, NEURON, model mechanisms and anatomical connectivity files. The authors report testing with NEURON 7.3, creating a potential compatibility issue with contemporary environments.

**Verdict:** Highest-priority anatomical-to-functional neural comparator.

---

## 4.5 CytoBridge — strongest stochastic interacting-cell candidate

Three related repositories were identified.

| Repository | Commit | Purpose |
|---|---|---|
| [CytoBridge-NeurIPS](https://github.com/zhenyiizhang/CytoBridge-NeurIPS) | [2cb7e82](https://github.com/zhenyiizhang/CytoBridge-NeurIPS/tree/2cb7e8284d213e3da0e2daa268b7af7ee8ca67c5) | Original experimental implementation |
| [CytoBridge](https://github.com/zhenyiizhang/CytoBridge) | [25ba91f](https://github.com/zhenyiizhang/CytoBridge/tree/25ba91fd748d286b68f59e8dd257c7c9cd1fd89b) | General-purpose toolkit |
| [cytobridge-spatial](https://github.com/zhenyiizhang/cytobridge-spatial) | [d008209](https://github.com/zhenyiizhang/cytobridge-spatial/tree/d0082093d2136a69092c58ecd49bc192d347eedd) | Spatial transcriptomics implementation |

These belong to the same research family and should not be counted as three independent confirmations.

### Computational mechanism

The framework models a combination of cellular drift, stochasticity, interactions and changing population mass.

Conceptually,

\[
dX_i =
\left[
f_\theta(X_i,t)
+
\sum_jK_\theta(X_i,X_j,t)
\right]dt
+
\sigma\,dW_t
\]

Individual cell dynamics can therefore depend on surrounding cells.

### Inspected source

| Component | Exact source |
|---|---|
| Original model definitions | [CytoBridge/models.py](https://github.com/zhenyiizhang/CytoBridge-NeurIPS/blob/2cb7e8284d213e3da0e2daa268b7af7ee8ca67c5/CytoBridge/models.py) |
| Training and integration | [CytoBridge/train.py](https://github.com/zhenyiizhang/CytoBridge-NeurIPS/blob/2cb7e8284d213e3da0e2daa268b7af7ee8ca67c5/CytoBridge/train.py) |
| Zebrafish experiment | [training/train_zebrafish.py](https://github.com/zhenyiizhang/CytoBridge-NeurIPS/blob/2cb7e8284d213e3da0e2daa268b7af7ee8ca67c5/training/train_zebrafish.py) |
| General toolkit trainer | [CytoBridge/tl/trainer.py](https://github.com/zhenyiizhang/CytoBridge/blob/25ba91fd748d286b68f59e8dd257c7c9cd1fd89b/CytoBridge/tl/trainer.py) |
| Flow matching | [CytoBridge/tl/flow_matching.py](https://github.com/zhenyiizhang/CytoBridge/blob/25ba91fd748d286b68f59e8dd257c7c9cd1fd89b/CytoBridge/tl/flow_matching.py) |
| Example configuration | [ruot_weinreb2.yaml](https://github.com/zhenyiizhang/CytoBridge/blob/25ba91fd748d286b68f59e8dd257c7c9cd1fd89b/CytoBridge/configs/ruot_weinreb2.yaml) |

### Reported performance

The original NeurIPS paper reports the following distribution-prediction results on zebrafish embryogenesis.

| Metric | Reported Wasserstein distance \(W_1\) |
|---|---:|
| Physical space | 0.035 |
| Gene-expression space | 4.712 |

The authors report the best result among the compared methods for both quantities in Table 13. The numerical scales differ, so these two values should not be compared directly. [papers.nips.cc](https://papers.nips.cc/paper_files/paper/2025/file/cbf552bd72c0dd301605d3f620fe0c3a-Paper-Conference.pdf?utm_source=chatgpt.com#page=26)

### Reproducibility concern

The original zebrafish training script reads a file named `mosta_three_time.csv`.

That filename warrants verification against the published dataset and preprocessing instructions before attempting reproduction.

The repository advertises pretrained checkpoints in its `checkpoints/` directory. I did not verify that every advertised checkpoint is complete and loadable.

**Dependencies:** CUDA, PyTorch, differential-equation libraries, optimal-transport utilities and correctly prepared datasets.

**Verdict:** Particularly important for testing whether interactions improve prediction beyond independent cell dynamics.

---

# 5. Other serious implementations

## 5.1 veloAgent

[Repository](https://github.com/mcgilldinglab/veloAgent)

veloAgent estimates transcription, splicing and degradation dynamics and uses a spatial agent-based mechanism to modify RNA velocities.

The publication also describes regulatory perturbations and spatially informed cell-state inference. [pubmed.ncbi.nlm.nih.gov](https://pubmed.ncbi.nlm.nih.gov/42092184/?utm_source=chatgpt.com)

### Source inspection

| Component | Source |
|---|---|
| Variational model and training | [vae.py](https://github.com/mcgilldinglab/veloAgent/blob/1924929faca34067185eee8a382fb42acd953a81/src/veloagent/vae.py) |
| Agent model | [abm.py](https://github.com/mcgilldinglab/veloAgent/blob/1924929faca34067185eee8a382fb42acd953a81/src/veloagent/abm.py) |
| Regulatory perturbations | [perturbations.py](https://github.com/mcgilldinglab/veloAgent/blob/1924929faca34067185eee8a382fb42acd953a81/src/veloagent/perturbations.py) |
| Gene association network | [gg_net.py](https://github.com/mcgilldinglab/veloAgent/blob/1924929faca34067185eee8a382fb42acd953a81/src/veloagent/gg_net.py) |

The decisive code is in [abm.py, lines 598–599](https://github.com/mcgilldinglab/veloAgent/blob/1924929faca34067185eee8a382fb42acd953a81/src/veloagent/abm.py#L598-L599).

The agents update their spliced and unspliced **velocities** synchronously.

That establishes recurrent velocity adjustment. It does not by itself establish autonomous recursive development of expression, cell division, migration and differentiation.

**CHARITH relevance:** A candidate molecular dynamics and local-interaction component.

---

## 5.2 Dynamic Landscape Analysis

[Repository](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-) · [Published paper](https://doi.org/10.1371/journal.pbio.3003953)

This is one of the most scientifically interesting candidates because it investigates neural fate decisions with a fitted stochastic landscape.

It was initially discoverable as a single-cell analysis repository. The current repository additionally contains a `FittingGlobalModel` directory and describes global simulation and fitting.

### Supporting materials

- [Repository README](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-/blob/6ea1fc4905ebf4f9244ac39adc1823c0b6a550ce/README.md)
- [Global model fitting directory](https://github.com/MarineAFontaine/Dynamic-Landscape-Analysis-DLA-/tree/6ea1fc4905ebf4f9244ac39adc1823c0b6a550ce/FittingGlobalModel)
- [Data-analysis appendix](https://doi.org/10.6084/m9.figshare.31342810)
- [Modelling appendix](https://doi.org/10.6084/m9.figshare.31342816)
- [Original archived software](https://doi.org/10.5281/zenodo.15584010)

The paper includes experimental validation of predictions involving signalling perturbations. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC13588503/?utm_source=chatgpt.com)

I could verify the repository structure and supporting publication, but could not retrieve enough of the global fitting implementation to establish its individual computational updates.

**CHARITH relevance:** High scientific priority, with additional source verification required.

---

## 5.3 DeNSE

[Repository](https://github.com/SENeC-Initiative/DeNSE)

DeNSE explicitly simulates growing neurons in spatial environments.

### State variables

- Soma positions.
- Growth-cone coordinates.
- Growth directions.
- Neurite lengths and branching.
- Local environmental properties.
- Network intersections and candidate synapses.

### Important source files

- [GrowthCone.cpp, growth implementation](https://github.com/SENeC-Initiative/DeNSE/blob/574e731dfce0a42fc4f03341b4cb5f4cc7463544/src/elements/GrowthCone.cpp#L236)
- [GrowthCone.cpp, movement implementation](https://github.com/SENeC-Initiative/DeNSE/blob/574e731dfce0a42fc4f03341b4cb5f4cc7463544/src/elements/GrowthCone.cpp#L712)
- [Simulation manager](https://github.com/SENeC-Initiative/DeNSE/blob/574e731dfce0a42fc4f03341b4cb5f4cc7463544/src/kernel/simulation_manager.cpp)
- [Seven-day growth example](https://github.com/SENeC-Initiative/DeNSE/blob/574e731dfce0a42fc4f03341b4cb5f4cc7463544/examples/tutorials/1_first-steps.py)
- [Connectivity generation](https://github.com/SENeC-Initiative/DeNSE/blob/574e731dfce0a42fc4f03341b4cb5f4cc7463544/examples/space_embedding/circular/circular_graph.py)

The introductory example specifies growth velocities in micrometres per minute and simulates seven days.

This makes DeNSE particularly useful for separating biological growth time from artificial neural-network iteration.

**Missing connection:** A validated transformation from measured gene-expression state to individual growth-cone parameters.

---

## 5.4 CITEVAE

[Repository](https://github.com/week3ndzZ/CITEVAE)

CITEVAE implements latent temporal transitions for predicting molecular responses to perturbation.

Its paper reports improved generalization to unseen perturbations. [arxiv.org](https://arxiv.org/abs/2605.25581?utm_source=chatgpt.com)

| Component | Source |
|---|---|
| Temporal transition and prediction | [models/citevae.py](https://github.com/week3ndzZ/CITEVAE/blob/a96badf99d13aee3dc32099011ace44a98381ab5/hiPSC_temporal/models/citevae.py#L272) |
| Paired temporal data | [data/hiPSC.py](https://github.com/week3ndzZ/CITEVAE/blob/a96badf99d13aee3dc32099011ace44a98381ab5/hiPSC_temporal/data/hiPSC.py) |
| Training | [train/citevae.py](https://github.com/week3ndzZ/CITEVAE/blob/a96badf99d13aee3dc32099011ace44a98381ab5/hiPSC_temporal/train/citevae.py) |
| Evaluation | [dynamics_eval.py](https://github.com/week3ndzZ/CITEVAE/blob/a96badf99d13aee3dc32099011ace44a98381ab5/hiPSC_temporal/dynamics_eval.py#L42) |
| Configuration | [citevae_emtab14065_test_best.json](https://github.com/week3ndzZ/CITEVAE/blob/a96badf99d13aee3dc32099011ace44a98381ab5/config/citevae_emtab14065_test_best.json) |

I verified that `predict_ood()` supports repeated latent transitions through `T_steps`.

However, the supplied evaluation function calls it with `T_steps=1`.

**This distinction matters.** Multistep functionality exists in the model, while the inspected evaluation provides one-step evidence.

The data loader also supports optimal-transport pairing. Such pairings represent inferred correspondence between cells.

**Missing materials:** E-MTAB-14065 processed data, GO embeddings, saved checkpoints and generated results are explicitly excluded from the lightweight release.

---

# 6. Mechanistic and sensorimotor implementations

These repositories are important because transcriptomic predictors alone cannot establish whether functional intelligence will develop.

| Repository | Actual mechanism | Inspected implementation | Main limitation |
|---|---|---|---|
| [BioDynaMo](https://github.com/BioDynaMo/biodynamo) | Agent-based growth, elongation, branching and mechanical interactions | [Neurite implementation](https://github.com/BioDynaMo/biodynamo/blob/b01574776a2d7f00d348321c487007949f637be3/src/neuroscience/neurite_element.cc), [Pyramidal example](https://github.com/BioDynaMo/biodynamo/blob/b01574776a2d7f00d348321c487007949f637be3/demo/pyramidal_cell/src/pyramidal_cell.h) | Growth rules and parameters must be supplied |
| [FlyGym](https://github.com/NeLy-EPFL/flygym) | Physical movement, proprioception, contact feedback and locomotor corrections | [Hybrid controller](https://github.com/NeLy-EPFL/flygym/blob/a63dc91a7ce432452e6521c2f3dcc1a7c2c7c6bc/src/flygym_demo/complex_terrain/hybrid_controller.py), [Closed-loop tutorial](https://github.com/NeLy-EPFL/flygym/blob/a63dc91a7ce432452e6521c2f3dcc1a7c2c7c6bc/tutorials/4c_hybrid_controller.ipynb) | Controller and mature body are supplied |
| [NetPyNE-STDP](https://github.com/NathanKlineInstitute/netpyne-STDP) | Reward-modulated spike-timing-dependent plasticity | [STDP mechanism](https://github.com/NathanKlineInstitute/netpyne-STDP/blob/c6e97052f4e4854e67dcea08339b6c38b307c9e3/mod/stdp.mod), [Plasticity application](https://github.com/NathanKlineInstitute/netpyne-STDP/blob/c6e97052f4e4854e67dcea08339b6c38b307c9e3/neurosim/sim.py#L648) | Artificial task, externally supplied reward |
| [Simfish2.0](https://github.com/azylbertal/Simfish2.0) | Larval fish-inspired sensorimotor reinforcement learning | [Fish actions](https://github.com/azylbertal/Simfish2.0/blob/0b1b047da0b1a2e6dc1b745d4366dd56c9cdcf37/simfish/simulation/fish.py#L152), [R2D2 learner](https://github.com/azylbertal/Simfish2.0/blob/0b1b047da0b1a2e6dc1b745d4366dd56c9cdcf37/simfish/simfish_rl/simfish_r2d2_learner.py), [Environment](https://github.com/azylbertal/Simfish2.0/blob/0b1b047da0b1a2e6dc1b745d4366dd56c9cdcf37/simfish/env_config/tethered_prey.yaml) | Artificial learning architecture |
| [DevoGraph](https://github.com/LspongebobJH/DevoGraph) | Temporal graph learning over embryonic cells | [Graph construction](https://github.com/LspongebobJH/DevoGraph/blob/b8272b2f26a96b43c1cf5e5870144528f8622afc/devograph/datasets/datasets.py), [GCN](https://github.com/LspongebobJH/DevoGraph/blob/b8272b2f26a96b43c1cf5e5870144528f8622afc/devograph/models/gcn.py) | Recorded positions and mother–daughter relationships supply developmental structure |
| [Growing NCA](https://github.com/google-research/self-organising-systems) | Local recurrent cell updates produce global morphology | [growing_ca.ipynb](https://github.com/google-research/self-organising-systems/blob/3d5547ca48b60ecac459834e2c05c9ff5df87991/notebooks/growing_ca.ipynb) | Target morphology supplied during training |

### Particularly important finding for CHARITH

FlyGym and NetPyNE-STDP implement different halves of your original question.

**FlyGym** implements the interaction between sensory information and physical movement. Its controller reads observations, identifies stumbling or retraction events, updates its central pattern generator and produces locomotor actions.

**NetPyNE-STDP** implements lasting changes to neural synaptic weights resulting from activity and feedback.

The associated motor-control study reports that selected trained models could maintain the CartPole task for approximately 500 steps per episode over 100 test episodes, with sensitivity to network initialization. [frontiersin.org](https://www.frontiersin.org/journals/computational-neuroscience/articles/10.3389/fncom.2022.1017284/full?utm_source=chatgpt.com)

Neither establishes that natural embryonic movements instruct developmental synaptic selection.

That is precisely the distinction CHARITH needs to investigate.

---

# 7. Foundation models and essential simple baselines

## 7.1 Linear perturbation benchmark

[Repository](https://github.com/const-ae/linear_perturbation_prediction-Paper)

This repository should be included in the evaluation suite even though it ranks lower as a developmental model.

The authors compared five foundation models and two other deep-learning models against simple methods for predicting perturbation effects. They found that the sophisticated models failed to consistently outperform simple baselines. In their double-perturbation comparison, the additive baseline was particularly strong. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC12328236/pdf/?utm_source=chatgpt.com#page=1)

### Source

- [Ridge-regularized linear prediction](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/src/run_linear_pretrained_model.R)
- [Benchmark instructions](https://github.com/const-ae/linear_perturbation_prediction-Paper/blob/bfa6eeea2bd145a1af2ec0127a2e808cc38456a9/benchmark/README.md)
- [Archived implementation](https://doi.org/10.5281/zenodo.14832393)

### Baselines that should accompany CHARITH's independent comparisons

| Baseline | Question answered |
|---|---|
| Persistence | Does the model improve on leaving the cell unchanged? |
| Age only | Does molecular information add predictive value beyond developmental time? |
| Population mean | Does cell-specific information matter? |
| Nearest neighbour | Does the model improve on retrieving similar recorded cells? |
| Linear regression | Is nonlinear modelling necessary? |
| Additive perturbation | Are learned interaction effects genuinely useful? |
| Spatial position only | Does expression improve predictions beyond location? |
| Cell type only | Does the model predict within-type variation? |
| Connectivity probability model | Does detailed anatomical growth improve functional prediction? |

The age-only baseline is particularly relevant given CHARITH's existing organoid results.

---

## 7.2 UCE

[Repository](https://github.com/snap-stanford/UCE)

UCE is useful as a representation model and comparator.

- [Model definition](https://github.com/snap-stanford/UCE/blob/9c416007be15ad6753dc84af4468c1dc10421ab9/model.py)
- [Data handling](https://github.com/snap-stanford/UCE/blob/9c416007be15ad6753dc84af4468c1dc10421ab9/eval_data.py)
- [Embedding inference](https://github.com/snap-stanford/UCE/blob/9c416007be15ad6753dc84af4468c1dc10421ab9/evaluate.py#L244)
- [Single-dataset evaluation](https://github.com/snap-stanford/UCE/blob/9c416007be15ad6753dc84af4468c1dc10421ab9/eval_single_anndata.py)
- [Associated reproduction repository](https://github.com/yhr91/uce_reproduce)

The pretrained implementation produces a cell embedding.

It does not inherently specify how the represented cell evolves into its next developmental state.

**Checkpoints:** Publicly referenced model weights, including four-layer and 33-layer variants.

**Dependencies:** PyTorch, Hugging Face Accelerate, AnnData and species-specific embedding resources.

**Verdict:** Useful encoder and baseline. A separate transition mechanism is required.

---

## 7.3 RiboNN

[Repository](https://github.com/Sanofi-Public/RiboNN)

RiboNN predicts translation efficiency from mRNA sequence.

### Source

- [Model](https://github.com/Sanofi-Public/RiboNN/blob/dc896e1d1f78bf6b4e9bb7525c7852fcf25532e8/src/model.py)
- [Data loader](https://github.com/Sanofi-Public/RiboNN/blob/dc896e1d1f78bf6b4e9bb7525c7852fcf25532e8/src/data.py)
- [Training](https://github.com/Sanofi-Public/RiboNN/blob/dc896e1d1f78bf6b4e9bb7525c7852fcf25532e8/src/train.py)
- [Prediction](https://github.com/Sanofi-Public/RiboNN/blob/dc896e1d1f78bf6b4e9bb7525c7852fcf25532e8/src/predict.py)
- [Pretrained models](https://zenodo.org/records/17258709)

The publication reports mean squared correlation of approximately 0.62 across cell types, with more than 70% of variation explained in some specific cell lines. [pmc.ncbi.nlm.nih.gov](https://pmc.ncbi.nlm.nih.gov/articles/PMC11326250/?utm_source=chatgpt.com)

This provides a potential intermediate molecular relationship.

\[
\text{mRNA sequence}
\rightarrow
\text{translation efficiency}
\]

Additional information is still required to predict protein abundance, membrane localization, channel properties and resulting neuronal activity.

**Verdict:** Useful component of a future molecular model, with limited evidence for developmental forecasting by itself.

---

# 8. Requested models with missing or incomplete public implementations

## 8.1 X-Cell and Looped X-Cell

### X-Cell

**Repository:** [Xaira-Therapeutics/X-Cell](https://github.com/Xaira-Therapeutics/X-Cell)

**Commit:** [`7195c647b8316234ddaf51565701cfdaa939b443`](https://github.com/Xaira-Therapeutics/X-Cell/tree/7195c647b8316234ddaf51565701cfdaa939b443)

**Licence:** CC BY-NC-SA 4.0.

**Classification:** 🔴 Placeholder in the inspected public release.

This is an important finding from direct code inspection.

The [model loading implementation](https://github.com/Xaira-Therapeutics/X-Cell/blob/7195c647b8316234ddaf51565701cfdaa939b443/src/xcell/model.py#L56-L95) explicitly raises `NotImplementedError`.

The repository describes a pretrained model interface, but its inspected source does not provide a complete working inference implementation.

An advertised model interface should therefore not be counted as an independently runnable virtual cell.

### Looped X-Cell

[Looped Virtual Cell — arXiv:2612.33491](https://arxiv.org/abs/2612.33491)

The proposed recurrent mechanism progressively resolves subsets of genes and carries forward a partially generated endpoint. [arxiv.org](https://arxiv.org/abs/2612.33491?utm_source=chatgpt.com)

That is computational recurrence during endpoint prediction. It does not automatically correspond to successive measured developmental stages.

I could not verify a separate complete public GitHub implementation of Looped X-Cell.

---

## 8.2 Additional unresolved implementations

| Model | Scientific contribution | Public implementation finding | Classification |
|---|---|---|---|
| [AIDO Cell](https://genbio.ai/aido-cell-simulator/) | Multiscale cellular simulation | Official project describes early access. Related [ModelGenerator](https://github.com/genbio-ai/ModelGenerator) exists, but I could not verify the complete simulator there. | Unverified release |
| [GeneMorphGen](https://arxiv.org/abs/2612.36609) | Gene-expression-conditioned three-dimensional neuronal morphology | Paper identified, including M1-EXC, M1-INH and VISp experiments. Complete matching GitHub implementation unresolved. | Paper identified |
| [MGRD](https://arxiv.org/abs/2609.23990) | Stochastic forecasting of future neurite morphology | Paper describes joint forecasting of twenty future observations. Matching public source unresolved. | Paper identified |
| [Looped X-Cell](https://arxiv.org/abs/2612.33491) | Recurrent gene-expression endpoint generation | Distinct runnable source unresolved. | Paper identified |

AIDO Cell's official project page advertises early access and a whitepaper upon request. GeneMorphGen uses gene-expression information alongside reference morphology, while MGRD directly addresses future neurite morphology. [GenBio AI](https://genbio.ai/aido-cell-simulator/?utm_source=chatgpt.com)

**GeneMorphGen and MGRD deserve continued attention** because they address the molecular-to-morphological and longitudinal morphology gaps respectively.

The absence of a verified implementation in this search does not prove that no public source exists.

---

# 9. Dataset, checkpoint and dependency audit

| Implementation | Main datasets or experimental material | Checkpoint availability | Outstanding requirements |
|---|---|---|---|
| Devo | Mouse, zebrafish and human embryo atlases, organoids, perturbations | Checkpoint conventions and training workflows documented | Prepared data stores, embeddings, exact checkpoint assets, CUDA |
| stVCR | Axolotl brain regeneration, Drosophila embryos, simulations | No universal checkpoint verified | Spatial datasets, preprocessing, numerical solvers |
| hh_sbi | Mouse cortical Patch-seq and synthetic HH simulations | Simulation archives available | Brian2, SBI, experimental pickle files, posterior assets |
| Tadpole | Xenopus spinal anatomy and physiological parameters | Mechanistic parameters and connectivity files | MATLAB, NEURON compatibility, complete biomechanical assets |
| CytoBridge | Synthetic regulatory systems, zebrafish, mouse and other cell trajectories | Original repository advertises checkpoints | Dataset mapping, CUDA and trained-model integrity |
| veloAgent | Spliced/unspliced and spatial transcriptomics | No general-purpose pretrained model verified | RNA preprocessing and suitable kinetic measurements |
| DLA | Neural differentiation scRNA-seq and flow cytometry | Archived scripts and appendices | Full global-model source and environment verification |
| DeNSE | Parameterized neuronal environments | Not applicable | C++ build, Python bindings and environment configuration |
| CITEVAE | E-MTAB-14065 | Explicitly excluded | Processed dataset, GO embeddings and training |
| BioDynaMo | Mechanistic demo configurations | Not applicable | Native simulation dependencies and biological calibration |
| FlyGym | Fly morphology and simulated terrain | Controller-dependent | MuJoCo and body assets |
| NetPyNE-STDP | CartPole task | Trained state availability unverified | NEURON, NetPyNE and compatible environment |
| Simfish2.0 | Simulated prey and predator environments | Unverified | Acme/R2D2 software stack and experiment configuration |
| DevoGraph | C. elegans developmental CSV and lineage information | Unverified | DGL and recorded developmental data |
| Growing NCA | Target images and artificial damage experiments | Notebook-dependent | TensorFlow and target assets |
| RiboNN | Mammalian translation-efficiency measurements | Public Zenodo weights | Compatible environment and sequence inputs |
| Linear benchmark | Single- and double-perturbation datasets | Baseline-dependent | R/Python environments, prepared benchmark datasets |
| UCE | Single-cell expression atlases | Public pretrained weights | Species resources, model files and GPU memory |

---

# 10. Which biological processes are actually connected?

The following table summarizes what is implemented in the inspected model families.

- **✓** Substantive implementation.
- **◐** Partial, indirect, conditional or externally supplied.
- **—** Not established in the inspected implementation.

| Model | Molecular dynamics | Spatial growth | Cell interactions | Neurite growth | Electrical activity | Sensorimotor feedback | Learning/plasticity |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Devo | ✓ | ◐ | ◐ | — | — | — | — |
| stVCR | ✓ | ✓ | ◐ | — | — | — | — |
| CytoBridge | ✓ | ✓ | ✓ | — | — | — | — |
| veloAgent | ✓ | ◐ | ✓ | — | — | — | — |
| DLA | ✓ | — | ◐ | — | — | — | — |
| hh_sbi | ◐ | — | — | — | ✓ | — | — |
| DeNSE | — | ✓ | ✓ | ✓ | — | — | — |
| BioDynaMo | ◐ | ✓ | ✓ | ✓ | — | — | — |
| Tadpole | — | ◐ | ✓ | ✓ | ✓ | ◐ | — |
| FlyGym | — | — | — | — | ◐ | ✓ | — |
| NetPyNE-STDP | — | — | — | — | ✓ | ✓ | ✓ |
| Simfish2.0 | — | — | — | — | — | ✓ | ✓ |
| Growing NCA | — | ✓ | ✓ | — | — | — | ◐ |

The key result is the separation between four research communities.

1. Molecular and developmental prediction.
2. Tissue and neuronal morphology.
3. Biophysical neural simulation.
4. Embodied sensorimotor learning.

Software exists within each community. Experimental relationships connecting their state variables remain much less complete.

---

# 11. The missing biological relationships for CHARITH

The following diagram summarizes where existing implementations could contribute and where the evidence is still insufficient.

```mermaid
flowchart TD
    A["Measured molecular state"] --> B["Cell differentiation"]
    B --> C["Cell position and tissue growth"]
    B -.-> D["Neurite growth parameters"]
    C -.-> D
    D --> E["Synaptic connectivity"]
    B -.-> F["Ion-channel properties"]
    F --> G["Electrical activity"]
    E --> G
    G --> H["Motor output"]
    H --> I["Physical movement"]
    I --> J["Sensory feedback"]
    J --> G
    J -.-> K["Synapse formation and survival"]
    K -.-> E
```

Solid arrows indicate relationships with corresponding computational implementations identified in this review. Dashed arrows indicate relationships requiring stronger developmental validation for CHARITH.

| Required relationship | Best existing candidate | Evidence assessment |
|---|---|---|
| Molecular state → later molecular state | Devo | Strong candidate for independent testing |
| Molecular state → spatial migration | stVCR | Jointly modelled, causal contribution unresolved |
| Neighbouring cells → fate dynamics | CytoBridge, veloAgent | Computationally implemented |
| Signalling → neural fate | DLA | Experimental perturbation evidence available |
| Gene expression → ion-channel properties | hh_sbi | Empirical predictive relationship with substantial uncertainty |
| Gene expression → neurite morphology | GeneMorphGen | Promising paper, source unresolved |
| Neurite geometry → connectivity | DeNSE, tadpole | Mechanistically implemented |
| Connectivity → electrical activity | Tadpole | Implemented |
| Electrical activity → physical movement | Tadpole publication, embodied simulators | Partial integration established |
| Movement → sensory feedback | FlyGym | Implemented |
| Sensory feedback → synaptic weight changes | NetPyNE-STDP | Implemented under artificial learning conditions |
| Movement → developmental synapse survival | No complete candidate verified | **Critical unresolved relationship** |

---

# 12. Five strongest candidates for independent testing

I recommend the following order. These are proposed tests only. No experiments have been launched.

| Priority | Candidate | Decisive independent test | Essential control |
|---:|---|---|---|
| 1 | **Devo** | Reproduce held-out embryonic stages recursively using generated expression, audit continuous time conditioning | Persistence, linear prediction, mean and nearest neighbour |
| 2 | **stVCR** | Determine whether molecular state improves prediction of later physical position and population distribution | Age and position alone |
| 3 | **hh_sbi** | Predict electrophysiological properties from held-out gene-expression measurements | Cell-type mean and linear regression |
| 4 | **Tadpole model** | Determine whether generated anatomical connectivity predicts physiological activity better than simplified connectivity | Matched probabilistic networks |
| 5 | **CytoBridge** | Determine whether learned cell interactions improve unseen-stage predictions | Independent-cell dynamics with interaction component disabled |

For a dedicated sensorimotor investigation, I would additionally prioritize FlyGym, NetPyNE-STDP and DeNSE.

They address mechanisms that the five primary candidates do not cover adequately.

---

# 13. Final research verdict

### Can we simulate individual virtual cells using existing implementations?

**Yes.** Existing implementations can predict molecular transitions, perturbation responses, growth and electrical activity under different assumptions.

### Can we simulate developing tissues?

**Partially.** stVCR and CytoBridge provide particularly relevant demonstrations of joint spatial and molecular dynamics.

### Can we simulate developing neuronal connectivity?

**Partially.** DeNSE, BioDynaMo and the Ferrario tadpole implementation provide substantial mechanistic starting points.

### Can we connect molecular measurements to neuronal electrical behaviour?

**Yes, with significant uncertainty.** hh_sbi provides direct experimental and computational evidence for this relationship.

### Can we start with an embryonic molecular state and independently generate a functioning, learning nervous system?

**No verified implementation found in this investigation achieves that complete objective.**

## My recommendation for CHARITH

The immediate research priority should remain **experimentally validated relationships between biological processes**.

This repository investigation has identified credible software implementations on both sides of several important relationships. The strongest opportunities now concern establishing whether outputs from one biological model contain enough information to predict the inputs required by another.

The most consequential unresolved question remains the one already present in your repository.

**Can self-generated movement, through its sensory consequences, alter the formation and survival of developing neural connections?**

That is where CHARITH could make a distinct research contribution.

---

**Audit limitations:** This is a substantive static source review, but it is not an exhaustive GitHub census or completed reproducibility audit. GitHub repository-search errors required supplementary public web discovery. I verified commit identities and inspected core source paths for the principal candidates, but could not complete every dependency, fork, release, checkpoint, evaluation-script and licence check across all repositories. Published performance figures are author-reported. No numerical results were independently reproduced, and no repository was modified.