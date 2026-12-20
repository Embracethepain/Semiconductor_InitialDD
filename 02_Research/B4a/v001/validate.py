"""Independent, read-only validation of the submitted screen. Run from v001."""
from pathlib import Path
import csv, datetime, re, hashlib, zipfile, xml.etree.ElementTree as ET
from collections import Counter
import os
os.chdir(Path(__file__).parent)
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:
  rdr=csv.DictReader(f)
  assert len(set(rdr.fieldnames))==len(rdr.fieldnames),p
  a=list(rdr)
  assert all(None not in row and None not in row.values() for row in a),p
  return a
db={f.stem:read(f) for folder in ('.','INPUTS','EXHIBITS') for f in Path(folder).glob('*.csv')}
def table(name,id):
 a=db[name]
 b={r[id]:r for r in a}
 assert '' not in b and len(b)==len(a),(name,len(b),len(a))
 return b
src,cl,ar,en,pr,op=[table(*z) for z in [('SOURCES','source_id'),('CLAIMS','claim_id'),('ASSUMPTIONS','assumption_id'),('ENTITIES','entity_id'),('E9.1_data','project_id'),('E9.2_keys','opportunity_id')]]
for a in ['DECISIONS','CORRECTIONS','E9.1_dedup','E9.3_roles','ORIGINS','OPPORTUNITY_PROPOSALS','rows','sources']:
 table(a,next(iter(db[a][0])))
for f,rows in db.items():
 for r in rows:
  for k,fields in [(src,'source_ids origin_source_ids'),(cl,'claim_ids counterevidence_ids'),(ar,'assumption_ids'),(en,'entity_ids operator_ids owner_or_sponsor_ids customer_ids partner_ids'),(op,'opportunity_id provisional_keys'),(pr,'project_id current_project new_project projects')]:
   for field in fields.split():
    missing=set(r.get(field,'').split('|'))-set(k)-{'','Unknown'}
    assert not missing,(f,field,missing)
  if f.startswith('E9.'): assert r['source_ids'] and r['claim_ids']
for r in db['E9.1_roles']:
 assert en[r['entity_id']]['party']==r['party'] and pr[r['project_id']]['opportunity_id']==r['opportunity_id']
for r in db['INPUTS']:
 assert hashlib.sha256((Path('../../..')/r['path']).read_bytes()).hexdigest()==r['sha256']
assert len(db['INPUTS'])==60
for s,d in src.items():
 assert d['page_or_section'] and d['title'] and (d['url'] or d['local_path']),s
 if d['local_path']:assert (Path('../../..')/d['local_path']).exists()
 if d['primary_or_secondary']=='CONTROL':assert d['publication_date']=='2026-12-20'
 elif s not in ['B1-S19','S081']:assert datetime.date.fromisoformat(d['publication_date'])<=datetime.date(2026,12,19)
for r in cl.values():
 assert all(r[k] for k in ['source_ids','source_locator','supporting_evidence','claim','inference_status','evidence_class']),r['claim_id']
origin=table('ORIGINS','local_key')
assert set(origin)==set(s.split()[0] for r in pr.values()for s in r['publication_dates'].split('|'))
for i,d in origin.items():
 assert d['source_id']==cl[d['claim_id']]['source_ids']
for x in db['sources']:
 assert src[origin[x['key']]['source_id']]['url']==x['url']
assert len(origin)==153 and sum(d['reuse'].startswith('Same') for d in origin.values())==34
assert len(set(d['prior_screen']for d in db['B3_CROSSWALK']))==21 and len(db['B3_CROSSWALK'])==22
assert len(pr)==46 and len(op)==45 and len({r['network_program_id'] for r in pr.values()})==45
assert {i[-3:]for i,d in pr.items()if d['decision']=='EXCLUDE'}=={'006','011','012','013','029','032','041'}
assert all(r['qualified']=='No proof' and r['legal_eligibility']=='U' and r['existing_coverage']=='Unknown' for r in pr.values())
gates=['G01','G02','G03','G04']
for r in [*pr.values(),*op.values()]:
 g=''.join(r[k]for k in gates)
 assert len(g)==4 and set(g)<=set('PUCF')
 assert r['decision']==('EXCLUDE' if 'F'in g else 'PASS'if g=='PPPP'else 'HOLD')
for f in ['E9.2_ratings','E9.2_reasons','E9.1_requirements','E9.1_jurisdictions']:
 b=table(f,'project_id')
 assert b.keys()==pr.keys()
 for k,r in b.items():
  assert r['opportunity_id']==pr[k]['opportunity_id']
  for c in gates:
   if c in r:assert r[c][0]==pr[k][c]
proposals=table('OPPORTUNITY_PROPOSALS','opportunity_id')
assert proposals.keys()==op.keys()
for i,r in op.items():
 items=[k for k,d in pr.items() if d['opportunity_id']==i]
 assert items and set(items)==set(r['projects'].split('|'))==set(proposals[i]['project_id'].split('|'))
 assert r['decision']==proposals[i]['gate_status']
 for g in gates:
  assert r[g]==min((pr[k][g]for k in items),key='FUCP'.index)==proposals[i][g]
for n,d in enumerate(db['E9.2_data']):
 rows=pr if n<5 else op
 col=d['test']
 assert col==(gates+['decision'])[n%5]
 ct=Counter(x[col]for x in rows.values())
 codes=['PASS','HOLD','EXCLUDE','UNKNOWN']if col=='decision'else list('PCFU')
 assert [ct[k] for k in codes]==[int(d[k])for k in ['passed','conditional_hold','fail','unknown_hold']]
 assert sum(ct.values())==int(d['denominator'])==len(rows) and d['check']=='0'
queue=db['E9.3_watch']
assert len(db['E9.2_data'])==10 and not db['E9.3_shortlist']
assert [int(r['project_id'][-3:])for r in queue]==[19,1,8,9,20,31,15,7]
assert all(op[r['opportunity_id']]['decision']=='HOLD' and r['gate_vector']==''.join(pr[r['project_id']][g]for g in gates) for r in queue)
print('Identity, reference, cutoff, provenance and evidence tests passed.',len(src),'sources,',len(cl),'claims.')
with zipfile.ZipFile('B4a_Screen.xlsx') as z:
 assert not z.testzip()
 count=0
 for n in range(1,7):
  root=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%n))
  cells={a.get('r'):a for a in root.findall('.//{*}c')}
  assert not any(c.get('t')=='e'for c in cells.values())
  fx={k:c.findtext('{*}v')for k,c in cells.items()if c.find('{*}f')is not None}
  expected={}
  if n==1:
   for j,d in enumerate(db['E9.2_data']):
    for a,c in zip('BCDEFG',['passed','conditional_hold','fail','unknown_hold','denominator','check']):
     expected[a+str(j+6+3*(j>=5))]=d[c]
  if n in [3,4]:
   for j,d in enumerate((pr if n==3 else op).values(),5):
    expected['H'+str(j)]=d['decision']
    if n==4:
     for a,c in zip('DEFG',gates):expected[a+str(j)]=d[c]
  assert fx==expected,(n,len(fx),len(expected),list((set(expected.items())^set(fx.items())))[:3])
  count+=len(fx)
 assert count==331
print('Gate reconciliation and 331 cached formulas passed.')
for folder in ('.','EXHIBITS'):
 for path in Path(folder).glob('*.md'):
  for href in re.findall(r'\]\(([^)]+)\)',path.read_text()):
   if href.startswith('https://'): assert href in {d['url'] for d in src.values()},href
   else:assert (path.parent/href.split('#')[0]).exists(),(path,href)
print('Markdown file targets and public URL correspondence passed.')
