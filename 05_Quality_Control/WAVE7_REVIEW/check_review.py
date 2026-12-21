from pathlib import Path
import math, csv, zipfile, hashlib, subprocess, itertools
from datetime import date
from decimal import Decimal as D
from collections import Counter, defaultdict
import argparse
from xml.etree import ElementTree as ET
d=Path('02_Research');q=Path('05_Quality_Control');w=q/'WAVE7_REVIEW';r=Path('03_Registers');h=q/'WAVE6_REVIEW';g=d/'Interim_Gap_Closing/v001/InnoLight_workpapers'
a,b,u,v,t=[d/x/'v001' for x in ('A6','B6','A5b','B5','A4')]
def rows(f):
 with open(f,encoding='utf-8-sig',newline='') as stream:return list(csv.DictReader(stream))
def key(f,col=None):return {x[col] if col else next(iter(x.values())):x for x in rows(f)}
def ex(x,name):return x/'EXHIBITS'/('E'+name+'.csv')
A=a/'A6_Economics.xlsx';B=b/'MODELS/B6_underwriting.xlsx'
def book(p):
 z=zipfile.ZipFile(p)
 strings=[''.join(t.text or '' for t in s.iterfind('.//{*}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))]
 out={}
 for i,sh in enumerate(ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet'),1):
  cells=out[sh.get('name')]={}
  for c in ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).findall('.//{*}c'):
   v=c.findtext('{*}v')
   if c.get('t')=='s':v=strings[int(v)]
   if c.get('t')=='inlineStr':v=''.join(t.text or '' for t in c.iterfind('.//{*}t'))
   cells[c.get('r')]=(v,c.findtext('{*}f'),c.get('t','n'))
 return out
# Reproduce from the root of InnoLight_InitialDD with Python 3.11+ and assertions enabled.
if not __debug__: raise RuntimeError("Run with assertions enabled")
ap=argparse.ArgumentParser()
ap.add_argument('--recalc',type=Path,help='directory of recalculated workbooks, same filenames')
ap.add_argument('--variants',type=Path,help='directory of recalculated stress.mjs fixtures')
ap.add_argument('--history',action='store_true',help='check hashes in a full Git checkout')
opts=ap.parse_args()
def check(x,y):
 assert math.isclose(float(x),float(y),abs_tol=1e-8,rel_tol=1e-10),(x,y)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def data(p,name):return rows(ex(p,name))
for p,n,k,count in [(a,60,5,73),(b,74,6,74)]:
 rec=rows(p/'repository/RECEIPTS.csv')
 assert len(rec)==k
 for y in rec:assert sha((p/y['matching_path_under_v001']).read_bytes())==y['sha256']
 with zipfile.ZipFile(next((p/'repository').glob('*.zip'))) as z:
  names=[j for j in z.namelist() if not j.endswith('/')]
  assert len(set(names))==len(names)==n
  for j in names:assert (p/j.removeprefix('v001/')).read_bytes()==z.read(j)
 manifest={y['path']:y['sha256'] for y in rows(p/'MANIFEST.csv')} if p==a else {k:v for v,k in (l.split(None,1) for l in (p/'SHA256SUMS.txt').read_text().splitlines())}
 assert len(manifest)==n-1
 for j,hashcode in manifest.items():assert sha((p/j).read_bytes())==hashcode
 inp=rows(p/'INPUTS.csv')
 assert len(inp)==count
 if opts.history:
  for y in inp:
   ref=y.get('source_commit',y.get('version'))
   if ref=='assignment/B5-v001':ref='b0deb1e2ae3160f3ee00e040ffbe44c3ad42e6a1'
   file=y.get('relative_path',y.get('path'))
   assert sha(subprocess.check_output(['git','show',ref+':'+file]))==y['sha256']
 print('PASS',p,k,'receipts',n,'archive members',len(manifest),'manifest digests',count,'inputs',('verified at cited commits' if opts.history else 'counted'))
for p,n in [(A,2888),(B,1177)]:
 wb=book(p)
 assert len(wb)==8
 if opts.recalc: other=book(opts.recalc/p.name)
 cnt=0
 for sheet,cells in wb.items():
  for addr,(val,f,ty) in cells.items():
   assert ty!='e'
   if f is None:continue
   cnt+=1
   assert val is not None and '#REF!' not in f
   if opts.recalc:
    new,nf,typ=other[sheet][addr]
    assert typ!='e' and nf is not None
    if val!=new:check(val,new)
 assert cnt==n
 print('PASS',p.name,cnt,'cached formulas, no stored errors', 'and all values tied to external recalculation' if opts.recalc else '(external recalculation skipped)')
assert book(A)['Quote']['B6'][0]=='Hold'
assert all(book(B)['Comparison']['E'+str(i)][0]=='Unknown' for i in range(6,10))
def unique(p,name,cols,n):
 z=data(p,name)
 assert len(z)==len({tuple(y[k] for k in cols.split()) for y in z})==n,(name,len(z))
 return z
T=date(2026,12,19)
def df(rate,year,lag=0):
 return (1+float(rate))**(-(((date(year,12,31) if year!=2026 else T)-T).days+lag)/365)
def ann(rt,first=2027,last=2031,lag=0):return sum(df(rt,j,lag) for j in range(first,last+1))
def pv(cf,rt):return sum(x*df(rt,2026+i) for i,x in enumerate(cf))
def pay(cf):
 bal=list(itertools.accumulate(cf))
 return next((str(i+2026) for i in range(len(cf)) if min(bal[i:])>=-1e-10),None)
rates=(.08,.1,.12,.15)
sc=key(ex(a,'6.1_scenarios'))
assert len(sc)==14
ledger=defaultdict(list)
for y in sorted(unique(a,'6.1_annual','case_id date',84),key=lambda j:j['date']):
 cid=y['case_id'];p=sc[cid]
 yr=date.fromisoformat(y['date']); i=yr.year-2026
 assert (yr-T).days==int(y['days'])
 live=0<i<=int(p['exposed_years'])
 cap=int(p['shared_test_cap'])
 swap=int(live and i<=int(p['swap_years']))*100
 new=int(live and i>int(p['s2_missed_years']))*int(p['s2_eligible_A'])
 base=9900 if live else 0
 for field,vv in [('S0_sets',base),('S1_sets',min(cap,base+swap)),('S2_sets',min(cap,base+new))]:check(y[field],vv)
 cash1=(min(cap,base+swap)-base)/100
 cash2=(min(cap,base+new)-base)/100
 loss=-(1-cash2)*int(p['unused_full_floor_cost']) if 0<i<=int(p['minimum_years']) else 0
 rev=ledger[cid][-1][:2] if i and int(p['catchup_next_year']) else (0,0)
 k=float(p['K_t0'])
 c1=cash1-rev[0];c2=cash2-rev[1]+loss-k*(i==0)+k*float(p['recovery_fraction_2028'])*(i==2)
 ledger[cid].append((cash1,cash2,c1,c2))
 for field,vv in [('S0_FCF_index',0),('S1_FCF_index',c1),('S2_FCF_index',c2),('S2_minus_S1',c2-c1),('unused_floor',loss)]:check(y[field],vv)
totals={}
for y in unique(a,'6.3_summary','case_id rate',56):
 cid=y['case_id'];rt=float(y['rate']);assert rt in rates
 one=[j[2] for j in ledger[cid]];two=[j[3] for j in ledger[cid]]
 delta=[r-l for l,r in zip(one,two)]
 vs={'S1':pv(one,rt),'S2':pv(two,rt),'S2-S1':pv(delta,rt)}
 totals[cid,rt]=vs
 for f,expected in [('S0_index',0),('S1_index',vs['S1']),('S2_index',vs['S2']),('S2_minus_S1',vs['S2-S1']),('S2_minus_better',vs['S2']-max(0,vs['S1']))]:check(y[f],expected)
 for tag,cf in [('S2',two),('delta',delta)]:
  check(y['peak_'+tag],max(0,-min(itertools.accumulate(cf))))
  assert y['sustained_payback_'+tag]==(pay(cf)+'-12-31' if pay(cf) else 'Beyond horizon'),(cid,tag,pay(cf),y['sustained_payback_'+tag])
  irr=y['XIRR_'+tag]
  if irr not in ('Undefined','Multiple sign changes. Suppressed'):check(pv(cf,float(irr)),0)
 assert y['actual_NPV']==y['actual_monthly_trough']=='Unknown'
bridge=defaultdict(float)
for y in unique(a,'6.2_waterfall','case_id rate comparison order',784):
 rt=float(y['rate']);k=y['case_id'],rt,y['comparison']
 check(y['opening_PV'],bridge[k]);amt=pv([float(y[j]) for j in ['t0','2027','2028','2029','2030','2031']],rt)
 check(y['signed_PV'],amt);bridge[k]+=amt;check(y['closing_PV'],bridge[k])
assert len(bridge)==168
for (cid,rt,path),amt in bridge.items():check(amt,totals[cid,rt][path])
for name,n in [('6.3_gross_grid',120),('6.3_grid',100),('6.3_thresholds',60),('6.3_delay',120),('6.3_recovery',20)]:
 z=data(a,name);assert len(z)==n
 for y in z:
  rt=float(y['rate']);f=df(rt,2027)
  if 'recovery' in name:check(y['PV_drag_if_fully_refunded'],1-df(rt,int(y['repayment_date'][:4])));continue
  yr=int(y.get('years',y.get('exposed_years')));u0=ann(rt,last=2026+yr)
  if 'gross' in name:
   check(y['S2_minus_S1'],u0*int(y['gross_S2_sets'])/100-f-1)
   check(y['minimum_whole_S2_sets'],math.floor(100*(1+f)/u0)+1)
  elif 'grid' in name:check(y['S2_edge_vs_matched_comparator'],u0*float(y['net_additional_share'])-1)
  elif 'thresholds' in name:
   check(y['annual_net_per_1m'],1/u0)
   check(y['after_tax_CNY_per_unit_to_cover_1m'],1e6/u0/int(y['paid_components_or_sets_per_year']))
  else:
   edge=ann(rt,2027+int(y['missed_S2_years']),2026+yr)-f-1
   check(y['advantage_after_K'],edge);assert y['strict_pass']==str(edge>0)
for y in unique(a,'6.3_duration','rate years',20):
 rt=float(y['rate']);fac=ann(rt,last=2026+int(y['years']));year1=df(rt,2027)
 check(y['gross_tie'],(1+year1)/fac);check(y['net_tie'],1/fac)
 check(y['K_tie_full_delivery'],fac-year1)
 check(y['gross_set_min'],math.floor(100*(1+year1)/fac)+1);check(y['net_set_min'],math.floor(100/fac)+1)
for y in unique(a,'6.3_matched_terms','stress rate minimum_years',40):
 rt=float(y['rate']);years=int(y['minimum_years'])
 n1,n2={'Persistent matched':(5,5),'Persistent swap expires':(1,5),'Normalizes immediately':(0,0),'Switch after one':(1,1),'S2 blocked':(1,0)}[y['stress']]
 unused=ann(rt,2027+n2,2026+years)
 val1=ann(rt,last=2026+n1);val2=ann(rt,last=2026+n2)-1-unused
 for col,value in [('S1_PV',val1),('S2_PV',val2),('edge',val2-val1),('unused_cost_PV',unused),('gross_exposure_max',1+max(0,years-n2))]:check(y[col],value)
print('PASS 20 gross and net duration boundaries and 40 matched commitments with and without minimum terms')
buy=unique(a,'6.1_buybacks','reported_trade',11)
assert sum(int(j['shares']) for j in buy)==882662 and sum(D(j['price_paid_CNY']) for j in buy)==D('401944718.94')
assert all(y['FCFF']==y['path_PV']=='Unknown' for y in unique(a,'6.1_unpriced','requirement case_id path period',2016))
assert all(y['actual_residual']=='Unknown' for y in data(a,'6.1_controls')+data(a,'6.1_requirements'))
print('PASS A6 independent rebuild of 84 annual rows, 56 comparisons including payback and numerical IRRs, 784 bridge steps, 420 reversal/threshold points, buyback sum and 2,016 unpriced records')
# B6: no revenue attribution in the normalized layer. The unit test spends 1 CNY m at t0.
price=1000*6.70269
start={'UP':2027,'REF':2028,'DN':2029,'FAIL':2032}
def testkey(yy,fields):
 return yy['scenario'],float(yy['rate']),int(yy[fields[0]]),yy['cadence'],float(yy[fields[1]])
paths=defaultdict(list)
for y in sorted(unique(b,'11.2_normalized','scenario rate annual_test_pairs cadence cash_fraction date',2304),key=lambda j:j['date']):
 k=testkey(y,('annual_test_pairs','cash_fraction'))
 scn,rt,qty,cad,pct=k
 yr=date.fromisoformat(y['date']).year
 qty0=qty if yr==start[scn] or (yr>start[scn] and cad=='annual') else 0
 raw=qty0*price/1e6
 cash=raw*pct-(yr==2026)
 paths[k].append(cash)
 for col,val in [('pairs',qty0),('module_positions',2*qty0),('buyer_reference_CNY_m',raw),('post_cost_cash_axis_CNY_m',raw*pct),('test_incremental_FCFF_CNY_m',cash),('discount_factor',df(rt,yr)),('PV_CNY_m',cash*df(rt,yr)),('cum_CF_CNY_m',sum(paths[k]))]:check(y[col],val)
 assert y['issuer_sales']==y['issuer_GP']==y['issuer_contribution']=='Unknown'
assert len(paths)==384
for y in unique(b,'11.3_payback','scenario rate links_per_active_year cadence incremental_cash_fraction',384):
 k=testkey(y,('links_per_active_year','incremental_cash_fraction'))
 cf=paths[k]
 assert len(cf)==6
 check(y['NPV_incl_t0_CNY_m'],pv(cf,k[1]))
 check(y['total_test_cash_less_K_CNY_m'],sum(cf))
 check(y['annual_peak_funding_CNY_m'],-min(itertools.accumulate(cf)))
 assert y['undiscounted_payback_year']==(pay(cf) or 'No recovery')
for y in unique(b,'11.3_heatmap','scenario rate incremental_pair_capture all_in_cash_fraction',576):
 v0=int(y['accessible_distinct_pairs_year'])*float(y['incremental_pair_capture'])*price*float(y['all_in_cash_fraction'])*ann(y['rate'],start[y['scenario']])/1e6-1
 check(y['delta_NPV_CNY_m'],v0);assert str(v0>0)==y['strict_positive']
for y in unique(b,'11.3_timing','rate first_FCFF',20):
 af=ann(y['rate'],int(y['first_FCFF']))
 check(y['annual_net_FCFF_CNY_m'],1/af);check(y['strict_pairs_per_year_at_full_reference'],math.floor(1e6/(af*price))+1)
for y in unique(b,'11.3_scale','rate first_cash cash_fraction_axis benchmark_lot_links',240):
 af=ann(y['rate'],int(y['first_cash']));pairs=math.floor(1e6/(af*price*float(y['cash_fraction_axis'])))+1
 check(y['min_pairs_per_year'],pairs);check(y['plugs_per_year'],2*pairs);check(y['min_whole_lots_per_year'],math.ceil(pairs/int(y['benchmark_lot_links'])))
for y in unique(b,'11.3_replication','rate start_year consecutive_distinct_100_pair_orders',60):
 first=int(y['start_year']);af=ann(y['rate'],first,first+int(y['consecutive_distinct_100_pair_orders'])-1)
 check(y['headroom_before_other_costs_CNY_m'],af*price/1e4-1);check(y['minimum_cash_per_pair_CNY'],1e4/af)
for y in unique(b,'11.3_fixed','rate first_receipt new_pairs_per_active_year',60):
 af=ann(y['rate'],int(y['first_receipt']));m=2*int(y['new_pairs_per_active_year'])
 check(y['required_CNY_per_module_per_CNY_m_entry'],1e6/af/m)
 check(y['additional_CNY_per_module_per_CNY_m_annual_fixed_from_2027'],1e6*ann(y['rate'])/af/m)
for y in unique(b,'11.3_terms','case rate path calendar_days',48):
 rt=float(y['rate']);days=int(y['calendar_days']);af=ann(rt,start[y['case']],lag=days)
 tail=df(rt,2031,days)*price/1e4
 check(y['PV_last_invoice_2032_CNY_m'],tail);check(y['PV_receipts_through_2031_CNY_m'],price*af/1e4-tail)
 check(y['gross_PV_less_K_including_tail_CNY_m'],price*af/1e4-1)
 check(y['min_annual_pairs_if_no_cost'],math.floor(1e6/(price*af))+1)
assert all(y['actual_PO']=='Unknown' for y in unique(b,'11.1_data','link_id scenario year',135))
assert all(y['net_revenue_CNY_m']=='Unknown' for y in unique(b,'11.1_path_link','link_id model scenario year',540))
assert all(y['delta_R']==y['delta_FCFF']==y['delta_vs_ALT_FCFF']=='Unknown' for y in unique(b,'11.2_data','record_id scenario date',576))
assert all(y['delta_NPV_vs_best_other']=='Unknown' for y in unique(b,'11.3_data','scenario path rate',64))
assert len(data(b,'11.1_admitted'))==0 and len(data(b,'11.4_open'))==12
print('PASS B6 independent rebuild of 2,304 cash rows, 384 returns, 576 heat cells, 20 timing, 240 quantities, 60 replication, 60 fixed and 48 settlement tests')
st=key(h/'STRUCTURES.csv');pop=key(h/'GB2_REVISIT.csv')
assert len(st)==12 and len(pop)==45
for y in unique(a,'6.1_structures','structure_id',12):
 orig=st[y['structure_id']]
 for c1,c2 in zip(['physical_path','group','requirement_id','mechanism','A6_import'],['path','group','requirement','mechanism','A6_import']):assert y[c1]==orig[c2],(c1,y[c1],orig[c2])
for y in unique(b,'11.1_population','opportunity_id',45):
 orig=pop[y['opportunity_id']]
 for col in ['project_ids','proposed_flag','G09_release','B6_import']:assert y[col]==orig[col],(col,y[col],orig[col])
gates=unique(b,'11.1_gates','opportunity_id gate_id',64)
assert Counter(y['rating'] for y in gates)=={'C':32,'U':29,'P':3}
assert all(y['rating']=='U' for y in gates if y['gate_id'] in ['G06','G07','G08'])
assert all(y['gate_id']=='G04' for y in gates if y['rating']=='P')
print('PASS Wave 6 identity, scope and release checks on 12 supplier structures and 45 purchases. Three G04 precedents, 24/24 G06 to G08 unknown. Zero live imports.')
for y in unique(b,'11.3_stress','stress rate',64):
 first=int(y['first_cash']) if y['first_cash']!='None' else 2032
 net=price/1e4*math.prod(float(y[c]) for c in ('residual_fraction','accessible_of_residual','delivery_or_position_factor','net_retention_index','FX_index')) if first<2032 else 0
 check(y['annual_cash_test_CNY_m'],net);check(y['NPV_test_CNY_m'],net*ann(y['rate'],first)-1)
print('PASS 64 commercial one-factor and combined stresses')
for x in rates:
 d1=df(x,2027);d2=df(x,2028);full=ann(x);late=ann(x,2028)
 print('Rate %2.0f%% | S2 min sets %d vs one-year S1 | S2 after 2 years lost %+.6f | B first 2028/29 CNY %.0f/%.0f | recurring pairs at 50%% net %d | 2 orders gross net of entry CNY %+.0f'%(100*x,math.floor(100*(1+d1)/full)+1,ann(x,2029)-1-d1,1e6/late,1e6/ann(x,2029),math.floor(2e6/late/price)+1,100*price*(d2+df(x,2029))-1e6))
assert len(rows(w/'FINDINGS.csv'))==5
assert len(rows(w/'RECONCILIATION.csv'))==16
assert len(rows(w/'PARTNER_DECISIONS.csv'))==13
assert all(x['approved_here']=='NO' for x in rows(w/'PARTNER_DECISIONS.csv'))
for name,base_files in [('CLAIM_SCOPE','CLAIMS'),('ASSUMPTION_SCOPE','ASSUMPTIONS'),('SOURCE_CROSSWALK','SOURCES')]:
 ids=[i for src in (a,b) for i in key(src/(base_files+'.csv'))]
 z=rows(w/(name+'.csv'))
 assert sorted(ids)==sorted(y[{'CLAIMS':'claim_id','ASSUMPTIONS':'assumption_id','SOURCES':'source_id'}[base_files]] for y in z)
for p in (a,b):
 for y in rows(p/'CLAIMS.csv'):assert set(y['source_ids'].split('|'))<=set(key(p/'SOURCES.csv'))
for file,orig in [('GA3_REQUIREMENTS',key(h/'GA2_REVISIT.csv')),('GA3_STRUCTURES',st),('GB3_PURCHASES',pop),('INTERIM_RECONCILIATION',key(r/'RESEARCH_GAP_REGISTER.csv'))]:
 output=key(w/(file+'.csv'))
 assert set(output)==set(orig) and len(rows(w/(file+'.csv')))==len(orig)
 for i,y in output.items():
  assert y['release']=='NO'
  if file=='INTERIM_RECONCILIATION':assert orig[i]['status']==y['prior_status']==y['recommended_status']
  if file=='GB3_PURCHASES':assert y['proposed_flag']==pop[i]['proposed_flag'] and y['G09_release']=='NO'
assert Counter(y['prior_status'] for y in output.values())=={'CLOSED':4,'OPEN':10,'PARTIAL':98}
assert sum(y['priority']=='High' and y['prior_status']!='CLOSED' for y in output.values())==39
print('PASS 43 claims, 60 cited source/control records, 32 assumptions, 112 interim dispositions, 8 requirements, 12 structures and 45 purchases. No release.')
if opts.variants:
 def fixture(name):
  test=book(opts.variants/(name+'.xlsx'))
  assert all(t!='e' for tab in test.values() for _,_,t in tab.values()),name
  src=book(A if name.startswith('A') else B)
  for sheet in src:
   for addr,(v,f,t) in src[sheet].items():
    if f is not None:assert test[sheet][addr][1]==f,(name,sheet,addr,f,test[sheet][addr][1])
  return test
 for name in ['tie','positive','floor','negative','blank','sign']:
  wb=fixture('A-'+name);qq=wb['Quote'];ready=name not in ('negative','blank')
  assert qq['B6'][0]==('Ready' if ready else 'Hold')
  if not ready:assert qq['F8'][0]=='Unknown'
  elif name=='tie':check(qq['F8'][0],0);assert qq['G8'][0]=='None'
  else:check(qq['F8'][0],df(.10,2027)-.5)
  print('A-'+name,'Quote B6/F8/G8',*[qq[c][0] for c in ['B6','F8','G8']], 'CONTROL EXCEPTION' if name in ['floor','sign'] else 'as expected')
 for name in ['internal','positive','case','excess','blank','sign','tail','float']:
  wb=fixture('B-'+name);cmp=wb['Comparison'];cash=wb['Cash']
  m1=2*df(.1,2028)-1;m2=1.6*df(.1,2028)-1
  if name=='internal':assert cmp['E9'][0]==cmp['G7'][0]=='Unknown'
  elif name in ['case','excess','blank']:assert cmp['E7'][0]==cmp['G7'][0]=='Unknown'
  else:
   if name=='sign':m1+=df(.1,2028);assert wb['Checks']['E21'][0]=='Pass'
   if name=='tail':m1-=1.5*df(.1,2033)
   if name=='float':check(cash['D75'][0],29);m1=.58*df(.1,2028)-1
   check(cmp['E7'][0],m1);check(cmp['G7'][0],m1-m2);check(cmp['H7'][0],min(m1,m1-m2))
  print('B-'+name,'Comparison E7/G7/H7',*[cmp[c][0] for c in ['E7','G7','H7']], 'CONTROL EXCEPTION' if name=='sign' else 'as expected')
 print('14 fixtures. Three unsafe control outcomes reproduced. These checks confirm the exceptions, not approval of live models.')
else:print('Optional workbook mutation tests skipped. See MODEL_VALIDATION.md and the archived run.')
