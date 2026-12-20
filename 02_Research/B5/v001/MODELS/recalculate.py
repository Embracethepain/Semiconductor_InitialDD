"""Run from anywhere. No account data, no probabilities, no project forecast."""
from pathlib import Path
from datetime import date
from decimal import Decimal as D, getcontext
from csv import DictReader, DictWriter
import sys
getcontext().prec=32
root=Path(__file__).resolve().parents[1]
def read(path):
 with (root/path).open(encoding='utf-8-sig') as f:return list(DictReader(f))
asm={r['assumption_id']:r for r in read('ASSUMPTIONS.csv')}
def val(i,k='value'):return asm[f'B5-ASM-{i:03d}'][k]
cut=date.fromisoformat(val(2));yrs=range(2027,2032)
def out(name,rows,claims,ass,src):
 for row in rows:
  row.update(claim_ids='|'.join(f'B5-CLM-{i:03d}' for i in claims),assumption_ids='|'.join(f'B5-ASM-{i:03d}' for i in ass),source_ids=src,status='MECHANICAL ONLY')
 f=root/'EXHIBITS'/('E10.3_'+name+'.csv')
 if '--write' in sys.argv:
  with f.open('w',newline='',encoding='utf-8') as file:
   wr=DictWriter(file,fieldnames=rows[0]);wr.writeheader();wr.writerows(rows)
 assert read(f.relative_to(root))==[{k:str(v) for k,v in x.items()} for x in rows]
T=[];CF=[]
for s in val(3).split('|'):
 rate=D(s);DF={y:1/(1+rate)**(D((date(y,12,31)-cut).days)/365) for y in yrs}
 z=D(val(4));initial=z/sum(DF.values())
 for start in yrs:
  fac=sum(d for y,d in DF.items() if y>=start)
  ann=z/fac
  T.append(dict(rate=rate,first_FCFF_year=start,upfront_CNY_m=z,PV_factor=fac,level_CNY_m_per_year=ann,increase_vs_2027=ann/initial-1))
  pv=-z
  for y in [2026,*yrs]:
   t=cut if y==2026 else date(y,12,31)
   cf=-z if y==2026 else (ann if y>=start else D(0))
   df=DF.get(y,D(1))
   CF.append(dict(rate=rate,first_FCFF_year=start,date=t.isoformat(),ACT_days=(t-cut).days,DF=df,incremental_FCFF_CNY_m=cf,PV_CNY_m=cf*df))
   if y!=2026:pv+=cf*df
  assert abs(pv)<D('1e-27')
out('timing',T,[46],[2,3,4],'B5-CTL-05')
out('annual',CF,[46],[2,3,4],'B5-CTL-05')
terms=[]
for d in ['low','high']:
 for r in ['low','high']:
  dd,rd=D(val(5,d)),D(val(6,r));delta=rd-dd
  terms.append(dict(direct_days=dd,distributor_days=rd,difference_days=delta,annual_net_billings_CNY_m=val(7),delta_AR_CNY_m=D(val(7))*delta/365))
out('terms',terms,[5,45],[5,6,7],'H82|B4a-SRC-CN|B5-CTL-05')
# The independent variable is an exact volume multiple, not an estimated win rate or realized discount.
front=[]
for total in [1,2,3,4,5]:
 front.append(dict(total_volume_multiple=total,new_per_retained=total-1,needed_unit_contribution_fraction=D(1)/total,maximum_fraction_surrendered_at_parity=D(1)-D(1)/total))
out('tradeoff',front,[42],[30],'B5-CTL-05|H82')
print('20 timing tests, 120 dated flows, 4 credit and 5 normalized contribution tests reconciled')
for r in T:
 if r['first_FCFF_year'] in [2027,2028,2029]:print(r['rate'],r['first_FCFF_year'],round(r['level_CNY_m_per_year'],5),round(r['increase_vs_2027'],4))
