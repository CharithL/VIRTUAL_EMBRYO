# CHARITH-ZF Recovery — Resume Instructions

**Purpose:** allow any agent to resume this investigation from the saved state without re-deriving completed work.
**State saved:** 2026-12-29 (America/Toronto)
**Interruption cause:** resource limits, not a scientific dead end. The investigation is incomplete, not concluded.

---

## 1. What is done

### Deliverables complete
| File | Rows | Status |
|---|---|---|
| CHARITH-ZF-Papers.csv | 47 | complete for searched rounds |
| CHARITH-ZF-Datasets.csv | 11 | complete for searched rounds |
| CHARITH-ZF-Connectomes.csv | 9 | complete for searched rounds |
| CHARITH-ZF-Models.csv | 24 | complete for searched rounds |
| CHARITH-ZF-GitHub.csv | 8 | complete for searched rounds |
| CHARITH-ZF-Interfaces.csv | 18 | complete for searched rounds |
| CHARITH-ZF-Timeline.csv | 12 | complete for searched rounds |
| CHARITH-ZF-Validation.csv | 14 | complete as a benchmark register; no benchmark executed |
| CHARITH-ZF-Contradictions.csv | 12 | complete for found contradictions |
| CHARITH-ZF-Search-Log.csv | 52 | complete record of searches performed |
| CHARITH-ZF-Citation-Trails.csv | 12 | partial; only trails actually traversed |
| CHARITH-ZF-Saturation.csv | 14 | complete audit; most categories NOT saturated |
| CHARITH-ZF-Review.md | — | interim assessment, 15 verdicts + 6 feasibility cases |

Row counts below are data rows (header excluded), verified 2026-12-29; re-verify with a csv read before citing, since later rounds may have appended.

### Substantive conclusions reached (do not re-derive)
1. No complete 5 dpf connectome exists; dense resources are 6 dpf (Fish-X) and 7 dpf (Fish1, Fish1.5).
2. The only 5 dpf synapse-resolution dataset is targeted (208 neurons, 1,079 synapses).
3. *C. elegans* developmental generative connectome (AUROC 0.78–0.81) is the key emergence precedent; no vertebrate equivalent.
4. No integrated zebrafish developmental simulator exists.
5. Interface incompatibility, not per-process accuracy, is the binding constraint.
6. Two CHARITH attribution errors found: chondrolectin abstract mismatch (CX02); *Xenopus*→zebrafish species transfer (CX07).
7. Compute is not the binding constraint; biological information is.
8. Learning (5 dpf) and circuit necessity (9–13 dpf) are not established to share a mechanism.

---

## 2. What is NOT done — prioritized

Work these in order. The first two have the highest chance of changing a verdict.

### P1. Search category R12 (inverse and generative developmental modelling) — highest value
Only 3 rounds completed. A vertebrate generative-connectome result published outside the sources reached would directly change verdicts V3, V4 and V9.
Search targets: generative models of vertebrate connectivity; developmental rule inference from connectomes; lineage-to-connectivity models; graph generative models validated against held-out connectomes; zebrafish-specific inverse developmental modelling.
Also try: bioRxiv/arXiv full-text search (not just web search), and forward citations of the *C. elegans* PNAS 2025 paper — anyone extending it to vertebrates is the single most important find available.

### P2. Verify dataset downloadability by actual access
Per the assignment rule, a dataset remains unverified until its repository is inspected. Currently access routes are verified but bulk downloads were not executed. Unverified: Svara 5 dpf EM annotations (PMC9636024), Fish-X deposition (bioRxiv 2025.06.12.659365), several ModelDB entries, simZFish repository URL.
Method: attempt a small ranged request or listing call per repository; record HTTP status and whether files are enumerable. Update the `data_available` field in CHARITH-ZF-Datasets.csv with the result.

### P3. Complete categories R01, R04, R06, R07, R14
- **R01** fertilization/ZGA: maternal mRNA degradation kinetics, ZGA timing datasets, first-cleavage variability.
- **R04** morphogenesis/mechanics: quantitative tissue-mechanics parameterisation of zebrafish neurulation; any coupling of mechanics to neural induction.
- **R06** guidance: quantitative cue-response parameters (turn rates, adaptation, cue gradients) in zebrafish; re-verify CHARITH B02–B08 growth-cone values at figure level.
- **R07** synaptogenesis: synaptic specificity models; mapping release-property heterogeneity onto identified neurons.
- **R14** compute: build an actual cost model for 100k neurons with structural plasticity; current estimates are order-of-magnitude only.

### P4. Figure-level verification of load-bearing quantitative parameters
The review's quantitative claims rest partly on abstracts. Any parameter intended for simulator calibration needs figure or table verification. Highest priority: the chondrolectin values (CX02), the reticulospinal and NMJ parameters, and the coiling frequency range.

### P5. Citation chaining
Only 12 trails recorded. Run backward and forward citation chaining from: Fish1 release, Fish-X, the *C. elegans* PNAS 2025 paper, the 2026 connectomics review, and Zocchi 2025. Record every new trail in CHARITH-ZF-Citation-Trails.csv.

### P6. Execute at least one benchmark
CHARITH-ZF-Validation.csv defines 14 benchmarks; none were run. The cheapest meaningful one is VB09 (compare a rule-based predictor against the *C. elegans* AUROC bar) or VB06 (ZAPBench, which ships training and evaluation code). Running one converts the review from document analysis to tested claim.

---

## 3. How to resume

### Environment
- Working directory: `/home/user/workspace/charith_zf/`, outputs in `out/`.
- `store.py` defines `FILES` (key → exact filename), `HEAD` (column lists), and `add(key, rows)` which appends via `csv.DictWriter` with `extrasaction='ignore'` and prints `KEY: +n -> total`.
- Pattern for a new batch: write `bN.py` containing `from store import add` plus a list of dicts, then run `python3 bN.py`. Existing `b1.py`–`b11.py` are working templates. **b11.py had a ragged-tuple bug that was patched by padding tuples to 9 fields — keep rows rectangular or the same error recurs.**

### Access notes
- `gh` CLI is NOT authenticated. Use `curl "https://api.github.com/search/repositories?q=<query>&sort=stars&per_page=6"`.
- Crossref DOI check: `curl -s "https://api.crossref.org/works/<DOI>"`; title search via `query.bibliographic`. Always check DOIs — one wrong DOI was already found this way.
- `search_web` / `fetch_url` work directly. For page extraction, `tools.llm({text, instruction, output_schema})` with a JSON schema.
- Prefer fetching repository READMEs and release pages directly over trusting search snippets. This caught real errors.

### Rules that must not be relaxed
- Mark a dataset unverified until its repository is inspected.
- Do not classify retrospective reconstruction as independent forecasting. Use the M0–M5 scale in Review.md §2.
- Preserve negative results and demonstrated failures.
- Keep the six evidence distinctions separate: imaged volume, segmented neurons, reconstructed morphology, identified synapses, predicted connections, validated functional connections.
- Distinguish 5 dpf from 6–7 dpf and from 9–13 dpf in every claim.
- Do not design an architecture, run simulations, train models, or modify the CHARITH GitHub repository. Evidence investigation only.
- No arbitrary cap on articles or rounds.

---

## 4. Known traps

1. **Do not assume a 5 dpf connectome exists.** It does not. Svara's volume is imaged but targeted in reconstruction. This error would invalidate the whole assessment.
2. **Do not treat Hildebrand 2017 as a connectome.** It is a volume (CX05).
3. **Do not assume day-5 mechanism from 9–13 dpf circuit work** (CX04, V12). This is the assignment's explicit warning and it is well founded.
4. **Do not use RNA enrichment as a protein proxy.** r = 0.014 (CX03).
5. **Do not cite CHARITH's B02–B08 growth-cone values without figure verification** (CX02).
6. **Do not cite PMID 16571768 as zebrafish.** It is *Xenopus* (CX07).
7. **Do not equate a README claim with a working capability.** Provisional status only.
8. **Do not assume more GPUs fix missing biology** (V14).

---

## 5. Suggested next-session opening

1. `wc -l out/*.csv` to confirm state.
2. Read CHARITH-ZF-Review.md §4 (verdicts) and CHARITH-ZF-Saturation.csv to see what is thin.
3. Start with P1 (R12 generative modelling, forward citations of the *C. elegans* paper). It has the highest chance of moving a verdict.
4. Append new rows, then rewrite the affected verdict in CHARITH-ZF-Review.md and update CHARITH-ZF-Saturation.csv.
5. Re-snapshot the ZIP with a new timestamp suffix; do not overwrite prior snapshots.

---

## 6. Honest summary of state

About seven search rounds completed across 14 categories. The structural and resource landscape (R08, R13) is confidently mapped. The modelling and generative side (R12) is thin. No benchmark was executed. No dataset was downloaded and reanalysed. The verdicts in Review.md are therefore evidence-based but provisional, and the two most likely to move with further work are V3 and V4 — both dependent on whether a vertebrate generative-connectome result exists that this search did not reach.
