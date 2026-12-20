# Evidence intake | Runbook

[Architecture](README.md) · [Question register](register.json) · [Source cards](examples/passages.json)

From this folder use Python 3.11 or later. The program uses the standard library. No API keys, GitHub tasks, GPU, model weights or Phase 3 files are required.

```sh
python -m unittest -v test_intake
python intake.py --db seed.sqlite import examples/passages.json
python intake.py --db seed.sqlite report
```

Use a different local database for an automatic [Europe PMC search](https://europepmc.org/RestfulWebService). This requires outbound access to www.ebi.ac.uk. The register limits each call to two pages of 25 records. Search terms select reports. The returned page order is the provider's, so snapshot the run for a repeatable review.

```sh
python intake.py --db live.sqlite discover
python intake.py --db live.sqlite report
```

If the provider is unreachable the command exits with an error and the local run ledger records a failed page. A subsequent report shows already committed pages only. Keep any partial search labeled incomplete. Import permitted offline records using the example envelope with origin, retrieval date, query and records. Supply a source and provider ID per row, plus title, DOI and URL if available. For text, include a specific locator. Use a dedicated database per register revision and purpose.

## Review

After a failed live page use `python intake.py --db live.sqlite discover --resume` with the original question register. The retry starts from the most recent failed cursor and retains the initial page limit. The failed page stays in the ledger. A historical error count is not a count of outstanding gaps. Start a fresh database when evaluating revised rules over all records, since a resume does not re-parse earlier pages. Separate DOI keys with identical normalized titles of at least five words generate an overlap review task. A reviewer still has to determine whether they share data.

A report lists candidate IDs, literal matches and character offsets in the captured text (zero-based, end exclusive). Inspect the original source and its scope independently. With the full ID assigned to the shell variable MENTION_ID, add a decision.

```sh
python intake.py --db seed.sqlite review "$MENTION_ID" uncertain "reviewer-id" "The figure identifies animals but has no cell crosswalk."
```

The three decisions are `verified_span`, `reject` and `uncertain`. They refer only to the transcription. This local prototype records a self-declared reviewer. It cannot authenticate identities or enforce independent review. Updating a decision appends an event. Inspect history and retrieve the local passage with SQLite.

```sql
SELECT id, origin, status, query, meta, digest FROM runs ORDER BY id;
SELECT h.work, h.url, p.locator, p.text, m.field, m.literal
FROM hits h JOIN passages p ON h.report = p.id
JOIN mentions m ON m.passage = p.id;
SELECT * FROM decisions ORDER BY seq;
```

## Scope

- Exact normalized DOI or provider keys group hits. All provider IDs and hit paths remain. Identical excerpts from one source reuse mention IDs. This does not deduplicate cohorts or determine eligibility.
- Phase 2 recognizes a narrow English vocabulary of sampling intervals, durations, age, stage, clock origin, treatment names, calcium imaging and linkage language. The same phrase can occur under negation or in another study's description. Every match begins pending. Source digests cover the captured page or import file and excerpt. They do not authenticate a whole paper.
- The three manually selected excerpts use short source spans with typographic normalization. They demonstrate ingestion and offset checking. The demonstration has no independent retrieval or extraction benchmark. Its paper links are in the source cards. Retain only permitted material in local files. Do not publish provider caches or article bodies by default.
- Coverage gaps remain for PDF tables, noisy OCR, specimen linkage, mechanistic relation extraction and study-level independence. The implementation exports no forecasts. Full acceptance criteria are in [DESIGN.md](DESIGN.md).
