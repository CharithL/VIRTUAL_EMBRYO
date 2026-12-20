"""Candidate extraction only. No model, no remote calls and no automatic evidence acceptance."""
import csv
import json
import re
import sqlite3
from collections import Counter
from screen import LOCAL, TOPICS, classify, has, core

SIGNALS = {
    'more':r'\b(?:increas|enhanc|accelerat|promot|higher|faster|more\b|greater|upregulat|elongat)',
    'less':r'\b(?:fewer|decreas|reduc|lower|slower|inhibit(?:s|ed)|suppress|attenuat|less\b|impair|downregulat)',
    'stability':r'\b(?:stabili[sz]|maintain|persist|stable|constant|unchanged)',
    'null_or_qualified':r'\b(?:no\b|neither|not\b|but\b|unchanged|without|unchang|failed to|independent of|unaffected|similar to|in contrast|whereas|although|despite|unlike|differential)',
    'association':r'\b(?:associat|correlat|depend|predict|relat(?:e|ion))',
}
TARGETS={
    'formation':r'branch (?:formation|addition)|new branch|synaptogen|synapse (?:number|formation)|branching|elaboration',
    'loss':r'prun|eliminat|retract|shorten|branch loss|withdraw|destabili[sz]',
    'size':r'arbor|length|volum|elongat|extension|complexity|dendritic growth|axon(?:al)? growth',
    'stabilization':r'stabili[sz]|lifetim|persist|stability|maintenance',
    'function':r'receptive field|retinotop|synaptic (?:function|strength|transmission)|response amplitude|excitability|calcium (?:signal|response|transient)',
    'synaptic_sites':r'synapse|punct[au]|synaptic (?:site|dens|contact)',
}
def labels(rules,s):
    return '|'.join(k for k,p in rules.items() if has(p,s))

def nominations(text):
    # Offsets are characters within the normalized passage in the CH12 database.
    for i,m in enumerate(re.finditer(r'\S.*?(?:[.!?](?=\s+[A-Z]|$)|$)',text),1):
        s=m.group()
        change=labels(SIGNALS,s)
        outcome=labels(TARGETS,s)
        if change and outcome:
            yield dict(sentence=i,start=m.start(),stop=m.end(),clause_hash=core.sha(s),
                       cues=change,outcomes=outcome,local_topics=labels(TOPICS,s),
                       status='candidate_only')

def run():
    out=LOCAL/'extraction'
    out.mkdir(exist_ok=False)
    records=[]
    stats={}
    for source in ['epmc','registry-screen']:
        folder=LOCAL/source
        con=sqlite3.connect((folder/'review.sqlite').as_uri()+'?mode=ro',uri=True)
        rows=con.execute('''SELECT p.id,p.work,p.locator,p.digest,p.text,min(h.title)
          FROM passages p JOIN hits h ON p.id=h.report GROUP BY p.id ORDER BY p.work,p.id''')
        scanned=0
        for pid,key,loc,digest,body,title in rows:
            if core.sha(body)!=digest:raise ValueError('changed source')
            tier,tags,tracked,species=classify(title+' '+body)
            if tier not in ('visual_context','priority_visual','other_structure','other_neural'):continue
            scanned+=1
            for row in nominations(body):
                records.append(dict(source=source,work=key,locator=loc,report=pid,
                            tier=tier,tracking_marker=int(tracked),species_marker=int(species),**row))
        con.close()
        proposals=[r for r in records if r['source']==source]
        stats[source]=dict(passages_scanned=scanned,works_with_cues=len({r['work'] for r in proposals}),
            candidates=len(proposals),qualified=sum('null_or_qualified' in r['cues'] for r in proposals))
    if not records: raise ValueError('no candidates')
    with (out/'candidates.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=records[0]);w.writeheader();w.writerows(records)
    (out/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    print(stats)

if __name__=='__main__': run()
