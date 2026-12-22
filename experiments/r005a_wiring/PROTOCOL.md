# CHARITH R005A | From early anatomy to later wiring

**Fixed analysis plan for the independent operator.** Use the [run guide](README.md). The predictions concern *C. elegans* brain neurons after hatching. This experiment starts from measured anatomy and known names. It needs no CHARITH checkpoints. It does not test whether an earlier embryo simulation can identify neurons or predict a connectome directly.

## Question and evidence

Consider two different neurons A and B that touch at 16 hours and have no recorded A → B chemical synapse in any of four early reconstructions. Can their early positions and changes in traced neurite length improve prediction of a later A → B chemical connection beyond physical contact history alone?

The study supplies eight different animals sampled at ordered ages. Names match corresponding neurons across animals. The outcome means **observed later after no earlier report in that direction**. A missing earlier annotation may reflect detection, individual variability or limited imaging. There is no direct observation of the first synapse forming, a growth cone moving, electrical coupling, learning, causation or function. This design tests a population pattern. It cannot estimate within-animal changes.

### Data and exact scope

Use Witvliet et al., [Connectomes across development reveal principles of brain maturation](https://doi.org/10.1038/s41586-021-03778-8), Nature (2021), and the [authors' archived code and measurements](https://github.com/dwitvliet/nature2021/tree/0646af9d25896ae660f97d462eab2d67282f5625). The [input manifest](inputs.json) fixes the source revision, 20 paths, byte lengths and Git blob IDs. No upstream Python code runs. The only roster is [cells.csv](cells.csv), a 180-name lookup for brain neurons and their classes and types derived from the authors' [neuron metadata](https://github.com/dwitvliet/nature2021/blob/0646af9d25896ae660f97d462eab2d67282f5625/src/data/neuron_info.py). Use the hours in their [dataset metadata](https://github.com/dwitvliet/nature2021/blob/0646af9d25896ae660f97d462eab2d67282f5625/src/data/dataset_info.py). Stage labels can differ between descriptions. Dataset IDs and these hours determine all calculations.

| Reconstruction | Hours after hatch | Role |
|---|---:|---|
| D1 | 0 | Starting anatomy and directed exclusions |
| D2 | 5 | First training forecast origin, using D1–D2 |
| D3 | 8 | Outcome for D2 and second training origin, using D1–D3 |
| D4 | 16 | Outcome for D3 and final forecast origin, using D1–D4 |
| D5 | 23 | Secondary check of the frozen D4 forecast |
| D6 | 27 | Secondary check of the same forecast |
| D7 | 50 | Primary adult 1 |
| D8 | 50 | Primary adult 2 |

D5–D8 never inform fitting, standardization, tuning, threshold choice, eligibility at forecast time or calibration. Use the same frozen D4 scores at every later age. A short-horizon score may generalize poorly over 34 hours. We explicitly measure that mismatch. D5 and D6 never update the adult forecast. The D6 length correction and unavailable D7 contact matrix are immaterial because no later anatomy is used as a predictor.

## Construct examples in temporal order

1. In each input prefix, require an exact neuron name, positive source length, usable 3D edges and a contact matrix row and column at **every** age through the origin. Exclude ambiguous or missing names, non-neural cells and self-pairs. Report common neuron and excluded pair counts. The resulting population favors early, consistently traced neurons.
2. Enumerate ordered pairs. Drop A → B whenever at least one A → B chemical site was reported anywhere in the prefix, including the origin. B → A remains a separate question. Early synapses serve only as exclusions and training outcomes. Never feed in degree, reverse connections, synapse size or future information.
3. The primary panel, `touching`, requires positive measured membrane contact area at the origin. The secondary `all_pairs` panel also admits recorded zeros and fits all models separately. Only a complete matrix permits interpreting zero as no measured contact. A missing row is unknown. Both panels require historical anatomy coverage, even for a model that omits contact features.
4. For the target reconstruction, check that both named cells have a positive-length skeleton with coordinates and an arbor. Training outcomes also require a usable shape. Exclude untraceable targets from scoring, retaining their original forecasts and reporting the missing counts. Do not require a later physical contact, prior survival across intermediate outcomes or the presence of any other synapse.
5. For eligible pairs, the label is one if a chemical site lists the source as `pre` and the target in `post`. Count each distinct partner once per site, even in a polyad. Zero means no reported record. Ignore gap junctions. A connection need not persist to another outcome age. Assess each animal independently.
6. An `open_ends` flag can reflect an imaging boundary. Keep these traces in the main analysis and report the `closed` subset with neither neuron flagged anywhere in the prefix. Flagging is never an input to a fitted model.

## Measured features

Use only the relevant prefix at each origin. All spatial normalizations are within that prefix's common neuron set and use no outcomes.

| Code | Measurements |
|---|---|
| P | At D1 and the origin, represent each neuron by its 3D centre of traced cable. Average segment midpoints with weights equal to Euclidean segment lengths. Subtract the unweighted mean of centres and divide by the median distance to this mean. Use pair distance and each neuron's radial distance at both ages. No axis alignment is required. |
| D | Only the origin pair distance from P. |
| L | Natural log of the reported cable length of each neuron at the origin. |
| G | For each neuron, change in log length per hour from D1 and from the preceding reconstruction to the origin. Negative values are allowed. These are cross-animal growth proxies, sensitive to tracing and scaling. |
| A | Origin contact area transformed as log(1 + area / median positive area) within the reconstruction and common set. |
| C | A plus the analogous D1 area, largest transformed area before the origin and fraction of earlier ages in contact. |
| T | Four binary indicators per neuron for sensory, interneuron, motor and modulatory categories. Secondary only. |

**Distinguish neurite position from cell-body position.** A cable centre is affected by branching and may lie outside the neuron. Only a subset of traces mark nuclei. When both cells have one usable nuclear tag at D4, compare the ranking by *negative* raw nuclear distance with the model rankings on exactly those pairs. The `nuclear` subset reports its size, even when too sparse to score. No missing nuclear coordinates are imputed.

## Model comparison

All trained models use the same eligible examples within a panel. The primary contrast is **full versus contact**. A single-area baseline is included, so a weak contact baseline cannot by itself justify a win.

| Model | Features | Purpose |
|---|---|---|
| prevalence | Training fraction positive | Constant within a held-out fold |
| distance | D | Simple spatial baseline |
| position | P | Spatial history alone |
| growth | G | Change in cable length alone |
| contact_now | A | Area alone |
| contact | C | Stronger contact-only reference |
| no_contact | PLG | Increment from measured contact beyond other predictors |
| no_position | LGC | Increment from position |
| no_growth | PLC | Increment from growth while retaining current size |
| full | PLGC | Primary anatomy model |
| contact_type | CT | Contact and broad neuron types |
| full_type | PLGCT | Secondary comparison with types available to both sides |

Pool the D2 → D3 and D3 → D4 examples with equal weight per row. Group by unordered pair of neuron classes, sorting class names lexically. Fold is the integer SHA-256 digest of `R005A|class1|class2` modulo five. For every D4 forecast in fold f, exclude f from both training transitions. This keeps reverse edges and homologues together. Neurons can appear in other class pairs. Generalization to unseen individual neurons is untested. Names and classes support matching and splitting. No identity dummy variables enter the models.

Fit deterministic logistic regression using L-BFGS-B, no resampling, no hyperparameter search and no neural network. Within each training fold, centre and divide by population standard deviations (use 1 below 1e-10). Minimize mean binary log loss plus 0.001 times half the squared norm of slopes. The intercept is unpenalized. Initialize it at the training log odds and slopes at zero. Stop on optimizer failure or one-class training. There is no random initialization to average over. Pool the out-of-fold D4 predictions once per panel before scoring.

## Scoring and decision fixed in advance

- **Primary** means `touching`, `standard`, one or more reported chemical sites. For D7 and D8 separately, measure non-interpolated average precision (AP), summing precision times the increase in recall over distinct descending thresholds. Resolve equal scores together. Compare with the observed positive fraction as a chance-ranking reference. Also report Brier score (mean squared probability error), log loss with probabilities clipped to [1e-12, 1 − 1e-12], and ten equal-width calibration bins with nonempty counts. AP rewards ranking. Brier measures overall probability error and is affected by both calibration and discrimination.
- **Decision** requires full minus contact AP strictly above zero and full minus contact Brier at or below zero in **each** adult using unrounded numbers. Mark a ranking-only gain if both AP differences are positive but probability error worsens in either animal. Otherwise report that the criterion was unmet. If either animal lacks both outcome classes, call the result inconclusive. A pass only supports incremental prediction under this rule. Check absolute AP versus prevalence before claiming useful performance.
- **Attribution** compares full with each omitted block on identical rows. Report both adult differences even when they disagree. The primary contrast alone cannot isolate growth from current length or position. The all-pairs comparison particularly tests whether access to measured contact helps when pairs without contact are included. The touching panel already conditions on contact.
- **Secondary** includes D5, D6, `all_pairs`, type comparisons, individual omissions and ranking-only subsets. `two_sites` requires at least two reported sites, treating zero or one as negative. `closed` and `nuclear` retain the one-site rule. These reuse the same probabilities, without refitting. Empty or one-class subsets receive blank metrics. No secondary result changes the primary decision.
- **Uncertainty** is descriptive. Two adults, repeated neuron classes, shared neurons and overlapping early histories do not support independent-pair significance tests or a precise population estimate. No pooled adult test, seed search, post hoc subgroup selection or adjusted decision is allowed. Any redesign after seeing outcomes needs a new experiment and fresh evaluation data for independent confirmation.

The [runner](runner.py) enforces phase-specific reads, freezes predictions, verifies their hashes and replays the early fit before opening later outcomes. A checksum alone cannot prove historical blindness on public data. A timestamped external record of the commit and seal plus disclosure of prior access is part of the handoff.
