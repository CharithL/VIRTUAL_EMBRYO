"""R005B. Check the inputs, predict, record the seal externally, then score once."""
import argparse
import csv
import json
import platform
import re
import subprocess
import tempfile
import zipfile
from pathlib import Path
from sources import (HERE,OLD,PINS,WORMS,np,cells,reader,history,adult,white,expression,sha,require)
from forecast import panel,predict,FOLDS
from evaluate import evaluate,report
import scipy

LOCK = ['runner.py','sources.py','forecast.py','evaluate.py','panel.R','sources.json',
        'PROTOCOL.md','DATA.md','requirements.txt']
PREVIOUS = ['anatomy.py','models.py','metrics.py','cells.csv','inputs.json']
ARTIFACTS = ['predictions.csv','fits.json','audit.json']


def write(path,obj):
    path.write_text(json.dumps(obj,indent=2,sort_keys=True,allow_nan=False)+'\n',encoding='utf8')


def csvout(path,rows):
    with path.open('w',encoding='utf8',newline='') as f:
        if rows:
            w = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
            w.writeheader()
            w.writerows(rows)


def digest(path,names):
    return {n:sha(path/n) for n in names}


def signature():
    try:
        rev = subprocess.check_output(['git','rev-parse','HEAD'],cwd=HERE,text=True,
                stderr=subprocess.DEVNULL,timeout=10).strip()
    except (OSError,subprocess.SubprocessError):
        rev = 'unavailable'
    return dict(experiment='CHARITH R005B',commit=rev,code=digest(HERE,LOCK),
                inherited=digest(OLD,PREVIOUS),sources=PINS['pins'],python=platform.python_version(),
                numpy=np.__version__,scipy=scipy.__version__,platform=platform.system(),
                machine=platform.machine())


def prepare(read,mode):
    roster = cells()
    hist = history(roster,read)
    genes,status = expression(roster,read,mode)
    four = panel(hist[:4],roster,{})
    six = panel(hist,roster,genes)
    if status=='extracted':
        good = (six.mapped.sum()>=500 and six.audit['mapped_neurons']>=50 and
                min(np.bincount(six.folds[six.mapped],minlength=FOLDS))>=20)
        status = 'eligible' if good else 'insufficient_mapping'
    if mode=='required':
        require(status=='eligible','Expression panel unavailable')
    audit = dict(stage_counts=[dict(stage=h.stage,usable=len(h.traces)) for h in hist],
                 D4=four.audit,D6=six.audit,expression=status)
    return audit,(roster,hist,four,six)


def check(work,source,mode):
    require(not (work/'frozen').exists() and not (work/'results').exists(),'Already frozen')
    audit,_ = prepare(reader(work,source,'check'),mode)
    write(work/'preflight.json',audit)
    print(json.dumps(audit,indent=2))
    print('Preflight complete. No training or White files opened.')


def build(folder,work,source,preflight):
    read = reader(work,source,'predict')
    mode = 'required' if preflight['expression']=='eligible' else 'off'
    audit,(roster,hist,four,six) = prepare(read,mode)
    if mode=='off':
        # Preserve the stated reason for a skipped optional panel, without requesting it again.
        audit['expression'] = preflight['expression']
        for k in ['mapped_pairs','mapped_neurons']:
            audit['D6'][k] = preflight['D6'][k]
    require(preflight==audit,'Eligibility changed since check')
    adults = [adult(d,roster,read) for d in (7,8)]
    rows,params = predict(four,six,hist,adults,mode=='required')
    write(folder/'audit.json',audit)
    write(folder/'fits.json',params)
    csvout(folder/'predictions.csv',rows)
    write(folder/'manifest.json',dict(**signature(),artifacts=digest(folder,ARTIFACTS)))
    return sha(folder/'manifest.json')


def freeze(work,source):
    require(not any((work/p).exists() for p in ('SEAL.txt','frozen','results')),'Already used work folder')
    require((work/'preflight.json').exists(),'Run check first')
    audit = json.loads((work/'preflight.json').read_bytes())
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        stage = Path(tmp)/'frozen'
        stage.mkdir()
        seal = build(stage,work,source,audit)
        stage.rename(work/'frozen')
    (work/'SEAL.txt').write_text(seal+'\n',encoding='ascii')
    print('Record Git commit, UTC time, expression status and this seal externally before scoring.')
    print(seal)
    return seal


def validate(work,source,seal):
    frozen = work/'frozen'
    require(re.fullmatch('[0-9a-f]{64}',seal or ''),'Supply the externally recorded SHA-256 seal')
    require(sha(frozen/'manifest.json')==seal==(work/'SEAL.txt').read_text().strip(),'Wrong seal')
    actual = json.loads((frozen/'manifest.json').read_bytes())
    require(actual==dict(**signature(),artifacts=digest(frozen,ARTIFACTS)),'Changed code, environment or outputs')
    audit = json.loads((frozen/'audit.json').read_bytes())
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        require(build(Path(tmp),work,source,audit)==seal,'Prediction replay mismatch')
    with (frozen/'predictions.csv').open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f)),audit['expression']


def score(work,source,seal):
    require(not (work/'results').exists(),'A scored run already exists')
    rows,status = validate(work,source,seal)
    print('Exact replay passed. Opening the two external files.',flush=True)
    read = reader(work,source,'score')
    roster = cells()
    tables = evaluate(rows,{n:white(n,roster,read) for n in WORMS})
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        stage = Path(tmp)/'results'
        stage.mkdir()
        for name,data in tables.items():
            csvout(stage/(name+'.csv'),data)
        for name in ['manifest.json','audit.json']:
            (stage/name).write_bytes((work/'frozen'/name).read_bytes())
        summary = report(tables,seal,status)
        (stage/'REPORT.md').write_text(summary,encoding='utf8')
        files = sorted(p.name for p in stage.iterdir())
        write(stage/'receipt.json',dict(seal=seal,replay=True,files=digest(stage,files)))
        with zipfile.ZipFile(stage/'share.zip','w',zipfile.ZIP_DEFLATED) as z:
            for name in files+['receipt.json']:
                z.write(stage/name,name)
        stage.rename(work/'results')
    z = work/'results'/'share.zip'
    print(summary)
    print('Return only',z,'SHA-256',sha(z))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('phase',choices=['check','predict','score'])
    p.add_argument('--source',type=Path,help='Offline root containing data/ and optionally L1_herm/')
    p.add_argument('--work',type=Path,default=Path('work'))
    p.add_argument('--expression',choices=['auto','required','off'],help='Only for check, default auto')
    p.add_argument('--seal',help='Required for score only')
    a = p.parse_args()
    if (a.phase=='score')!=(a.seal is not None) or (a.phase!='check' and a.expression):
        p.error('Supply --seal only and always for score. Use --expression only for check.')
    a.work.mkdir(parents=True,exist_ok=True)
    if a.phase=='check':
        check(a.work,a.source,a.expression or 'auto')
    elif a.phase=='predict':
        freeze(a.work,a.source)
    else:
        score(a.work,a.source,a.seal)


if __name__=='__main__':
    main()
