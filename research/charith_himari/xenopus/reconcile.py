"""Create an item ledger with reversible provider links, without assuming cohort identity."""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from screen import LOCAL

def read(path):
    with path.open(encoding='utf8',newline='') as f:
        yield from csv.DictReader(f)

def write(path,rows):
    with path.open('w',encoding='utf8',newline='') as f:
        wr=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)

def dc_key(x):
    val=x['id']
    if val.startswith('figshare:') and '/articles/' in x['url']:return 'articles:'+val.split(':')[1]
    m=re.fullmatch(r'doi:10\.6084/m9\.figshare\.c\.(\d+)',val)
    if m and '/collections/' in x['url']:return 'collections:'+m[1]
    return ''

TIERS=['priority_visual','visual_context','other_structure','other_neural','oocyte_check','background','missing_text']
SYMBOLS='VCSNOBU'

def main():
    path=LOCAL/'combined'
    path.mkdir(exist_ok=False)
    first={'articles:'+x['id']:x for x in read(LOCAL/'job1/direct/ledger.csv')}
    nextpass={x['id']:x for x in read(LOCAL/'job2/scope-screen/ledger.csv')}
    registry={dc_key(x):x for x in read(LOCAL/'registry-screen/ledger.csv') if dc_key(x)}
    abstracts={x['work'] for x in read(LOCAL/'epmc/ledger.csv')}
    parents=defaultdict(list)
    merged=[]
    for key in sorted(set(first)|set(nextpass)):
        a,b,d=first.get(key),nextpass.get(key),registry.get(key)
        best=b or a
        views=[i for i in [a,b,d] if i]
        preferred=min((i['priority'] for i in views),key=TIERS.index)
        parent=sorted(set(t.lower().strip() for x in views for t in x['parent'].split('|') if t.strip()))
        links=[t for t in parent if 'doi:'+t in abstracts]
        for t in links:parents[t].append(key)
        kind,num=key.split(':')
        merged.append(dict(kind=kind,id=num,initial=int(bool(a)),repeat_scope=int(bool(b)),registry_id=d['id'] if d else '',
            work=best['work'],url=best['url'],parent='|'.join(parent),epmc_parent='|'.join(links),
            initial_tier=a['priority'] if a else '',scope_tier=b['priority'] if b else '',
            registry_tier=d['priority'] if d else '',queue=preferred,
            description=int(any(i['coverage']=='description' for i in views)),
            topics='|'.join(sorted(set(t for x in views for t in x['topics'].split('|') if t))),
            tracking_marker=max(int(i['tracking_marker']) for i in views)))
    write(path/'items.csv',merged)
    write(path/'visual.csv',[x for x in merged if x['queue'] in TIERS[:2]])
    groups=[dict(doi=k,linked_records=len(v),ids='|'.join(v)) for k,v in sorted(parents.items())]
    if groups:write(path/'parent_links.csv',groups)
    # Compact manifest for permanent hosting in Git, split into reviewable text files.
    compact=[dict(k=x['kind'][0],id=x['id'],a=x['initial'],b=x['repeat_scope'],d=x['description'],
                  q=SYMBOLS[TIERS.index(x['queue'])]) for x in merged]
    for i in range(0,len(compact),2200):
        write(path/('ids-%02d.csv'%(1+i//2200)),compact[i:i+2200])
    out=dict(ids=len(merged),historical_count=7876,difference=len(merged)-7876,
        types=dict(Counter(x['kind'] for x in merged)),common=len(set(first)&set(nextpass)),
        only_initial=len(set(first)-set(nextpass)),only_followup_articles=sum(k.startswith('articles:') and k not in first for k in nextpass),
        article_dois=len({x['work'] for x in merged if x['kind']=='articles' and x['work'].startswith('doi:')}),
        with_description=sum(x['description'] for x in merged),
        registry_match=sum(bool(x['registry_id']) for x in merged),
        parent_matched_items=sum(bool(x['epmc_parent']) for x in merged),matched_parent_dois=len(groups),
        priority=dict(Counter(x['queue'] for x in merged)))
    assert sum(out['types'].values())==len({(x['kind'],x['id']) for x in merged})
    assert sum(out['priority'].values())==out['ids']
    (path/'summary.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
if __name__=='__main__': main()
