# Forecast, lock, verify, replay and score

Use the README environment and finish the training stages first. This stage accesses only the 84 development movies for forecast and scoring. Each fold uses only its matching model files. The original held-out R004G outcomes play no role.

```bash
python -m unittest -v test_trial_h
python trial_h.py freeze "$work/input" "$work/r004h"
sha256sum "$work/r004h/MANIFEST.json" | cut -d' ' -f1
```

Only the 64-character checksum goes into MANIFEST.sha256. Publish it and independently fetch it from the verified GitHub commit. Reproduction uses the published checksum. Neither the private manifest nor any movie-level materials belong on GitHub.

```bash
python trial_h.py evaluate "$work/input" "$work/r004h" --remote MANIFEST.sha256
```

The private manifest commits to all trajectory byte hashes, launch metadata, failure flags, model and source hashes. Within each fold, the entire set of trajectories must regenerate byte for byte on fresh prefix-only copies before the outcome workers run. After scoring each fold, its replay files are released. Keep source data, weights, summaries, scores and provenance privately. Identical forecasts among variants are evaluated once and assigned to their original comparisons.

Every scored movie must have steps 1–100 and an observed 350 crossing, as verified in the previous development experiments. Score spatial errors over steps 1–20 and 81–100 and at the first recorded crossing of 350. Rate the timing of the initial nuclei's first division through step 100, restricting to traceable families. First timing MAE uses jointly divided cases. The first hit rate gives the fraction of recorded first divisions predicted within one nominal interval. Report joint crossing time error only for crossings by both observation and prediction. Reached and fail in the summary are fractions. All timing errors use nominal minutes, and counts are in nuclei. Count100 uses steps 1–100. Founder-linked OSPA at 350 restricts matching to each traceable founding family and weights families equally.

Per-seed means give each movie equal weight. Summaries average per-seed means. Paired contrasts retain movies with all ten paired values for that metric. All deltas are left minus right. The lower columns count numerically lower values even on signed or higher-is-better metrics. The predeclared consistency flag applies only to late OSPA.
