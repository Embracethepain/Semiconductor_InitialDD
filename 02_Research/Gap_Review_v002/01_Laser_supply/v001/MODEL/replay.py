"""Offline diagnostic replay. Python 3 standard library only. Does not value an actual order.
Run in any directory. Reads the four adjacent normalized fixtures, never the project.
The weekly output checks unknown propagation for the actual reviewed horizon.
"""
import csv
from collections import defaultdict
from datetime import date
from pathlib import Path
from math import isclose, isfinite
m=Path(__file__).resolve().parent
def read(f):
 with (m/f).open(encoding='utf-8-sig',newline='') as h:
  return list(csv.DictReader(h))
def write(f,head,rows):
 with (m/f).open('w',encoding='utf-8-sig',newline='') as h:
  w=csv.writer(h); w.writerow(head.split()); w.writerows(rows)
def eq(x,y):
 if not isclose(float(x),float(y),abs_tol=1e-10,rel_tol=1e-10):raise ValueError((x,y))
def residual(nlo,nhi,clo,chi):
 for lo,hi in [(nlo,nhi),(clo,chi)]:
  if any(v is not None and (v<0 or not isfinite(v)) for v in (lo,hi)):raise ValueError('invalid bound')
  if None not in (lo,hi) and hi<lo:raise ValueError('inverted interval')
 def minus(a,b):return None if None in (a,b) else max(0,a-b)
 return minus(nlo,chi),minus(nhi,clo)
def serial_count(pool,approved,timely,released,other):
 if any(x is None for x in [pool,approved,timely,released,other]):return None
 if not (approved|timely|released|other)<=pool:raise ValueError('foreign serial')
 return len((pool & approved & timely & released)-other)
def unique_assignments(groups):
 used=set()
 for group in groups:
  for serial in group:
   if serial in used:raise ValueError('lot used twice')
   used.add(serial)
 return used
def sets(good,bom,caps):
 # Applies only AFTER a jointly feasible assignment in the same shock state.
 # Absent evidence returns None, explicit measured zeros are allowed.
 if not bom or not caps or any(x is None for x in caps):return None
 if any(good.get(k) is None or v is None for k,v in bom.items()):return None
 if any(v<=0 or type(v)!=int for v in bom.values()):raise ValueError('BOM')
 if any(type(x)!=int or x<0 for x in list(good.values())+caps):raise ValueError('count')
 return min(caps+[good[k]//v for k,v in bom.items()])
def pv(flows,r):
 if not flows or r is None or any(None in x for x in flows):return None
 return sum(c*(1+r)**(-(date.fromisoformat(d)-date(2026,12,19)).days/365) for d,c in flows)
def headroom(pre_fee,current,amendment,backup):
 # All four branches here require comparable, evidenced, feasible and complete cash paths.
 if None in (pre_fee,current,amendment,backup):return None
 return pre_fee-max(current,amendment,backup)
def run():
 # A3-09 arithmetic tests. No operational observations or assumed business case.
 assert serial_count(set(range(100)),set(range(60)),set(range(40,100)),set(range(100)),set())==20
 assert serial_count({1},None,{1},{1},set()) is None
 try:unique_assignments([[1,2],[2,3]])
 except ValueError:pass
 else:raise ValueError('duplicate escaped')
 for a,b,w in [(399,1,1),(396,3,0),(400,8,0)]:
  assert sets({'x':a+b},{'x':4},[100])-sets({'x':a},{'x':4},[100])==w
 assert residual(None,None,None,None)==(None,None)
 try:residual(3,2,1,1)
 except ValueError:pass
 else:raise ValueError("inverted bounds escaped")
 assert residual(1,2,2,2)==(0,0) and residual(1,2,1,2)==(0,1)
 assert residual(2,3,None,1)==(1,None) and residual(2,3,0,1)==(1,3)
 assert headroom(None,None,None,None) is None
 assert pv([('2027-12-31',None)],0.10) is None
 weekly=read('../EXHIBITS/06_weekly_shortage.csv')
 assert len(weekly)==27
 for w in weekly:
  a=[None if w[k]=='Unknown' else int(w[k]) for k in ['N_low','N_high','C_low','C_high']]
  assert tuple('Unknown' if v is None else str(v) for v in residual(*a))==(w['L'],w['U'])
 color=[]
 for t in read('fixture_colors.csv'):
  b={x:1 for x in 'ABCD'}
  cap=[int(t['order_sets']),int(t['test_cap_sets'])]
  before=sets(dict(zip('ABCD',[9900,10100,10000,10000])),b,cap)
  after=sets({k:int(t['available_'+k]) for k in b},b,cap)
  for v,k in zip([before,after,after-before],['before','after','incremental_sets']):eq(v,t[k])
  color.append(['R25',t['case_id'],t['test'],before,after,after-before,'Illustrative'])
 write('check_colors.csv','claim_id stress test initial_sets resulting_sets incremental_sets scope',color)
 cf=defaultdict(list);out=[]
 for r in read('fixture_A6.csv'):
  a,b,c,d,sw,n,q,dsp,asm,ft=(int(r[x]) for x in 'A B C D swap_B_for_A new_A demand DSP assembly final_test'.split())
  def y(x,z):return sets(dict(zip('ABCD',[x,z,c,d])),dict.fromkeys('ABCD',1),[q,dsp,asm,ft])
  y0,y1,y2=y(a,b),y(a+sw,b-sw),y(a+n,b)
  for v,k in zip([y0,y1,y2],['S0_sets','S1_sets','S2_sets']):eq(v,r[k])
  # R20 fixture only. One index unit per 100 additional sets. Reversals and other flows already signed.
  s1=(y1-y0)/100+float(r['S1_reversal'])
  s2=(y2-y0)/100+sum(float(r[k]) for k in ['S2_reversal','capital','recovery','unused_floor'])
  eq(s1,r['S1_FCF_index']);eq(s2,r['S2_FCF_index'])
  k=r['case_id'];dt=r['date'];cf[k].append((dt,s1,s2))
  out.append(['R20',k,dt,y0,y1,y2,s1,s2,s2-s1,'Index only'])
 write('check_annual.csv','claim_id stress date initial_sets exchange_sets new_right_sets exchange_flow new_right_flow difference scope',out)
 out=[]
 for r in read('fixture_grid.csv'):
  k=r['case_id'];rate=float(r['rate']);fl=cf[k]
  x,y=(pv([(row[0],row[i]) for row in fl],rate) for i in [1,2])
  edge=y-max(0,x)
  for v,a in [(x,'S1_PV'),(y,'S2_PV'),(edge,'smaller_edge')]:eq(v,r[a])
  out.append(['R21',k,r['state'],rate,x,y,edge,edge>0,'Index only'])
 assert len(out)==56 and sum(row[7] for row in out)==16
 write('check_grid.csv','claim_id stress state rate exchange_PV new_right_net_PV vs_stronger positive scope',out)
 out=[]
 for r in read('fixture_duration.csv'):
  rate=float(r['rate']);n=int(r['exposed_years'])
  df=[pv([(str(y)+'-12-31',1)],rate) for y in range(2027,2032)]
  ann=sum(df[:n]);shift=df[0]-df[1];room=ann-df[0];late=sum(df[2:n])-df[0]-1
  for v,a in zip([ann,shift,room,late],['annuity','timing_only_27_vs_28','full_pre_K_room_vs_swap','edge_after_two_missed_years']):eq(v,r[a])
  out.append(['R30',rate,n,df[0],df[1],shift,shift/df[0],ann,room,late,'Index only'])
 assert len(out)==20
 write('check_duration.csv','claim_id rate years permanent_2027 deferred_2028 timing_delta fraction_of_permanent annuity vs_one_year_swap_before_cost missed_two_net_edge scope',out)
 print('PASS. Unknown propagation, serial exclusivity, intersections, partial stock, 27 reporting windows, 6 color checks, 84 annual rows, 56 PV checks, 20 duration checks. No live valuation.')
if __name__=='__main__':run()
