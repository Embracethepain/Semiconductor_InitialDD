"""Offline release checks. No external service or office software. Run on the issued defaults."""
import hashlib,zipfile,datetime as dt,xml.etree.ElementTree as ET
from collections import Counter
from recalculate import *

def dataset(prefix):return read(E/('E3.'+prefix+'.csv'))
def unique(p,k):
 a=read(p)
 assert len(set(r[k] for r in a))==len(a),p
 return {r[k]:r for r in a}
def refs(s):return set(s.split('|'))-{''}
def close(x,y):return math.isclose(float(x),float(y),rel_tol=1e-10)
src=unique(P/'SOURCES.csv','source_id')
claims=unique(P/'CLAIMS.csv','claim_id')
ass=unique(P/'ASSUMPTIONS.csv','assumption_id')
assert len(src)==127 and len(claims)==47 and len(ass)==23
aliases={r['specialist_id']:r['source_id'] for r in read(M/'source_aliases.csv')}
keys=set(src)|{k for k,v in aliases.items() if v in src}
fullclaims=set(claims)|set(unique(M/'released_claims.csv','claim_id'))
fullass=set(ass)|set(unique(M/'released_assumptions.csv','assumption_id'))
for r in list(claims.values())+list(ass.values()):
 assert refs(r['source_ids'])<=keys
 assert refs(r.get('counterevidence_ids',''))<=fullclaims
 assert refs(r.get('claim_ids',''))<=fullclaims
for r in claims.values():
 for s in refs(r['source_ids']):
  assert src[s]['access_status'].startswith('Original'),s
for s,r in src.items():
 if r['access_status'].startswith('Original') and r['url']:
  assert r['publication_date'][:10]<='2026-12-19'
  assert r['page_or_section'] and r['title']
for path in E.glob('*.csv'):
 for r in read(path):
  assert None not in r and None not in r.values(),path
  for cols,scope in [(['source_id','source_ids','sources','A2_source_ids','A3_sources','calendar_only'],keys),(['claim_ids','claims','A2_claims'],fullclaims),(['assumptions','assumption_ids'],fullass)]:
   for c in cols:
    if c in r:assert refs(r[c])<=scope,(path,c,refs(r[c])-scope)
print('References resolved for all exhibits and A3 ledgers')
assert len(read(M/'citation_paths.csv'))==49 and len(read(M/'coverage_fields.csv'))==82
for d in ['Global','InnoLight']:
 a=dataset('8_'+d)
 assert len(a)==len({r['id'] for r in a})==1215
 assert len({(r['year'],r['engineering'],r['market'],r['architecture']) for r in a})==1215
 for r in a:
  n=int(r['per_product']);v=int(r['scenario_products'])
  assert v=={'UP':2000000,'REF':1000000,'DN':500000}[r['market']]
  assert n*v==int(r['conditional_active_need']) and r['actual_gap']==r['actual_gross']==r['qualified_supply']==U
  if r['ELS_per_product']!='N/A':assert int(r['conditional_ELS'])==v*int(r['ELS_per_product'])
  akey=int(r['architecture'][-2:]);idx=['ENG_DN','ENG_REF','ENG_UP'].index(r['engineering'])
  if akey in [8,9,10,11]:assert n=={8:[8]*3,9:[8,4,2],10:[8]*3,11:[8,4,4]}[akey][idx]
  assert r['scope']==d
assert len(dataset('8_anchor_bounds'))==60 and len(dataset('8_switches'))==315
for r in dataset('8_anchor_bounds'):
 assert int(r['rate_modules'])*int(r['per_product'])==int(r['active_per_1pp'])*100==int(r['active_ceiling_at_x1'])
for r in dataset('8_switches'):
 assert int(r['remove'])>0 and int(r['add'])>0 and r['actual_eligible']==U
a=dataset('8_scenarios');assert len(a)==360
for r in a:
 y=int(r['year']);ev=r['event'];q=int(r['starting_DR8_products']);v=int(r['EML_200G_sites_needed'])
 miss=int(r['unfilled_sets_high'])
 assert miss==(q//100 if ev=='Persistent' or ev=='Disruption' and y==2028 or ev=='Normalization' and y==2027 else 0)
 assert v-int(r['EML_sites_if_stress'])==miss*8
 if ev=='Substitution' and y>=2028:assert v==8*(q-q//100) and int(r['CW_emitters_needed'])==q//100*{'ENG_DN':8,'ENG_REF':4,'ENG_UP':2}[r['engineering']]
 else:assert v==8*q and int(r['CW_emitters_needed'])==0
print('Physical cases, two scopes, 360 event combinations, switches and alternative demand bounds passed')
a=dataset('7_capacity');assert len(a)==len({r['record_id'] for r in a})==41
assert all(r['accessible_ZJI']==U for r in a)
s=dataset('8_supply');assert len(s)==1025
assert len({(r['record'],r['year'],r['scenario']) for r in s})==len(s)
assert all(r['global_deficit']==r['ZJI_access']==r['qualified']==U for r in s)
plans=[r for r in s if r['scenario']=='Issuer timing' and r['projected_output']!=U]
assert len(plans)==10
for t,b in [('CW-100',[720,2160,3600,5760,7200]),('HP-400-COC',[5,180,480,840,1200])]:
 assert [int(r['projected_output']) for r in plans if r['technology']==t]==[v*10000 for v in b]
assert 72000000*.4==7200000+21600000 and round(22.2031/23.9434*100,2)==92.73
assert len(dataset('9_heatmap'))==22 and len(dataset('9_controls'))==37
assert not {'A1-R036','A1-R037'}&{r['record_id'] for r in dataset('9_controls')}
assert all(r['A3_residual']==U for r in dataset('9_heatmap'))
assert len(dataset('10_thresholds'))==270
for r in dataset('10_thresholds'):
 g=int(r['required_active']);ceiling=int(r['conditional_high_if_all_remaining_fit']);y=int(r['year'])
 assert int(r['min_other_good_units_if_ceiling_realizes'])==max(0,g-ceiling)
 if r['event']=='One year ramp slip' and y==2028:assert ceiling==7200000
 if r['event']=='One year approval slip' and y==2028:assert ceiling==21600000
 if r['event']=='Two year approval slip' and y==2028:assert ceiling==0
 if r['event']=='Route blocked in 2028' and y==2028:assert ceiling==0
assert all(int(r['complete_sets'])==9900 for r in dataset('10_color'))
assert [int(r['other_at_high']) for r in dataset('10_plot')]==[400000,0,0,0,0]
assert [round(100*float(r['required_fraction_of_plan']),2) for r in dataset('10_crosscheck') if r['engineering']=='ENG_REF']==[16.11,8.0]
st=unique(E/'E3.8_stresses.csv','id');fin=unique(E/'E3.10_A6.csv','id')
assert len(st)==630 and st.keys()==fin.keys()
for i,r in fin.items():
 assert close(float(r['foregone_CNYm_per_CNY1_if_all_permanent'])*1e6,int(st[i]['unrecovered_products_high']))
 assert close(float(r['premium_CNYm_per_CNY1_if_full_replacement'])*1e6,int(st[i]['net_uncovered_if_stress']))
 assert r['actual_CNYm']==r['incremental_FCFF_CNYm']==U
print('Supplier staging, restrictions, delays, color, thresholds and A6 bridge passed')
assert stages(6400,1,.5,.5,.5,.5,.5,100)==[6400,3200,1600,800,400,200,100]
assert stages(100,U,1,1,1,1,1,0)==[U]*7
row=('lot1','pool1',30,29,25,40)
assert reconcile(40,[row],False)==reconcile(40,[],True)==(U,U)
assert reconcile(40,[row],True)==(25,15)
assert reconcile(20,[row],True)==(25,0)
assert reconcile(40,[row,('lot2','pool1',15,15,15,40)],True)==(40,0)
for x in [row,('lot2','pool1',20,20,20,40),('lot2','pool1',15,15,15,41)]:
 try:reconcile(40,[row,x],True)
 except ValueError:pass
 else:raise AssertionError('duplicate or cap violation missed')
print('Unknown propagation, disjoint lots, explicit zero, overlap and shared-pool controls passed')
with zipfile.ZipFile(P/'A3_model.xlsx') as z:
 names=[n.attrib['name'] for n in ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')]
 assert len(names)==14 and not any('externalLinks' in n for n in z.namelist())
 data={};count=0
 for i,name in enumerate(names,1):
  tab=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
  data[name]={}
  for c in tab.findall('.//{*}c'):
   assert c.get('t')!='e',(name,c.get('r'))
   if c.find('{*}f') is None:continue
   v=c.findtext('{*}v')
   assert v is not None and '#REF!' not in c.findtext('{*}f')
   count+=1;data[name][c.get('r')]=v
 assert data['Decision']['B10']=='4000000' and data['Decision']['H6']==U
 assert data['Coverage']['D13']==data['Cash']['D23']==data['Supply']['I13']==U
 assert data['Colors']['G6']=='9900' and close(data['Colors']['F10'],10*math.log10(1.4))
 for i,y in enumerate(years):
  assert close(data['Cash']['C'+str(i+6)],(dt.date(y,12,31)-dt.date(2026,12,19)).days/365)
 assert Counter(data['Checks']['D'+str(i)] for i in range(6,13))==Counter({'Pass':5,'Evidence pending':2})
 print('XLSX 14 tabs,',count,'cached formulas, no error cells, 5 arithmetic passes, 2 evidence checks pending')
if (P/'../../../AGENTS.md').exists():
 for row in read(P/'INPUTS.csv'):
  f=P/'../../..'/row['path']
  assert hashlib.sha256(f.read_bytes()).hexdigest()==row['sha256'],row['path']
 print('51 project inputs match recorded hashes')
print('PASS for mechanics and release scope. Actual residual remains unknown.')
