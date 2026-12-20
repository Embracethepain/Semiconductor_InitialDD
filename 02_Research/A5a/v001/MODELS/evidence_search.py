"""Optional local Hyperresearch index of public source observations. No private records or external queries."""
import csv, subprocess, json, os, re, collections
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
root=Path.cwd()
p=root/'.private/hr'
p.mkdir(parents=True,exist_ok=True)
os.chdir(p)
def hr(*args):
 r=subprocess.run(['hyperresearch',*args,'--json'],capture_output=True,check=True,text=True)
 return json.loads(r.stdout)['data']
if not Path('.hyperresearch').exists():hr('init','.','--name','Public photonics disclosures')
db={x['key']:x for x in csv.DictReader(open(root/'MODELS/observations.csv')) if x['use']=='BASE'}
for k,x in db.items():
 title=k+' '+x['title']
 ref='---\ntitle: '+json.dumps(title,ensure_ascii=False)+'\nid: public-'+k.lower()+'\ntags: [abstract]\nstatus: draft\ntype: note\ncreated: 2026-12-20\n---\n\n'
 ref+='\n\n'.join([title,x['issuer'],x['publication_date'],x['page_or_section'],x['evidence'],x['url']])+'\n'
 Path('research/notes/abstract-'+k+'.md').write_text(ref,encoding='utf8')
r=hr('sync','--force')
print(str(r)[:240])
q=['SemiNex','NVIDIA','Furukawa','Greensboro','CWDM','Shijia','仕佳光子','磷化铟','100mW','MACOM','wafer','prorate','GCS','Wellywave','GlobalFoundries','Yuanjie','Sumitomo','Tower','Almae','Optoway','validation','priority']
hits={}
for query in q:
 hits[query]=hr('search',query,'--tag','abstract','--no-body','--limit','150')
Path('hits.json').write_text(json.dumps(hits,ensure_ascii=False))
pairs=hr('dedup','--threshold','0.55','--limit','50')
Path('pairs.json').write_text(json.dumps(pairs,ensure_ascii=False))
print(str(pairs)[:245])
for query,y in hits.items():
 keys=sorted(set(z.upper() for z in re.findall(r'public-([a-z]{2}\d{2})',str(y))))
 print(query,keys)
out=[]
for query,y in hits.items():
 hit={z['id'].replace('public-','').upper() for z in y['results']}
 direct={k for k in db if query.lower() in Path('research/notes/abstract-'+k+'.md').read_text().lower()}
 codes=sorted(hit|direct)
 out.append(dict(search_term=query,hyperresearch_hits=len(hit),index_keys='|'.join(sorted(hit)) or 'None',additional_literal_keys='|'.join(sorted(direct-hit)) or 'None',source_ids='|'.join('A5a-SRC-'+k for k in codes),scope='Public abstracts only. Search audit. No evidence inference from misses.'))
with open(root/'SEARCH_AUDIT.csv','w',encoding='utf-8',newline='') as h:
 w=csv.DictWriter(h,fieldnames=out[0]);w.writeheader();w.writerows(out)
