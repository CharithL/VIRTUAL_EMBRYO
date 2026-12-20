# CHARITH R003C | Xenopus axon forecasts

See [frozen design](PROTOCOL.md) and [pinned Figshare collections](catalog.json). Main endpoint is total traced 3D axonal length at day four. Fast series are a separate descriptive tip-count challenge. These are derived measurements, not simulations of complete neurons.

## Run order

After pushing this directory and verifying every file against GitHub, run inside it on CPython 3.12.16, with curl on PATH. Use a new work directory. The source script caches verified Figshare downloads. Pre-existing article JSONs from the Figshare v2 endpoint are acceptable only if their canonical file lists match the v1 pins.

```sh
python -m pip install -r requirements.txt
CODE=$(git rev-parse HEAD)
python -m unittest -v
mkdir -p work lock
python source.py work
python geometry.py work
cp work/source.json work/early.json lock/
python forecast.py lock/early.json lock/predictions.json "$CODE"
(cd lock && sha256sum source.json early.json predictions.json > SHA256SUMS)
```

Push the lock folder separately. Verify the branch, commit and every file byte, including SHA256SUMS. For a fresh replay obtain lock from that verified commit. Use the actual prediction commit ID and verified SHA-256 in the next command. The offline scorer checks bytes and the embedded source revision, while retrieving and authenticating the Git commit is an external step. Run only after this gate.

```sh
(cd lock && sha256sum -c SHA256SUMS)
HASH=$(sha256sum lock/predictions.json | cut -d' ' -f1)
python score.py work lock results "$LOCK_COMMIT" "$HASH" "$CODE"
python plots.py lock results
```

To reproduce without overwriting committed results, write new forecasts to work/predictions.json, compare the three files to lock with cmp, and substitute work/replay for results in both final commands. Raw data are not included. Curl must reach api.figshare.com and ndownloader.figshare.com. Group assignments are used only for reporting and identity checks. No fitted parameter is shared between arbors.
