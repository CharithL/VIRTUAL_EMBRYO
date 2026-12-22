# CHARITH R005A | Can early anatomy predict later synapses?

**Independent run guide.** Start here with no prior CHARITH context. The job is to produce one reproducible, unmodified evaluation, including negative or mixed results. Read the [fixed protocol](PROTOCOL.md) before running. The study uses public *C. elegans* reconstructions from [Witvliet et al. (2021)](https://doi.org/10.1038/s41586-021-03778-8). No previous experiments, model weights, private files or GitHub write access are needed.

The main question is whether early neuron geometry and differences in neurite length add predictive value beyond physical contact history. We ask which directed chemical connections appear in two later adult reconstructions among previously unconnected, touching pairs. Each age comes from a different worm. We cannot date the first synapse in one animal.

## Instructions to forward to a reviewer or agent

> Run CHARITH R005A at the exact commit supplied by the requester. Use a clean checkout. Follow this guide in order. Record the commit and prediction seal in a timestamped log outside the work folder before scoring. Keep later measurements closed until then. Score once. Make no changes to the analysis. Return only the aggregate archive, checksum and summary below. If blocked, report the failed command, error and last completed phase. Never substitute another dataset or tune on the adult outcomes.

## 1. Get a clean copy

Use Git, 64-bit Python 3.12 with venv and pip, and a CPU. Budget 4 GB of RAM and 2 GB of free disk space for the normal run. The 20 pinned data files total about 118 MB. The default path needs access to GitHub, raw.githubusercontent.com and Python package downloads. The program does not upload anything.

Run in a fresh directory. Replace `COMMIT_FROM_REQUESTER` with the full 40-character Git revision supplied with this link. In a permalink it is the text after `/blob/` or `/tree/`. If you received only a branch link, record the current output of `git rev-parse HEAD` before proceeding and use that revision.

```sh
git -c core.autocrlf=false clone --branch r005a-wiring --single-branch https://github.com/CharithL/VIRTUAL_EMBRYO.git
cd VIRTUAL_EMBRYO
git checkout --detach COMMIT_FROM_REQUESTER
git rev-parse HEAD
git status --porcelain
cd experiments/r005a_wiring
```

Confirm the printed revision is the one requested and the status output is empty. Use the same checkout and environment throughout. All following commands run inside `experiments/r005a_wiring`.

On Linux or macOS, create and activate a virtual environment.

```sh
python3.12 -m venv .venv
. .venv/bin/activate
```

On Windows PowerShell, use these commands instead.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If activation is unavailable, replace `python` in every remaining command with `.\.venv\Scripts\python.exe` on Windows or `.venv/bin/python` on Linux or macOS.

## 2. Install and check

```sh
python -m pip install -r requirements.txt
python -m unittest discover -v
python runner.py check
```

The tests use invented neurons, no downloads and no biological outcomes. Look for `OK`. The input check retrieves only D1–D4 using the revision in [inputs.json](inputs.json), verifies the original file bytes and checks eligibility across stages and folds. It does no fitting. Confirm `Early inputs verified` and save `work/preflight.json` locally. A closed or nuclear subset may be small. Do not relax the rules to grow it.

### Expected early input counts

Compare the output of `check` with these reference counts, verified from the pinned files before any real model fit. Each row describes an origin. Later adult coverage can reduce the number of pairs scored.

| Origin | Neurons shared since D1 | Touching directed candidates | All directed candidates | Positives at next training age among touching pairs |
|---|---:|---:|---:|---:|
| D2 | 162 | 7,417 | 25,054 | 228 at D3 |
| D3 | 162 | 7,543 | 24,800 | 184 at D4 |
| D4 | 162 | 7,237 | 24,577 | Reserved for scoring |

At D4 the five touching folds contain 1,308 / 1,439 / 1,412 / 1,574 / 1,504 pairs. Only 87 touching candidates have both nuclei marked and just eight have neither neuron flagged with open ends across all input ages. Treat these small subsets as diagnostics. An open end can indicate the boundary of the imaged volume. The main position feature uses traced neurite centres, and the growth measure is sensitive to how much cable was imaged. If the counts differ, stop before fitting and report the discrepancy.

## 3. Make predictions and record the seal

```sh
python runner.py predict
```

This fits the models on earlier transitions and writes one set of forecasts from D4. The private `work/frozen/` directory contains pair predictions, fitted coefficients, an eligibility audit and a manifest. The runner prints a **64-character SHA-256 seal** of that manifest and saves it to `work/SEAL.txt`.

**Stop before scoring.** Record the Git revision, seal, UTC time and any prior access to later measurements in a timestamped log external to the run directory. Use the reviewer's existing audit system or give that record to the requester. For an autonomous agent, an externally timestamped task log suffices. No public posting is required. Keep the seal from this record for step 4. A hash file beside the outputs alone does not establish when the predictions were made.

## 4. Score once

Replace `RECORDED_SEAL` below with the 64 characters recorded in step 3. Keep every other argument unchanged.

```sh
python runner.py score --seal RECORDED_SEAL
```

The program checks the recorded seal, code, data manifest, runtime and frozen files. It recomputes the early predictions and requires an exact match before it opens D5–D8. It then scores both adults separately, plus two secondary larval ages. Expect a printed decision, the archive path and a ZIP checksum. The guard refuses to overwrite an existing result.

## 5. Return the result

Read `work/results/REPORT.md`. Return **`work/results/share.zip`** and a short message using this template. The archive includes the report, metrics, model differences, calibration, coverage, aggregate input audit, manifest and receipt with file hashes. It excludes downloaded measurements, predictions, neuron names at pair level and fitted coefficients. Keep the whole work directory private. Do not commit it.

```text
CHARITH R005A at <Git revision>
Recorded at <UTC time> with seal <64 characters>
Later-data access before sealing <none, or explain>
Archive SHA-256 <printed value>
D7 adult | eligible and positive pairs | full AP and Brier | contact AP and Brier
D8 adult | eligible and positive pairs | full AP and Brier | contact AP and Brier
Primary decision <copy first sentence of REPORT.md>
Largest limitation, coverage losses and any deviations <brief explanation>
```

Average precision (AP) measures how well the scores put positive connections first. Higher is better. Lower Brier score means smaller probability errors. Both adults must show higher AP and equal or lower Brier score for the full model than for the contact-history model. Check the unrounded differences in `contrasts.csv`. Also report whether dropping position, growth or contact hurt ranking in both adults. A failure to improve is a valid result. Do not replace the main comparison with a more favorable secondary one.

## Troubleshooting and offline data

- If the normal download is blocked, have a data custodian prepare the [exact source archive](https://github.com/dwitvliet/nature2021/archive/0646af9d25896ae660f97d462eab2d67282f5625.zip) outside this repository. Extract it without editing files. The root must directly contain `data/skeletons`, `data/synapses` and `data/physical_contact`. A Git checkout of that revision with `core.autocrlf=false` also works. Do not inspect later measurements. For strict separation the custodian can provide only D1–D4 initially, then add the remaining files after the seal is recorded.
- For offline data append `--source "/absolute/path/to/nature2021-root"` to **each** runner command, including score. Use the same root throughout. Only listed data files are read. For offline package installation use a wheelhouse matching your Python and platform, with `python -m pip install --no-index --find-links "/path/to/wheels" -r requirements.txt`.
- If you need a different private work folder, append the same `--work "/absolute/path/to/private-run"` each time. Only the default `work/` is ignored here. Use a new folder outside Git for any alternate path.
- For network errors restore connectivity or use the offline mirror, then retry the interrupted phase with the original seal. Document retries and whether later data were opened. For a checksum, replay, revision or schema mismatch, stop and preserve the files. Report the exact message. Never bypass a verification, edit a prediction, discard a completed run or open a new run to improve the result.
- If D7 or D8 has no evaluable comparison, report the inconclusive decision. Missing metrics are blank in CSV and shown as `NA` in the report. Two adult worms cannot support precise population-level estimates.
