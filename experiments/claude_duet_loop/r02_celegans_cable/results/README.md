# R02 | Partial: the slowing rule beat persistence for adult cable length but not the line

Round 2 (1 earlier round). For 204 C. elegans cells, M2 fitted to 16, 23 and 27 h skeletons had the lowest MAE for adult (Dataset8, 50 h) traced cable length, but its edge over the line was not resolved, so the pre-declared pass rule was **not met**. Lengths are in the repository's skeleton units (nanometres); mean adult length 46,272.

| Rule | MAE | M2 minus rule | Paired 95% interval |
|---|---:|---:|---:|
| M0 hold 27 h | 17,481 | −8,442 | [−9,584, −7,222] |
| M1 line | 9,736 | −697 | [−1,853, +433] |
| M2 slowing | 9,039 | — | — |

Mean signed errors: M0 −17,418, M1 +3,026, M2 −4,694. As in R01, the line overshot and M2 undershot.

## Sensitivity and secondary (descriptive; cannot rescue the primary)

| Variant | M2−M0 | M2−M1 | Meets rule |
|---|---:|---:|---|
| Length, L/R pairs together | [−9,834, −6,986] | [−2,109, +653] | no |
| Length, target Dataset7 | [−9,769, −7,396] | [−2,676, −487] | yes |
| Length, mean of Dataset7 and 8 | [−9,899, −7,617] | [−2,181, −18] | yes (no when pairs resampled together) |
| Terminal ends, Dataset8 | [−0.02, +0.69] | [−0.85, −0.34] | no |
| Terminal ends, Dataset7 | [+0.78, +1.50] | [−1.12, −0.62] | no, persistence better |

Terminal counts repeat R003C: persistence was best or tied, M2 beat the line. The length result depends on which adult is the target, which shows how much one animal's variation matters with one animal per age.

## Limits

Same eight animals as R01, so this is a second endpoint, not a replication. Cross-sectional ages, retrospective, nerve-ring growth trend public. Shell access limited to GitHub-hosted data.

## Evidence

[Protocol](../PROTOCOL.md); lock pushed at commit 8873ef1f817fb21758b5c8fdaa17c6abbca9d67c and read back from GitHub before adult skeletons were opened; [scores](scores.json), [observations](observations.csv), [run log](tests.log).
