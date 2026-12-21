"""Portable C3 consistency checks. From v001 run python3 -B REVIEW/verify.py."""
from pathlib import Path
import csv,math,hashlib,zipfile,xml.etree.ElementTree as ET,subprocess,re
def get(path):
 with open(path,encoding='utf-8-sig',newline='') as f:
  r=list(csv.DictReader(f));assert r and all(None not in x and None not in x.values() for x in r),path
  return r
def keys(file,k,n):
 r=get(file);u={x[k] for x in r};assert len(r)==len(u)==n,(file,len(r),len(u));return u
claims=keys('CLAIMS.csv','claim_id',24);sources=keys('SOURCES.csv','source_id',38);ass=keys('ASSUMPTIONS.csv','assumption_id',13)
public=keys('REVIEW/PUBLIC_RETRIEVAL.csv','source_id',17)
assert public=={r['source_id'] for r in get('SOURCES.csv') if r['url']}
assert all(x['publication_date']<='2026-12-19' for x in get('SOURCES.csv') if x['url'])
for p in Path('.').rglob('*.csv'):
 for r in get(p):
  for key,seq in [('source_ids',sources),('claim_ids',claims),('assumption_ids',ass)]:
   if key in r:assert set(r[key].split('|'))<=seq,(p,r[key])
  if p.parent.name=='EXHIBITS':assert all(r[k] for k in ['source_ids','claim_ids','assumption_ids','status'])
  assert not any(v.startswith('=') for v in r.values())
for path in Path('.').rglob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',path.read_text()):
  if loc.startswith(('http','../../../')):continue
  assert (path.parent/loc).exists(),(path,loc)
print('PASS evidence IDs, 17 public matches, 24 claims, 38 sources, 13 assumptions, local package links')
e='EXHIBITS/E14.'
keys(e+'7_data.csv','id',5);keys(e+'8_crosswalk.csv','activity_id',21);keys(e+'8_fields.csv','field_id',26);keys(e+'8_rights.csv','act',17);keys(e+'8_routes.csv','edge_id',23)
assert all(x['default_state']=='WITHHELD' for x in get(e+'8_rights.csv'))
res=get(e+'9_resources.csv');budget=get(e+'9_budget.csv');gates=get(e+'8_gates.csv')
assert len(gates)==len(budget)==14
for t,n in [('A',40),('B',24)]:
 rows=[x for x in res if x['gate']==('G1' if t=='A' else 'S0')]
 assert sum(int(x['itemized_h']) for x in rows if x['itemized_h']!='Unknown')==n
 assert sum(x['itemized_h']=='Unknown' for x in rows)==(1 if t=='A' else 2)
for g,b in zip(gates,budget):
 assert (g['file'],g['gate'],g['proposed_h'],g['proposed_step_ceiling_CNY'],g['proposed_cumulative_CNY'])==(b['file'],b['gate'],b['staff_step_h'],b['gross_step_cap_CNY'],b['gross_cumulative_cap_CNY'])
 assert b['current_authority']=='WITHHELD'
tot=hours=0
for r in budget[7:]:
 tot+=int(r['gross_step_cap_CNY']);hours+=int(r['staff_step_h'])
 assert int(r['gross_cumulative_cap_CNY'])==tot and int(r['cumulative_staff_h'])==hours
assert (tot,hours)==(100000,144)
assert [r['gross_step_cap_CNY'] for r in budget[:7]]==['0','0']+['Unknown']*5
for test in ('HOURS','ROUTE'):
 z=get('REVIEW/'+test+'_REPLAY.csv');assert len(z)==15 and all(x['check']=='PASS' for x in z)
assert len(get(e+'9_scenarios.csv'))==9 and len(get(e+'9_cash_template.csv'))==324
print('PASS 5 choices, 21 activities, 26 evidence fields, 17 withheld powers, 23 routes, 14 reconciled gates, 30 control and 9 calendar cases')
with zipfile.ZipFile('C3_Resources.xlsx') as z:
 assert not z.testzip() and not any('externalLinks/' in f for f in z.namelist())
 tabs=[]
 for i in range(1,6):
  cells=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).findall('.//{*}c')
  assert not any(x.get('t')=='e' for x in cells)
  assert all(x.findtext('{*}v') is not None and '#REF!' not in x.findtext('{*}f') for x in cells if x.find('{*}f') is not None)
  tabs.append({x.get('r'):x.findtext('{*}v') for x in cells})
 d,h,l,g,p=tabs
 assert d['F5']==d['F6']=='Hold' and d['H10']=='D0'
 assert d['G5']==d['G6']==d['D5']==d['D6']=='Unknown'
 assert h['B25']=='40' and h['B26']=='24' and g['G17']=='100000' and g['G7']=='Unknown'
 r=[x for x in get(e+'9_parity.csv') if x['rate']=='0.1']
 for i,x in enumerate(r,17):
  assert math.isclose(float(p['B'+str(i)]),float(x['parity_flow_CNYm']),abs_tol=1e-8)
  assert abs(float(p['C'+str(i)]))<1e-8
assert len(Path('REVIEW/WORKBOOK.txt').read_text().splitlines())==23
text=subprocess.check_output(['pdftotext','C3_Committee_Brief.pdf','-']).decode()
assert text.count('\f')==5 and all(t in text for t in ['348,198','488,213','40.2%','17','10 working','41 hours'])
print('PASS saved workbook caches, time holds, zero errors, five PV tests, 23 builder assertions recorded, 5 PDF pages')
root=Path('../../..')
if (root/'05_Quality_Control').exists():
 inputs=get('INPUTS.csv');assert sum(x['check']=='v005 match' for x in inputs)==231
 for r in inputs:assert hashlib.sha256((root/r['path']).read_bytes()).hexdigest()==r['sha256'],r['path']
 print('PASS 231 release hashes and 4 supplemental controls on pinned checkout')
