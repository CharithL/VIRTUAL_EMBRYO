# First intake run | 20 December 2026

**Decision.** Proceed to a review of methods and supplemental tables before increasing the search volume. This run tested software and data flow. It produced zero eligible forecasting records by design.

| Check | Result | Trace |
|---|---|---|
| Offline checks | 15 passed after the second code revision | [Test log](tests.txt) |
| Three known reports, short excerpts chosen by hand | 12 literal matches, all pending | [Sources](../examples/passages.json) · [Output](seed-report.json) |
| Registered live search | Two pages, 50 report keys, 49 abstracts, one metadata-only hit | [Query](../register.json) · [IDs, hashes and attempts](discovery.json) |
| Final parser on a local replay of those 50 hits | 10 pending spans in 10 reports, seven assay mentions and three age mentions | [Review queue](live-report.json) |
| Cross-DOI check | One title pair queued for review. Zero automatic merges | [Preprint](https://doi.org/10.1101/2025.05.14.654067) · [Article](https://doi.org/10.1002/dneu.70007) |

The provider reported 2,191 hits at the time of retrieval. We intentionally stopped after two pages. This was a small engineering sample. The 50 keys do not establish 50 studies, 50 eligible datasets or any number of independent animals. The 10 literal matches cannot estimate recall. No eligibility labels or outcomes were learned.

## What changed after seeing the first page?

The first page contained the same normalized Xenopus study title under two DOIs. It also contained a phrase with two ages sharing a unit. The initial parser retained just the latter age. The updated parser flags the title pair without merging it and keeps the two ages in one source span. Both cases informed development, so neither is a blind test.

The live abstract of [Li et al.](https://doi.org/10.1002/dneu.70007) produced one match for calcium imaging. A separate hand-selected [passage](../examples/passages.json) also yielded the early and late stages and a statement about repeated animals. That statement still provides no ID join across tables. The next review should locate those keys and verify which measurements actually refer to the same cell. A reported match at the animal level is insufficient to assume that the cell, region and session can be joined.

## Execution order

1. [Architecture](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/e3f0517db1fa75007e564a4894e590ba33792018) was published first. [Initial implementation](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/ba29f71a73cab858c6c6f4205f67f676fad19abc) was verified on GitHub before 12 offline checks, curated replay and the first provider search.
2. The first page succeeded. Page two returned HTTP 503. A fresh attempt in a separate database failed on its first page with HTTP 503 as well. Its failed run appears separately in the discovery log. No hits were counted from it.
3. [Revision](https://github.com/CharithL/VIRTUAL_EMBRYO/commit/1e592986ef918bd663da9aad1b996ace3c8e4d70) was verified before 15 checks. The original query resumed at the failed second page and reached its two-page budget. Both successful pages used the same question register.
4. The final report uses the revised parser on both pages. The local replay imported the saved source, ID, title, DOI, URL, locator and abstract fields in page order. The replay is a single local import, so the report has one run. The discovery file preserves the original attempt history. Source digests refer to raw response bytes for successes and the recorded error envelope where no body was ingested.

## Reproduction and limitations

Run the [offline checks](../INTAKE.md) with a fresh database. The excerpt report is deterministic. A new live search can return different articles. The repository retains IDs, digests, offsets and short matched spans. It omits the full provider payloads, abstracts and local databases. Exact live replay requires the matching abstract text. Source records remain pending review.

No Phase 3 code, prediction files or withheld outcomes were consumed or edited. There was no model training, neuronal simulation, autonomous scheduling, external outreach or cost-bearing compute.
