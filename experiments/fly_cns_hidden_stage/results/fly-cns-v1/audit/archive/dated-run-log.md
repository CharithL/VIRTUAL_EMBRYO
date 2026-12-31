# Dated log of the earlier analysis, 30 December 2026 (Toronto time)

Written automatically while the cells ran. Cells 1 to 21, unchanged.

```text
15:53  cell 1 · Python · 10 s — Write the embryo comparison and check it on a simple known shape
       wrote results/cns_same_age_check.py
16:23  cell 2 · Python · 0.6 s — Quality check of the 30 embryos before any shape comparison
       (the kernel had been replaced before this cell: earlier variables were gone)
16:24  cell 3 · Python · 0.4 s — Check the length unit and the two age labels
16:25  cell 4 · Python · 2.1 s — Build made-up embryos with a known answer and time the comparison
       wrote results/synthetic_embryos.py
16:26  cell 5 · Python · failed after 0.0 s — Test the GO/STOP rule on made-up embryos with a known answer
       PicklingError: Can't pickle <function posecheck at 0x7f7dd437e480>: attribute lookup posecheck on __main__ failed
16:26  cell 6 · Python · 15 min — Test the GO/STOP rule on made-up embryos with a known answer
16:28  cell 7 · Python · 0.0 s — Write the script for the real embryos while the method test runs
       wrote real_run.py (work folder), validate_method.py (work folder)
16:43  cell 8 · Python · 15 min — Test the improved rule, then compute real distances unseen
16:47  cell 9 · Python · 0.6 s — Read the test result of the improved rule
       wrote results/cns_same_age_check.py, validate_method.py (work folder)
16:59  cell 10 · Python · 6.7 s — Open the real results and apply the tested rule
17:00  cell 11 · Python · 4.4 s — Check the answer with other measures and the second age clock
17:01  cell 12 · Python · 14 s — Test whether cutting, quality or single embryos drive the answer
17:01  cell 13 · Python · 0.4 s — Find head and belly direction of each embryo from its organs
17:02  cell 14 · Python · 0.6 s — Quick look at the CNS of all 21 embryos from the side
17:02  cell 15 · Python · 2 min 20 s — Strict head-to-head comparison and nerve cord length
       wrote strict_run.py (work folder)
17:05  cell 16 · Python · 1 min 17 s — Work out which hidden-stage test the atlas can support
17:07  cell 17 · Python · 0.7 s — Compute the values that the main figure will show
17:08  cell 18 · Python · 0.4 s — Draw the main result figure
       wrote results/same_age_vs_age_gap.png
17:08  cell 19 · Python · 0.6 s — Fix the overlapping labels in the main figure
       wrote results/same_age_vs_age_gap.png
17:09  cell 20 · Python · 1.2 s — Draw the CNS of all 21 embryos in age order
       wrote results/cns_of_21_embryos.png
17:09  cell 21 · Python · 1.2 s — Redraw the CNS picture so that no cell is cut off
       wrote results/cns_of_21_embryos.png
```
