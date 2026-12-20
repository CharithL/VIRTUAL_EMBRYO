"""Reconcile public Figshare namespaces. Run once in a fresh local directory."""
import json
import csv
import re
import time
from collections import Counter
from get_sources import LOCAL, TARGET, request
from screen import classify, norm, process
from html.parser import HTMLParser

BASE='https://api.figshare.com/v2/'
KINDS=('articles','collections','projects')
OUT=LOCAL/'scope'
def get(kind,order,size):
    folder=f'scope-{kind}-{order}-{size}'
    seen=set()
    for page in range(1,1+10_000//size):
        body={'search_for':'Xenopus','page_size':size,'page':page}
        if kind!='projects':
            body.update(order='published_date',order_direction=order)
        data=json.loads(request(folder,f'{page:04d}.json',BASE+kind+'/search',body))
        if not isinstance(data,list): raise ValueError('expected results list')
        new={r['id'] for r in data}-seen
        if data and not new: raise ValueError('page did not advance')
        seen.update(new)
        yield folder,page,data
        if len(data)<size: return
        time.sleep(.5)
    raise ValueError('limit or incomplete page sequence')

def packet(kind,rec):
    ident=str(rec['id'])
    return dict(source='Figshare-'+kind,id=kind+':'+ident,doi=rec.get('doi'),
                url=rec.get('url_public_html') or rec.get('url') or BASE+kind+'/'+ident,
                title=norm(rec.get('title')),text=norm(rec.get('description')),
                locator='description',parent=rec.get('resource_doi'))

class Visible(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts=[]
        self.skip=False
    def handle_starttag(self,tag,attrs):
        if tag in ('script','style'): self.skip=True
    def handle_endtag(self,tag):
        if tag in ('script','style'): self.skip=False
    def handle_data(self,d):
        if not self.skip:self.parts.append(d)

def check_html():
    parser=Visible()
    parser.feed(request('scope-web','public.html',TARGET).decode(errors='replace'))
    visible=' '.join(' '.join(parser.parts).split())
    return re.findall(r'(?i)(?:[0-9,]+ (?:results?|items?)\b|(?:results?|items?)\s*[(:]?\s*[\d,]+)',visible)[:8]

def interest(rec):
    title=rec['title']
    if re.search('retinotect|tectal|tectum|retinal ganglion|branch length|branch dynam|dendrit|ipsi (egfp|tent)|optic axon',title,re.I):return 0
    tier=classify(title)[0]
    if tier in ('priority_visual','visual_context'):return 1
    if rec['id']=='articles:13339232' or re.search('neuropil|axon|synapt|neurite|tadpole.*brain',title,re.I): return 2
    if rec['parent'] in ('10.1371/journal.pbio.3002070','10.1371/journal.pone.0033153'):return 3
    return 9

def put_csv(name,rows,fields):
    with (OUT/name).open('w',newline='',encoding='utf8') as f:
        out=csv.DictWriter(f,fieldnames=fields)
        out.writeheader()
        out.writerows(rows)

def main():
    OUT.mkdir(parents=True,exist_ok=False)
    state={'web':None,'passes':{},'errors':{}}
    try:state['web']=check_html()
    except Exception as err:state['web']=str(err)[:130]
    print('Visible count candidates',state['web'],flush=True)
    records={}
    for kind in KINDS:
        for order,size in [('desc',500),('asc',200)]:
            label=f'{kind}-{order}-{size}'
            keys=[]
            try:
                for folder,p,rows in get(kind,order,size):
                    for row in rows:
                        x=packet(kind,row)
                        keys.append(x['id'])
                        records.setdefault(x['id'],x)
                state['passes'][label]=[len(keys),len(set(keys))]
                print(label,state['passes'][label],flush=True)
                if len(keys)==len(set(keys)):break
            except Exception as err:
                state['errors'][label]=str(err)[:130]
                print(label,str(err)[:130],flush=True)
    state['ids']=dict(Counter(k.split(':')[0] for k in records))
    print('Union by namespace',state['ids'],flush=True)
    if not records:raise RuntimeError('incomplete')
    meta=[]
    errors={}
    targets=sorted([r for r in records.values() if interest(r)<9],key=lambda x:(interest(x),x['id']))
    state['flagged_for_description']=len(targets)
    for r in targets[:145]:
        kind,ident=r['id'].split(':')
        if r['text'] or kind=='projects':continue
        try:
            time.sleep(.45)
            raw=json.loads(request('scope-detail',kind+'-'+ident+'.json',BASE+kind+'/'+ident,attempts=2,timeout=12))
            if str(raw['id'])!=ident:raise ValueError('ID mismatch')
            r['text']=norm(raw.get('description'))
            r['parent']=raw.get('resource_doi') or r['parent']
            meta.append(dict(id=r['id'],files=len(raw.get('files') or []),
                             bytes=sum(f.get('size') or 0 for f in (raw.get('files') or [])),
                             suffixes='|'.join(sorted(set(re.sub('[^a-z0-9]','',str(f.get('name') or '').lower().split('.')[-1])[:10] for f in (raw.get('files') or [])))),
                             related='|'.join(sorted({m['identifier'] for m in (raw.get('related_materials') or []) if str(m.get('identifier') or '').startswith('10.')}))))
        except Exception as err:errors[r['id']]=str(err)[:90]
        if len(errors)>=8:break
    state['details']=len(meta)
    state['detail_errors']=errors
    put_csv('inventory.csv',meta,['id','files','bytes','suffixes','related'])
    (OUT/'scope.json').write_text(json.dumps(state,indent=2)+'\n')
    folder=LOCAL/'scope-packets'
    folder.mkdir()
    rows=list(records.values())
    for i in range(0,len(rows),300):
        (folder/f'{1+i//300:04}.json').write_text(json.dumps({'records':rows[i:i+300]}))
    process([folder.name],LOCAL/'scope-screen')
    print('Metadata audit',state,flush=True)

if __name__=='__main__':main()
