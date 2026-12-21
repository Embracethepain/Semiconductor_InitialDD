"""A6 v001. Unit tests only. Run from package root. Standard library."""
from datetime import date
import csv,math,json,itertools
from pathlib import Path
out=Path('EXHIBITS')
D=[date(2026,12,19)]+[date(y,12,31) for y in range(2027,2032)]
days=[(d-D[0]).days for d in D]
rates=[.08,.10,.12,.15]
def df(r,i): return (1+r)**(-days[i]/365)
def pv(v,r): return sum(x*df(r,i) for i,x in enumerate(v))
def save(name,head,rows,claims,ass='001|002|003|004|005|006|007',sources='01|02|03'):
 def ids(prefix,n):return '|'.join('A6-'+prefix+'-'+i for i in n.split('|'))
 with open(out/(name+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head.split()+['claim_ids','assumption_ids','source_ids','scope'])
  for row in rows:
   assert len(row)==len(head.split()),(row,head)
   w.writerow([*row,ids('CLM',claims),ids('ASM',ass),ids('SRC',sources),'Synthetic coefficient only. No GA2 use'])
def metrics(v):
 sign=[x>0 for x in v if abs(x)>1e-10]
 flips=sum(x!=y for x,y in zip(sign,sign[1:]))
 irr='Undefined'
 if flips>1:irr='Multiple sign changes. Suppressed'
 elif flips==1 and v[0]<0 and pv(v,-.99)>0 and pv(v,100)<0:
  a,b=-.99,100
  for k in range(110):
   m=(a+b)/2
   if pv(v,m)>0:a=m
   else:b=m
  irr=(a+b)/2
  assert abs(pv(v,irr))<1e-7
 cum=list(itertools.accumulate(v))
 pay='No outlay' if min(cum)>=0 else next((str(D[i]) for i in range(1,6) if min(cum[i:])>=-1e-10),'Beyond horizon')
 return [-min(0,min(cum)),flips,irr,pay]
# test, label, exposure years, years of swap access, S2 delay, accepted A units, shared cap,
# one year catch-up, incremental cash at risk, year-2 net recovery fraction, minimum years, fee per unused floor-year
cases=[
['REF','Timing only',1,1,0,100,10000,1,1,0,0,0],
['UP-M','Persistent, matched',5,5,0,100,10000,0,1,0,0,0],
['UP-X','Persistent, swap expires',5,1,0,100,10000,0,1,0,0,0],
['DN-N','Supply normalizes',0,1,0,100,10000,0,1,0,2,1],
['DN-A','Architecture switches',1,1,0,100,10000,0,1,0,2,1],
['DN-D','Two-year release delay',5,1,2,100,10000,0,1,0,0,0],
['DN-R','Rights cut in half',5,1,0,50,10000,0,1,0,0,0],
['DN-C','One extra cost unit',5,1,0,100,10000,0,2,0,0,0],
['DN-F','Consent fails, no refund',5,1,5,0,10000,0,1,0,0,0],
['DN-B','Consent fails, refund',5,1,5,0,10000,0,1,1,0,0],
['DN-T','Final test binds',5,1,0,100,9900,0,1,0,0,0],
['DN-H','Half the test slots',5,1,0,100,9950,0,1,0,0,0],
['DN-J','Switch and delay',1,1,2,100,10000,0,1,0,2,1],
['DN-P','One lost sale cohort',1,1,0,100,10000,0,1,0,0,0]]
fields='case_id stress exposed_years swap_years s2_missed_years s2_eligible_A shared_test_cap catchup_next_year K_t0 recovery_fraction_2028 minimum_years unused_full_floor_cost'
save('E6.1_scenarios',fields,cases,'007|008|009|010')
annual=[];summary=[];wf=[];checks=[];dur=[];grid=[];delays=[];adv=[];rate_rows=[]
for c in cases:
 key,label,n,swap,lag,extra,cap,late,K,rec,floor,fp=c
 rows=[]
 for t in range(6):
  # Each year is a different cohort. Outside the window, no exposed cohort enters.
  live=0<t<=n
  a,b,q,orders=(9900,10100,10000,10000) if live else (0,0,0,0)
  dsp=assembly=orders
  moved=min(100,b-q) if live and t<=swap else 0
  added=extra if live and t>lag else 0
  def sets(x,y):return min(orders,dsp,assembly,cap,x,y,q,q)
  base=sets(a,b);one=sets(a+moved,b-moved);two=sets(a+added,b)
  x=(one-base)/100;y=(two-base)/100
  rev1= -rows[-1][0]*late if t else 0;rev2= -rows[-1][1]*late if t else 0
  capital=-K if t==0 else 0
  recovery=K*rec if t==2 else 0
  unused=(1-y) if 0<t<=floor else 0
  penalty=-fp*unused
  f1=x+rev1;f2=y+rev2+capital+recovery+penalty
  row=[x,y,rev1,rev2,capital,recovery,penalty,0,f1,f2,f2-f1]
  assert 0<=one-base<=100 and 0<=two-base<=100 and one<=orders and two<=orders
  rows.append(row)
  annual.append([key,str(D[t]),days[t],orders,a,b,q,q,dsp,assembly,cap,moved,added,base,one,two,unused,*row,df(.10,t),f1*df(.1,t),f2*df(.1,t)])
  assert not(t==5 and late and (x or y))
 streams=list(zip(*rows))
 for r in rates:
  p=[pv(v,r) for v in streams];p0,p1,p2,delta=p[-4:]
  assert abs(p2-p1-delta)<1e-10 and abs(p2-sum(p[i] for i in [1,3,4,5,6]))<1e-10
  pre=p[1]+p[3]+p[6]
  h=pre-max(0,p1);kstar=h/(1-rec*df(r,2))
  summary.append([key,label,r,p0,p1,p2,delta,min(p2,delta),K,rec,p[6],-min(0,p2),*metrics(streams[9]),*metrics(streams[10]),h,kstar if kstar>1e-10 else 'No positive premium','Unknown','Unknown'])
  for path,inds in [('S1',[0,2]),('S2',[1,3,4,5,6]),('S2-S1',[1,0,3,2,4,5,6])]:
   cum=0
   for j,i in enumerate(inds):
    mult=-1 if path=='S2-S1' and i in (0,2) else 1
    cash=[v*mult for v in streams[i]];z=p[i]*mult
    wf.append([key,path,r,j+1,['Swap cash','New supply cash','Swap reversal','New supply reversal','Cash at risk','Net recovery','Unused minimum'][i],*cash,cum,z,cum+z]);cum+=z
   assert abs(cum-{'S1':p1,'S2':p2,'S2-S1':delta}[path])<1e-10
  checks.append([key,r,p2-p1-delta,p2-sum(p[i] for i in [1,3,4,5,6]),'Pass'])
for r in rates:
 for i in range(1,6):
  v=df(r,i);ann=sum(df(r,j) for j in range(1,i+1))
  rate_rows.append([r,str(D[i]),days[i],v,v-df(r,i+1) if i<5 else 'Need 2032',100/ann])
  adv.append([r,str(D[i]),1,1-v,1/v,1,1/v-1])
  for fraction in (0,.25,.5,.75,1):
   grid.append([r,i,fraction,ann,fraction*ann,1,fraction*ann-1,1/ann])
  for lag in range(6):
   eff=sum(df(r,j) for j in range(lag+1,i+1))
   delays.append([r,i,lag,eff,df(r,1),eff-df(r,1)-1,eff-df(r,1)-1>0])
  for q in (1,10000,1000000):
   dur.append([r,i,ann,1/ann,100/ann,q,1e6/(ann*q),1/ann*100,math.floor(100/ann)+1])
save('E6.1_annual','case_id date days demand A B C D DSP assembly final_test swap_B_for_A new_A S0_sets S1_sets S2_sets unused_year_fraction S1_receipt S2_receipt S1_reversal S2_reversal capital recovery unused_floor S0_FCF_index S1_FCF_index S2_FCF_index S2_minus_S1 DF10 PV1_10 PV2_10',annual,'006|007|008|009')
save('E6.2_waterfall','case_id comparison rate order driver t0 2027 2028 2029 2030 2031 opening_PV signed_PV closing_PV',wf,'007|008|009')
save('E6.3_summary','case_id stress rate S0_index S1_index S2_index S2_minus_S1 S2_minus_better t0_K recovery_rate PV_unused S2_loss_vs_S0 peak_S2 sign_changes_S2 XIRR_S2 sustained_payback_S2 peak_delta sign_changes_delta XIRR_delta sustained_payback_delta pre_K_and_refund_H strict_K_ceiling actual_NPV actual_monthly_trough',summary,'007|008|009|010')
save('E6.3_grid','rate years net_additional_share annuity_PV pre_K_PV K S2_edge_vs_matched_comparator tie_share',grid,'010','001|002|007|008')
save('E6.3_delay','rate exposed_years missed_S2_years S2_pre_K S1_first_year advantage_after_K strict_pass',delays,'010','001|002|007|008')
save('E6.3_thresholds','rate years PV_factor annual_net_per_1m annual_net_per_100m paid_components_or_sets_per_year after_tax_CNY_per_unit_to_cover_1m tie_pct_of_block minimum_whole_sets_per_year_of_100',dur,'010|011','001|002|008')
save('E6.3_rates','rate date days PV_one_CNY acceleration_one_year_CNY recurring_FCF_cover_100m_through_date',rate_rows,'007|011','001|002')
save('E6.3_recovery','rate repayment_date advance PV_drag_if_fully_refunded gross_exit_multiple_for_tie PV_drag_no_recovery return_pct_needed_for_tie',adv,'012','001|002|006')
save('E6.1_checks','case_id rate delta_error waterfall_error status',checks,'007|008|009')
print('case | S0 | S1 | S2 | difference | lower')
for x in summary:
 if x[2]==.1: print(x[0],*[round(v,5) for v in x[3:8]],x[14],x[18:20])
if __name__=='__main__': Path('MODELS/cases.json').write_text(json.dumps(cases,indent=2)+'\n')
