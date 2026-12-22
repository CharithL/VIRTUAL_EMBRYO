"""CHARITH R005A. Run check, then predict, record the seal, then score once."""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS',
            'VECLIB_MAXIMUM_THREADS','NUMEXPR_NUM_THREADS'):
    os.environ[key] = '1'

import argparse
import csv
import json
import platform
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
import numpy as np
import scipy
from anatomy import EARLY,LATE,HERE,PIN,cells,reader,snapshot,endpoint,sha,require
from models import PANELS,FOLDS,forecast,batch,labels
from metrics import evaluate,report

LOCKED = ('runner.py','anatomy.py','models.py','metrics.py','cells.csv','inputs.json',
          'PROTOCOL.md','requirements.txt')
OUTPUTS = ('predictions.csv','fits.json','audit.json')


def write_json(path,obj):
    path.write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf8')


def write_csv(path,rows):
    with path.open('w',newline='',encoding='utf8') as f:
        if rows:
            w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
            w.writeheader()
            w.writerows(rows)


def revision():
    try:
        return subprocess.check_output(['git','rev-parse','HEAD'],cwd=HERE,
                stderr=subprocess.DEVNULL,text=True,timeout=10).strip()
    except (OSError,subprocess.SubprocessError):
        return 'unavailable'


def fingerprints(folder,names):
    return {n:sha(folder/n) for n in names}


def signature():
    return dict(experiment='CHARITH R005A',git=revision(),protocol_files=fingerprints(HERE,LOCKED),
                data_revision=PIN['revision'],python=platform.python_version(),numpy=np.__version__,
                scipy=scipy.__version__,system=platform.system(),machine=platform.machine())


def early(work,source):
    roster = cells()
    read = reader(work,source,EARLY)
    return roster,[snapshot(stage,roster,read) for stage in EARLY]


def check(work,source):
    roster,history = early(work,source)
    log = dict(source=PIN['revision'],stages=[x.audit for x in history],prefixes=[])
    for panel in PANELS:
        for d in (2,3,4):
            b = batch(history[:d],roster,panel)
            info = b.audit
            if d<4:
                after = history[d]
                y,ok = labels(b,set(after.shapes),after.counts)
                info.update(outcome_stage=after.stage,known=int(ok.sum()),positive=int((y[ok]>0).sum()))
                for f in range(FOLDS):
                    a = y[ok & (b.folds!=f)]
                    require((a>0).any() and (a==0).any(),'One-class training prefix')
            else:
                info['fold_sizes'] = np.bincount(b.folds,minlength=FOLDS).tolist()
                require(min(info['fold_sizes'])>0,'Empty test fold')
            log['prefixes'].append(info)
    write_json(work/'preflight.json',log)
    print(json.dumps(log,indent=2))
    print('Early inputs verified. No models fitted or later outcomes read.')


def build(folder,work,source):
    roster,history = early(work,source)
    rows,params,details = [],{},[]
    for panel in PANELS:
        block,params[panel],audit = forecast(history,roster,panel)
        rows.extend(block)
        details.extend(audit)
    write_csv(folder/'predictions.csv',rows)
    write_json(folder/'fits.json',params)
    write_json(folder/'audit.json',dict(stages=[x.audit for x in history],prefixes=details))
    write_json(folder/'manifest.json',dict(**signature(),artifacts=fingerprints(folder,OUTPUTS)))
    return sha(folder/'manifest.json')


def predict(work,source):
    frozen = work/'frozen'
    require(not any((work/x).exists() for x in ('SEAL.txt','frozen','results')),
            'Work directory already used. Preserve the original run.')
    with tempfile.TemporaryDirectory(dir=work) as temp:
        stage = Path(temp)/'frozen'
        stage.mkdir()
        seal = build(stage,work,source)
        stage.rename(frozen)
    (work/'SEAL.txt').write_text(seal+'\n',encoding='ascii')
    print('Record this SHA-256 seal and the Git revision externally before scoring.')
    print(seal)
    return seal


def validate(work,source,seal):
    frozen = work/'frozen'
    require(re.fullmatch('[0-9a-f]{64}',seal or ''),'Supply the recorded 64-character seal')
    require(seal==sha(frozen/'manifest.json')==(work/'SEAL.txt').read_text().strip(),
            'Seal mismatch. Stop and preserve the run.')
    original = json.loads((frozen/'manifest.json').read_bytes())
    require(original==dict(**signature(),artifacts=fingerprints(frozen,OUTPUTS)),
            'Frozen predictions, implementation or runtime changed.')
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        require(build(Path(tmp),work,source)==seal,'Early-only replay differs from recorded predictions.')
    with (frozen/'predictions.csv').open(newline='',encoding='utf8') as f:
        return list(csv.DictReader(f))


def score(work,source,seal):
    destination = work/'results'
    require(not destination.exists(),'Results already exist. Preserve the original run.')
    rows = validate(work,source,seal)
    print('Seal and exact early replay verified. Opening later inputs.',flush=True)
    read = reader(work,source,LATE)
    roster = cells()
    outcomes = [endpoint(d,roster,read) for d in LATE]
    tables = evaluate(rows,outcomes)
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        stage = Path(tmp)/'results'
        stage.mkdir()
        for t,data in tables.items():
            write_csv(stage/(t+'.csv'),data)
        summary = report(tables,seal)
        (stage/'REPORT.md').write_text(summary,encoding='utf8')
        for n in ('manifest.json','audit.json'):
            (stage/n).write_bytes((work/'frozen'/n).read_bytes())
        files = sorted(p.name for p in stage.iterdir())
        write_json(stage/'receipt.json',dict(seal=seal,early_replay=True,
                   endpoints=[o.audit for o in outcomes],files=fingerprints(stage,files)))
        with zipfile.ZipFile(stage/'share.zip','w',zipfile.ZIP_DEFLATED) as z:
            for n in files+['receipt.json']:
                z.write(stage/n,n)
        stage.rename(destination)
    print(summary)
    print('Return only',destination/'share.zip')
    print('ZIP SHA-256',sha(destination/'share.zip'))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase',choices=['check','predict','score'])
    parser.add_argument('--source',type=Path,help='Optional root of a byte-identical nature2021 checkout')
    parser.add_argument('--work',type=Path,default=Path('work'),help='Private run directory')
    parser.add_argument('--seal',help='Prediction seal, required only for score')
    a = parser.parse_args()
    if (a.phase=='score') != (a.seal is not None):
        parser.error('Use --seal only with score and always supply it for score')
    a.work.mkdir(exist_ok=True,parents=True)
    if a.phase=='score':
        score(a.work,a.source,a.seal)
    elif a.phase=='predict':
        predict(a.work,a.source)
    else:
        check(a.work,a.source)


if __name__=='__main__':
    main()
