# Opus 5.6 | Run CHARITH R005B v2 independently

Your task is to execute the fixed experiment once and assess its scientific limitations. The requester will provide a link containing the exact Git commit. This package includes the full study, data manifest, synthetic tests and scoring code. No private data or previous chat is needed.

**Question.** At 27 hours after hatching, among touching neuron pairs with no earlier reported chemical synapse in a given direction, can length, growth, local geometry, branching and contact persistence improve prediction beyond neuron types, contact history and existing wiring?

## Before opening any external outcomes

1. Read [README.md](README.md) for exact installation and commands, [DATA.md](DATA.md) for provenance and [PROTOCOL.md](PROTOCOL.md) for the locked analysis. Work from the requested revision on `r005b-wiring-v2` in a clean directory. Do not run the original branch separately.
2. Prior review of R005A and its adults D7/D8 is allowed. Both are now development data. **Do not preview, analyze or tune on the White N2U or JSH tables.** If you have already seen their outcome records or R005B external scores, disclose it and stop the blind execution. If an earlier external run already took place, tell the requester before claiming independence.
3. Follow README steps 1–2. Run all synthetic tests and the real eligibility check. Prefer Rscript for the optional CeNGEN comparison. Report any unavailable component explicitly. Stop on incorrect input hashes, failed tests or disagreement with the expected D4 and D6 cohorts. Keep the code and thresholds unchanged.
4. Run README step 3 with the truthful prior-access option. Before scoring, copy the complete printed prediction block into an independently timestamped task log visible to the requester. Record the actual UTC log time to the second. If you cannot make that record, return the block to the requester and pause. Do not use a guessed timestamp.

## External evaluation

Use the exact logged seal and UTC entry time in README step 4. Keep the same private work folder and environment. The runner replays forecasts, then opens both White tables. Score once and preserve any negative, mixed or inconclusive finding. Do not rerun to change an outcome or to add the optional panel after seeing results.

- N2U is the single primary adult. JSH is one L4 transfer specimen. Never pool them or select the better one.
- Use `combined` minus `network` for the amended primary decision. Report the original `expanded` minus `reference` comparison separately. The program evaluates both from one unsealing.
- The two AP gains must each reach 0.010. Their paired 95% class resampling intervals must both have positive lower endpoints. Brier score and log loss must each stay level or decrease. Use unrounded figures. Note any probability interval spanning zero.
- Give the number of shared and single-specimen annotations on the matched cohort. Differences across animals or stages do not show that a particular worm formed or lost a synapse.
- Describe the reverse-connection, mirror, partner-count and length controls. Distinguish improvement in overall ranking from improvement within each sending neuron. Report class-deletion sensitivity, imaging coverage and missing molecular data.

## Return to the requester

Return `work/results/share.zip`, its SHA-256, the external log record and a brief assessment following README step 5. Include prior access and all deviations, failures or retries. If blocked, give the last completed phase, exact command and error, and whether either outcome table was opened. Do not push results to GitHub or send raw data, per-pair forecasts or fitted parameters.
