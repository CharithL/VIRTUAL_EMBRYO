# CHARITH Phase 3 • R003D

[Protocol](PROTOCOL.md) · [Evidence and prior work](evidence.md) · [Functional pilot](../r003e_functional_prediction)

Run from this directory on CPython 3.12.16. Keep the sibling R003C lock or pass its directory as --archive. Only source.json and predictions.json are required. The code verifies both. Supply the 148 original numeric file IDs under work/files from the R003C cache or use --fetch when the source permits access. The file list is the union of daily frames in source.json. Never substitute generated trees.

After verifying the code commit on GitHub, set CODE to its full SHA. In a fresh code checkout use the following commands.

~~~sh
python -m pip install -r requirements.txt
python -m unittest -v
python d.py "$CODE" --fetch
~~~

Commit lock separately. Verify the commit, files and manifest SHA-256 against the remote. Only then set DIGEST to the remote SHA-256 of lock/manifest.json.

~~~sh
python evaluate.py "$DIGEST"
~~~

For offline replay from the result checkout, use --out replay_lock for d.py, compare with diff -r lock replay_lock and use --out replay_results for evaluate.py. Use --files PATH on both scripts to reuse a cache. Do not overwrite locks. Interpret split=date as primary. split=year is a separate sensitivity. The same axon appears once in each analysis. Group and date subsets overlap. Contrast deltas use candidate minus reference. Raw SWC files remain with the depositor.
