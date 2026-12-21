"""Read-only verification of the B7 v001 package. Optional historical checks in the project."""
from pathlib import Path
import math,csv,datetime as dt,hashlib,zipfile,xml.etree.ElementTree as ET,re
V=Path(__file__).resolve().parent
def read(n):
 with open(V/n,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def keyed(n,k):
 rows=read(n);d={r[k]:r for r in rows};assert len(d)==len(rows);return d
C=keyed('CLAIMS.csv','claim_id');S=keyed('SOURCES.csv','source_id');A=keyed('ASSUMPTIONS.csv','assumption_id')
def valid(row):
 for name,t in [('source_ids',S),('claim_ids',C),('assumption_ids',A)]:
  if name in row:assert set(row[name].split('|'))<=t.keys(),(name,row[name])
for t in [C,A]:
 for row in t.values():valid(row)
for n in ['DECISIONS.csv','SLIDE_INPUTS.csv']:
 for r in read(n):valid(r)
total=0
for f in (V/'EXHIBITS').glob('*.csv'):
 for row in read(f):
  assert None not in row and None not in row.values() and all(v.strip() for v in row.values()),(f,row)
  valid(row);total+=1
I=keyed('research/INHERITED_CLAIMS.csv','claim_id');J=keyed('research/INHERITED_SOURCES.csv','source_id')
for r in I.values():assert set(r['source_ids'].split('|'))<=J.keys()
for r in read('EXHIBITS/E12.2_accounts.csv'):
 for k in ['B4b_claims','B5_claims']:assert set(r[k].split('|'))<=I.keys()
 assert r['G01_G08'].endswith('UUU')
print('Linked claims / sources / assumptions / inherited claims / inherited sources / exhibit rows',len(C),len(S),len(A),len(I),len(J),total)
pop=keyed('EXHIBITS/E12.2_population.csv','opportunity_id')
assert len(pop)==45 and len({p for r in pop.values() for p in r['project_ids'].split('|')})==46
assert sum(r['proposed_GB2']=='CONDITIONAL' for r in pop.values())==38 and all(r['G09_release']=='NO' for r in pop.values())
st=read('EXHIBITS/E12.1_data.csv');assert len(st)==7
cash=hrs=0
for r in st:
 cash+=int(r['proposed_gross_cap_CNY']);hrs+=int(r['incremental_person_hours'])
 assert int(r['proposed_cumulative_gross_cap_CNY'])==cash and int(r['cumulative_person_hours'])==hrs and int(r['authorized_new_cash_CNY'])==0
 assert sum(map(int,re.findall(r'(\d+)h\b',r['proposed_specialists'])))==int(r['incremental_person_hours'])
assert (cash,hrs)==(100000,144) and sum(int(x['max_hours']) for x in read('EXHIBITS/E12.1_internal.csv'))==24
print('Population, scope, exposure, specialist-hour and unknown checks passed.')
def getxlsx(path):
 with zipfile.ZipFile(path) as z:
  assert z.testzip() is None
  names=[x.get('name') for x in ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')]
  tabs={}
  for i,name in enumerate(names,1):
   cells=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).findall('.//{*}c')
   assert all(x.get('t')!='e' for x in cells)
   tabs[name]={x.get('r'):x.findtext('{*}v') for x in cells if x.find('{*}f') is not None}
  return tabs
book=getxlsx(V/'MODELS/B7_decision.xlsx')
assert all(v is not None for t in book.values() for v in t.values())
assert book['Pilot']['B25']==book['Decision']['C19']==book['Decision']['C20']=='Unknown'
assert float(book['Sensitivity']['B21'])==104 and abs(float(book['Sensitivity']['H15'])-982.2121)<.01
assert abs(float(book['Sensitivity']['B25'])-117444.0343)<.01
def close(a,b):return abs(float(a)-float(b))<.0001
b6path=V.parents[1]/'B6/v001/MODELS/B6_underwriting.xlsx'
b6=getxlsx(b6path) if b6path.exists() else None
report=(V/'REPORT.md').read_text()
timing=read('EXHIBITS/E12.3_timing.csv')
for y in range(2027,2032):
 values=[]
 for i,rate in enumerate((.08,.1,.12,.15)):
  t=next(x for x in timing if int(x['first_year'])==y and float(x['rate'])==rate)
  days=[(dt.date(a,12,31)-dt.date(2026,12,19)).days for a in range(y,2032)]
  parity=1e6/sum(1/(1+rate)**(d/365) for d in days)
  assert close(t['parity_net_annual_CNY'],parity)
  assert close(book['Recovery']['CDEF'[i]+str(y-2007)],parity)
  if b6:assert close(float(b6['Threshold']['BCDEF'[y-2027]+str(i+19)])*1e6,parity)
  values.append(format(parity,',.0f'))
 assert '| '+str(y)+' | '+' | '.join(values)+' |' in report
for r in read('EXHIBITS/E12.3_pilot_recovery.csv'):
 t=next(t for t in timing if t['first_year']==r['first_year'] and t['rate']==r['rate'])
 assert close(r['annual_net_parity_CNY'],float(t['parity_net_annual_CNY'])*.025)
 assert close(r['one_payment_parity_CNY'],float(t['one_time_parity_CNY'])*.025)
for r in read('EXHIBITS/E12.3_scale.csv'):
 n=int(r['strict_pairs_annual']);v=float(r['illustrative_CNY_pair'])*float(r['net_fraction'])
 k=next(float(t['parity_net_annual_CNY']) for t in timing if t['first_year']==r['first_year'] and t['rate']==r['rate'])
 assert v*(n-1)<=k<v*n
print('Workbook formulas',sum(len(x) for x in book.values()),'with populated caches, no errors. Timing 20/20. B6 original comparison',bool(b6),'. Strict scale boundaries 240/240.')
if b6:
 for r in read('INPUTS.csv'):
  f=V.parents[2]/r['path']
  assert hashlib.sha256(f.read_bytes()).hexdigest()==r['sha256'],f
 print('All project input hashes match.')
for f in V.rglob('*.md'):
 if 'tmp' in f.relative_to(V).parts:continue
 for m in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if m.startswith(('http','mailto:','#')):continue
  assert (f.parent/m.split('#')[0]).exists(),(f,m)
print('Local Markdown paths passed.')

