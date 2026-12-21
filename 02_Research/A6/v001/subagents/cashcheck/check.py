"""Reconstruct the synthetic cash tests using Decimal and independent interval algebra.
Usage: python3 subagents/cashcheck/check.py from the A6 package.
Reads only the package's case definitions and published CSVs. Writes a concise local receipt.
"""
import json,csv,datetime
from decimal import Decimal as D,getcontext
from pathlib import Path
from collections import Counter
getcontext().prec=40
HERE=Path(__file__).resolve().parent
P=HERE.parent.parent
E=P/'EXHIBITS'
cases=json.loads((P/'MODELS/cases.json').read_text())
day=[0,377,743,1108,1473,1838]
dates=['2026-12-19']+[str(y)+'-12-31' for y in range(2027,2032)]
assert [(datetime.date.fromisoformat(daystr)-datetime.date(2026,12,19)).days for daystr in dates]==day
rates=list(map(D,['0.08','0.1','0.12','0.15']))
cashkeys=['t0','2027','2028','2029','2030','2031']
def discount(r):return [D(1)]+[(1+r)**(-D(t)/365) for t in day[1:]]
dfs={r:discount(r) for r in rates}
def dot(v,w):return sum(x*y for x,y in zip(v,w))
counts={}
def records(name,pk):
 rows=list(csv.DictReader((E/(name+'.csv')).open(encoding='utf-8-sig')))
 idx={tuple(str(x[k]) for k in pk.split()):x for x in rows}
 assert len(idx)==len(rows)
 counts[name]=len(rows)
 return idx
def check(row,**vals):
 for k,v in vals.items():
  if isinstance(v,str): assert row[k]==v,(k,row[k],v)
  else: assert abs(D(row[k])-D(v))<=D('1e-10')*max(1,abs(D(v))),(k,row[k],v)
annual=records('E6.1_annual','case_id date')
water=records('E6.2_waterfall','case_id rate comparison order')
summary=records('E6.3_summary','case_id rate')
for cid,desc,n,s,h,a,cap,rev,k,refund,minimum,unused_cost in cases:
 # Start with unused headroom after 9,900 baseline deliveries.
 # Track the benefit that can be delivered in each eligible interval.
 room=max(0,min(cap,10000)-9900)
 swap_units=[room*int(1<=i<=min(n,s)) for i in range(6)]
 extra_units=[min(room,a)*int(h<i<=n) for i in range(6)]
 x=[D(j)/100 for j in swap_units]; y=[D(j)/100 for j in extra_units]
 q=[0]+[-rev*j for j in x[:-1]]; u=[0]+[-rev*j for j in y[:-1]]
 assert rev*x[-1]==rev*y[-1]==0
 k0=[-k,0,0,0,0,0]; back=[0,0,k*refund,0,0,0]
 floor=[(1-y[i])*int(1<=i<=minimum) for i in range(6)]
 loss=[-unused_cost*f for f in floor]
 c1=[sum(t) for t in zip(x,q)]
 c2=[sum(t) for t in zip(y,u,k0,back,loss)]
 gap=[b-a1 for a1,b in zip(c1,c2)]
 for i,dt in enumerate(dates):
  base=9900*int(1<=i<=n); ds=dfs[D('0.1')][i]
  check(annual[cid,dt],days=day[i],S0_sets=base,S1_sets=base+swap_units[i],S2_sets=base+extra_units[i],unused_year_fraction=floor[i],
   S1_receipt=x[i],S2_receipt=y[i],S1_reversal=q[i],S2_reversal=u[i],capital=k0[i],recovery=back[i],unused_floor=loss[i],
   S0_FCF_index=0,S1_FCF_index=c1[i],S2_FCF_index=c2[i],S2_minus_S1=gap[i],DF10=ds,PV1_10=c1[i]*ds,PV2_10=c2[i]*ds)
 for r,d in dfs.items():
  l=summary[cid,str(r)]
  pv1=dot(c1,d);pv2=dot(c2,d)
  head=pv2+k*(1-refund*d[2])-max(0,pv1)
  check(l,S0_index=0,S1_index=pv1,S2_index=pv2,S2_minus_S1=dot(gap,d),S2_minus_better=pv2-max(pv1,0),t0_K=k,
      recovery_rate=refund,PV_unused=dot(loss,d),S2_loss_vs_S0=max(0,-pv2),pre_K_and_refund_H=head,
      strict_K_ceiling=head/(1-refund*d[2]) if head>0 else 'No positive premium', actual_NPV='Unknown',actual_monthly_trough='Unknown')
  for tag,cf in [('S2',c2),('delta',gap)]:
   signs=[j for j in cf if j]; flips=sum(a*b<0 for a,b in zip(signs,signs[1:]))
   cumulative=[sum(cf[:i+1]) for i in range(6)]
   peak=max(0,-min(cumulative))
   bad=[i for i,v in enumerate(cumulative) if v<0]
   pay='No outlay' if not bad else ('Beyond horizon' if max(bad)==5 else dates[max(bad)+1])
   check(l,**{'peak_'+tag:peak,'sign_changes_'+tag:flips,'sustained_payback_'+tag:pay})
   irr=l['XIRR_'+tag]
   if flips==0:assert irr=='Undefined'
   elif flips>1:assert 'Suppressed' in irr
   else:assert cf[0]<0 and abs(dot(cf,discount(D(irr))))<D('1e-10')
  for path,flow,m in [('S1',c1,2),('S2',c2,5),('S2-S1',gap,7)]:
   prior=0; bridge=[0]*6
   for j in range(1,m+1):
    w=water[cid,str(r),path,str(j)]
    leg=[D(w[yr]) for yr in cashkeys]; value=dot(leg,d)
    check(w,opening_PV=prior,signed_PV=value,closing_PV=prior+value)
    prior+=value;bridge=[a+b for a,b in zip(leg,bridge)]
   assert bridge==flow
assert len(annual)==len(cases)*6 and len(summary)==len(cases)*4 and len(water)==len(summary)*14
grid=records('E6.3_grid','rate years net_additional_share')
delay=records('E6.3_delay','rate exposed_years missed_S2_years')
threshold=records('E6.3_thresholds','rate years paid_components_or_sets_per_year')
rec=records('E6.3_recovery','rate repayment_date')
rate=records('E6.3_rates','rate date')
assert [len(x) for x in [grid,delay,threshold,rec,rate]]==[100,120,60,20,20]
for r,d in dfs.items():
 for i in range(1,6):
  total=sum(d[1:i+1]); a=1/total
  check(rate[str(r),dates[i]],days=day[i],PV_one_CNY=d[i],acceleration_one_year_CNY=(d[i]-d[i+1] if i<5 else 'Need 2032'),recurring_FCF_cover_100m_through_date=100*a)
  check(rec[str(r),dates[i]],advance=1,PV_drag_if_fully_refunded=1-d[i],gross_exit_multiple_for_tie=1/d[i],PV_drag_no_recovery=1,return_pct_needed_for_tie=1/d[i]-1)
  for share in ['0','0.25','0.5','0.75','1']:
   v=D(share)*total
   check(grid[str(r),str(i),share],annuity_PV=total,pre_K_PV=v,K=1,S2_edge_vs_matched_comparator=v-1,tie_share=a)
  for lag in range(6):
   eff=sum(d[lag+1:i+1]); gap=eff-1-d[1]
   check(delay[str(r),str(i),str(lag)],S2_pre_K=eff,S1_first_year=d[1],advantage_after_K=gap,strict_pass=str(gap>0))
  for q in [1,10000,1000000]:
   check(threshold[str(r),str(i),str(q)],PV_factor=total,annual_net_per_1m=a,annual_net_per_100m=100*a,after_tax_CNY_per_unit_to_cover_1m=1000000*a/q,tie_pct_of_block=100*a,minimum_whole_sets_per_year_of_100=int(100*a)+1)
result=['Independent arithmetic check, A6 v001','All comparisons passed on the saved diagnostic rows. No live case or financial authority.', 'Discount days: '+str(day),'Relative and absolute tolerance 1e-10. IRR validation uses direct substitution.']
result.extend('%s: %d rows'%(n,c) for n,c in counts.items())
result.append('At K=1 and 5 years, strict breakpoints by comparator:')
for r,d in dfs.items():
 total=sum(d[1:]); alt=(1+d[1])/total; gridtie=1/total; maxlag=max([h for h in range(6) if sum(d[1+h:])>1+d[1]])
 result.append('%.0f%%: level net share > %.6f%%. Gross share vs full first-year swap > %.6f%%, at least %d whole sets out of 100. Maximum full years missed by S2 vs first-year swap: %d.'%(100*r,100*gridtie,100*alt,int(100*alt)+1,maxlag))
result.append('One-year net shares above 100% exceed the test block. Annual peak funding is a lower bound. Review intra-period cash separately. Timing-only and permanently avoided losses are alternative cases.')
print('\n'.join(result))
(HERE/'RESULTS.txt').write_text('\n'.join(result)+'\n')
