# Reproducing the final verification

Run the steps in README.md with one change to the last command only. Use the following post-lock checker for the independent square-assignment verification and the exact comparison with R004D.

```bash
python recheck_e.py "$work/input" "$work/r004e" "$work/r004d" --remote LOCK.json
```

The original checker can reject identical reference scores if a missing crossing in a different arm changes the inferred type of the CSV column. Read predicted_step as a nullable integer in both tables, retaining missing values and requiring exact equality of every compared value. Read the other numerical values with round-trip precision. No training, forecast, scoring or metric changes. The original files and the pre-scoring lock remain unchanged.
