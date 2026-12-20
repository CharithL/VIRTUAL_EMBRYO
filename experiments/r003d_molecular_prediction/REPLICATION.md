# CHARITH Phase 3 • Replication record

20 December 2026 • CPython 3.12.16. All work is in two new directories on main. Earlier commits, R003C and the Duet branch were preserved. The user-supplied Li files arrived after the first pair of pilots. The extension has its own code and lock sequence.

## Remote gates

1. [Primary code and protocols](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/41beffe69b521f1216388f09f51f5f3849a8669f) • 14 files verified before running ten tests or forecasts.
2. [Primary predictions](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/65579274d273a14405560196a8768c1c2cd77fd3) • eight files verified before scoring.
3. [Offline replay utility](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/23f3f34cab17f5635916ac431d0f70de9b797937) • post-score check, verified before execution. No change to forecasts.
4. [Li protocol and code](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/e1fbf5256e2ecf170c11e17adc3ae412b968986b) • three files verified before running three tests or forecasts.
5. [Li predictions](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/15807be9f982809ac553f4999aadfdb58dff7b67) • five files verified before scoring.

Each gate used a fast-forward push, remote commit readback and byte comparison of every changed file. Scorers received manifest digests computed from the published bytes. Laboratory data were previously collected and published. Git history establishes execution order and cannot make this a prospective cohort.

## Offline reproduction from the released measurements

Begin at the root of the replication ZIP or the repository containing the experiments directory. Use a clean Python environment with both requirements files. Preserve exact line endings in the Git checkout to keep the byte digests valid. The distributed ZIP already preserves them.

~~~sh
D=experiments/r003d_molecular_prediction
E=experiments/r003e_functional_prediction
python -m pip install -r "$D/requirements.txt" -r "$E/requirements.txt"
(cd "$D" && python -m unittest -v && python replay.py)
(cd "$E" && python -m unittest -v)
(cd "$E/li_xenopus" && python -m unittest -v && python li.py replay e28e3575a458fab0168874767602873cbf87aa2b6286b40b44d773e0bce1ed15)
~~~

Replay checks derivations from the published measurements without raw source access. Underlying prediction functions reapply the training splits. It cannot independently validate the tracing, identities or biological data collection. For raw replication see below. Execution logs appear in each results/execution.txt.

## Raw replication

Use separate fresh checkouts of the two verified code commits for the two stages. Run from the indicated directory with absolute environment paths. Place the two frozen R003C JSON files under ARCHIVE, the 148 original daily SWC files under FILES named by numeric ID, the Tsimring workbook under R003E_CACHE as mouse.xlsx, and original Li files under DEPOSIT. Protocol READMEs describe how to obtain them. Missing or changed data must halt a reproduction. The archive excludes third-party raw files.

~~~sh
# R003D
python -m unittest -v
python d.py 41beffe69b521f1216388f09f51f5f3849a8669f --archive "$ARCHIVE" --files "$FILES"
# Compare lock/ against commit 65579274d273a14405560196a8768c1c2cd77fd3 before scoring.
python evaluate.py 8557eab68da96ec26ecd7c61be3af125f1494e3854686095654c9556b88fa60c --archive "$ARCHIVE" --files "$FILES"

# R003E mouse, with R003E_CACHE exported or default workbook download
python -m unittest -v
python E.py predict 41beffe69b521f1216388f09f51f5f3849a8669f
# Compare lock/ against commit 65579274d273a14405560196a8768c1c2cd77fd3 before scoring.
python E.py score 782c7eb4a930b747303b447aa341f5a9d30f105d69d1eb14823938d53de4d8fa

# R003E li_xenopus
python -m unittest -v
python li.py predict e1fbf5256e2ecf170c11e17adc3ae412b968986b --folder "$DEPOSIT"
# Compare lock/ against commit 15807be9f982809ac553f4999aadfdb58dff7b67 before scoring.
python li.py score e28e3575a458fab0168874767602873cbf87aa2b6286b40b44d773e0bce1ed15 --folder "$DEPOSIT"
python li.py replay e28e3575a458fab0168874767602873cbf87aa2b6286b40b44d773e0bce1ed15
~~~

If the installed numerical libraries serialize tiny floating differences, preserve the originals and investigate. Do not replace the verification digest with the new output. Use the distributed lock and the offline replay tolerance for computational comparisons. Metrics use full precision before formatting. Negative differences favor the added feature. Intervals throughout condition on frozen predictions.

## Interpretation

R003D reuses R003C outcomes. The Li follow-up has separate animal identifiers for morphology and function. Only the mouse data permit the two directional comparisons. No dataset provides all three modalities for the same animals. Go forward with audited benchmarking only. Defer automatic mechanism discovery and selection until a prespecified incremental improvement transfers to independent animals with identifiable batches.
