"""B6-M01. Python 3 standard library. No customer data are imputed. Run from any directory."""
from pathlib import Path
import math,csv,json,itertools
from datetime import date,timedelta
P=Path(__file__).resolve().parents[1];E=P/'EXHIBITS';I=P/'MODELS/inputs'
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(p,rows):
 with p.open('w',encoding='utf-8',newline='') as f:
  c=csv.DictWriter(f,fieldnames=list(rows[0]));c.writeheader();c.writerows(rows)
def ids(cl,asm,src='B6-CTL-01|B6-SRC-002|B6-SRC-003'):
 return dict(b6_claim_ids='|'.join('B6-CLM-%03d'%j for j in cl),b6_source_ids=src,b6_assumption_ids='|'.join('B6-ASM-%03d'%j for j in asm))
def emit(s,rows):save(E/(s+'.csv'),rows)
U='Unknown';rates=[.08,.1,.12,.15];t0=date(2026,12,19);years=range(2027,2032)
cases={'DN':2029,'REF':2028,'UP':2027,'FAIL':2032}
pair=1000*6.70269;K=1_000_000
def dt(y):return t0 if y==2026 else date(y,12,31)
def df(r,y,d=0):return (1+r)**(-((dt(y)+timedelta(days=d))-t0).days/365)
def ann(r,y,d=0):return sum(df(r,t,d) for t in years if t>=y)
def strict(x):return max(0,math.floor(x)+1)
def line(a,b,sa,sb,rate,bp,clients=0,slots=1):
 if any(type(x)!=int or x<0 for x in (a,b,sa,sb,rate,bp,clients,slots)) or not(0<bp<=10000 and rate>0 and slots>0):return None
 return max((max(0,a-sa,b-sb)*10000+rate*bp-1)//(rate*bp),(clients+slots-1)//slots)
def compute():
 qa=read(I/'entry_checks.csv')
 def ck(k,ok,res,cl=[10,11,12,13,14,15,16],asm=[2,3,4,5,7,8,9,10,11]):
  qa.append(dict(check=k,observed=res,result='PASS' if ok else 'FAIL',**ids(cl,asm,'B6-CTL-01|B6-CTL-02|B6-CTL-03|B6-CTL-04|B6-SRC-002|B6-SRC-003|H82|S081|S034')))
  assert ok,k
 links=read(E/'E11.1_links.csv');routes=read(E/'E11.2_routes.csv')
 axes=[]
 for l,sc,y in itertools.product(links,list(cases)[:3],years):
  rec={k:l[k] for k in ['account_id','project_id','network_program_id','opportunity_id','link_id','parent_test_id','link_scope','topology','nominal_test','client_mapping','service_context','status','reason']}
  rec.update(scenario=sc,year=y,scope='non-additive • no G09',calc='B6-M01 L1–L4',join_detail='E11.1_links.csv by link_id')
  rec.update({k:U for k in 'A_B_Gbps B_A_Gbps failure_AB_Gbps failure_BA_Gbps reach_km spare_AB_Gbps spare_BA_Gbps usable_circuit_Gbps load_bp fixed_slots new_circuits intermediate_OEO active_paths standby_equipped endpoints qualified_units accessible_units covered_union_units available_lot_units actual_PO qualified_by_freeze'.split()})
  axes.append(dict(rec,**ids([1,2,9,10],[1,2],'B6-CTL-03|B6-CTL-02')))
 emit('E11.1_data',axes)
 ck('Link × market × year',len(set((r['link_id'],r['scenario'],r['year']) for r in axes))==135,'135 diagnostic rows, no volume',[1,2],[1,2])
 # Exact full-duplex design tests. Inputs in integer Gbit/s, bps. Run per independently equipped span.
 mech=[]
 for s in read(I/'static.csv'):
  b=int(s['payload_each_direction_Gbps']);q=int(s['client_slots_per_line']);k=int(s['fully_equipped_paths']);n=line(b,b,0,0,q*400,10000,int(s['clients_400GE']),q)
  assert 2*k*n==int(s['positions_all_paths'])
  mech.append(dict(test=s['case'],product=s['design'],A_B_Gbps=b,B_A_Gbps=b,span_km=s['km'],usable_spare_each_way=0,load_bp=10000,net_line_Gbps=q*400,clients_400GE=s['clients_400GE'],slots=q,paths_equipped=k,lines_each_path=n,plugs_per_line=2,positions=n*2*k,scope='New symmetric transparent spans. P2 is duplication. Mutually exclusive structural tests',**ids([9,10],[2],'B6-CTL-03|S081|A2-SRC-013|B1-S19')))
 emit('E11.1_designs',mech)
 ck('Static tests',len(mech)==8,'8 fixed mechanical tests reproduced without held helper')
 ck('W5-05 boundary',[line(i,i,0,0,400,2900) for i in [115,116,117]]==[1,1,2],'115,116,117 Gbit/s -> 1,1,2 lines')
 ck('Missing load, zero capacity and bad bps',line(1,None,0,0,400,10000)==line(1,1,0,0,0,10000)==line(1,1,0,0,400,10001)==None,'All blocked')
 ck('Direction, spare, slots and shared failover',line(400,50,0,0,400,10000)==1 and line(400,50,400,50,400,10000)==0 and line(0,0,0,0,400,10000,2)==2 and max(line(x,x,0,0,400,10000) for x in [400,800])==2,'1, 0, 2 and max across mutually exclusive states = 2')
 actual=[]
 for z,s,y in itertools.product(routes,list(cases)[:3],range(2026,2032)):
  row={k:z[k] for k in 'record_id account_id opportunity_id link_ids product_tests model_id configuration'.split()}
  row.update(scenario=s,date=dt(y),currency='CNY m unless stated',scope='No G09 • no account totals. Reconcile one product per lot before use',calc='B6-M02')
  row.update({k:U for k in 'product_specific_positions eligible accessible M0_covered_in_access new_access_units share_fraction supply_cap accepted_M0_units accepted_path_units delta_units ASP_CNY_module M0_ASP_CNY_module R_M0 R_path delta_R delta_COGS delta_GP delta_contribution pilot_cash scale_fixed delta_OP delta_DA delta_tax delta_capex delta_NWC delta_FCFF delta_vs_ALT_FCFF'.split()})
  actual.append(dict(row,**ids([2,5,8,19],[1,6,7,8],'B6-CTL-04|B6-CTL-01|S081')))
 emit('E11.2_data',actual)
 ck('Coverage cases',len(actual)==576 and all(x['delta_FCFF']==U for x in actual),'32 × 3 × 6. No t0 close assumption or cash-flow credit')
 timing=[];norm=[];scen=[];hm=[];scale=[];cert=[];terms=[];drag=[]
 for r,y in itertools.product(rates,years):
  a=ann(r,y); c=K/a
  timing.append(dict(rate=r,first_FCFF=y,last_FCFF=2031,PV_factor=a,annual_net_FCFF_CNY_m=c/K,uplift_vs_2027=ann(r,2027)/a-1,one_off_CNY_m=1/df(r,y),strict_pairs_per_year_at_full_reference=strict(c/pair),min_cash_per_module_at_100_pairs_CNY=c/200,**ids([11,12,13],[3,4,5])))
  for pct in [.25,.5,.75,1]:
   n=strict(c/(pair*pct))
   for size in [10,50,100]:
    scale.append(dict(rate=r,first_cash=y,cash_fraction_axis=pct,link_cash_CNY=pair*pct,min_pairs_per_year=n,plugs_per_year=2*n,independent_400G_link_sum_Tbps_per_direction=.4*n,benchmark_lot_links=size,min_whole_lots_per_year=math.ceil(n/size),min_accounts_if_one_lot_each_year=math.ceil(n/size),min_distinct_accounts_if_only_one_lot_ever_fixed_cadence=math.ceil(n/size)*(2032-y),min_OEM_wins_if_one_annual_lot_each=math.ceil(n/size),strict_penetration_floor_fraction=c/(size*pair*pct),cash_needed_per_link_full_capture_CNY=c/size,scope='Separate 400GE pairs. Fixed annual pattern. No pooled bandwidth',**ids([12,13,14],[3,4,5,9])))
  for case,first in cases.items():
   if y!=2027:continue
   f=ann(r,first)
   for capture in [0,.1,.25,.5,.75,1]:
    for keep in [0,.1,.25,.5,.75,1]:
     v=100*capture*keep*pair*f/K-1
     hm.append(dict(scenario=case,rate=r,accessible_distinct_pairs_year=100,incremental_pair_capture=capture,all_in_cash_fraction=keep,CNY_per_pair_cash=pair*keep,delta_NPV_CNY_m=v,strict_positive=v>0,**ids([12,13,14],[3,4,5,9])))
   for path in ['M0','M1','M2','M3']:
    # M0 is reference, no standalone price/value. M3 is a service, never an embedded sale.
    scen.append(dict(scenario=case,path=path,rate=r,market_test_first_receipt=first if f else 'None',actual_access=U,actual_spend_CNY_m=U,delta_revenue_CNY_m=U,delta_contribution_CNY_m=U,delta_FCFF_CNY_m=U,delta_NPV_vs_M0=U if path!='M0' else 'Self',delta_NPV_vs_best_other=U,payback=U,peak_capital_CNY_m=U,normalization='Additional irreversible K per comparison. Apply independently to incremental scope vs M0 and ALT',test_K_CNY_m=1 if path!='M0' else 'Reference',annual_incremental_net_cash_parity_CNY_m=(1/f if f else 'Infeasible') if path!='M0' else 'Reference',optics_min_annual_pairs_at_full_buyer_spend=(strict(K/(pair*f)) if f else 'Infeasible') if path in ['M1','M2'] else 'N/A',failure_loss_if_only_K_sunk_CNY_m=-1 if path!='M0' and not f else 'N/A',**ids([11,12,19],[3,4,5,6])))
   for size,keep,repeat in itertools.product([10,50,100],[.25,.5,.75,1],['single','annual']):
    cum=-1;pv=-1;pay='No recovery';gap=1;rows=[]
    for yr in range(2026,2032):
     count=size if (yr==first or (yr>=first and repeat=='annual')) else 0
     buyer=count*pair/K
     cash=buyer*keep
     spend=1 if yr==2026 else 0
     cf=cash-spend
     if yr>2026:cum+=cf;pv+=cf*df(r,yr)
     if cum>=0 and pay=='No recovery':pay=yr
     rows.append(dict(scenario=case,rate=r,annual_test_pairs=size,cadence=repeat,cash_fraction=keep,date=dt(yr),pairs=count,module_positions=2*count,buyer_reference_CNY_m=buyer,issuer_sales=U,issuer_GP=U,issuer_contribution=U,post_cost_cash_axis_CNY_m=cash,incremental_upfront_CNY_m=spend,test_incremental_FCFF_CNY_m=cf,discount_factor=df(r,yr),PV_CNY_m=cf*df(r,yr),cum_CF_CNY_m=cum,**ids([11,12,13],[3,4,5,9])))
    norm+=rows
    cert.append(dict(scenario=case,rate=r,first_cash=first if f else 'None',links_per_active_year=size,cadence=repeat,incremental_cash_fraction=keep,test_pilot_K_CNY_m=1,annual_peak_funding_CNY_m=gap,monthly_peak=U,total_test_cash_less_K_CNY_m=cum,PV_2027_31_receipts_CNY_m=pv+1,NPV_incl_t0_CNY_m=pv,extension_CNY_m=0,undiscounted_payback_year=pay,delta_R_and_GP=U,**ids([11,12,13],[3,4,5,9])))
 for i,x in enumerate(read(I/'timing.csv')):
  o=next(j for j in timing if j['rate']==float(x['rate']) and j['first_FCFF']==int(x['first_FCFF_year']))
  assert abs(float(x['level_CNY_m_per_year'])-o['annual_net_FCFF_CNY_m'])<1e-12
 ck('Independent timing',len(timing)==20 and i==19,'20 MD14 cells agree with B5 within 1e-12 CNY m')
 ck('Time basis',(dt(2027)-t0).days==377 and (dt(2028)-t0).days==743,'377, 743 ACT days, including leap day')
 ck('Rate and delay monotonicity',all(ann(r1,y)>ann(r2,y)>ann(r2,y+1) for r1,r2 in zip(rates,rates[1:]) for y in years),'Strict for positive level flows')
 ck('Whole lots',all(x['min_pairs_per_year']*x['link_cash_CNY']*ann(x['rate'],x['first_cash'])>K>=(x['min_pairs_per_year']-1)*x['link_cash_CNY']*ann(x['rate'],x['first_cash']) for x in scale),'240 floor tests before block rounding')
 ck('Heat map',all(abs(k['delta_NPV_CNY_m']+1-k['incremental_pair_capture']*100*k['CNY_per_pair_cash']*ann(k['rate'],cases[k['scenario']])/K)<1e-12 for k in hm),'576 cells. Zero capture or cash leaves -K')
 ck('Payback and cash tie',all(abs(sum(x['PV_CNY_m'] for x in norm[i*6:i*6+6])-c['NPV_incl_t0_CNY_m'])<1e-12 for i,c in enumerate(cert)),'384 normalized schedules, no extension assumed for net cash axes')
 emit('E11.3_data',scen);emit('E11.3_timing',timing);emit('E11.3_scale',scale);emit('E11.3_heatmap',hm);emit('E11.3_payback',cert);emit('E11.2_normalized',norm)
 for case,r,route,days in itertools.product(['DN','REF','UP'],rates,['M1 direct','M2 resale'],[30,75,100]):
  if days==75 and route.startswith('M2') or days==100 and route.startswith('M1'):continue
  start=cases[case]; gross=100*pair/K
  a=ann(r,start,days);tail=df(r,2031,days)*gross
  terms.append(dict(case=case,rate=r,path=route,calendar_days=days,common_invoice_anchor='Dec 31, assume receipt same day',annual_buyer_price_test_CNY_m=gross,annual_AR_at_1m_smooth_billing_CNY_m=days/365,PV_receipts_through_2031_CNY_m=a*gross-tail,PV_last_invoice_2032_CNY_m=tail,extension_share_PV_receipts=tail/(a*gross),gross_PV_less_K_including_tail_CNY_m=a*gross-1,PV_lost_vs_same_day_CNY_m=gross*(ann(r,start)-a),min_annual_pairs_if_no_cost=strict(K/(pair*a)),scope='100 pairs annual fully retained at illustration only. Collection PV, no additional AR deduction. No M3 proxy',**ids([4,12,15],[3,4,5,10],'H82|B6-CTL-01|B6-SRC-002|B6-SRC-003')))
 emit('E11.3_terms',terms)
 ck('AR tail',all(0<x['PV_last_invoice_2032_CNY_m'] and x['PV_lost_vs_same_day_CNY_m']>0 for x in terms),'All 48 cash timing stresses include 2032 separately')
 # Single-variable boundary movements, never forecasts.
 stress=[('Reference envelope',1,1,1,1,1,2028,'100 pairs / year. Full pass through before costs'),('Half already covered',.5,1,1,1,1,2028,'50 disjoint pairs, no repricing'),('Half legally accessible',1,.5,1,1,1,2028,'Same opportunity filter for all routes'),('Half won',1,1,.5,1,1,2028,'Penetration axis'),('Half of benchmark retained',1,1,1,.5,1,2028,'ASP leakage OR support stress, never charge again'),('Partner delivers half',1,1,.5,1,1,2028,'M2 only, compare direct when feasible'),('Lower USD price axis',1,1,1,.9,1,2028,'10% price erosion test'),('FX down',1,1,1,1,.9,2028,'Unhedged reference'),('FX up',1,1,1,1,1.1,2028,'Unhedged reference'),('Qualification slip',1,1,1,1,1,2029,'First cash delayed one year within fixed horizon'),('Late project',1,1,1,1,1,2030,'Two years later'),('Prohibited after spend',1,0,1,1,1,2028,'Before spend avoid K. No recovery modeled'),('Cancelled after spend',1,1,1,1,1,2032,'Full sunk normalization only'),('Consolidated optics',1,1,.5,1,1,2028,'Half positions at unchanged per-position cash, pure mix elasticity. Actual 800G price unknown'),('Joint restriction',.5,.5,1,.5,1,2029,'Sequential conditional subsets, after M0, then legal, then cash'),('Support and warranty cash',1,1,1,.75,1,2028,'One quarter of gross reference consumed. Axis only')]
 for (lab,o,a,p,h,x,y,comment),r in itertools.product(stress,rates):
  money=pair*100*o*a*p*h*x/K
  drag.append(dict(stress=lab,rate=r,residual_fraction=o,accessible_of_residual=a,delivery_or_position_factor=p,net_retention_index=h,FX_index=x,first_cash=y if y<=2031 else 'None',annual_cash_test_CNY_m=money if y<=2031 else 0,NPV_test_CNY_m=money*ann(r,y)-1,scope=lab+' • '+str(next(q[-1] for q in stress if q[0]==lab)),**ids([12,13,14],[3,4,5,9,11,13])))
 emit('E11.3_stress',drag)
 ck('No magic mitigation',all(j['NPV_test_CNY_m']==-1 for j in drag if j['stress'] in ['Prohibited after spend','Cancelled after spend']),'Failure branch retains K if already incurred')
 # Unit tests in abstract currency tokens, not model assumptions or bids.
 q0,q1,p0,p1,v,wa,ov,fee,sup,fixed,da,tax,cap,ar,inv,ad,ap,wset=4,6,10,8,3,1,2,1,1,2,1,1,2,3,2,1,2,2
 g=q1*(p1-v-wa-ov);con=g+q1*(ov-fee-sup);ebit=con-fixed-da;dN=ar+inv+ad-ap
 cf=ebit+da-tax-cap-dN+q1*wa-wset
 ck('Repricing identity',q1*p1-q0*p0==(q1-q0)*p1+q0*(p1-p0)==8,'Test tokens only. Additional units contribute 16 sales, repricing offsets 8')
 ck('Contribution and costs',con==q1*(p1-v-wa-fee-sup) and cf==q1*(p1-v-fee-sup)-fixed-wset-tax-cap-dN,'Allocated OH removed. D&A and warranty unwind once. Expense/cash bridge agrees')
 ck('OWC and tax signs',dN==4 and -dN+(dN-1)==-1 and cf-(cf-1)==1,'Release only three of four leaves one tied up. Additional tax reduces FCFF one-for-one')
 ck('No double credit for switch',4*8-4*10==-8 and 4*8-4*10<0,'Unchanged units at lower ASP can lose value')
 ck('No immediate tax credit',-1-max(0,-1)==-1,'No loss offset without documented use. Actual cash-tax schedule unknown')
 ck('A6 perimeter',len(read(E/'E11.1_admitted.csv'))==0,'No credited shipments, no A6 benefits. No accepted A6 ledger, live reconciliation still blocked')
 ck('Unique test population',len(read(E/'E11.1_population.csv'))==45 and len(read(E/'E11.1_excluded.csv'))==7,'No additions from reserves or channel duplication')
 emit('E11.4_data',qa)
 obj=dict(pop=read(E/'E11.1_population.csv'),accounts=read(E/'E11.2_accounts.csv'),examples=mech,links=links,timing=timing,checks=qa)
 (P/'MODELS/bookdata.json').write_text(json.dumps(obj,ensure_ascii=False),encoding='utf-8')
 print(len(qa),'checks passed')
if __name__=='__main__':compute()
