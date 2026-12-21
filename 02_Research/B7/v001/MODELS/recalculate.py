"""B7-M01. Python standard library. Regenerates conditional exhibits only."""
from pathlib import Path
import math,csv,datetime as dt
V=Path(__file__).resolve().parents[1]
def out(name,cols,rows,claims,asm,price=False):
 def link(typ,lst):return '|'.join('B7-'+typ+'-%03d'%n for n in lst)
 src='B7-CTL-03|B7-CTL-07|B7-CTL-09'+('|B6-SRC-002|B6-SRC-003' if price else '')
 if name=='pilot_recovery':src+='|B7-CTL-10'
 tail=[link('CLM',claims),src,link('ASM',asm),'ISOLATED SENSITIVITY' if price else 'CONDITIONAL']
 with open(V/'EXHIBITS'/('E12.3_'+name+'.csv'),'w',newline='',encoding='utf-8-sig') as f:
  w=csv.writer(f);w.writerow(cols.split()+['claim_ids','source_ids','assumption_ids','status'])
  for r in rows:
   assert len(r)==len(cols.split())
   w.writerow(r+tail)
t0=dt.date(2026,12,19);dates=[t0]+[dt.date(y,12,31) for y in range(2027,2032)]
K=1000000;P=1000*6.70269;timing=[];annual=[];thr=[];lots=[];check=[];mix=[]
def df(d,r):return (1+r)**(-(d-t0).days/365)
for r in [.08,.10,.12,.15]:
 B=sum(df(d,r) for d in dates[1:])
 for s,y in [('UP',2027),('REF',2028),('DN',2029),('LATE',2030),('LAST',2031),('FAIL',None)]:
  if y is not None:
   A=sum(df(d,r) for d in dates if d.year>=y)
   cash=K/A
   timing.append([s,r,y,2032-y,K,A,cash,cash/100,cash/200,K/df(dates[y-2026],r)])
   n=math.floor(cash/(P*.5))+1
   assert n*.5*P*A>K and (n-1)*.5*P*A<=K
   thr.append([s,r,y,K,P,A,B,n,2*n,104*.5*P*A-K,cash/(P*100),cash/(P*75),cash/(P*.5*100),(100*.75*P*A-K)/B,(100*P*A-K)/B])
   for h in [.25,.5,.75,1]:
    for fx in [.9,1,1.1]:
     p=P*fx;m=math.floor(cash/(p*h))+1
     lots.append([s,r,y,h,fx,p,m,2*m,math.ceil(m/50),math.ceil(m/50)*(2032-y),cash/(p*h*100),m<=100,100*p*h*A-K])
   for L in range(1,2033-y):
    F=sum(df(d,r) for d in dates if y<=d.year<y+L)
    mix.append([s,r,y,L,100,100*P*F,100*P*F-K,K/(100*F),K/(100*F*P)])
  total=0;pv=0
  for d in dates:
   q=104 if y and d.year>=y else 0
   k=K if d==t0 else 0;f=q*P*.5-k
   total+=f;pv+=f*df(d,r)
   annual.append([s,r,d.isoformat(),(d-t0).days,q,2*q,k,q*P*.5,f,df(d,r),f*df(d,r),total,pv,'Unknown','Unknown'])
  assert abs(pv-((104*.5*P*A if y else 0)-K))<.00001
out('timing','scenario rate first_year periods K_CNY A parity_net_annual_CNY parity_per_pair_100_CNY parity_per_module_200_CNY one_time_parity_CNY',timing,[18],[6,7,8,13])
out('thresholds','scenario rate first_year K_CNY illustrative_CNY_pair A B strict_pairs_half modules_half NPV_104_half_CNY net_fraction_at_100_wins net_fraction_at_75_wins penetration_at_half_100_pool fixed_service_parity_75pct_100_wins_CNY_year fixed_service_parity_full_100_wins_CNY_year',thr,[18,19,22],[6,7,8,9,10,13],True)
out('annual','scenario rate cash_date ACT_days fresh_pairs positions t0_outlay_CNY net_receipt_CNY delta_FCFF_CNY DF PV_CNY cumulative_nominal_CNY cumulative_PV_CNY account_revenue account_FCFF',annual,[18,19],[6,7,8,9,10],True)
out('scale','scenario rate first_year net_fraction FX_multiplier illustrative_CNY_pair strict_pairs_annual modules_annual whole_50_pair_lots_annual single_buyers_if_one_lot_ever penetration_parity_100_pool fits_100_pool NPV_full_capture_100_CNY',lots,[18,19],[6,7,8,9,10,13],True)
out('cadence','scenario rate first_year distinct_releases pairs_each gross_PV_CNY gross_less_entry_CNY net_CNY_pair_parity required_fraction',mix,[18,19],[6,7,8,9,13],True)
with open(V/'EXHIBITS/E12.1_data.csv',encoding='utf-8-sig') as file:
 cap=float(next(x for x in csv.DictReader(file) if x['stage_id']=='S4')['proposed_gross_cap_CNY'])
test=[[x[0],x[1],x[2],cap,cap/x[5],cap*x[9]/K] for x in timing]
out('pilot_recovery','scenario rate first_year hypothetical_entry_CNY annual_net_parity_CNY one_payment_parity_CNY',test,[18,20,35],[4,6,7,8,14])
print('Rows timing / thresholds / annual / scale / cadence',*[len(x) for x in (timing,thr,annual,lots,mix)])
for demand,expected in [(115,1),(116,1),(117,2)]:
 assert (demand*10000+400*2900-1)//(400*2900)==expected
print('Adjacent counts, ACT/365, cumulative PV, zero-recovery failure and integer boundaries passed.')

