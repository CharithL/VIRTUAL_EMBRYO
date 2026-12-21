# M4 | What the Wang equation can predict

[Overview](README.md) · [Spatial protocol](PROTOCOL.md) · [Source code](https://github.com/Jianguo-Wang/canalizationENV/tree/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code)

**Keep two clocks.** M7 forecasts a position 300 seconds after a common cutoff. M4 predicts a standardized velocity over a cycle whose end time is still unknown. Neither a forecast of the end time nor a within-cycle path follows from M4. Multiplying a completed-cycle average by 300 seconds would add a constant-velocity assumption and could cross a division. Exclude M4 from the primary ranking.

## What the R code computes

- [Raw positions](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/raw-1-embryo_coordinates_from_raw.R#L90-L114) are sampled at 11 points within each recorded track. [Index 11](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/raw-1-embryo_coordinates_from_raw.R#L306-L316) is the final point.
- [The velocity implementation](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/Mechanism-1-theoretical_curve_displacement_velocity_time-final.R#L136-L161) subtracts the mother's **last** aligned position from the focal cell's **last** aligned position, then divides by the focal cell's scaled cycle length. The source comment about births should not override the two index-11 operands. Starting instead at the focal cell's first measured position removes the mother-to-daughter jump. Report that as a separate sensitivity with its own elapsed duration.
- [Whole-series spatial alignment](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/raw-2-embryo_coordinates_alignment.R#L132-L194) and [cycle-length scaling](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/raw-3-embryo_CCL_CDT_from_raw_%26_alignment.R#L62-L99) can depend on later records. A reconstruction with their original scaling is retrospective. The following prospective adaptation preserves the endpoint convention, with a fixed prefix pose and measured elapsed time in place of full-series scaling.

## Prospective cycle benchmark

At the first frame in which both sisters are observed, while the observed count is 24 through 100 inclusive, issue one forecast per eligible daughter. Require two fully recorded ancestral cycles with verified links and a training reference for the relevant names. Score each distinct daughter once, regardless of the number of terminal descendants. Average within sister pair, embryo and independent group. Use only prefix-verifiable names in the named panel. If only hindsight names exist, label it an oracle analysis.

For each axis, use the difference of last positions defined above divided by focal cycle duration measured between observed division events. Freeze the orientation at the forecast origin for the entire ancestral chain and the future target. The evaluation service alone supplies the focal end and duration. Standardize each generation's velocity with training-only, identity- and axis-specific means and standard deviations. If a scale is zero or missing, report the unsupported target count. Retain censored cycles, deaths and arrests in the denominator of follow-up reports. A completed-cycle score is conditional on observing the event.

Let $V_g$ denote the standardized target, $D=V_{g-1}$ the nearer completed ancestor and $M=V_{g-2}$ the older one. The [three-generation code](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/Mechanism-11-gene_identification.R#L249-L271) fixes the coefficient order.

| Forecast | What it isolates |
| --- | --- |
| Zero standardized deviation | Identity-specific training mean. |
| $-\varphi^2 D-\varphi^3 M$, with $\varphi=(\sqrt5-1)/2$ | Fixed published approximation. |
| $-q^2 D-q^3 M$ with shared $q$ fitted on training data | Value of fixing the numerical constant. |
| $b_1D+b_2M$ with freely fitted coefficients | Cost of tying the two lags together. |
| Ridge and small GRU with past cycles | Additional history beyond two lags. |
| All available lags and the innovation alternative below | Consequence of propagating realized velocities versus shocks. |

Compare mean absolute standardized error by axis on identical eligible rows. Report physical velocity errors after reversing the training transform. For longer histories use the identical subset for every comparator and identify the initial history convention. A fixed model must beat the lineage mean to show predictive value. Compare against free lags and fitted $q$ before attributing any gain to the constant. Similar performance supports parsimony at most. Analyse an anonymous version separately in physical coordinates, with no name-dependent decoding.

## Why direct cancellation and recursive response differ

The [residual function](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/Mechanism-3-self_similarity_analysis.R#L385-L388) subtracts weights applied to one initial disturbance. The [working model](https://github.com/Jianguo-Wang/canalizationENV/blob/03e73e0a9eca20261e37a1126a4d90c309e196a0/Code/Mechanism-9-working_model.R#L19-L25) feeds back previous realized velocities. With zero prehistory, an initial unit shock and no further shocks, the distinction can be written analytically.

| Model | Recursion or filter |
| --- | --- |
| Direct action on innovations | $V_t=\epsilon_t-\alpha\sum_{j=1}^{t}\beta^j\epsilon_{t-j}$ |
| Feedback on previous velocities | $V_t=\epsilon_t-\alpha\sum_{j=1}^{t}\beta^j V_{t-j}$ |

For the first model, the cumulative response through generation $n$ is $1-\alpha\beta(1-\beta^n)/(1-\beta)$. At $\alpha=\beta=\varphi$ this tends to zero. For the second model the second descendant also receives feedback through the first. Its response is $-\varphi^3+\varphi^4$. Summing the recurrence gives the generating function

$$
G(z)=\frac{1-\beta z}{1-\beta(1-\alpha)z}.
$$

For the stable case at the stated constant, the single-generation response tends to zero while the sum **including the initial shock** is $G(1)=1/(1+\alpha\beta/(1-\beta))=1/2$. Iterating just the two-lag approximation instead gives $1/(1+\varphi^2+\varphi^3)$, a third quantity. These are infinite-depth standardized impulse sums. Physical displacement needs time and scale factors for every generation. Variance under ongoing noise depends on squared responses and shock covariances.

For the innovation alternative, infer past shocks from prefix observations under a specified zero initial state and repeat with a finite-history state-space filter fitted on development data. Never provide true shocks. The filter has a zero at unit frequency at the stated constant, so a stable infinite-history inverse cannot simply be assumed. In the realized-velocity model a correctly specified full-lag regression with exogenous innovations targets the lag kernel. In the innovation model a regression on realized velocities estimates a projection determined by their covariance, not the direct innovation weights.

**Confound check.** Adjacent displacement estimates share one noisy endpoint with opposite signs. For independent coordinate error with variance $\sigma^2$, this alone contributes $-\sigma^2$ to adjacent displacement covariance. Repeat with separate first-to-last, within-track windows and independent annotations. Keep the original target as a separate panel. Check siblings, common drift and passive packing. Neither negative dependence nor a fitted coefficient near the golden ratio establishes active correction, selection for a constant or complete cancellation in living embryos.
