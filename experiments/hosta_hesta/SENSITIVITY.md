# Section dependence

The primary check passed in E1S3 and missed the matched threshold in E2S3. We designed this extra diagnostic after seeing those results, before reading the other seven expression matrices. It cannot change the original decision. Apply the identical primary statistic per section to every CS12–13 primary file with annotated spinal cord, with no tuning. Include all panel genes present, require at least 20, and report missing names. E1 only contributes section 3, while E2 has sections 1 through 8. The other three E1 sections have no annotated spinal bins. Count positive sections and sections above their own 95th percentile in E2. Report variation by section and check PAX6 and OLIG2 separately. These are repeated views of one embryo.

With the environment and DATA directory from REPRODUCE.md, allow roughly another 4 GB.

```sh
python sensitivity.py "$DATA" --urls | while read -r name address; do
  curl -fsSL --retry 2 "$address" -o "$DATA/$name" || exit 1
done
python sensitivity.py "$DATA" --out "$DATA/results"
```
