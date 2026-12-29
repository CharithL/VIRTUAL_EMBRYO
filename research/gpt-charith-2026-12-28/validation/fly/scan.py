import csv,re,sys
from pathlib import Path
root=Path(sys.argv[1])
with open("fly-leads.csv","w") as f:
 w=csv.writer(f);w.writerow(["file","record_after_header","title_or_label","identifier"])
 for p in sorted(root.rglob("*.csv")):
  with p.open(encoding="utf-8-sig",errors="replace") as file:
   rd=csv.DictReader(file)
   cols={a.lower():a for a in rd.fieldnames or [] if a}
   t=next((cols[a] for a in ['title','short_title','study','title at review','paper title','method or label'] if a in cols),None)
   if not t:continue
   n=i=0
   for i,r in enumerate(rd,1):
    if re.search(r'drosophil|fruit fl|flysta|kenyon|mushroom bod|larval fly|fly brain|flywire|antennal lobe|neural superposition|36893230|26141956|16802336|science.add9330|journal.pbio.1001400',' '.join(str(a) for a in r.values()),re.I):
     w.writerow([p.relative_to(root),i,r[t],next((r[cols[a]] for a in ['pmid','journal doi','doi','biorxiv','pubmed'] if a in cols and r[cols[a]]), '')]);n+=1
   print(p.relative_to(root),i,n)
