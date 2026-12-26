# CHARITH Level 4B · GPT design

**Normal-only measurement completed. Model proposed and unrun.** This branch is separate from the [Level 4A proposal](../README.md). No model was trained, evaluated or used to simulate perturbations.

| Read first | What it contains |
|---|---|
| [4B-0 findings](FINDINGS.md) | Measured agreement by age, technical adjustment, sampling depth and nuclear split |
| [4B model design](MODEL.md) | Learning objective, data boundaries, architecture, baselines and future decision rules |
| [Reference architecture](model_reference.py) | Unexecuted PyTorch module and paired loss, with no training or test driver |
| [Measurement plan](MEASUREMENT.md) | Prespecified metric, inputs, uncertainty and reproduction instructions |
| [Measurement outputs](results/) | Aggregate results and checksums |

Across 392 normal embryos, same-age split-half agreement fell from 0.07152 to **0.03840** under the primary technical adjustment. Repeated splits gave 0.03840–0.03873. The small residual may include both biology and shared processing. The next question is whether measurements of different genes in an unseen study predict that variation.

## Record of decisions

1. [19cc2e0](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/19cc2e0d1bd0b0b95795ea660bc2c0d0da9699f2) fixed the descriptive procedure and source code before measurement.
2. [8bdc0aa](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/8bdc0aa79678d7294aa32a89d8a31ccb515380b5) recorded the normal data findings.
3. The proposed model keeps the full nuclear depth and prioritizes transfer of same-age differences. Its design is informed by these measurements. A later evaluation on these 392 embryos can be blind to the fitted model, while the design team has already seen aggregate reliability.

Neither this branch nor the measurement provides a model result, a causal interpretation, or authorization for a future test.
