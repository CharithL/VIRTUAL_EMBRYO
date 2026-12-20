"""DataCite recovery of Figshare-hosted metadata when the primary search is inaccessible."""
import argparse
from collections import defaultdict
from pathlib import Path
import re
import json
from urllib.parse import urlencode, urlparse
from get_sources import request, LOCAL
from screen import norm
BASE='https://api.datacite.org/dois'
SEARCH={
    'figshare':{'query':'Xenopus','client-id':'figshare.ars'},
    'hosts':{'query':'Xenopus AND url:*figshare.com*'},
    'prefix':{'query':'Xenopus','prefix':'10.6084'},
    'frontiers':{'query':'Xenopus','prefix':'10.3389'},
    'publisher':{'query':'Xenopus AND publisher:figshare'}
}

def acquire(key,size):
    folder=f'dc-{key}-{size}'
    params={**SEARCH[key],'page[size]':size,'page[cursor]':'1'}
    url=BASE+'?'+urlencode(params)
    seen=set()
    for page in range(1,151):
        if url in seen or not url.startswith(BASE+'?'): raise ValueError('unexpected cursor')
        seen.add(url)
        page_obj=json.loads(request(folder,f'{page:04d}.json',url,timeout=65))
        total=page_obj['meta']['total']
        count=len(page_obj['data'])
        print(key,'page',page,'n',count,'total',total,flush=True)
        url=page_obj['links'].get('next')
        if not url or not count or page*size>=total: return
    raise RuntimeError('page budget reached')

def parse(obj):
    a=obj['attributes']
    doi=obj['id'].lower()
    url=a.get('url') or ''
    host=(urlparse(url).hostname or '').lower()
    figs=bool(host=='figshare.com' or host.endswith('.figshare.com') or re.match(r'10\.6084/m9\.figshare\.',doi))
    if not figs: return None
    match=re.search(r'10\.6084/m9\.figshare\.(\d+)',doi)
    if not match: match=re.search(r'/(\d{5,})(?:/\d+)?/?$',urlparse(url).path)
    key='figshare:'+match[1] if match and '/collections/' not in url else 'doi:'+re.sub(r'\.v\d+$','',doi)
    parents=[d['relatedIdentifier'] for d in a.get('relatedIdentifiers',[]) if
             d.get('relationType') in ('IsSupplementTo','IsPartOf') and d.get('relatedIdentifierType')=='DOI']
    text=norm(' '.join(x.get('description') or '' for x in a.get('descriptions',[])))
    return dict(source='DataCite',id=key,doi=doi,title=norm(' '.join(x.get('title') or '' for x in a.get('titles',[]))),
                text=text,locator='description',url=url or 'https://doi.org/'+doi,parent='|'.join(sorted(set(parents))),
                subjects=[x.get('subject') for x in a.get('subjects',[])],updated=a.get('updated',''),
                version=a.get('version'),kind=a.get('types',{}).get('resourceTypeGeneral'),client=obj.get('relationships',{}).get('client',{}).get('data',{}).get('id'))

def consolidate(directories,out):
    dest=LOCAL/out
    dest.mkdir(parents=True,exist_ok=False)
    units=defaultdict(dict)
    counts={}
    for folder in directories:
        seen=set(); kept=0; total=None
        for path in sorted((LOCAL/folder).glob('[0-9]*.json')):
            raw=json.loads(path.read_bytes())
            total=raw['meta']['total']
            for obj in raw['data']:
                seen.add(obj['id'])
                rec=parse(obj)
                if rec:
                    units[rec['id']][rec['doi']]=rec
                    kept+=1
        counts[folder]=dict(total=total,received=len(seen),host_matches=kept)
    def priority(rec):
        v=re.search(r'\.v([0-9]+)$',rec['doi'])
        return (int(v.group(1)) if v else 0, rec['updated'] or '', len(rec['text']))
    rows=[]
    with (dest/'versions.tsv').open('w') as f:
        print("item_id\tselected_doi\tindexed_doi\tversion",file=f)
        for key,d in sorted(units.items()):
            r=max(d.values(),key=priority)
            rows.append(r)
            for other in d.values():
                print(key,r['doi'],other['doi'],other['version'],sep='\t',file=f)
    for i in range(0,len(rows),250):
        (dest/f'{i//250+1:04}.json').write_text(json.dumps({'records':rows[i:i+250]},ensure_ascii=False))
    result=dict(queries=counts,doi_versions=sum(len(r) for r in units.values()),items=len(rows))
    (dest/'sources.json').write_text(json.dumps(result,indent=2))
    print(result)
if __name__=='__main__':
    a=argparse.ArgumentParser()
    a.add_argument('key')
    a.add_argument('--size',type=int,default=400)
    a.add_argument('--combine',nargs='+')
    v=a.parse_args()
    if v.combine: consolidate(v.combine,v.key)
    else: acquire(v.key,v.size)
