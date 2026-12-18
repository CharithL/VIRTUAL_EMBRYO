"""Read pinned public measurements. No external code is executed."""
import csv
import hashlib
import re
from pathlib import Path
from urllib.request import urlopen
import numpy as np
from scipy.io import loadmat

ROOT = Path(__file__).resolve().parent
SAN = 'Cibiv/SANjar/86cb9f37bf527bd0657286066738d69ff7348d48/data-raw/'
MEA = 'utokyoIkeuchilab/loop-connectoid-activity-MEA-analysis/993820c1d1ac821dd70edea00171ff5bed5aa0a8/example_data/'
INPUTS = {
    'growth_count.tsv': (SAN+'h9_organoidsizes_facs.tsv', 'e1ee3f0e41df86c080562623c1a2b39ea22c1bff87390fae0bdccdf254227f83'),
    'growth_area.tsv': (SAN+'h9_organoidsizes_area.tsv', '298856347300d2d82be074d38bcace0e87feee5a5b8d4646f499d63d50dbdb90'),
    'spikes.mat': (MEA+'example_spike_data.mat', '91da4f139e1d5418302944095ee16b4ed9c4c6a8324a0f70268e7b6dd1ff8195')
}


def verified(fetch=False):
    folder = ROOT / 'inputs'
    paths = {}
    for name, (url, sha) in INPUTS.items():
        p = folder / name
        if not p.exists() and fetch:
            with urlopen('https://raw.githubusercontent.com/'+url, timeout=120) as f:
                data = f.read()
        else:
            data = p.read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise ValueError('File hash mismatch for '+name)
        if not p.exists():
            p.parent.mkdir(exist_ok=True)
            p.write_bytes(data)
        paths[name] = p
    return paths


def growth(paths):
    counts, batches = {}, {}
    with paths['growth_count.tsv'].open() as f:
        for r in csv.DictReader(f, delimiter='\t'):
            day = int(r['day'])
            if day < 25:
                counts.setdefault(day, []).append(int(r['count']))
    with paths['growth_area.tsv'].open(encoding='latin1') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            day = int(r['Day'][3:])
            batch = re.sub(r'\s+', '', r['Batch'])
            batches.setdefault(day, {}).setdefault(batch, []).append(float(r['radius']))
    # Reduce within each batch before combining batches, so large batches do not dominate.
    summary = {}
    for day, groups in batches.items():
        m = [np.median(g) for g in groups.values()]
        summary[day] = dict(day=day, batches=len(m), observations=sum(map(len,groups.values())),
                            observed_um=float(np.median(m)), q25_um=float(np.percentile(m,25)),
                            q75_um=float(np.percentile(m,75)))
    return {d:float(np.median(v)) for d,v in counts.items()}, summary


def recording(paths):
    # Spike times in seconds are in column one. Column two contains channel IDs.
    a = loadmat(paths['spikes.mat'])['All_spikes']
    if a.shape != (64, 2):
        raise ValueError('Unexpected electrode layout')
    if any(not np.all(a[i,1] == i+1) for i in range(64)):
        raise ValueError('Unexpected channel codes')
    if max(np.max(v) for v in a[:,0] if v.size) < 600:
        raise ValueError('Less than 10 minutes available')
    # First 600 s only. Four 4x4 quadrants of an 8x8 array, as in the source analysis.
    quadrants = np.arange(64).reshape(8,8).reshape(2,4,2,4).transpose(0,2,1,3).reshape(4,16)
    for corner, indices in zip(('TL','TR','BL','BR'),quadrants):
        b = np.stack([np.histogram(a[i,0].ravel(), bins=12000, range=(0,600))[0]
                      for i in indices], axis=1)
        for w, window in enumerate(b.reshape(60,200,16)):
            yield corner, w, window
