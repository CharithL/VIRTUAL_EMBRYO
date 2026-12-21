# Continuation stage

Run in the README environment after the 60 base fits have finished. Keep the cached one-step training records in place.

```bash
python -m unittest -v test_correction
python refine_h.py "$work/input" "$work/r004h"
```

The cached nine-frame coordinates are in the fixed launch axes. Training cuts the original sequences every 12 steps and at movie boundaries. The observed control and simulated continuation see the same windows. In each window a simulated training state starts with survival one and uses the base shift. Both continuations use the raw logit in binary cross-entropy, matching the base fit. The position loss uses half the squared displacement error. The two losses have equal weight, averaged within frame and window. The true family labels never replace the simulated state. First-division labels are one on the event frame when the simulated parent has yet to divide. If the simulated split precedes the observed one, both predicted daughters receive zero split targets. Simulated families too large to align remain in the rollout but do not supply training labels.

The fast output-layer calculation is tested against R004E's complete forward and backward passes. Copies of all hidden weights and daughter-offset columns are checked after every continuation. Count calibration rolls out each candidate independently from launch and compares its first 100 predicted counts with the corresponding observed counts. It never changes the fitted network weights.
