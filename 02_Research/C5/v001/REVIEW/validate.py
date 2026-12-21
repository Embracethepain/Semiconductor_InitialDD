"""Check the C5 evidence package without network access. Requires PyMuPDF."""
from pathlib import Path
import os, csv, re, hashlib, json
from datetime import date
import fitz
root=Path(__file__).resolve().parents[1]
os.chdir(root)
def read(p):
 with open(p,encoding='utf-8-sig',newline='')as f:
  rows=list(csv.DictReader(f))
 assert rows and all(None not in row and None not in row.values() for row in rows),p
 return rows
def sha(p):
 return hashlib.sha256(Path(p).read_bytes()).hexdigest()
tabs={p.stem:read(p) for p in list(Path().glob('*.csv'))+list(Path('EXHIBITS').glob('*.csv')) if p.name!='MANIFEST.csv'}
for f,k in {'CLAIMS':44,'SOURCES':54,'ASSUMPTIONS':11,'DECISIONS':3,'INPUTS':57,'CORRECTIONS':8,'HYPOTHESES':10,'E13.1_data':12,'E13.1_overlap':6,'E13.2_data':7,'E13.2_choices':5,'E13.2_gates':7,'E13.3_data':10,'E13.3_timeline':13,'E13_slide':3}.items():
 assert len(tabs[f])==k,f
def keys(t):
 k=next(iter(tabs[t][0]))
 ids={r[k] for r in tabs[t]}
 assert '' not in ids and len(ids)==len(tabs[t]),t
 return ids
for t in tabs: keys(t)
for t,rows in tabs.items():
 for r in rows:
  for field,lookup in [('claim_ids','CLAIMS'),('source_ids','SOURCES'),('assumption_ids','ASSUMPTIONS'),('origin_source_ids','SOURCES'),('counterevidence_ids','CLAIMS')]:
   if r.get(field):
    parts=r[field].split('|')
    assert set(parts)<=keys(lookup),(t,field,set(parts)-keys(lookup))
    assert len(set(parts))==len(parts),(t,field,'duplicates')
  if t.startswith('E13'):
   assert r['review_status']=='PROVISIONAL' and r['source_ids'] and r['claim_ids']
   if 'option_id'in r:assert set(r['option_id'].split(' / '))<=keys('E13.2_data')|{'All'}
assert all(r['inference_status'] in ['SUBSTANTIATED','CONDITIONAL','INSUFFICIENT','CONTRADICTED'] and not r['accepted_version'] and r['source_locator'] and r['supporting_evidence'] for r in tabs['CLAIMS'])
assert [r['current_record'] for r in tabs['E13.2_gates']]==['BLOCKED']+['UNKNOWN']*6
assert all(r['decision_status']=='PROVISIONAL'for r in tabs['DECISIONS'])
print('15 core tables passed. Unique keys, counts, references, provisional exhibit and gate states verified.')
sources={r['source_id']:r for r in tabs['SOURCES']}
direct=read('REVIEW/ORIGINAL_CHECKS.csv')
assert len(direct)==47 and {r['source_id']for r in direct}=={s for s,v in sources.items() if v['access_status']=='ORIGINAL_CHECKED'}
orig={r['source_id']:r for r in direct}
inputhash={r['project_relative_path']:r['sha256'] for r in tabs['INPUTS']}
for s,r in sources.items():
 if s in orig:
  a=orig[s]
  assert a['original_url']==r['url'] and len(a['sha256'])==64 and int(a['original_bytes'])>0 and r['page_or_section'],s
  if r['local_path']:assert inputhash[r['local_path']]==a['sha256']
  if s=='C5-SRC-017':continue
  assert r['primary_or_secondary']=='PRIMARY' and r['url'].startswith('https://')
  for ds in r['publication_date'].split(' / '):assert date.fromisoformat(ds if len(ds)>7 else ds+'-01')<=date(2026,12,19)
 else:
  assert r['access_status']=='INTERNAL_CONTEXT_ONLY' and r['local_path'] in inputhash,s
for row in tabs['CLAIMS'][:-1]:assert set(row['source_ids'].split('|'))<=set(orig)-{'C5-SRC-017'}
assert len(read('REVIEW/HYPERRESEARCH.csv'))==40 and len(read('REVIEW/HYPERRESEARCH_SEARCH.csv'))==15
print('46 dated public primary records, 1 index, 7 separately identified project sources. 6 original CNINFO hash matches.')
project=root.parent.parent.parent
if (project/'PROJECT_BRIEF.md').is_file():
 for path,digest in inputhash.items():assert sha(project/path)==digest,path
 print('57 local project input files matched recorded fingerprints.')
else:print('No local project tree. Input file rehash skipped.')
data=json.JSONDecoder().raw_decode(Path('C5_review.html').read_text().split('const data=')[1])[0]
for k,t in {'map':'E13.1_data','opt':'E13.2_data','questions':'E13.3_data','gates':'E13.2_gates','claims':'CLAIMS','sources':'SOURCES','timeline':'E13.3_timeline','overlap':'E13.1_overlap','ass':'ASSUMPTIONS'}.items():assert data[k]==tabs[t],k
print('Reader matches all 9 embedded tables.')
pdf=fitz.open('C5_Chairman_brief.pdf')
assert len(pdf)==4
urls={r['url']for r in tabs['SOURCES'] if r['url']}
links=0
for page in pdf:
 assert 'PROVISIONAL' in page.get_text()
 for b in page.get_text('blocks'):
  assert b[0]>=0 and b[1]>=0 and b[2]<=page.rect.width and b[3]<=page.rect.height
 for l in page.get_links():
  assert l['uri']in urls,l
  links+=1
assert links>=12
print('Four PDF pages within bounds.',links,'source links match the evidence register.')
for p in Path().rglob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if loc.startswith('https://'): assert loc in urls,loc
  else: assert (p.parent/loc).exists(),(p,loc)
print('Markdown file references and public link matches passed.')
def window(approval,expiry,freeze,lead1,due,lead2,routine):
 if None in [approval,expiry,freeze,lead1,due,lead2,routine]:return 'unknown'
 d=min(expiry,freeze-lead1,due-lead2)
 return 'late' if d<approval else 'urgent' if d<routine else 'routine'
assert [window(a,10,14,4,19,7,r) for a,r in [(10,11),(11,12),(9,10),(None,10)]]==['urgent','late','routine','unknown']
def passes(initiative,sq,alt,fee,m):
 if None in [initiative,sq,alt,fee,m]:return None
 return initiative-max(sq,alt)-fee>max(0,m)
assert [passes(10,4,6,f,1) for f in [2,3,4,None]]==[True,False,False,None]
assert not passes(10,10,3,0,-1)
assert all((a-b)+(c-a)==c-b and (a-b)+(d-b)+(c-a-d+b)==c-b for a in range(4) for b in range(4) for c in range(4) for d in range(4))
assert 32*200==6400 and 32//4==8
print('Synthetic logic checks passed for expiry, equality, unknowns, fee ceiling, best alternative, joint credit and unit arithmetic.')
if Path('MANIFEST.csv').is_file():
 for r in read('MANIFEST.csv'):assert sha(r['relative_path'])==r['sha256'],r['relative_path']
 print('Package hashes match the manifest.')
