# PubMed expansion and abstract screening

**GPT handoff · 28 December 2026**

To recover the 188 parents, use [round-3-parents.csv](round-3-parents.csv), or filter [the original register](CHARITH-PubMed-Expansion.csv) to `Earliest round = 3` and take distinct PMIDs. All 188 were already expanded in round 4. When continuing the search, deduplicate against the [round 8 register](CHARITH-Round8.csv), which includes the earlier discoveries.

| Discovery round | New PMIDs | Cumulative | Parents expanded for that round | New automated candidates in rounds 4–8 |
|---|---:|---:|---:|---:|
| 1 | 298 | 298 | — | — |
| 2 | 220 | 518 | — | — |
| 3 | 188 | 706 | — | — |
| 4 | 3,960 | 4,666 | 188 | 34 |
| 5 | 699 | 5,365 | 34 | 78 |
| 6 | 1,012 | 6,377 | 78 | 13 |
| 7 | 197 | 6,574 | 13 | 3 |
| 8 | 60 | 6,634 | 3 | 0 |

The [round archive](CHARITH-Round-History.zip) preserves cumulative snapshots 4–8, 316 parent lists under `rec/` and the historical search rule in `Method.txt`. One discovery may have multiple topic tags and parent routes. Rank in a returned list is a search lead. It does not establish an experimental relationship.

## Two assessments of the same literature

1. The automated expansion used keywords and numerical patterns to select records for more expansion. The last round found 60 new PMIDs and no new matches under the rule. This establishes exhaustion of that queue only.
2. An earlier researcher supplied a [separate screen](../previous/architecture/CHARITH-6571-screen.csv) and [grading criteria](../previous/architecture/CHARITH-6571-screen-criteria.md). The screen covers 6,571 distinct PMIDs. Of these, 6,569 have a usable decision, comprising 686 yes, 1,000 maybe and 4,883 no. Two failed the quote check, [29567716](https://pubmed.ncbi.nlm.nih.gov/29567716/) and [21386859](https://pubmed.ncbi.nlm.nih.gov/21386859/). Another 63 are absent from that screen. Recheck current abstract availability before excluding them.
3. The [crosswalk](screen-crosswalk.csv) joins by PMID. Filter the status column for entries other than `read` to see all 65 without a usable judgment. Preserve the historical grade for auditing. Exclude retracted [10399920](https://pubmed.ncbi.nlm.nih.gov/10399920/) and [11239147](https://pubmed.ncbi.nlm.nih.gov/11239147/) from supporting evidence. These flags are a partial check.

Seven abstract records were tagged d. Two concern a developmental study in one of the six numbered interfaces. For [15581697](https://pubmed.ncbi.nlm.nih.gov/15581697/) and [15339341](https://pubmed.ncbi.nlm.nih.gov/15339341/), the earlier review could not establish that an original forecast preceded an independent test. Keep those entries provisional. Screening labels are distinct from conclusions after full-text assessment.

## Continue from here

Search each biological interface independently, starting with [the measurement table](../interfaces/CHARITH-Relationships.csv). Add direct queries and references and citations of relevant primary studies. Maintain a record of failed retrievals, retractions, additional routes, and parent IDs already expanded. Save a new cumulative file after each round. Recheck high-value nonmatches and report the remaining queues. Do not infer scientific saturation from the historical filters.
