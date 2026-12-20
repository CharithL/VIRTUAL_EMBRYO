"""HIMARI phase 1 item screening and phase 2 candidate tagging. No auto-approval."""
import argparse
from pathlib import Path
from html import unescape
from collections import Counter
import csv
import json
import sys
import re
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import intake as core
from get_sources import LOCAL

FROG=r'\b(?:xenopus|x\.\s*(?:laevis|tropicalis)|tadpoles?)\b'
CIRCUIT=r'retino.?tectal|optic tect|tectal (?:neuron|cell|dendrit|ax|circuit)|visual system|retinal ganglion|RGCs?\b|visual (?:experience|stimulation|deprivation)|optic (?:axon|tract)'
STRUCTURE=r'arbori[zs]|arbo[u]?r\b|dendrit|neurite|axonal|axons?\b|synap|branch (?:tip|dynam|form|stabili|retract|addit|elimin|growth)|growth cone'
NERVE=r'neuron|nervous system|retina|brain|spinal cord|neural circuit|neural activity|neurogenesis'
OOCYTE=r'oocytes?|heterologous expression'
TRACK=r'time.lapse|longitudinal|repeated(?:ly)? imag|in vivo imag|underg[oia]|two.photon|daily imag|over (?:\d+|several) days|same (?:animal|cell|neuron)'
TOPICS={
    'turnover':r'retract|branch (?:dynam|addition|elimin|stabili|loss|lifetime|extension|withdraw)|filopodi|prun(?:ing|e)|turnover|remodel|reorgani[sz]',
    'neurotrophin':r'\bBDNF|neurotroph|TrkB|p75|trophic factor',
    'timing':r'coactiv|co.activ|spike.tim|synchron|asynchron|temporal pattern|Hebbian|Stentian|correlat\w* activity|activity.depend|visual (?:stimula|experien|depriv)|sensory experien',
    'maturation':r'stage.depend|developmental (?:stage|window)|matur|critical period|immature|sensitive period',
    'competition':r'competiti|compet(?:e|ing)|neighbou?r|converg|territor|innervation density|binocular',
    'synapse_state':r'GABA|inhibit|excitatory|NMDA|AMPA|glutamat|synaptogen|synapt\w* (?:stabili|matur|strength)|calcium|CaMKII',
    'scaling':r'scal(?:ing|ed)|proportion|spanning volume|tissue growth|neuropil|tectal (?:growth|size|volume)|allometr|density',
    'cell_identity':r'cell.type|subtype|lineage|birth.?date|birth.?time|neuron(?:al)? class|laminar|interneuron',
}
def norm(text):
    return ' '.join(re.sub('<[^>]*>',' ',unescape(str(text or ''))).split())
def has(pattern,t):
    return bool(re.search(pattern,t,re.I))
def classify(t):
    circ,struct,neuron,oo,track=[has(p,t) for p in (CIRCUIT,STRUCTURE,NERVE,OOCYTE,TRACK)]
    tags=[k for k,v in TOPICS.items() if has(v,t)]
    if not t: decision='missing_text'
    elif circ and (struct or tags or track): decision='priority_visual'
    elif circ: decision='visual_context'
    elif oo: decision='oocyte_check'
    elif struct: decision='other_structure'
    elif neuron: decision='other_neural'
    else: decision='background'
    return decision,tags,track,has(FROG,t)

def records(folder):
    for p in sorted(folder.glob('[0-9]*.json')):
        raw=p.read_bytes()
        obj=json.loads(raw)
        if isinstance(obj,dict) and 'resultList' in obj:
            rows=core.europe_page(obj)
        elif isinstance(obj,dict) and 'records' in obj:
            rows=obj['records']
        else:
            rows=[dict(source='Figshare',id=str(x['id']),doi=x.get('doi'),title=x.get('title'),
                       url=x.get('url_public_html') or x.get('url'),text=x.get('description'),
                       locator='description',parent=x.get('resource_doi')) for x in obj]
        yield p.name,rows,core.sha(raw)

def process(folders,out):
    out.mkdir(exist_ok=False,parents=True)
    reg={'id':'CH12-002','protocol':core.sha(Path(__file__).with_name('PROTOCOL.md').read_bytes()),
         'screen':core.sha(Path(__file__).read_bytes()),'intake':core.sha(Path(core.__file__).read_bytes())}
    db=core.open_db(out/'review.sqlite')
    rows=[]
    seen=set()
    titles={}
    for name in folders:
        for page,items,digest in records(LOCAL/name):
            for x in items:
                x['text']=norm(x.get('text'))
                x['title']=norm(x.get('title'))
                x['locator']=x.get('locator') or 'description'
            core.ingest(db,reg,dict(origin=name,query='CH12-002 '+name,page=page,records=items),digest)
            for idx,x in enumerate(items,1):
                text=norm(x['title']+' '+x['text'])
                tier,tags,track,species=classify(text)
                key=core.identity(x)
                dup=key in seen
                seen.add(key)
                std=' '.join(re.findall(r'\w+',x['title'].casefold()))
                flag=titles.setdefault(std,key) if len(std.split())>=5 else key
                rows.append(dict(folder=name,page=page,position=idx,id=x['id'],work=key,url=x.get('url'),
                                 parent=x.get('parent'),duplicate=int(dup),similar_title=flag if flag!=key else '',
                                 priority=tier,topics='|'.join(tags),tracking_marker=int(track),species_marker=int(species),
                                 coverage=x['locator'] if x['text'] else 'title_only' if x['title'] else 'empty',
                                 text_sha256=core.sha(text)))
    if not rows: raise ValueError('No records')
    unique=[x for x in rows if not x['duplicate']]
    stats=dict(register=reg,hits=len(rows),unique_work_keys=len(unique),unique_item_ids=len({x['id'] for x in rows}),
               by_coverage=dict(Counter(x['coverage'] for x in unique)),
               by_priority=dict(Counter(x['priority'] for x in unique)),
               priority_topics=dict(Counter(k for x in unique if x['priority']=='priority_visual' for k in x['topics'].split('|') if k)),
               version_flags=len(core.overlap_queue(db)),span_candidates=db.execute('SELECT COUNT(*) FROM mentions').fetchone()[0])
    with (out/'ledger.csv').open('w',newline='',encoding='utf8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys()); w.writeheader();w.writerows(rows)
    (out/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    db.close()
    print(stats)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('out')
    p.add_argument('inputs',nargs='+')
    a=p.parse_args()
    process(a.inputs,LOCAL/a.out)
