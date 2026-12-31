# Command record, 30 December 2026 (Toronto time)

PRIVATE is a folder outside the checkout. Exact options are in [ANALYSIS_PLAN.md](../../../ANALYSIS_PLAN.md), section 8.

| Time | Where | Step | Outcome |
|---|---|---|---|
| 19:03 | user's computer | SHA-256 of the archive and its 43 members, field names of the eight early files | archive equals the publisher's record |
| 19:29 | cloud | push 92c1491, compare local and remote SHA | equal |
| 19:29–19:31 | cloud | test_synthetic, test_adapter, test_extra | 8, 10 and 13 passed, no failure |
| 19:31 | user's computer | test_adapter with Python 3.10.12, NumPy 2.2.6, h5py 3.16.0 | 10 passed |
| 19:31 | user's computer | adapter.py train | 8 embryos, no check failed |
| 19:33 | cloud, isolated | run.py predict, mode rna | 33 forecasts |
| 19:34 | cloud, isolated | extra_controls.py predict | 9 forecasts |
| 19:34 | cloud | push the lock e0db615, compare SHAs, cmp with the private files and with the file served by GitHub | equal |
| 19:35 | user's computer | adapter.py target, with the lock downloaded from GitHub | 9 embryos, no check failed |
| 19:35–19:44 | cloud, isolated | run.py score, decide.py | 297 registered scores |
| 19:44–19:49 | cloud | extra_controls.py score | 162 scores, 81 of them for the extra controls |
| 19:48–19:55 | cloud | historical_audit.py, audit.py, quality table, crosswalk | done |
| 19:51–20:28 | cloud | post_hoc.py | done |
| 19:55–20:13 | cloud | verify.py | 189 scores and 8 forecast types agree |
| 20:01–20:39 | cloud | null_calibration.py, 12, 12 and 6 repeats | done |
| 20:32 | cloud | results commit e0ee720, compare local and remote SHA | equal |
| 20:32 | cloud | make_figures.py (Python 3.13.18, matplotlib 3.11.2, NumPy 2.5.3, SciPy 1.18.1) | 3 figures |

Attempts that were stopped or repeated:

- null_calibration.py started at 19:31 with 40, 40 and 20 repeats. It was too slow, and I stopped it at 20:01 before it printed or wrote anything. It restarted at 20:01 with 12, 12 and 6 repeats and unchanged code.
- post_hoc.py was restarted after its first minute, before any result, because its average shape was not turned back into one common frame. The corrected function recovers a known shape exactly.
- audit.py first failed to import run.py because of a Python path setting in the calling tool. It ran unchanged with the setting removed.
- The preprint's supplement page needed the user's approval, which timed out. It was not opened.
