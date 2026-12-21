# R004G | Pre-scoring checksum

Only one SHA-256 checksum is public. It covers the complete private manifest. No movie IDs, predictions, scores, weights or run files are included.

```text
1f689cc4720f411a0eababe64ad609b64072600db49359d92cd19a765065deb1
```

This replaces the remote LOCK.json delivery step at the end of the README. The run settings, code, parameters and forecast bytes were fixed before publishing the checksum. No change to model selection, scoring or split is involved. Keep the private manifest in the score archive. Verify this file from GitHub before using the following commands in the experiment directory, with the same environment as in the README.

```bash
set -e
python - "$work/r004g" <<'PY'
from pathlib import Path
import re, sys
from study_g import commitment, digest, require, validate, write
work = Path(sys.argv[1])
values = re.findall(r'^[0-9a-f]{64}$', Path('COMMITMENT.md').read_text(), re.M)
require(len(values) == 1 and digest(work/'LOCK.json') == values[0], 'Wrong manifest')
verified = work/'checked'/'LOCK.json'
verified.parent.mkdir(exist_ok=False)
write(verified, commitment(work))
require(digest(verified) == values[0], 'Regenerated manifest differs from the public checksum')
validate(work, verified)
print('Both private manifests match the single public checksum.')
PY
python study_g.py replay "$work/input" "$work/r004g" --remote "$work/r004g/checked/LOCK.json"
python study_g.py score "$work/input" "$work/r004g" --remote "$work/r004g/checked/LOCK.json"
```

The two final commands may run concurrently. The verified local manifest supplies the existing command-line interface with the content authenticated by the public checksum. A reproduction must use a fresh private work directory.
