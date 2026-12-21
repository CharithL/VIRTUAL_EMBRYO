# R004B model specification

[Overview](README.md) · [Study design](PROTOCOL.md) · [Cycle velocity](VELOCITY.md)

**Choice.** Use a small spatiotemporal graph transformer as the primary learned candidate, M7. It predicts a displacement directly at 300 seconds. This lets us test the value of past motion without making a second model's division errors a prerequisite for success. A separate rollout tests error accumulation. Neither task generates a new population of cells.

## 1. From a movie to a graph

One example is one embryo at its first observed crossing of 50 nuclei. Let `t0` be the cutoff and `N` its observed count. The input is a sequence of ragged point clouds over the last 600 seconds, including `t0`. Use observed seconds and calibrated micrometres. Use earlier prefix observations only to verify the crossing and record observed birth and parent events. Longer ancestral motion summaries are exclusive to the explicitly labelled ancestor and cycle comparisons. Mask unknown ages. A newly born nucleus receives a forecast even if it has one observation.

| Object | Representation available to M7 |
| --- | --- |
| Observation | Anonymous key for linking only, time relative to cutoff, position relative to the frozen cutoff centre, observed age, birth and gap indicators, current count. |
| Motion | Position increments divided by actual elapsed seconds along the same track. Missing velocity is zero with an explicit mask. Treat a parent-to-daughter transition as its own edge type. |
| Spatial graph | At each observed time use the 6 nearest other nuclei by 3D distance, symmetrized by union. Include all distance ties at the boundary. Store relative vectors, distances and relative velocities with masks. Proximity does not establish contact. |
| Temporal graph | Directed links from earlier observations of the same nucleus and from a verified parent to its first observed daughters. No propagation from later observations into past states. Cut ambiguous links. |
| Pace | Shared, anonymous scalar. Fit the slope of log nuclear count against seconds over complete prefix frames in the input window. Centre and scale by training statistics. Use the training median and flag if fewer than three distinct times are available. |
| Outputs | `N × 3` displacement vectors in µm, one per cutoff key. Add them to the corresponding measured positions. No sorting or matching to future nuclei. |

The candidate sees no cell names, lineage strings, embryo IDs, gene labels, filename order, known axes of division, future events, atlas features or Wang coefficients. Names used for training a separate identifier cannot reach M7 through a normalizer or decoder. Randomize row order while preserving links. Relative geometry, counts and observed family structure may still reveal identity. Measure that possibility explicitly.

## 2. M7 forward pass

1. **Encode each observation.** Use one global length scale, the training median nearest-neighbour distance. Scale velocities by that length per 75 seconds and time by 600 seconds. Project scalar features, vector magnitudes, dot products and missingness flags to 64 channels. Encode distance with 16 Gaussian radial basis functions spaced from 0 to 4 length scales. Keep unscaled physical vectors for the readout. The 75-second constant here is a unit conversion, independent of the movie cadence.
2. **Read the neighbourhood.** Each of two blocks first applies four-head attention on the spatial edges. A learned bias depends on distance, relative speed and radial approach rate. Mask invalid terms, protect zero distances and define an empty aggregate as zero. Aggregate neighbour states by a normalized weighted sum, with a residual connection and layer normalization.
3. **Read the trajectory.** Each block next applies four-head masked attention over the node and its earlier same-track or ancestral observations inside the window. Include elapsed time, displacement magnitude and edge type. A 128-unit feed-forward layer with GELU and dropout 0.1 completes the block. A cutoff token can now represent how nearby motion changed before the forecast.
4. **Produce a vector.** Use the final scalar states to give signed coefficients to available geometric vectors. Use one shared head for all nuclei. The coefficient networks see scalar invariants, never individual lab-axis components.

For cutoff position `x_i`, frozen centre `c`, recent velocity `v_i` and history positions `x_i(s)`, one concrete decoder is

$$
\widehat d_i = a_i(x_i-c) + b_i H v_i
 + \sum_{j\in N_i} w_{ij}(x_j-x_i)
 + \sum_{s<t_0} u_{is}[x_i(s)-x_i] .
$$

Here $H=300$ seconds. The last sum uses only observed same-track positions. Use a masked mean of signed contributions in each sum by incorporating the inverse valid count into the weights. Missing vectors contribute zero. The output is `x_i + d_i_hat`. A rigid rotation of the inputs rotates the prediction, and changing the coordinate origin shifts all predicted positions equally. This decoder also respects reflections, which may limit its ability to distinguish handedness. A chirality-sensitive variant would require a separate comparison.

**Loss and fitting.** Minimize mean Euclidean endpoint error in µm with equal embryo weighting within equally weighted development clusters. Average five independently trained displacement vectors at inference. Proposed defaults are seeds 17, 29, 43, 71, 101, AdamW, learning rate 0.0003, weight decay 0.0001, gradient norm cap 1, four embryos per batch, at most 150 epochs and patience 15. Choose stopping epoch by grouped development validation and refit at the median chosen epoch. No per-test adaptation. Disagreement among seeds is a stability diagnostic, not a prediction interval.

## 3. Benchmarks that can explain a win

All five-minute arms use the same cutoff keys and the same destination definition. Atlas coordinates use a common orientation fitted from development examples. Rotate forecast vectors back into each movie's physical frame. Use the same prefix-only pose for the history and scoring. Identity-aware steps must be listed even when buried in preprocessing.

| Arm | Construction | What it tests |
| --- | --- | --- |
| M0 | Predict `x_i`. | How far does the target move? |
| M1 | Fit a least-squares velocity over the last three contiguous same-track points, using two if necessary. Predict `x_i + H v_i`. Fall back to M0 for a singleton. | Is inertia enough? |
| M2 | Estimate a typical displacement from the 20 closest cutoff points in training, one nearest point per embryo, using standardized registered position, count and pace. Take their geometric median. Use all available if fewer. | How much does coarse location explain? |
| M3 | Infer names and pose from the cutoff cloud. Use the identity-weighted, pace-adjusted atlas below. | Can recognition and a timetable explain the forecast? |
| M3+ | Correct M3 by ridge regression on recent velocity, offset from the atlas, local mean velocity, missingness, age and pace. Train on out-of-fold M3 errors. | Does a simple local correction suffice? |
| M4 | Use the [completed-cycle experiment](VELOCITY.md). The fixed equation has no inherent five-minute output. | Do ancestral velocities predict the next cycle? |
| M5 | Use the packing model below, with no division schedule. | Can passive local relaxation account for the signal? |
| M6 | Use the same geometric encoder and decoder as M7 with a shared 64-unit GRU for each history in place of temporal attention. Initialize daughters from the parent through a learned projection. | Does attention improve on recurrent neighbourhood dynamics? |
| M7 | Use the anonymous model above. | Can observation history beat atlas lookup? |
| M8 | Fit the M7 network to correct the M5 displacement, using out-of-fold M5 predictions. Add that correction to M5 at inference. | Does the mechanical prior improve M7 and M5 on the same cases? |

**M3 fitting.** In each training fold build a count-indexed atlas of labelled clouds from the relevant mounting condition. Fit a rigid pose by multistart alignment and soft one-to-one matching in the style of EmbAlign. Use an unmatched state. In training, iteratively align cutoff clouds with shared labels by rigid least squares against a training template. For a query, use the observed count to retrieve templates, search proper rotations, then alternate entropic transport and rigid least squares. Use only distances and counts to select a pose. Do not assume the published accuracy carries over. Estimate the training mean cutoff location $A_{0k}$ and mean branch-centre destination $A_{Hk}$ for identity $k$ by ridge regression on count and pace. Fit the initial pose without future targets. Where training support for an identity is absent, transfer its mass to the unmatched state.

For each possible identity use $A_{Hk}+\lambda(x_i-A_{0k})$ in registered coordinates. Mix those forecasts by inferred assignment weights, with M2 for unmatched mass. Compare `λ = 0` (normal endpoint), `λ = 1` (retain individual offset) and one shared fitted `λ` in [0,1] (partial relaxation). Select by inner grouped validation. Select the ridge penalty over 0.01, 0.1, 1, 10 and 100 on standardized training features. Fit a fresh atlas and matcher for every fold. If registration fails entirely, fall back to M1 and flag it. Report failure frequency and accuracy of inferred identities separately by mount. Also check M3 against the verified-name variant to separate registration error from identity assignment error. A failed identity control makes the interpretation inconclusive.

**M5 fitting.** Start with the M1 velocity. Every 15 seconds update each fixed slot by the sum of decaying velocity and short-range repulsion. Use $v_i(0)\exp(-t/\tau)+\kappa\,\mathrm{mean}_j[(r-d_{ij})_+\,e_{ji}]$, where $e_{ji}$ points away from neighbour $j$ and is zero for coincident points. Rebuild neighbours on predicted positions. Set $r$ to the training median nearest-neighbour distance. Select $\tau$ from 75 or 300 seconds and $\kappa$ from 0, 0.001 or 0.005 per second in development. No membrane data, measured forces, cell radii or prescribed splits are implied.

## 4. What information actually helped?

- **Known identity.** Repeat M3 and M3+ with independently verified names available at cutoff. Post-hoc names belong to a separate oracle analysis. Fit a frozen-state linear probe on development embeddings and report held-out name accuracy after prediction lock.
- **History.** Retrain M7 with only the cutoff cloud and count, then with timing and birth history retained but earlier spatial coordinates, historical neighbours and velocity removed. The second comparison isolates movement history from the clock.
- **Ancestors and neighbours.** Remove parent links and inherited features, then separately remove spatial messages and neighbour vectors. Also compare M3+ with and without completed ancestor motion summaries. Use identical valid rows for each pair.
- **Capacity.** Fit ridge regression and a single-track GRU on the anonymous histories without neighbours. Match recurrent and attention parameter budgets within 10% where possible, report actual counts and keep the validation budget fixed. A simpler model that matches M7 is the preferred candidate for R004C.
- **Autonomous motion diagnostic.** On verified 75-second series train a separate one-step transition on branch-centre trajectories. Roll four steps from the observed prefix, rebuilding neighbours from predictions only, preserving the original slots and advancing time without observed future events. Compare to the direct model at 300 seconds. Evaluate intermediate times only where measured. This tests drift, leaving generation of new daughters to R004C.
