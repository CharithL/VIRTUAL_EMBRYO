"""Public Figshare and Europe PMC acquisition. Local source cache, no model API."""
from pathlib import Path
import argparse
import hashlib
import json
import time
import sys
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from datetime import datetime, timezone

LOCAL = Path(__file__).resolve().parent/'local'
TARGET = 'https://figshare.com/search?q=Xenopus%20'
EPMC = 'https://www.ebi.ac.uk/europepmc/webservices/rest/search'
FIG = 'https://api.figshare.com/v2/articles/search'
QUERIES = {
    'visual': 'TITLE_ABS:Xenopus AND (TITLE_ABS:retinotectal OR TITLE_ABS:"optic tectum" OR TITLE_ABS:"tectal neuron" OR TITLE_ABS:"retinal ganglion")',
    'development': 'TITLE_ABS:Xenopus AND (TITLE_ABS:dendrit* OR TITLE_ABS:"axon arbor" OR TITLE_ABS:"axon branching" OR TITLE_ABS:"synaptic maturation")'
}

def request(folder, name, url, data=None, attempts=3, timeout=48):
    path=LOCAL/folder/name
    if path.exists():
        return path.read_bytes()
    path.parent.mkdir(parents=True,exist_ok=True)
    for attempt in range(attempts):
        run=dict(at=datetime.now(timezone.utc).isoformat(),url=url,request=data,name=name)
        try:
            headers={'User-Agent':'CHARITH-HIMARI/0.2 research metadata','Accept':'application/json' if name.endswith('.json') else 'text/html'}
            body=None
            if data is not None:
                headers['Content-Type']='application/json'
                body=json.dumps(data).encode()
            with urlopen(Request(url,data=body,headers=headers),timeout=timeout) as r:
                raw=r.read(48_000_001)
                run.update(status=r.status,received=len(raw),location=r.url,
                           sha256=hashlib.sha256(raw).hexdigest())
                if len(raw)>48_000_000:
                    raise ValueError("response too large")
                if name.endswith('.json'):
                    json.loads(raw)
                path.with_suffix('.part').write_bytes(raw)
                path.with_suffix('.part').replace(path)
                print(folder,name,len(raw),flush=True)
                return raw
        except Exception as exc:
            run.update(error=str(exc)[:220],status=getattr(exc,'code',None))
            print(folder,name,run['error'],flush=True)
            if attempt+1==attempts or run['status'] in (400,401,403,404,405,422):
                raise
            time.sleep(2**(attempt+1))
        finally:
            with (path.parent/'log.jsonl').open('a') as log:
                print(json.dumps(run,sort_keys=True),file=log)

def articles(size=100):
    seen=set()
    folder='figshare-'+str(size)
    for i in range(1,1+9000//size):
        data={'search_for':'Xenopus','page_size':size,'page':i,'order':'published_date','order_direction':'asc'}
        results=json.loads(request(folder,f'{i:04}.json',FIG,data))
        if not isinstance(results,list): raise ValueError("expected list of Figshare items")
        ids={x['id'] for x in results}
        if results and ids<=seen: raise ValueError("page did not advance")
        seen.update(ids)
        print('distinct',len(seen),flush=True)
        if len(results)<size: return
        time.sleep(0.4)
    raise ValueError("review pagination limit")

def papers(key,size=150):
    cursor='*'
    n=0
    for i in range(1,101):
        params=dict(query=QUERIES[key],format='json',resultType='core',pageSize=size,cursorMark=cursor)
        data=json.loads(request(f'epmc-{key}-{size}',f'{i:04}.json',EPMC+'?'+urlencode(params)))
        n+=len(data['resultList']['result'])
        print('received',n,'total',data['hitCount'],flush=True)
        nxt=data.get('nextCursorMark')
        if n>=data['hitCount']: return
        if not nxt or nxt==cursor: raise ValueError('early stop')
        cursor=nxt
        time.sleep(0.4)
    raise ValueError('page budget exhausted')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('source',choices=['site','figshare',*QUERIES])
    p.add_argument('--size',type=int)
    a=p.parse_args()
    if a.source=='site':
        request('site','search.html',TARGET)
    elif a.source=='figshare':
        articles(a.size or 100)
    else:
        papers(a.source,a.size or 150)
