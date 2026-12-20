"""Offline cross-checks for the issued baseline. No third-party dependencies."""
from pathlib import Path
import csv,math,re,zipfile,xml.etree.ElementTree as ET
from collections import Counter
M=Path(__file__).resolve().parent
D=M.parent
E=D/'EXHIBITS'
def load(path):
 with open(path,encoding='utf-8-sig',newline='') as f:
  reader=csv.DictReader(f);r=list(reader)
  assert len(set(reader.fieldnames))==len(reader.fieldnames)
  assert all(None not in row and None not in row.values() for row in r),path
  return r
def key(rows,k):
 d={x[k]:x for x in rows}
 assert len(d)==len(rows) and '' not in d
 return d
sources=key(load(D/'SOURCES.csv'),'source_id')
claims=key(load(D/'CLAIMS.csv'),'claim_id')
assumptions=key(load(D/'ASSUMPTIONS.csv'),'assumption_id')
routes=key(load(E/'E3.4_data.csv'),'architecture_id')
points=key(load(E/'E3.5_data.csv'),'control_id')
assert len(routes)==27 and len(points)==22
assert len({r['url'] for r in sources.values()})==len(sources)
for i,r in sources.items():
 date=re.match(r'(\d{4}-\d\d(?:-\d\d)?)',r['publication_date'])[1]
 assert date<='2026-12-19' and r['url'].startswith('https://') and r['page_or_section'] and r['notes'],i
for f in D.rglob('*.csv'):
 for row in load(f):
  for col,v in row.items():
   for typ,reg in [('SRC',sources),('CLM',claims),('ASM',assumptions),('AR',routes),('CP',points)]:
    for found in re.findall('A2-'+typ+'-[0-9]+',v):assert found in reg,(f,col,found)
  for col,reg in [('source_ids',sources),('claim_ids',claims),('assumption_ids',assumptions)]:
   if col in row:assert all(s in reg for s in row[col].split('|')),(f,row[col])
levels=['necessity','exposure','substitution_difficulty','qualification_complexity','future_relevance','consequence']
assert all(r[l] in ['H','M','L','U'] for r in points.values() for l in levels)
assert {x['A1_matrix_id'] for x in points.values()}=={'A1-P%02d'%j for j in range(1,18)}
tree=key(load(E/'E3.6_tree.csv'),'branch_id')
covered=Counter()
for i,r in tree.items():
 code=i;visited=set()
 while code!='ROOT':
  assert code not in visited;visited.add(code);code=tree[code]['parent_id']
 covered.update(z for z in r['candidate_architectures'].split('|') if z)
assert set(covered)==set(routes) and set(covered.values())=={1}
cases=load(M/'case_inputs.csv')
annual=key(load(E/'E3.6_annual.csv'),'input_id')
assert len(annual)==405 and len(cases)==81
db={}
for r in cases:
 i,k=r['architecture_id'],r['scenario']
 l,g,h=[int(r[m]) for m in ['lanes_or_carriers','distinct_colors','factor']]
 v=(l*h if r['technology'] in ('LITE','ZR') else g*((l//g+h-1)//h))
 assert v==int(r['expected_active'])
 assert (i,k) not in db;db[i,k]=v
 for y in range(2027,2032):
  t=annual[f'{i}-{k}-{y}']
  assert int(t['active_per_product'])==v and int(t['year'])==y
  assert t['active_unit']==routes[i]['active_unit']
  assert all(t[m]=='Unknown' for m in ('die_count','gross_requirement','actual_mix','approval'))
  if r['outputs_per_ELS']!='N/A':assert int(t['modeled_ELS_per_dedicated_product'])==math.ceil(v/int(r['outputs_per_ELS']))
for i,r in routes.items():
 assert r['actual_InnoLight_BOM']=='Unknown'
 assert [db[i,k] for k in ['UP','REF','DN']]==[int(r[j]) for j in ['count_low','count_ref','count_high']]
assert [db['A2-AR-09',i] for i in ['DN','REF','UP']]==[8,4,2]
assert [db['A2-AR-11',i] for i in ['DN','REF','UP']]==[8,4,4]
P=load(E/'E3.6_power.csv')
for j,r in enumerate(P):
 assert int(r['feeds'])*int(r['fanout'])==32
 assert float(r['low_corner_loss_ceiling_dB'])==[-.5,0,2.5,3][j]
 assert float(r['min_attenuation_high_corner_dB'])==[.5,0,3.5,.5][j]
 assert math.isclose(float(r['nominal_mW_total_TPL2']),[798.105,800,1592.429,1596.21][j],abs_tol=.001)
splits=load(E/'E3.6_split.csv')
for r in splits:
 assert int(r['active_emitters'])*int(r['lanes_per_emitter'])==8
 delivered=10**(float(r['draft_OMAouter_min_dBm'])/10)
 budget=10*math.log10(float(r['assumed_hot_EOL_facet_mW'])/(int(r['lanes_per_emitter'])*delivered))
 assert abs(budget-float(r['max_combined_debit_dB']))<=.00051
def checkbook():
 # Inspect the exported caches, independent of the workbook calculation engine.
 with zipfile.ZipFile(M/'A2_sensitivity.xlsx') as z:
  t=[ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')) for i in range(1,4)]
  assert all(not x.findall('.//{*}c[@t="e"]') for x in t)
  assert all(x.findall('.//{*}f') for x in t)
  def val(j,addr):return float(t[j].find(f'.//{{*}}c[@r="{addr}"]/{{*}}v').text)
  for i,name in enumerate(routes,5):
   for j,k in zip('JKL',['DN','REF','UP']):assert val(0,j+str(i))==db[name,k]
  for i,r in enumerate(splits,5):
   for col,field in zip('GHI',['draft_OMAouter_min_dBm','ideal_split_dB','max_combined_debit_dB']):
    assert abs(val(1,col+str(i))-float(r[field]))<.00051
  for col,ratio in zip('ABC',[100/70,2,2*70/100]):
   assert math.isclose(val(1,col+'18'),10*math.log10(ratio))
  for i,r in enumerate(P,5):
   for col,field in zip('HIJ',['nominal_mW_total_TPL2','min_attenuation_high_corner_dB','low_corner_loss_ceiling_dB']):
    assert abs(val(2,col+str(i))-float(r[field]))<.00051
   status=t[2].find(f'.//{{*}}c[@r="K{i}"]/{{*}}v').text
   assert status==r['unregulated_static_window'].replace('Screen further','Check further')
  count=sum(len(x.findall('.//{*}f')) for x in t)
  assert count==3*len(routes)+3*len(splits)+3+4*len(P)
  return count
print('Verified',len(sources),'sources,',len(claims),'claims,',len(assumptions),'assumptions,',len(routes),'routes,',len(points),'control points,',len(annual),'annual rows,',checkbook(),'workbook formulas.')
migrations=key(load(E/'E3.6_migration.csv'),'switch_id')
assert len(migrations)==21
for _,r in migrations.items():
 a,b,c=r['old_route'],r['replacement_route'],r['case']
 assert routes[a]['nominal_Gbps']==routes[b]['nominal_Gbps']
 assert db[a,c]==int(r['removed_count']) and db[b,c]==int(r['added_count'])
 assert r['eligible_quantity']=='Unknown'
assert len(key(load(E/'E3.4_coherent_limits.csv'),'limit_id'))==20
assert len(key(load(M/'coverage_fields.csv'),'field_id'))==82
print('Verified route substitutions, coherent limits and coverage schema.')
