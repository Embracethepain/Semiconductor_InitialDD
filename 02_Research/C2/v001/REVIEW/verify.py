"""Run from v001. Optional first argument is an independently recalculated workbook."""
from pathlib import Path
import csv,hashlib,math,re,sys,zipfile,datetime as dt
from xml.etree import ElementTree as xml
from collections import Counter
import fitz
def read(path):
 with open(path,encoding='utf-8-sig') as f:
  x=list(csv.DictReader(f));assert all(None not in row and None not in row.values() for row in x),path
  return x
def ids(p,k):
 v=[r[k] for r in read(p)];assert len(set(v))==len(v);return set(v)
root=Path('../../..')
M=read('INPUTS.csv')
if (root/'05_Quality_Control').exists():
 for d in M:
  f=root/d['project_path'];assert hashlib.sha256(f.read_bytes()).hexdigest()==d['sha256'],f
 print('PASS hashes for 102 scoped files and',len(M)-102,'administrative checks')
claims=ids('CLAIMS.csv','claim_id');sources=ids('SOURCES.csv','source_id');ass=ids('ASSUMPTIONS.csv','assumption_id')
for p in Path('.').rglob('*.csv'):
 for d in read(p):
  for col,univ in [('source_ids',sources),('claim_ids',claims),('assumption_ids',ass)]:
   if col in d:assert set(d[col].split('|'))<=univ,(p,col,d[col])
  if 'inherited_claims' in d:assert not re.search(r'C1-CLM-(001|002|024|026)\b',d['inherited_claims'])
print('PASS schema, links and exclusion checks.',len(claims),'claims,',len(sources),'sources,',len(ass),'assumptions')
for z in read('SOURCES.csv'):
 if z['url']:
  assert z['publication_date'][:10]<='2026-12-19'
 elif (root/'05_Quality_Control').exists():assert (root/z['local_path']).exists()
D='EXHIBITS/'
activities=read(D+'E14.4_data.csv');allact=ids(D+'E14.4_data.csv','C1_activity');ca=ids(D+'E14.4_data.csv','activity_id')
assert len(allact)==len(ca)==21
if (root/'02_Research/C1/v001').exists():
 assert allact==ids('../../C1/v001/EXHIBITS/E14.1_data.csv','activity_id')
 initial=read('../../C1/v001/EXHIBITS/E14.3_thresholds.csv')
fields=ids(D+'E14.4_fields.csv','field_id')
assert fields=={'A7-ORD-%02d'%i for i in range(1,17)}|{'B7-F%02d'%i for i in range(1,11)}
for z in read(D+'E14.4_fields.csv'):assert set(z['C2_links'].split('|'))<=ca and z['observed_value']==z['signed_reference']=='Unknown'
assert len(ids(D+'E14.4_functions.csv','function_id'))==15
assert set(' '.join(d['C1_mechanisms'] for d in activities).split())==ids(D+'E14.5_mechanisms.csv','mechanism_id')
assert len(ids(D+'E14.5_branches.csv','C1_branch'))==6
K=read(D+'E14.6_data.csv')
assert len(K)==11 and all(z['direct_evidence']==z['adjacent_evidence']=='Unknown' for z in K)
for z in activities:assert set(z['capability_ids'].split('|'))=={w['capability_id'] for w in K if z['C1_activity'] in w['activity_ids'].split('|')}
rows=read(D+'E14.5_data.csv');role=ids(D+'E14.5_roles.csv','code')
assert len(rows)==23 and len(role)==12
for row in rows:
 assert sum('A' in row[k] for k in role)==1 and any('R' in row[k] for k in role),row['right_id']
assert set('|'.join(z['activity_ids'] for z in rows).split('|'))==allact
H=read(D+'E14.4_hours.csv')
assert [sum(int(d['proposed_person_hours']) for d in H if d['file']==x and d['proposed_person_hours'].isdigit()) for x in 'AB']==[40,24]
assert {d['line'] for d in H if d['proposed_person_hours']=='Unknown'}=={'A7-ORD-02','B7-F06','B7-F10'}
assert H[8]['line']=='R09' and H[8]['proposed_person_hours']=='3'
assert len(read('SLIDE_INPUTS.csv'))==3
print('PASS 21 activities, 26 fields, 15 functions, 6 mechanisms, 6 branches, 11 skills and 23 rights with exactly one A and at least one R. Separate 40/24 caps and 3 unknowns.')
def sheet(p):
 with zipfile.ZipFile(p) as z:
  assert z.testzip()==None
  assert not any('externalLinks/' in f or 'vbaProject' in f for f in z.namelist())
  ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
  root=xml.fromstring(z.read('xl/worksheets/sheet1.xml'));vv={}
  for n in z.namelist():
   if n.startswith('xl/worksheets/sheet') and n.endswith('.xml'):
    assert not any(u.get('t')=='e' for u in xml.fromstring(z.read(n)).iter(ns+'c')),n
  for x in root.iter(ns+'c'):
   if x.find(ns+'f') is None:continue
   v=x.findtext(ns+'v')
   assert v is not None
   vv[x.get('r')]=v if x.get('t')=='str' else float(v)
  return vv
r=sheet('C2_Exhibits.xlsx');assert r['D5']==40 and r['D6']==24 and r['E5']==r['E6']==0
assert all(abs(r['I'+str(i)])<1e-8 for i in range(16,20))
if len(sys.argv)>1:
 other=sheet(sys.argv[1]);assert set(r)==set(other)
 for k,x in r.items():
  assert x==other[k] if isinstance(x,str) else math.isclose(x,other[k],abs_tol=1e-8,rel_tol=1e-10),(k,x,other[k])
 print('PASS independent office recalc of',len(r),'formula results')
rows=read('MODELS/annual.csv');assert len(rows)==112
for j,p in enumerate(read('MODELS/parity.csv')):
 d=[z for z in rows if z['test']==p['test'] and p['rate']==z['rate']];rate=float(p['rate']);assert len(d)==7
 pv=sum(float(z['FCFF_CNYm'])*math.exp(-math.log1p(rate)*(dt.date.fromisoformat(z['date'])-dt.date(2026,12,19)).days/365) for z in d)
 assert abs(pv)<1e-9
 if 'initial' in globals():
  ref=initial[j//4][['recover_2027_CNYm','advance_10_calendar_days_CNYm','advance_2028_to_2027_CNYm','annual_2027_31_CNYm'][j%4]]
  assert abs(float(ref)-float(p['parity_CNYm']))<1e-8
 if rate==0.10:assert abs(r[['D16','C17','D18','D19'][j%4]]-float(p['parity_CNYm']))<1e-8
print('PASS 16 isolated parity schedules, 112 dated rows, four workbook examples. No company forecast.')
doc=fitz.open('C2_Chairman_Brief.pdf');assert len(doc)==5
for page in doc:
 assert not page.get_links()
 for x0,y0,x1,y1,*_ in page.get_text('words'):assert x0>=0 and y0>=0 and x1<=page.rect.width and y1<=page.rect.height
print('PASS five PDF pages, no off-page words or embedded links.')
for p in Path('.').rglob('*.md'):
 for loc in re.findall(r'\]\(([^)]+)\)',p.read_text()):
  if not loc.startswith('https:'): assert (p.parent/loc.split('#')[0]).exists(),(p,loc)
print('PASS internal Markdown link targets.')
