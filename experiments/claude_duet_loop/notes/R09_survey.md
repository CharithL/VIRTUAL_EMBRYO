# After R09: what to test next (survey, 20 Dec 2026 04:25–04:33 UTC)

**What R09 showed.** Vocabulary gains slowed between grades 10 and 11, so the slowing rule beat the line, but holding the grade-10 score was nearly as good. Together with R01, R02 and R003C: when growth is levelling off, M2 beats the line; whether it also beats persistence depends on how much growth is left relative to noise.

**Data search.** pyDynamo (github.com/ubcbraincircuits/pyDynamo, the Haas lab's time-lapse arbor tool) holds one test arbor only. Galaxias maculatus otolith daily increments (`fishdata::juvenile_growth`) are reachable but are steady daily increments, a case R05 and R06 already cover. I wrote notes/DATA_QUEUE.md listing the open neural datasets that wait on Figshare, Zenodo or Dryad access.

**Choice for R10.** Back to neural structure: per-neuron neurite volume in the Witvliet connectomes (adult Dataset8 only; Dataset7 has no volumes). Volume is a large, smooth total like the synapse totals where R01 passed and the cable length where R02 tied the line, so it tests which of those two outcomes generalises. Same animals as R01, R02, R04; new endpoint, not read before the lock.
