# R004D | Extending autonomous forecasts towards 350 nuclei

21 December 2026. Determine whether learning from the model's own multi-step errors reduces drift in held-out movies. Start at the first observed frame with at least 50 nuclei. Keep the original 84 development movies in the same three outer folds as R004C. Never select on later coverage, exclude the original 21 evaluation movies from fitting and scoring, and keep other cohorts sealed. There is no verified independent cohort here.

Before any new forecasts, count frame indices and endpoint availability in the development roster. The count audit only informs horizon length and whether a 350-nucleus endpoint can be scored. No positions, trajectories or identifiers are reported. Never feed the evaluation movie's later positions, counts, survival or crossing time to a rollout. Use the same fixed horizon for all movies. Distinguish missing follow-up from missed predictions. Preserve a paired, fixed-time measure of late drift even if the stage is censored.

Use training-only autonomous rollouts to learn a correction and compare with the uncorrected parent. Freeze design, code and tests on GitHub before execution. Freeze and verify forecast hashes before scoring. Keep individual results private.
