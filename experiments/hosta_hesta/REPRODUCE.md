# Reproducing the public-data check

Use Python 3.12. Download all four public files in sources.tsv to a folder outside this repository, using the filenames in the second column. The combined download is approximately 1.06 GB. No controlled-access material is needed. From this directory on Linux or macOS run the commands below.

```sh
python3 -m venv /tmp/charith-overlap-env
. /tmp/charith-overlap-env/bin/activate
python -m pip install -r requirements.txt
DATA=$(mktemp -d)
tail -n +2 sources.tsv | while read -r key name address; do
  curl --retry 2 -fLsS "$address" -o "$DATA/$name" || exit 1
done
python -m unittest -v test_score
python score.py "$DATA" --out "$DATA/results"
```

The code verifies four SHA-256 hashes, reads AnnData HDF5 files directly, and uses the HESTA counts layer for both primary specimens. Nonzero calls require a strictly positive entry. The 3D file uses its dense X values. A gene with no detection is distinct from an absent gene column. The image rectangles are recorded in original JPEG coordinates. Fractions in the output with suffix pct are on a 0–100 scale, and pp means percentage points. The 112 rectangles are views of selected fields, not replicate embryos.
