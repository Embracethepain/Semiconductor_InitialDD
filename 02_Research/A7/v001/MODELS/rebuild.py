"""One command from v001. Source workpapers stay unchanged."""
from plan import *
import math,datetime as dt,json,zipfile,xml.etree.ElementTree as ET
def data(k):return read('../../A6/v001/EXHIBITS/'+k+'.csv')
cases=[list(r.values())[:12] for r in data('E6.1_scenarios')]
cases=[[i,t,*map(int,v)] for i,t,*v in cases]
assert cases==json.loads(P('../../A6/v001/MODELS/cases.json').read_text())
common=[cl('14 15 17 27'),sr('I5 I12 I17 I18 I24 I25 I26 A7'),ass('6 7 8'),'Illustration only. Actual money, rights and volumes unknown.']
suffix=' claim_ids source_ids assumption_ids status'
write('MODELS/Cases.csv',list(data('E6.1_scenarios')[0])[:12]+suffix.split(),[i+common for i in cases])
dates=[dt.date(2026,12,19)]+[dt.date(y,12,31) for y in range(2027,2032)]
days=[(d-dates[0]).days for d in dates]
rates=[.08,.1,.12,.15]
bench={(r['case_id'],float(r['rate'])):r for r in data('E6.3_summary')}
base={(r['case_id'],r['date']):r for r in data('E6.1_annual')}
out=[]; pv=[];grid=[];check=[]
def match(a,b):assert abs(float(a)-float(b))<1e-10,(a,b)
for case in cases:
 i,t,e,w,delay,qty,cap,late,K,recover,yrs,floor=case
 v1=[];v2=[];old1=old2=unused=0
 for n,d in enumerate(dates):
  active=0<n<=e
  a,b,c,m=([9900,10100,10000,10000] if active else [0]*4)
  x=100 if active and n<=w else 0
  y=qty if active and n>delay else 0
  s0=min(a,b,c,cap);s1=min(a+x,b-x,c,cap);s2=min(a+y,b,c,cap)
  g1=(s1-s0)/100;g2=(s2-s0)/100
  # Stress on unused committed quantity in the synthetic fixed examples
  cost=(1-g2)*floor if 0<n<=yrs else 0
  unused+=cost
  k=K if n==0 else 0;back=K*recover if n==2 else 0
  f1=g1-old1*late;f2=g2-old2*late-k+back-cost
  v1.append(f1);v2.append(f2)
  record=base[i,d.isoformat()]
  for key,val in zip(['S0_sets','S1_sets','S2_sets','S1_FCF_index','S2_FCF_index'],[s0,s1,s2,f1,f2]):match(record[key],val)
  out.append([i,d,days[n],s0,s1,s2,g1,-old1*late,g2,-old2*late,-k,back,-cost,0,f1,f2,f2-f1,(1.1)**(-days[n]/365)]+common)
  old1,old2=g1,g2
 for r in rates:
  df=[(1+r)**(-j/365) for j in days]
  a1=sum(q*s for q,s in zip(v1,df));a2=sum(q*s for q,s in zip(v2,df));edge=a2-max(a1,0);peak=-min([0]+[sum(v2[:j+1]) for j in range(6)])
  for fld,val in zip(['S1_index','S2_index','S2_minus_better','peak_S2'],[a1,a2,edge,peak]):match(bench[i,r][fld],val)
  pv.append([i,t,r,0,a1,a2,a2-a1,edge,peak,K+unused, 'Fails economic test' if edge<=0 else 'Positive sensitivity only','Unknown']+common)
for r in rates:
 dfs=[(1+r)**(-d/365) for d in days[1:]]
 for n in range(1,6):
  factor=sum(dfs[:n]);gross=(1+dfs[0])/factor
  grossmin=math.floor(100*gross)+1
  for x in data('E6.3_gross_grid'):
   if float(x['rate'])==r and int(x['years'])==n:
    match(x['tie_fraction'],gross);match(x['minimum_whole_S2_sets'],grossmin);match(x['S2_minus_S1'],float(x['gross_S2_sets'])*factor/100-1-dfs[0]);check.append(x)
  grid.append([r,n,factor,dfs[0]-dfs[1],1/factor,gross,grossmin,'Impossible' if grossmin>100 else 'Within abstract block',factor-dfs[0],sum(dfs[2:n])-1-dfs[0]]+common)
assert len(check)==120 and len(pv)==56 and len(out)==84
write('EXHIBITS/E7.3_annual.csv','case_id date ACT_days S0_sets S1_sets S2_sets S1_gain S1_catchup_reversal S2_gain S2_catchup_reversal S2_outlay S2_refund S2_unused S0_delta S1_delta S2_delta S2_less_S1 DF10'+suffix,out)
write('EXHIBITS/E7.3_values.csv','case_id state rate S0_increment S1_PV S2_PV S2_less_S1 smaller_edge annual_peak_deficit_S2 K_plus_unused_nominal economic_test actual_CNYm'+suffix,pv)
write('EXHIBITS/E7.3_boundaries.csv','rate exposed_years annuity timing_only_27_vs_28 net_tie_per_unit gross_tie_fraction gross_whole_sets feasibility full_pre_K_room_vs_swap edge_after_two_missed_years'+suffix,grid)
checks=[]
def test(name,actual,expected,unit):
 assert actual==expected,(name,actual,expected)
 checks.append([name,actual,expected,unit,'Pass',cl('16 19 27'),sr('I4 I7 I17 I20 A7'),ass('4 7 12')])
def gap(a,b,c,d):
 if None in [a,b,c,d] or min(a,c)<0 or b<a or d<c:return 'Hold'
 lo=max(0,a-d);hi=max(0,b-c)
 return 'Close' if hi==0 else 'Investigate' if lo>0 else 'Hold'
for arr,res in [((10,20,20,25),'Close'),((10,20,9,15),'Hold'),((10,20,5,9),'Investigate'),((10,20,0,None),'Hold'),((2,1,1,1),'Hold')]:test('Need/cover bounds '+str(arr),gap(*arr),res,'disposition')
for a,x in [(399,1),(396,3)]:test('Partial stock '+str((a,x)),(a+x)//4-a//4,1 if a==399 else 0,'complete sets')
def joint(a,b):
 return 'Hold' if a is None or b is None else len(set(a)&set(b))
test('Shared 60 of 100 lots with two 60-unit flags, offset 40',joint(range(60),range(40,100)),20,'joint units')
test('No intersection certificate',joint(range(60),None),'Hold','illustrative policy')
for m in [9900,9940,9950,10000]:
 for x in [0,100]:test('B released '+str(x)+' with cap '+str(m),min(10000,10100-x,m)-min(9900,m),m-9900,'additional sets')
test('Noncarryable weekly match',min(100,0)+min(0,100),0,'modules')
test('Invalid annual proxy',min(100+0,0+100),100,'apparent modules')
def fee(h1,h2,cost,proof,liquid,independent):
 if None in [h1,h2,cost,proof,liquid,independent] or not proof or liquid<0 or not independent:return 'Hold'
 return 'Consider' if min(h1,h2)>cost else 'Reject'
for vals,expected in [((1,2,1,True,1,True),'Reject'),((2,2,1,True,1,True),'Consider'),((2,2,1,False,1,True),'Hold'),((2,2,1,True,-1,True),'Hold'),((2,2,1,True,1,False),'Hold'),((2,None,1,True,1,True),'Hold')]:test('Fee '+str(vals),fee(*vals),expected,'policy check')
test('Count residuals',sum(x['A3_residual']=='Unknown' for x in read('../../A3/v001/EXHIBITS/E3.9_heatmap.csv')),22,'controls')
test('Variants',len(data('E6.1_structures')),12,'variants')
test('Physical route count',len(set(x['physical_path'] for x in data('E6.1_structures'))),7,'routes')
test('Eligible',len(read('../../A5b/v001/EXHIBITS/E5.6_eligible.csv')),0,'rows')
test('Unpriced',sum(x['delta_FCFF_CNYm']=='Unknown' for x in read('../../A5b/v001/EXHIBITS/E5.6_annual.csv')),60,'structure-years')
test('Proposed internal hours',sum(int(x['G1_hour_ceiling']) for x in read('EXHIBITS/E7.2_resources.csv')),40,'hours')
for ix,r in enumerate(checks):
 if ix>=25:r[5:]=[cl('2 3 25'),sr('I6 I9 I10 A7'),ass('2 4')]
write('REVIEW/CHECKS.csv','test observed expected units result claim_ids source_ids assumption_ids',checks)
write('EXHIBITS/E7.2_peer.csv','record scenario physical_70mW_m physical_100mW_m physical_200mW_m physical_400mW_m chips_m weighted_m required_100mW_m credited_100mW_m'+suffix,[[i,desc,a,b,c,d,a+b+c+d,a+b+3*c+5*d,100,min(b,100),cl('10 11'),sr('29 30 31 A7'),ass('4 11'),'Illustrative mix only. 100m required is hypothetical, not a buyer order.'] for i,desc,a,b,c,d in [('P1','Issuer illustration',70,0,10,0),('P2','A7 equal weight alternative',0,100,0,0),('P3','A7 equal weight extreme',0,0,0,20)]])
write('EXHIBITS/E7.2_consideration.csv','tranche CNY_m share condition'+suffix,[[i,m,m/1520,c,cl('9 10'),sr('29 30 31'),ass('9'),'Original 3 Dec peer proposal, neither completion nor price benchmark'] for i,m,c in [(1,390,'Initial conditions including disclosures and applicable approvals'),(2,910,'Further documents, approvals and registration'),(3,220,'Additional FY27 adjusted audited sales > CNY1200m AND priority under separate supply terms. See pp.10–11 for waiver and full conditions.')]])
d={'cases':cases,'dates':[d.isoformat() for d in dates],'summary':[r[:10] for r in pv if r[2]==.1],'hours':[[r['function'],int(r['G1_hour_ceiling'])] for r in read('EXHIBITS/E7.2_resources.csv')],'sources':{r['source_id'][7:]:r['issuer']+' • '+r['title']+' ('+r['publication_date']+'), '+r['page_or_section']+' '+(r['url'] or r['local_path']) for r in read('SOURCES.csv')}}
P('MODELS/build.json').write_text(json.dumps(d,ensure_ascii=False))
print(len(checks),'checks plus 84 annual rows, 56 PVs and 120 boundaries')

write('DECISIONS.csv','decision_id assignment_id slide_ids decision_question alternatives preferred_or_conditional_action rationale claim_ids model_ids assumption_ids strongest_counterargument reversal_condition required_internal_evidence resource_or_capital_bound gate_id decision_status approved_by approval_date version',
 [[z['decision_id'],'A7','1|7|14',q,opts,z['recommendation'],why,z['claim_ids'],'A7-M01',z['assumption_ids'],opp,rev,z['next_record'],z['boundary'],gate,'PROVISIONAL','None','None','v001'] for z,(q,opts,why,opp,rev,gate) in zip(read('EXHIBITS/E7.3_decisions.csv'),[
 ('What to authorize now?','Monitor only or seek external rights','Residual need unknown','The slot may expire','Reuse equivalent owner work or stop at expiry','G1'),
 ('When to engage?','Stay internal or discuss a named lot','No contact basis yet','Delay can lose a slot','Prove a positive lower gap with affected accepted sets, cash loss and slack','G2'),
 ('When to pay for evidence?','Desk analysis or capped screen','No priced learning plan','Representative tests can be time critical','Show decision impact, rights, signed limits and funded failure','G3'),
 ('When to bind?','Amend, substitute, reserve or invest','No priced incremental right','Nonrenewing cover may strand profitable demand','Beat both comparators, pass all legal, operational and risk conditions','G5–7')])])
fields="""01~Procurement~Case key~One unique order line, customer token, entity, module revision, plant and delivery week. Reuse across A and B.
02~Legal~Authority~Approved scope, records custodian, signers, expiry, consent basis, internal restrictions.
03~Procurement~Last action time~Time zone and earliest of expiry less execution, freeze less approval path, and last intake less delivery path.
04~Account~Commercial need~Firm quantity by week, cancellation, acceptance, price, collection date, substitution, rebooking and latest recovery.
05~Engineering~Released part~Component code, exact revision, grade, wavelength, site, attached power plane, units per module, mixing rules and approved exception.
06~Quality~Release~Approved site, process, lot, serial set, customer sign-off reference, release date and process-change status.
07~Operations~Need low and high~Required good units for scoped order after yield and quantity reconciliation. Stage and loss counted once.
08~Procurement~Coverage ledger~Current call, PO, inventory, qualified receipts, credible plan, dates, fees paid or due and allowed exchanges. Link unique lot IDs.
09~Planning~Coverage low and high~Jointly eligible units net of senior claims, other builds, unavailable bins and line loss. Include partial stock once.
10~Planning~Residual range~L and U by bucket. Reconcile correlated shocks, date, supplier and customer limits. Hold if unresolved.
11~Operations~Sets before and after~Complete released modules at downstream bottleneck, before and after remedy by week. Document feasible carry and displacement.
12~Procurement~Alternatives~S0, new M01, timely independent substitute M02, proposed remedy, qualification path and each fallback deadline. Explain exclusions.
13~Account finance~Cash bridge~Incremental cash and tax by currency and date after catch-up reversal, lost margin, variable costs, replacement and other displaced orders.
14~Treasury~Current exposure~Payer, currency, existing invoices and deposits, owner of cash and evidence of headroom or missing limits. No inference from group balance.
15~Legal~Disposition~Operative shortage clause, priority, force majeure, remedy, clean information scope and route restrictions.
16~Coordinator~Return~Owner signatures, hours consumed, deadline, close or hold reason, unresolved evidence, next trigger and authority sought. Any later step needs separate approval."""
write('EXHIBITS/E7.1_order_file.csv','record_id owner field evidence_needed value evidence_reference signed_by as_of claim_ids source_ids assumption_ids status',
 [['A7-ORD-'+n,o,k,v,'Unknown','Unknown','Unknown','Unknown',cl('2 13 16 18 24'),sr('I4 I6 I7 I14 I17 A7'),ass('1 2 3 4 5 11'),'Proposed internal template'] for n,o,k,v in parse(fields)])
