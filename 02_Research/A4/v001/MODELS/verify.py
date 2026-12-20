"""A4 static release and arithmetic checks. Run with Python 3.9+ from any directory.
Pass --write to regenerate A4 diagnostic CSVs. Never imports the held A3 coverage engine.
"""
from pathlib import Path
import csv, datetime as dt, hashlib, sys, zipfile, re
from xml.etree import ElementTree as ET
P=Path(__file__).resolve().parents[1]
R=P.parents[2]
E=P/'EXHIBITS'
T=R/'02_Research/A3/v001/EXHIBITS'
Q=R/'05_Quality_Control'
def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def checkfile(p,header,rows):
 data=[dict(zip(header.split(),map(str,r))) for r in rows]
 assert all(len(header.split())==len(r) for r in rows)
 if '--write' in sys.argv:
  with p.open('w',encoding='utf8',newline='') as f:
   writer=csv.DictWriter(f,fieldnames=header.split(),lineterminator='\n')
   writer.writeheader()
   writer.writerows(data)
 assert read(p)==data,p
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
manifest=read(Q/'INPUTS_A4_v001.csv')
assert len(manifest)==82
for entry in manifest:
 assert sha(R/entry['path'])==entry['sha256'],entry
print('PASS | 82 manifest hashes, launch inputs unchanged')
heat=read(T/'E3.9_heatmap.csv')
assert len(heat)==len({r['control_id'] for r in heat})==22 and all(r['A3_residual']=='Unknown' for r in heat)
req=read(T/'E3.10_decisions.csv')
assert len(req)==8 and all(x['parent_requirement']=='A-REQ-001' for x in req)
pairs={(x['market_scenario'],x['engineering_case']) for x in read(Q/'Release_A3_B3_v001/A3/scenario_map.csv')}
assert len(pairs)==9
scale=[]
grid=read(T/'E3.8_InnoLight.csv')
assert len(grid)==1215
for ar,s,n in [('09',1,[8,4,2]),('11',2,[8,4,4]),('08',3,[8]*3),('10',3,[8]*3),('04',3,[4]*3),('06',3,[4]*3)]:
 group=[r for r in grid if r['architecture']=='A2-AR-'+ar]
 assert len(group)==len({(r['market'],r['engineering'],r['year']) for r in group})==45
 for r in group:
  m,g=r['market'],r['engineering']
  assert (m,g) in pairs
  k=n[['ENG_DN','ENG_REF','ENG_UP'].index(g)]
  v={'DN':500000,'REF':1000000,'UP':2000000}[m]
  assert int(r['per_product'])==k and int(r['scenario_products'])==v and int(r['conditional_active_need'])==v*k
  assert r['actual_gap']==r['accessible']=='Unknown'
  if r['year']!='2027':continue
  # Price and demand are not calibrated by this scale-only example.
  for share in ([1,0.5] if ar=='09' else ['n/a']):
   ref=ar=='09'
   plan=720*10000 if ref else 'n/a'
   if ref:
    b=next(q for q in read(T/'E3.10_thresholds.csv') if q['year']==r['year'] and q['market']==m and q['engineering']==g and q['architecture']==r['architecture'] and q['event']==('On plan' if share==1 else 'Half reserved by others'))
    assert int(b['shifted_production'])==plan and int(b['min_other_good_units_if_ceiling_realizes'])==max(0,v*k-plan*share)
   scale.append([f'A3-REQ-{s:02}',r['id'],m,g,'2027',r['unit'],v,k,v*k,plan,share,round(v*k/(plan*share),8) if ref else 'n/a',int(max(0,v*k-plan*share)) if ref else 'n/a','Unknown','Unknown','A4-CLM-022|A4-CLM-003','A4-INT-04|A3-SRC-101','A4-ASM-009',r['assumptions'],'Normalized only. No stacking paths. Project comparison limited to hypothetical DR8.'])
checkfile(E/'E4.1_scale.csv','requirement_id inherited_row market engineering illustrative_year unit products sites_per_product active_sites assumed_project_chips fraction_remaining required_share_remaining min_other_sites_if_full_fit actual_coverage actual_gap claim_ids source_ids assumption_ids inherited_assumptions limit',scale)
print('PASS | 22 unknown, 8 hypotheses, 270 annual route cells across 9 pairs. 63 first-year sensitivities')
raw=next(x for x in read(T/'E3.10_color.csv') if x['architecture']=='A2-AR-11' and x['engineering']=='ENG_REF')
bins=[int(raw['bin_'+c]) for c in 'ABCD']
d=int(raw['modules'])
assert bins==[9900,10100,10000,10000] and d==10000 and int(raw['per_color'])==1
color=[]
for label,change in [('As supplied',[0,0,0,0]),('Add surplus color',[0,100,0,0]),('Split equally',[25]*4),('Add scarce color',[100,0,0,0]),('Swap B for A',[100,-100,0,0])]:
 post=[x+y for x,y in zip(bins,change)]
 sets=min([d]+post)
 color.append(['A3-REQ-02',label,*change,*post,sum(post),sets,sets-int(raw['complete_sets']),d-sets,'Unknown','A4-CLM-016','A4-INT-04','A4-ASM-008','One build, hypothetical approval and availability. Net of no scrap or spares. Each option resets to the starting mix.'])
assert [r[12] for r in color]==[0,0,25,100,100]
checkfile(E/'E4.1_color.csv','requirement_id case change_A change_B change_C change_D after_A after_B after_C after_D total_emitters complete_sets incremental_sets short_sets actual_exchange_right claim_ids source_ids assumption_ids scope',color)
# Fixed boundary examples only. No live lot joins or A3 repairs.
def change(q,add,k=4):return min(100,(q+add)//k)-min(100,q//k)
assert change(399,1)==1 and change(396,3)==0 and change(400,4)==0
approved=set(range(60))
timely=set(range(40,100))
assert len(approved & timely)==20
assert (max(0,60+60-100),min(60,60))==(20,60)
def reject_duplicates(rows):
 if len(set(rows))!=len(rows): raise ValueError('duplicate economic lot')
try:reject_duplicates(['same','same'])
except ValueError:pass
else:raise AssertionError
def valid_outcomes(total,permanent,delayed,covered,unaffected):
 parts=(permanent,delayed,covered,unaffected)
 return min(parts)>=0 and sum(parts)==total
assert valid_outcomes(100,0,10,20,70)
assert not valid_outcomes(100,100,0,100,0) and not valid_outcomes(100,100,10,-10,0)
assert 72000000*0.4==7200000+21600000
print('PASS | equal changes restore 0, 25 or 100. Static carry, set cap, overlap bounds, duplicate and exclusive outcome tests. W3 holds remain.')
date=dt.date(2026,12,19)
pv=[]
for rate in [.08,.10,.12,.15]:
 dfs=[]
 for y in range(2027,2032):
  days=(dt.date(y,12,31)-date).days
  dfs.append((1+rate)**(-days/365))
 assert (dt.date(2027,12,31)-date).days==377
 pv.append([rate,*[round(x,9) for x in dfs],round(sum(dfs),9),round(1/sum(dfs),9),round(1/dfs[0],9),round(dfs[0]-dfs[1],9),'A4-CLM-020','A4-INT-05','A4-ASM-006|A4-ASM-007','Per unit of net cash. No later flows or tax effects beyond those embedded. No price or probability implied.'])
checkfile(P/'MODELS/unit_thresholds.csv','annual_rate DF_2027 DF_2028 DF_2029 DF_2030 DF_2031 PV_per_annual_CNY annual_CNY_needed_per_t0_CNY CY27_only_needed_per_t0_CNY PV_of_one_CNY_moved_2028_to_2027 claim_ids source_ids assumption_ids limit',pv)
print('PASS | 4 dated annuity, single-year and catch-up thresholds')
domains={'claim_ids':('CLAIMS.csv','claim_id'),'source_ids':('SOURCES.csv','source_id'),'assumption_ids':('ASSUMPTIONS.csv','assumption_id')}
for col,(name,key) in domains.items():
 records=read(P/name)
 ids={r[key] for r in records}
 assert len(ids)==len(records)
 for file in list(E.glob('*.csv'))+[P/'CLAIMS.csv',P/'ASSUMPTIONS.csv',P/'DECISIONS.csv',P/'MODELS/unit_thresholds.csv']:
  for r in read(file):
   if col in r: assert r[col] and set(r[col].split('|'))<=ids,(col,file,r)
for f in E.glob('*.csv'):
 for row in read(f):
  assert all(row[k] for k in domains),f
  assert None not in row and all(v is not None for v in row.values())
for file,kind in [('CLAIMS','CLAIM'),('SOURCES','SOURCE'),('ASSUMPTIONS','ASSUMPTION'),('DECISIONS','DECISION')]:
 assert list(read(P/(file+'.csv'))[0])==list(read(R/'03_Registers'/(kind+'_REGISTER.csv'))[0])
for f,col,expected in [('E4.2_matrix','mechanism_id',15),('E4.1_tree','node',7)]:
 rows=read(E/(f+'.csv'))
 assert len(rows)==len({(r['requirement_id'],r[col]) for r in rows})==8*expected
 assert {r['requirement_id'] for r in rows}=={r['id'] for r in req}
assert set('|'.join(x['mechanism_ids'] for x in read(E/'E4.3_slide4.csv')).split('|'))=={f'M{i:02}' for i in range(15)}
for row in read(P/'SOURCES.csv'):
 if row['url']:assert row['publication_date'][:10]<='2026-12-19' and row['url'].startswith('https://')
 if row['local_path']:assert (R/row['local_path']).exists(),row
print('PASS | Four project schemas, ID links, dated public sources, 56 branches, 120 unique comparisons and slide coverage')
if (P/'MODELS/A4_thresholds.xlsx').exists():
 with zipfile.ZipFile(P/'MODELS/A4_thresholds.xlsx') as z:
  assert not any('externalLink' in name for name in z.namelist())
  cells={}
  for n in z.namelist():
   if re.match(r'xl/worksheets/sheet[0-9]+.xml$',n):
    tree=ET.fromstring(z.read(n))
    cells[n]={x.get('r'):x for x in tree.findall('.//{*}c')}
    assert not any(x.get('t')=='e' for x in cells[n].values())
  count=sum(x.find('{*}f') is not None for s in cells.values() for x in s.values())
  assert count>50
  print('PASS | workbook sheets',len(cells),'formulas',count,'no cached error or linked workbook')


  def cached(sheet,ref):
   return float(cells[f'xl/worksheets/sheet{sheet}.xml'][ref].find('{*}v').text)
  for i,r in enumerate(pv):
   for j,k in enumerate([0,6,7,8,9,1,5]):
    assert abs(cached(1,'ABCDEFG'[j]+str(17+i))-r[k])<1e-8
   for j in range(5):
    assert abs(cached(1,'CDEFG'[j]+str(25+i))-r[1+j])<1e-8
  for i,r in enumerate(color[1:]):
   assert cached(3,'F'+str(i+8))==r[11] and cached(3,'G'+str(i+8))==r[12]
  for col in 'BCDEFG':
   for rr in (9,10,11,12,13,14,15,19,20,21,22,23,24,25):
    cell=cells['xl/worksheets/sheet2.xml'].get(col+str(rr))
    assert cell is None or cell.find('{*}v') is None
  print('PASS | 48 financial and 8 physical Excel results agree, no commercial flow inputs supplied')
