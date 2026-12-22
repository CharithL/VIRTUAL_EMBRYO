# CHARITH R005B | Independent run guide

**Start here.** You need no previous chat, trained models or private data. The experiment asks which neurons that already touch in a juvenile worm are likely to have a directed chemical connection in an older worm. The main test compares extra anatomical measurements against contact history plus broad neuron types. JSH is one late larva and N2U is one adult. Both are different animals from the training specimens.

> Run the supplied revision once using the steps below. Read the [data audit](DATA.md) and [fixed protocol](PROTOCOL.md). Do not inspect either White outcome file until the prediction seal has been logged externally. Return the aggregate archive even if the result is negative. Do not change the code, select features, adjust cutoffs or substitute another connectome.

## 1. Clean installation

Use a 64-bit CPU, Python 3.12 with pip and venv, Git and a network connection to GitHub, raw.githubusercontent.com and Python packages. Allow 4 GB RAM for the main study and 2 GB disk. For the optional gene analysis, prefer base R 4.3 or newer on PATH as `Rscript` and 8 GB of RAM. No extra R packages, GPU, GitHub token or write access are needed. Download size for study data is about 118 MB plus 38 MB for the optional expression table.

Use an empty directory. Replace `REVISION` with the 40-character commit from the requester or from the permalink after `/blob/`. Keep the adjacent `r005a_wiring` folder because it contains shared helpers. You do not run any R005A experiment.

```sh
git -c core.autocrlf=false clone --single-branch --branch r005b-wiring https://github.com/CharithL/VIRTUAL_EMBRYO.git
cd VIRTUAL_EMBRYO
git checkout --detach REVISION
git rev-parse HEAD
git status --porcelain
cd experiments/r005b_wiring
```

Verify the revision and empty status output. If you received only the branch, record the exact revision returned by `git rev-parse HEAD` before any run. Keep that checkout and environment unchanged.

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

D6 defines the forecast cohort. In 6,843 of its 6,848 directions at least one neuron's trace has an open end at some early stage. Image boundaries may affect length and branching. Only five directions avoid this limitation throughout. Keep the specified cohort and mention the limitation in the returned assessment.

Use the default automatic expression check whenever possible. `eligible` runs the molecular comparison on its own matched subset. Report any other status verbatim. If the optional table is unavailable, the main study can proceed. To require the panel use `python runner.py check --expression required` in place of the default check. For a prespecified core-only run use `--expression off` and log the reason. Fix this choice before prediction. Input hash failures always require investigation.

## 3. Train and freeze forecasts

```sh
python runner.py predict
```

This step may fetch D7 and D8, which are **training data** from the completed R005A study. The external test files are still closed. The runner writes a private `work/frozen` folder and a 64-character SHA-256 seal to the terminal and `work/SEAL.txt`.

**Pause before scoring.** Record the Git revision, UTC time, expression panel status, any prior access to JSH or N2U and the exact seal in an external timestamped task log or give this record to the requester. A local hash alone cannot prove when it was made. No public posting is necessary.

## 4. Score the two external animals once

Replace `RECORDED_SEAL` with the 64 characters from that external log.

```sh
python runner.py score --seal RECORDED_SEAL
```

The runner verifies files and reproduces the predictions byte for byte before it accesses either external file. It evaluates N2U and JSH separately. Higher average precision means better ranking. Within-sender average precision measures partner ranking for each sending neuron. Smaller Brier score and log loss mean smaller probability errors. A primary pass requires both rankings to improve without either error worsening on N2U. Use the unrounded differences in `contrasts.csv`.

## 5. Send the result to the requester

Return **`work/results/share.zip`**, the printed ZIP checksum and the short summary below. The eight files in the archive are REPORT.md, metrics.csv, contrasts.csv, calibration.csv, coverage.csv, audit.json, manifest.json and receipt.json. No raw measurements, pair-level forecasts or model weights are included. Do not publish the work directory. The runner never uploads data.

```text
CHARITH R005B | Git revision and UTC seal time
Seal and ZIP SHA-256
Prior external data access and any deviations
N2U adult | evaluated pairs, positives and eligible senders | four primary differences | decision
JSH L4 | same figures, clearly secondary
Which omissions helped or hurt partner choice?
Did adult training or the odds correction reduce bias and log loss?
Expression status and matched-subset differences, if eligible
Main limitation and any unexpected behavior
```

## Offline setup and failures

A custodian can copy the exact files listed in [sources.json](sources.json) into one root, preserving every relative path. The three pinned sources are [Witvliet](https://github.com/dwitvliet/nature2021/tree/0646af9d25896ae660f97d462eab2d67282f5625), [CeNGEN](https://github.com/cengenproject/cengen-reference-data/tree/370a5725c5ca9d2095351bd06de16f36bb48e34f) and [White tables via Brittin](https://github.com/cabrittin/elegansbrainmap/tree/049a26a094e085bacc70f5b05ea04a007d00eb2c). Preserve original line endings. Place the Witvliet `data` directory directly under the root, optionally add `L1_herm` and put the two White files in `data/zhen_data` **only after sealing**. Do not mix the entire Brittin repository into the inputs.

Append `--source "/absolute/path/to/root"` to each runner command for offline mode. No automatic network fallback occurs in this mode. Use `--work "/path/outside/git"` consistently for a different private work folder. The default `work/` is ignored by Git.

If a download is interrupted, restore access and retry the interrupted step, retaining the same seal. Record whether any external files were opened. If the revision, bytes, eligibility, fitted outputs or seal disagree, stop and report the command and error. Preserve the files. Do not bypass checks, delete unfavorable results, tune against JSH or N2U or create a replacement run. A completed run refuses a second score.
