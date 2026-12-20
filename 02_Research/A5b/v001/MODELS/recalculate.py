"""A5b-M01. Static evidence tests and annual unit sensitivities. No live lot or deal inputs."""
from pathlib import Path
import datetime as dt,csv,math
from decimal import Decimal as D
out=Path(__file__).resolve().parents[1]/'EXHIBITS'
def write(name,h,rows,ids,sources,assumptions):
 with open(out/('E5.6_'+name+'.csv'),'w',newline='',encoding='utf8') as f:
  x=csv.writer(f);x.writerow(h.split('|')+['claim_ids','source_ids','assumption_ids'])
  for r in rows:x.writerow([*r,'|'.join('A5b-CLM-'+v for v in ids.split()),'|'.join('A5b-SRC-'+v for v in sources.split()),'|'.join('A5b-ASM-'+v for v in assumptions.split())])
def sets(q,need,cap):
 if any(v is None for v in [*q,need,cap]):return None
 if min(*q,need,cap)<0 or len(q)!=4:raise ValueError
 return min(need,cap,*q)
q=[9900,10100,10000,10000]
rows=[]
for ceiling in (10000,9950,9900):
 before=sets(q,10000,ceiling)
 alt=sets([10000]*4,10000,ceiling)
 for label,delta in [('No change',[0]*4),('Add B',[0,100,0,0]),('Add even',[25]*4),('Add A',[100,0,0,0]),('Swap B for A',[100,-100,0,0])]:
  new=[u+v for u,v in zip(q,delta)];post=sets(new,10000,ceiling)
  rows.append([f'A5b-T{len(rows)+1:02}',label,10000,ceiling,*new,sum(new),before,alt,post,post-before,post-alt,'Synthetic one-per-color. Test cap fixed within comparison.'])
assert [r[12] for r in rows if r[1]=='Add A']==[100,50,0] and all(r[13]==0 for r in rows if r[1]=='Add A')
assert sets([None,1,1,1],1,1) is None
write('sets','test_id|action|orders|test_ceiling|A|B|C|D|total_emitters|current|swap_ALT|result|delta_vs_current|delta_vs_swap|scope',rows,'019 020','I31 I06 I14','004 016')
t0=dt.date(2026,12,19)
coeff=[]
for r in [.08,.10,.12,.15]:
 dfs=[]
 for y in range(2027,2032):
  days=(dt.date(y,12,31)-t0).days
  dfs.append((1+r)**(-days/365))
  coeff.append(['A5b-M01',r,y,days,1,dfs[-1],dfs[-1]-(1+r)**(-((dt.date(y+1,12,31)-t0).days)/365) if y<2031 else 'Extension required','Unit after-tax unlevered cash. No forecast.'])
assert round(coeff[5][6],4)==.0826
write('timing','model|sensitivity|CY|days|year_end_CNY|PV_per_CNY_preserved|PV_per_CNY_one_year_earlier|scope',coeff,'020','I07','005 006')
low=D('72')*D('0.4');value=D('852.7471');assert D('29.6')<value/low<D('29.61')
write('backlog','group|order_date|amount_CNYm|mature_addition_m_chips_per_year|strict_order_share_gt|ordered_m_gt|average_book_value_CNY_per_chip_lt|C1_K_value_share_pct|mature_revenue_share_gt|implied_product_plan_revenue_CNYm_lt|limit',[['A5a-CP-02','2026-11-30',value,72,.4,low,value/low,D('45.17')+D('41.47'),D('.8'),value/D('.8'),'Same book only. Not a quote or calendar capacity.']],'009 110 111 231 235 236 237','CN17 CN18','015')
print('Static tests passed. 15 color cases, 20 ACT/365 unit cases, one order book with conditional bounds.')
