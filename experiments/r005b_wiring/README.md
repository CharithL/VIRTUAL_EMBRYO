# CHARITH R005B v2 | Independent run guide

**Opus 5.6 should start with [OPUS.md](OPUS.md).** You need no previous chat, trained models or private data. The experiment asks which neurons that already touch in a juvenile worm are likely to have a directed chemical connection in an older worm. The main test measures the extra value of anatomy beyond contact history, broad neuron types, reverse and mirrored connections and existing partner counts. JSH is one late larva and N2U is one adult. Both are different animals from the training specimens.

> Run the supplied revision once using the steps below. Read the [data audit](DATA.md) and [fixed protocol](PROTOCOL.md). Do not inspect either White outcome file until the prediction seal has been logged externally. Return the aggregate archive even if the result is negative. Do not change the code, select features, adjust cutoffs or substitute another connectome.

## 1. Clean installation

Use a 64-bit CPU, Python 3.12 with pip and venv, Git and a network connection to GitHub, raw.githubusercontent.com and Python packages. Allow 4 GB RAM for the main study and 2 GB disk. For the optional gene analysis, prefer base R 4.3 or newer on PATH as `Rscript` and 8 GB of RAM. No extra R packages, GPU, GitHub token or write access are needed. Download size for study data is about 118 MB plus 38 MB for the optional expression table.

Use an empty directory. Replace `REVISION` with the 40-character commit from the requester or from the permalink after `/blob/`. Keep the adjacent `r005a_wiring` folder because it contains shared helpers. You do not run any R005A experiment.

```sh
git -c core.autocrlf=false clone --single-branch --branch r005b-wiring-v2 https://github.com/CharithL/VIRTUAL_EMBRYO.git
cd VIRTUAL_EMBRYO
git checkout --detach REVISION
git rev-parse HEAD
git status --porcelain
cd experiments/r005b_wiring
```

Verify the revision and empty status output. Use the requested v2 permalink. The [original v1 revision](https://github.com/CharithL/VIRTUAL_EMBRYO/tree/a15ac07bab69f05cf18eea56eba6f16d6ec4e91e/experiments/r005b_wiring) is for comparison only. Use a fresh private work folder and keep the checkout and environment unchanged.

Linux and macOS

```sh
python3.12 -m venv .venv
. .venv/bin/activate
```

Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell does not activate the environment, use `.\.venv\Scripts\python.exe` in place of `python` below.

## 2. Test and check eligibility

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python runner.py check
```

The software tests use synthetic data. Expect `OK`. The real check reads D1–D6, builds features, checks the class folds and attempts the optional L1 panel if Rscript is available. No adult or White files are needed for this step. Compare `work/preflight.json` with the following counts from the exact pinned input files. Stop before fitting if these differ.

| Origin | Shared neurons | Directions with no earlier site | Touching directions | Folds 0 through 4 |
|---|---:|---:|---:|---|
| D4, 16 hours | 162 | 24,577 | 7,237 | 1308 / 1439 / 1412 / 1574 / 1504 |
| D6, 27 hours | 162 | 24,036 | 6,848 | 1206 / 1386 / 1322 / 1491 / 1443 |

Verify the `network` fields too. Both cohorts have 150 neurons with matched left/right counterparts. Only a direction with two matched endpoints and a distinct mirrored pair is evaluable.

| Origin | Earlier reverse connection | Evaluable mirror | Earlier mirrored connection |
|---|---:|---:|---:|
| D4 | 1,029 | 5,955 | 292 |
| D6 | 1,264 | 5,618 | 360 |

Earlier includes the origin itself. These figures describe input features and do not reveal either external outcome.

D6 defines the forecast cohort. In 6,843 of its 6,848 directions at least one neuron's trace has an open end at some early stage. Image boundaries may affect length and branching. Only five directions avoid this limitation throughout. Keep the specified cohort and mention the limitation in the returned assessment.

Use the default automatic expression check whenever possible. `eligible` runs the molecular comparison on its own matched subset. Report any other status verbatim. If the optional table is unavailable, the main study can proceed. To require the panel use `python runner.py check --expression required` in place of the default check. For a prespecified core-only run use `--expression off` and log the reason. Fix this choice before prediction. Input hash failures always require investigation.

## 3. Train and freeze forecasts

```sh
python runner.py predict --prior-access none
```

Use `none` only if you have seen neither external label file nor its records. Reading this guide and the R005A report is fine. If you have only checked external file metadata such as size or schema, use `--prior-access metadata-only` and describe it in your log. An operator who has seen pair-level outcomes or held-out scores should stop and disclose this. D7 and D8 are **training data** from the completed R005A study. The external test files are still closed. The runner writes a private `work/frozen` folder and a 64-character SHA-256 seal to the terminal and `work/SEAL.txt`.

**Pause before scoring.** Record the Git revision, UTC time, expression panel status, any prior access to JSH or N2U and the exact seal in an external timestamped task log or give this record to the requester. A local hash alone cannot prove when it was made. No public posting is necessary.

## 4. Score the two external animals once

Replace `RECORDED_SEAL` with the 64 characters from the external log and `LOGGED_UTC` with the timestamp of that entry in UTC, formatted `YYYY-MM-DDTHH:MM:SSZ`. The log time must fall between manifest generation and scoring. Preserve the original log. If your clocks disagree, report the discrepancy.

```sh
python runner.py score --seal RECORDED_SEAL --logged-utc LOGGED_UTC
```

The runner verifies files and reproduces the predictions byte for byte before it accesses either external file. It evaluates N2U and JSH separately. Higher average precision means better ranking. Within-sender average precision measures partner ranking for each sending neuron. Smaller Brier score and log loss mean smaller probability errors. For a primary pass on N2U both AP differences must reach +0.010 and have positive lower bounds in the class resampling analysis. Neither probability error may increase. Use the unrounded differences and both versions of the decision from `decisions.csv`. JSH is secondary.

## 5. Send the result to the requester

Return **`work/results/share.zip`**, the printed ZIP checksum and the short summary below. All 12 files are aggregate outputs. Keep the rest of the work folder private. The runner never uploads data.

| Files | What to check |
|---|---|
| REPORT.md, decisions.csv | Amended primary verdict, original comparison and larval transfer |
| metrics.csv, contrasts.csv, calibration.csv, coverage.csv | Individual scores, feature effects, probability errors and missing observations |
| intervals.csv | Paired class resampling intervals and leave-one-class-out sensitivity |
| agreement.csv, repeat_ranking.csv | Shared and single-specimen records and the ranking of repeatedly observed directions |
| audit.json, manifest.json, receipt.json | Eligibility, sealed code and prediction digests, timing, access declaration and output checksums |

```text
CHARITH R005B v2 | Git revision and external UTC log time
Seal and ZIP SHA-256
Prior external data access and any deviations
N2U adult | evaluated pairs, positives and eligible senders | four primary differences | decision
JSH L4 | same figures, clearly secondary
Both v1 and v2 decisions, class intervals and sign flips
Reverse, mirror, partner-count and length controls, plus anatomical omissions
Overlap and differences among traceable directions in each pair of animals
Did adult training or the odds correction reduce bias and log loss?
Expression status and matched-subset differences, if eligible
Main limitation and any unexpected behavior
```

## Offline setup and failures

A custodian can copy the exact files listed in [sources.json](sources.json) into one root, preserving every relative path. The three pinned sources are [Witvliet](https://github.com/dwitvliet/nature2021/tree/0646af9d25896ae660f97d462eab2d67282f5625), [CeNGEN](https://github.com/cengenproject/cengen-reference-data/tree/370a5725c5ca9d2095351bd06de16f36bb48e34f) and [White tables via Brittin](https://github.com/cabrittin/elegansbrainmap/tree/049a26a094e085bacc70f5b05ea04a007d00eb2c). Preserve original line endings. Place the Witvliet `data` directory directly under the root, optionally add `L1_herm` and put the two White files in `data/zhen_data` **only after sealing**. Do not mix the entire Brittin repository into the inputs.

Append `--source "/absolute/path/to/root"` to each runner command for offline mode. No automatic network fallback occurs in this mode. Use `--work "/path/outside/git"` consistently for a different private work folder. The default `work/` is ignored by Git.

If a download is interrupted, restore access and retry the interrupted step, retaining the same seal. Record whether any external files were opened. If the revision, bytes, eligibility, fitted outputs or seal disagree, stop and report the command and error. Preserve the files. Do not bypass checks, delete unfavorable results, tune against JSH or N2U or create a replacement run. A completed run refuses a second score.
