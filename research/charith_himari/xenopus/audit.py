"""Offline checks of the distributed metadata, links and review decisions."""
from pathlib import Path
import csv
import json
import hashlib
from collections import Counter
from reconcile import read, TIERS, SYMBOLS
from screen import LOCAL

def check(condition,msg):
    if not condition:raise ValueError(msg)

def verify():
    base=Path(__file__).resolve().parent/'results'
    rows=[r for file in sorted(base.glob('ids-*.csv')) for r in read(file)]
    keys={(x['k'],x['id']) for x in rows}
    s=json.loads((base/'summary.json').read_text())
    check(len(keys)==len(rows)==s['ids'],'typed identity')
    check(Counter(x['k'] for x in rows)=={k[0]:n for k,n in s['types'].items()},'type counts')
    check(sum(int(x['d']) for x in rows)==s['with_description'],'descriptions')
    check(Counter(x['q'] for x in rows)=={SYMBOLS[TIERS.index(k)]:v for k,v in s['priority'].items()},'tiers')
    visual={(x['k'],x['id']) for x in rows if x['q'] in 'VC'}
    full={(x['kind'][0],x['id']) for x in read(base/'visual.csv')}
    check(visual==full,'visual shortlist')
    cards=list(read(base/'evidence.csv'))
    check(len({r['doi'] for r in cards})==len(cards),'source card uniqueness')
    check({r['status'] for r in cards}=={'source_checked_unvalidated'},'unreviewed promotion')
    links=list(read(base/'parent_links.csv'))
    for x in links:
        check(int(x['linked_records'])==len(x['ids'].split('|')),'linked count')
        for key in x['ids'].split('|'):
            kind,num=key.split(':')
            check((kind[0],num) in keys,'parent membership')
    check(len(links)==s['matched_parent_dois'],'parent count')
    print('Verified',len(rows),'Figshare IDs,',len(full),'priority/context decisions,',len(cards),'study cards.')
    if (LOCAL/'combined/items.csv').exists():
        detail=list(read(LOCAL/'combined/items.csv'))
        check({(x['kind'][0],x['id']) for x in detail}==keys,'full inventory')
        q={(r['work'],r['id']) for r in read(LOCAL/'epmc/ledger.csv')}
        hits={(r['work'],r['sentence']) for r in read(LOCAL/'extraction/candidates.csv') if r['source']=='epmc'}
        for c in cards:
            doi='doi:'+c['doi']
            check((doi,c['pmid']) in q,'paper identity '+doi)
            seq=c['candidate_sentences_for_triage']
            if seq!='manual':
                check(all((doi,v) in hits for v in seq.split('|')),'candidate locator '+doi)
        print('Checked full item keys, PMID/DOI pairs and triage locators against source ledgers.')
    print('No inference of biological independence or predictive accuracy.')
if __name__=='__main__':verify()
