"""R005B v2. Check inputs, predict with disclosure, log the seal externally, score once."""
import argparse
from datetime import datetime,timezone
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
from evaluate import evaluate,report,diagnostics,agreement
import scipy

LOCK = ['runner.py','sources.py','forecast.py','evaluate.py','panel.R','sources.json',
        'PROTOCOL.md','DATA.md','requirements.txt','robustness.py','README.md','OPUS.md']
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
    return dict(experiment='CHARITH R005B v2',commit=rev,code=digest(HERE,LOCK),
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


def utc():
    return datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def timestamp(value):
    require(isinstance(value,str) and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',value),
            'Use UTC with seconds, formatted YYYY-MM-DDTHH:MM:SSZ')
    return datetime.strptime(value,'%Y-%m-%dT%H:%M:%SZ')


def build(folder,work,source,preflight,access,created=None):
    require(access in ('none','metadata-only'),'Declare prior external access before prediction')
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
    write(folder/'manifest.json',dict(**signature(),artifacts=digest(folder,ARTIFACTS),
          prior_external_access=access,generated_utc=created or utc()))
    return sha(folder/'manifest.json'),[agreement(six.pairs,*adults,'D7','D8',n)[0] for n in (1,2)]


def freeze(work,source,access):
    require(not any((work/p).exists() for p in ('SEAL.txt','frozen','results')),'Already used work folder')
    require((work/'preflight.json').exists(),'Run check first')
    audit = json.loads((work/'preflight.json').read_bytes())
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        stage = Path(tmp)/'frozen'
        stage.mkdir()
        seal,_ = build(stage,work,source,audit,access)
        stage.rename(work/'frozen')
    (work/'SEAL.txt').write_text(seal+'\n',encoding='ascii')
    info = json.loads((work/'frozen'/'manifest.json').read_bytes())
    print('Record this block in a timestamped external task log BEFORE opening either White table.')
    print('CHARITH R005B v2',info['commit'],info['generated_utc'],audit['expression'],access)
    print(seal)
    return seal


def validate(work,source,seal,logged):
    frozen = work/'frozen'
    require(re.fullmatch('[0-9a-f]{64}',seal or ''),'Supply the externally recorded SHA-256 seal')
    require(sha(frozen/'manifest.json')==seal==(work/'SEAL.txt').read_text().strip(),'Wrong seal')
    actual = json.loads((frozen/'manifest.json').read_bytes())
    access,created = actual['prior_external_access'],actual['generated_utc']
    require(timestamp(created)<=timestamp(logged)<=timestamp(utc()),
            'The external log time must fall between manifest generation and scoring. Check clock and log.')
    require(actual==dict(**signature(),artifacts=digest(frozen,ARTIFACTS),
                         prior_external_access=access,generated_utc=created),'Changed code, environment or outputs')
    audit = json.loads((frozen/'audit.json').read_bytes())
    with tempfile.TemporaryDirectory(dir=work) as tmp:
        replay,training = build(Path(tmp),work,source,audit,access,created)
        require(replay==seal,'Prediction replay mismatch')
    with (frozen/'predictions.csv').open(encoding='utf8',newline='') as f:
        return list(csv.DictReader(f)),audit['expression'],training,created,access


def score(work,source,seal,logged):
    require(not (work/'results').exists(),'A scored run already exists')
    rows,status,training,created,access = validate(work,source,seal,logged)
    print('Exact replay passed. Opening the two external files.',flush=True)
    read = reader(work,source,'score')
    roster = cells()
    opened = utc()
    animals = {n:white(n,roster,read) for n in WORMS}
    tables = evaluate(rows,animals)
    diagnostics(rows,animals,roster,tables)
    tables['agreement'] = training+tables['agreement']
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
        write(stage/'receipt.json',dict(seal=seal,replay=True,files=digest(stage,files),
              prior_external_access=access,generated_utc=created,operator_logged_utc=logged,
              external_read_started_utc=opened,completed_utc=utc()))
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
    p.add_argument('--prior-access',choices=['none','metadata-only'],help='Required for predict only')
    p.add_argument('--logged-utc',help='External seal log timestamp YYYY-MM-DDTHH:MM:SSZ, score only')
    a = p.parse_args()
    if ((a.phase=='score')!=(a.seal is not None) or (a.phase=='score')!=(a.logged_utc is not None)
            or (a.phase=='predict')!=(a.prior_access is not None) or (a.phase!='check' and a.expression)):
        p.error('Use --expression only for check. Predict requires --prior-access. Score requires --seal and --logged-utc.')
    a.work.mkdir(parents=True,exist_ok=True)
    if a.phase=='check':
        check(a.work,a.source,a.expression or 'auto')
    elif a.phase=='predict':
        freeze(a.work,a.source,a.prior_access)
    else:
        score(a.work,a.source,a.seal,a.logged_utc)


if __name__=='__main__':
    main()
