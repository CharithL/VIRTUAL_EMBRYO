# Screening and access report

29 December 2026 · Toronto · Frozen at user request

The original review supplied 516 PubMed records without abstracts and 485 borderline records. Both queues were included in full in Access.csv. Alternative retrieval was interrupted. Neither a missing body nor a missing abstract is a negative result.

| Original queue | In queue | Body text processed | No body screen at cutoff |
|---|---:|---:|---:|
| No abstract | 516 | 38 | 478 |
| Borderline | 485 | 134 | 351 |
| Combined | 1,001 | 172 | 829 |

The frozen body screen also covered 10 earlier evidence records and 62 additional records from other screening categories. Across 244 texts, 235 were article bodies from XML and nine were publisher HTML candidates. Completeness of publisher HTML is less certain. These figures count machine screening, not individual expert reads or independent studies. The report draws on selected methods, results, corrections, figure captions and one source spreadsheet inspected before the stop. No full-text saturation streak can be certified for any relationship.

## Files

- Access.csv contains all target records, earlier evidence and supplemental texts. The batch column groups the alternative access queue in sets of 12. Initial PMC work used sets of ten. Pending means the access result was unresolved at the frozen screen. Some additional attempts were logged before cancellation. Cutoff.csv records the last available retrieval status separately. Access checks, no response and unverified HTML do not establish that a paper is paywalled.
- Bodies.csv records article-body text length, checksum, source and automated counts. A–D count paragraphs containing a regional cue, an early developmental cue and a relationship term. The specific-term field lists paragraph positions. These are screening aids. No co-occurrence does not imply a biological absence. Article body text excludes separate supplements. No raw articles are redistributed.
- Evidence.csv gives selected claim-level findings and limits. Only these selected extractions are represented as findings. The source for the Fig. 1P/Q values is the Figure 1 worksheet of https://pmc-oa-opendata.s3.amazonaws.com/PMC6634974.1/elife-45274-data1.xlsx, rows 139 and 164. Values are reported rounded from stored means.
- The updates and olfactory tables are PubMed ELink results in small parent groups. Each parent retains every returned non-self rank. Suffixes refs and citedin indicate references and citations. Neighbors.csv deduplicates the 1,384 linked PMIDs across these tables. Of those, 377 were outside the earlier screen. The flag is a broad title/abstract filter, not proof of inclusion or a full-text review. Do not add these numbers to the body count.
- All PubMed identifiers resolve at https://pubmed.ncbi.nlm.nih.gov/ followed by the PMID. This package is a checkpoint, with no automatic continuation.
