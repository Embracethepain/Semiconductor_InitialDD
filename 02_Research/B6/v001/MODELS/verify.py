"""B6 v001 offline export validation. No access to company systems or search providers."""
from pathlib import Path
from datetime import date
import csv,math,zipfile,xml.etree.ElementTree as ET
P=Path(__file__).resolve().parents[1]
def read(name):
 with (P/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:
  return list(csv.DictReader(f))
def ex(n):return read('EXHIBITS/E11.'+n)
def equal(x,y):return math.isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-10)
def unique(rows,k):
 keys=[tuple(x[t] for t in k.split()) for x in rows]
 assert len(set(keys))==len(keys),k
def ids(f,k):
 r=read(f);unique(r,k);return {x[k] for x in r}
def contained(row,key,lookup):
 entries=set(row.get(key,'').split('|'))-{''};assert entries<=lookup,(key,entries-lookup)
checks=[]
def done(s):checks.append(s);print('PASS',s)
s=ids('SOURCES','source_id');c=ids('CLAIMS','claim_id');a=ids('ASSUMPTIONS','assumption_id')
su=ids('UPSTREAM_SOURCES','source_id')|s
for f in ['CLAIMS','ASSUMPTIONS','SLIDE_INPUTS','DECISIONS']:
 for x in read(f):
  for key,reg in [('source_ids',s),('claim_ids',c),('assumption_ids',a),('counterevidence_ids',c)]:contained(x,key,reg)
n=0
for f in sorted((P/'EXHIBITS').glob('*.csv')):
 with f.open(encoding='utf-8-sig',newline='') as data:
  for x in csv.DictReader(data):
   assert None not in x and None not in x.values(),f
   for key,reg in [('b6_source_ids',s),('b6_claim_ids',c),('b6_assumption_ids',a),('inherited_source_ids',su),('source_ids',su)]:contained(x,key,reg)
   assert all(x['b6_'+key+'_ids'] for key in ['source','claim','assumption'])
   n+=1
done(f'{n} exhibit rows, {len(s)} direct sources/controls, {len(c)} claims and {len(a)} assumptions. B6 IDs and inherited source locators resolve.')
pop=ex('1_population');unique(pop,'opportunity_id');assert len(pop)==45
assert len(set(i for x in pop for i in x['project_ids'].split('|')))==46
assert all(x['G09_release']==x['B6_import']=='NO' for x in pop)
assert len(ex('1_excluded'))==7 and len(ex('1_children'))==14 and len(ex('1_admitted'))==0
ac=ex('2_accounts');unique(ac,'account_id');assert len(ac)==8
assert {x['account_id'][-3:] for x in ac if x['gate_vector'][3]=='P'}=={'019','008','015'} and all(x['gate_vector'].endswith('UUU') for x in ac)
l=ex('1_links');z=ex('1_data');r=ex('2_routes');u=ex('1_path_link');v=ex('2_data')
for group,keys,total in [(l,'link_id',9),(z,'link_id scenario year',135),(r,'account_id model_id',32),(u,'unique_key',540),(v,'record_id scenario date',576)]:
 unique(group,keys);assert len(group)==total
assert set(x['route_id'] for x in u)==set(x['record_id'] for x in r)==set(x['record_id'] for x in v)
assert all(x['net_revenue_CNY_m']==x['net_ASP_CNY']==x['incremental_units']=='Unknown' for x in u)
assert all(x['delta_FCFF']==x['delta_R']==x['delta_contribution']=='Unknown' for x in v)
assert all(x[k]=='Unknown' for x in r for k in list(x)[33:65])
assert len(ex('4_data'))==31 and all(x['result']=='PASS' for x in ex('4_data'))
assert len(ex('4_open'))==12 and all(x['result']=='OPEN' for x in ex('4_open'))
done('Purchase identity, gates, complete panels and unknown-value preservation. 31 snapshot checks and 12 open evidence controls.')
def disc(rate,dt):return math.exp(-math.log1p(rate)*(dt-date(2026,12,19)).days/365)
def D(rate,yr):return math.fsum(disc(rate,date(i,12,31)) for i in range(yr,2032))
for x in ex('3_timing'):
 f=D(float(x['rate']),int(x['first_FCFF']));assert equal(x['annual_net_FCFF_CNY_m'],1/f)
for x in ex('3_fixed'):
 F=D(float(x['rate']),2027);d=D(float(x['rate']),int(x['first_receipt']));q=int(x['new_pairs_per_active_year'])
 assert equal(float(x['max_annual_fixed_CNY_m_from_2027_at_full_reference_after_unit_entry'])*F+1,q*.00670269*d)
 assert equal(float(x['additional_CNY_per_module_per_CNY_m_annual_fixed_from_2027'])*2*q*d/1e6,F)
for x in ex('3_replication'):
 y=int(x['start_year']);ff=sum(disc(float(x['rate']),date(i,12,31)) for i in range(y,y+int(x['consecutive_distinct_100_pair_orders'])))
 assert equal(x['headroom_before_other_costs_CNY_m'],ff*.670269-1)
for x in ex('3_scale'):
 f=D(float(x['rate']),int(x['first_cash']));n=int(x['min_pairs_per_year']);q=int(x['benchmark_lot_links']);cash=float(x['link_cash_CNY'])
 assert (n-1)*f*cash<=1e6<n*f*cash and math.ceil(n/q)==int(x['min_whole_lots_per_year'])
for x in ex('3_terms'):
 assert equal(float(x['PV_receipts_through_2031_CNY_m'])+float(x['PV_last_invoice_2032_CNY_m'])-1,x['gross_PV_less_K_including_tail_CNY_m'])
for x in ex('3_company'):
 assert equal(float(x['operating_cash'])-float(x['long_lived_asset_purchases']),x['proxy'])
 assert int(float(x['sales'])/10000/.00670269)+1==int(x['strict_pairs_for_1bp_if_full_reference_sales'])
done('ACT/365, 60 fixed and 60 repeat tests, 240 minimum quantities, 48 payment tails and reported scale.')
runs=ex('2_normalized');cas=ex('3_payback');assert len(runs)==2304 and len(cas)==384
for j,x in enumerate(cas):
 bal=0;pv=0;repay='No recovery'
 for m in runs[j*6:j*6+6]:
  assert x['scenario']==m['scenario'] and m['issuer_sales']==m['issuer_GP']==m['issuer_contribution']=='Unknown'
  day=date.fromisoformat(m['date'])
  cf=int(m['module_positions'])*.003351345*float(m['cash_fraction'])-float(m['incremental_upfront_CNY_m'])
  bal+=cf;pv+=cf*disc(float(x['rate']),day)
  if bal>=0 and repay=='No recovery':repay=str(day.year)
  assert equal(m['cum_CF_CNY_m'],bal)
 assert equal(pv,x['NPV_incl_t0_CNY_m']) and repay==x['undiscounted_payback_year']
assert len(ex('3_data'))==len(ex('3_stress'))==64
hm=ex('3_heatmap');assert len(hm)==576
for h in hm:
 d=D(float(h['rate']),{'DN':2029,'REF':2028,'UP':2027,'FAIL':2032}[h['scenario']])
 assert equal(h['delta_NPV_CNY_m'],.670269*d*float(h['incremental_pair_capture'])*float(h['all_in_cash_fraction'])-1)
done('Rebuilt every normalized cash flow, cumulative payback, NPV and 576 heat map cells.')
book=P/'MODELS/B6_underwriting.xlsx'
with zipfile.ZipFile(book) as zipf:
 assert zipf.testzip() is None
 tabs=[x.get('name') for x in ET.fromstring(zipf.read('xl/workbook.xml')).findall('.//{*}sheet')]
 assert len(tabs)==8
 assert not any('externalLinks/' in f or f.endswith('vbaProject.bin') for f in zipf.namelist())
 cells={};count=0
 for i,t in enumerate(tabs,1):
  sheet=ET.fromstring(zipf.read('xl/worksheets/sheet%d.xml'%i));assert sheet.find('.//{*}pane') is not None
  for x in sheet.findall('.//{*}c'):
   assert x.get('t')!='e',(t,x.get('r'))
   fn=x.find('{*}f')
   if fn is None:continue
   count+=1
   assert '#REF!' not in fn.text and x.findtext('{*}v')
   cells[t,x.get('r')]=x.findtext('{*}v')
 assert count==1177,count
 assert all(cells['Checks','D'+str(k)]=='Pass' for k in range(6,17))
 assert all(cells['Comparison','E'+str(k)]=='Unknown' for k in range(6,10))
 for k,y in enumerate([45,38,7,0,8,9]):assert equal(cells['Decision',chr(65+k)+'7'],y)
 for n,y in enumerate([1,1/D(.1,2028),52,1/(.670269*D(.1,2028)),.3351345*D(.1,2028)-1,.670269*disc(.1,date(2028,12,31))-1],11):assert equal(cells['Decision','B'+str(n)],y)
 for x in ex('3_timing'):
  addr=chr(66+int(x['first_FCFF'])-2027)+str(19+[.08,.1,.12,.15].index(float(x['rate'])))
  assert equal(cells['Threshold',addr],x['annual_net_FCFF_CNY_m'])
 axes=[0,.1,.25,.5,.75,1]
 for x in hm:
  if x['scenario']=='REF' and float(x['rate'])==.1:
   addr=chr(66+axes.index(float(x['incremental_pair_capture'])))+str(27+axes.index(float(x['all_in_cash_fraction'])))
   assert equal(cells['Threshold',addr],x['delta_NPV_CNY_m'])
 for i,x in enumerate(ex('1_designs'),6):assert equal(cells['Architecture','L'+str(i)],x['positions'])
done(f'Workbook ZIP, eight tabs, {count} formulas and caches, eleven controls, no stored errors, headline, 20 timing, 36 heat and eight structural cells.')
print('All offline checks passed. Commercial evidence remains open.')
