"""08 v1.0 | Python 3.10+ | offline. No customer data or financial authority.
Rebuild all calculated schedules from the enclosed frozen extracts and published inputs.
Assertions validate mathematical controls, never a transaction.
"""
from pathlib import Path
import csv, math, itertools as it, calendar
from collections import defaultdict
from datetime import date,timedelta
from decimal import Decimal as D
path=Path(__file__).resolve().parent
E=path.parent/'EXHIBITS'
t=date(2026,12,19)
end=date(2031,12,31)
U='unknown'
def load(name):
 with open(path/name,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def emit(n,h,data):
 with open(E/(n+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f); h=h.split('|');w.writerow(h)
  for row in data:
   assert len(row)==len(h),(row,h)
   w.writerow(row)
def df(d,r):
 assert d>=t and r>-1
 return (1+r)**(-(d-t).days/365)
def dec(s):
 v=D(s); assert v.is_finite()
 return v
def check(v,w):assert math.isclose(v,float(w),abs_tol=1e-7,rel_tol=1e-11),(v,w)
def margins(values,kind='full'):
 """Absolute values keyed by state, or supplied increments vs the SAME V0."""
 assert kind in ('full','increment')
 v0=values.get('V0') if kind=='full' else 0
 def diff(l,r):return None if l is None or r is None else l-r
 a,b,j=[diff(values.get(k),v0) for k in ('VA','VB','VAB')]
 return [a,b,j,diff(j,a),diff(j,b),diff(diff(j,a),b)]
def low(v,frequency):
 assert frequency in ('W','M')
 if v is None:return U
 return 'pass' if (v>0 if frequency=='W' else v>=0) else 'fail'
def cap(ts):
 """(post-floor before new path, cumulative draw per unit, W/M).
 Returns continuous upper endpoint, open if any binding week. Nonnegative draw profiles only.
 Route, authority, exposure, loss and all tails still required separately."""
 if not ts or any(a is None or b is None for a,b,f in ts):return U
 if any(low(a,f)=='fail' for a,b,f in ts):return 'base breach'
 assert all(b>=0 for a,b,f in ts)
 z=[(a/b,f) for a,b,f in ts if b>0]
 if not z:return 'no positive draw in file'
 k=min(v for v,f in z)
 return k,'open' if (k,'W') in z else 'closed'
def peak(flows):
 return max([0]+[-x for x in it.accumulate(flows)])
def score_dated(records,rate,complete,kind='full'):
 """Only a certified complete ledger has a value. Include one row per external event
 allocation with unique allocation key and signed native amount. Use a separate run for
 parent net distributions and their own required rate. No illustrative default events."""
 if not complete or rate is None:return [None]*6
 needed={'VA','VB','VAB'}|({'V0'} if kind=='full' else set())
 v=defaultdict(float);seen=set()
 for state,key,day,native,fx in records:
  if any(k is None for k in [key,day,native,fx]) or not key or fx<=0:return [None]*6
  if (state,key) in seen:raise ValueError('duplicate economic allocation')
  seen.add((state,key));v[state]+=native*fx*df(day,rate)
 if set(v)!=needed:return [None]*6
 return margins(v,kind)
assert margins(dict.fromkeys(['VA','VB','VAB'],None))==[None]*6
assert margins(dict(V0=12,VA=14,VB=15,VAB=16))==margins(dict(VA=2,VB=3,VAB=4),'increment')==[2,3,4,2,1,-1]
assert score_dated([],None,False)==[None]*6
assert [low(i,'W') for i in [-1,0,1,None]]==['fail','fail','pass',U]
assert [low(i,'M') for i in [-1,0,1,None]]==['fail','pass','pass',U]
assert cap([(1,1,'W'),(1,1,'M')])==(1,'open') and cap([(2,1,'W'),(1,1,'M')])==(1,'closed')
# Check the archived, already incremental A series. Never add either A series to B.
a=load('E7.3_annual.csv'); controls=load('E7.3_values.csv')
assert len(a)==84 and len(controls)==56
A=[]
for c in controls:
 r=float(c['rate']);cid=c['case_id']; q=[x for x in a if x['case_id']==cid]
 dates=[date.fromisoformat(x['date']) for x in q];assert dates==[t]+[date(y,12,31) for y in range(2027,2032)]
 def vec(k):return [float(x[k]) for x in q]
 v,w=[sum(x*df(d,r) for d,x in zip(dates,vec(k))) for k in ['S1_delta','S2_delta']]
 g=-sum(vec('S2_outlay')+vec('S2_unused'));p=peak(vec('S2_delta'))
 for f,key in zip((v,w,w-v,p,g),'S1_PV S2_PV S2_less_S1 annual_peak_deficit_S2 K_plus_unused_nominal'.split()):check(f,c[key])
 A.append([cid,r,v,w,w-v,p,g,'illustration only','M02'])
emit('A_replay','case|rate|S1_PV_blocks|S2_PV_blocks|S2_minus_S1_blocks|annual_peak_blocks|gross_blocks|limit|claim',A)
rates=[.08,.10,.12,.15]
dates=[t,date(2026,12,31)]+[date(y,12,31) for y in range(2027,2032)]
emit('Dates','anchor|days|years_ACT365|DF_8pct|DF_10pct|DF_12pct|DF_15pct|claim',[[d,(d-t).days,(d-t).days/365]+[df(d,r) for r in rates]+['M01'] for d in dates])
B=[]
for x in load('E12.3_timing.csv'):
 r=float(x['rate']);y=int(x['first_year']);K=float(x['K_CNY'])
 H=sum(df(d,r) for d in dates if d.year>=y)
 check(K/H,x['parity_net_annual_CNY'])
 B.append([r,y,H,1/H,K,K/H,K/df(date(y,12,31),r),df(dates[2],r)-df(dates[3],r),df(dates[2],r),'M02'])
assert len(B)==20
emit('Switching','rate_sensitivity|first_31Dec|sum_DF_to_2031|annual_net_per_upfront_CNY|illustrative_K_CNY|annual_parity_CNY|once_at_first_date_CNY|unit_2028_to_2027|permanent_2027_unit_saved|claim',B)
bridge=[]
for label,k,tail,alt in [('once',1,0,16000),('duplicate error',2,0,16000),('exit in 2033',1,15000,16000),('tie',1,0,20000)]:
 present=20000*df(dates[3],.1)-10000*k-tail*df(date(2033,12,31),.1)
 margin=present-(alt*df(dates[3],.1)-10000)
 bridge.append([label,k,tail,present,margin,'strict value test only','M03'])
check(bridge[0][4],3294.5823009185974);check(bridge[1][4],-6705.417699081403)
assert bridge[2][4]<0 and bridge[3][4]==0
emit('Trial_control','PMO_fixture|charges|end_2033_exit_CNY|vs_M0_CNY|vs_other_CNY|no_approval|claim',bridge)
# Published amounts. Money in native units except for rows explicitly in HKD million.
hist=[]
def line(label,expr,val,units,claim,limit):
 hist.append([label,expr,val,units,claim,limit])
def c(*args):return sum(dec(x) for x in args)
cf=c('10943807433.04','8008444194.49','-12417298134.89','47946227763.23','-991714134.90')
assert cf==D('53489467120.97')
line('Sep group CCE','10943807433.04 + 8008444194.49 - 12417298134.89 + 47946227763.23 - 991714134.90',cf,'CNY','P10','opening + operating + investing + financing + FX')
line('June to Sep movement','Sep less 6363673080.79',cf-D('6363673080.79'),'CNY','P09 P10','Historical only')
line('Sep monetary funds less CCE','53532493243.56 less Sep CCE',D('53532493243.56')-cf,'CNY','P10','Composition unresolved')
line('9M operating cash less long asset purchases','8008444194.49 - 9160875564.49',c('8008444194.49','-9160875564.49'),'CNY','P10','Historical proxy only. Not project FCFF')
line('H1 current prepayments aged over one year','4582264.54 + 166083 + 169471.77',c('4582264.54','166083','169471.77'),'CNY','P11','Text says 813565692.24. Scope unresolved')
line('H1 combined prepayment proxy','953622834.48 + 178653217.63 + 1605456503.58',c('953622834.48','178653217.63','1605456503.58'),'CNY','P11','Rounds to HK statement 2737733 thousand. Exclude top-five narrative until tied')
line('Increase in current prepayments','1566985499.08 - 953622834.48',c('1566985499.08','-953622834.48'),'CNY','P11 P12','Change in balance, no inferred laser cash')
line('June asset commitments','8582332 + 221771 in thousands',(8582332+221771)*1000,'CNY','P13','No second charge to paid capex')
line('Offer base net','53410 - 519',53410-519,'HKD million','P14','Estimated expenses')
extra=D('8.175')*980
line('Option gross','8.175m shares times HKD 980',extra,'HKD million','P14','Proceeds before costs')
line('Option implied cost','8011.5 - 7938.7',extra-D('7938.7'),'HKD million','P14','Estimate')
net=c('52891','7938.7')
line('Estimated combined net','52891 + 7938.7',net,'HKD million','P14','Do not add to September cash or treat as final receipts')
for perc,label in [(7,'Supplier'),(3,'Commercial')]:
 line(label+' pro rata planning reference','60829.7 x '+str(perc)+'%',net*perc/100,'HKD million','P08 P14','Intention only. Same envelope as 10% combined')
line('Jones Tech','873724236 + 873724237',873724236+873724237,'CNY','P15','Reconcile actual settlement with investments')
line('H dividend gross','62675000 x 1.20',62675000*D('1.20'),'CNY','P16','Default HKD settlement. Not additional to original plan')
line('Revised combined dividend','1331497893.60 + 75210000',c('1331497893.60','75210000'),'CNY','P16','Before tax. Payment and outstanding payable must tie')
rep=load('../EVIDENCE/Repurchases.csv')
amt=sum(dec(x['gross_CNY_ex_fees']) for x in rep)
assert len(rep)==len(set(x['trade'] for x in rep))==11 and amt==D('401944718.94')
line('Second plan trades','sum of 11 HKEX trade rows',amt,'CNY','P17','Excludes fees. Check settlement in opening balance')
for k in (2000000000,4000000000):line('Conditional second plan remainder',str(k)+' less disclosed trades',k-amt,'CNY','P17','Alternate endpoints, not simultaneous calls')
for s in (50,30,20):line('Guanghe III indicative tranche','50000000 x '+str(s)+'%',50000000*s//100,'CNY','P18','Notice controls')
emit('Historical_bridge','item|calculation|result|unit|claim|boundary',hist)
bases=['C','F','I'];states=['V0','VA','VB','VAB']
def months():
 for i in range(61):
  y,m=divmod(11+i,12);y+=2026;m+=1
  yield f'M{i+1:02}',max(t,date(y,m,1)),date(y,m,calendar.monthrange(y,m)[1])
weeks=[(f'W{i+1:03}',t+timedelta(days=i*7),min(end,t+timedelta(days=i*7+6))) for i in range((end-t).days//7+1)]
assert len(weeks)==263 and list(months())[-1][-1]==end
weeks13=weeks[:13]
routes=load('../EXHIBITS/Routes.csv')
# No attestations supplied. Do not copy corporate balances into payer tests.
emit('Funding_calendar','route|payer|native_unit|period|start|end|rule|minimum_post_floor_native|draw_capacity_native|result|scope|evidence',
 ([x['route'],x['entity'],x['currency'],n,s,e,'strictly positive' if n[0]=='W' else 'nonnegative',U,U,low(None,n[0] if n!='TAIL' else 'M'),'all tiers, states and stresses withheld individually',x['claim']+' U04 M01'] for x in routes for n,s,e in weeks13+list(months())+[('TAIL','2032-01-01','last obligation unknown')]))
emit('Weekly_conflicts','tier|state|period|start|end|protected_first|laser_sets_free|released_plant_slots|engineering_h|procurement_h|quality_h|support_h|account_h|finance_h|legal_h|treasury_h|optical_test_min|coherent_test_min|payer_cash_native|displaced_CNY|deadline_misses|status|claim',
 ([base,v,n,s,e,'mandatory calls, accepted delivery, service, payroll and maintenance']+[U]*15+['unresolved','I06 U03 U04 M01'] for base,v in it.product(bases,states) for n,s,e in weeks+[('TAIL','2032-01-01','through final duty')]))
measures=['VA−V0','VB−V0','VAB−V0','VAB−VA','VAB−VB','VAB−VA−VB+V0']
emit('Dated_cash_status','tier|state|period|first_day|last_day|nominal_FCFF_CNY|PV_at_policy_CNY|minority_claim_CNY|trapped_CNY|remit_tax_and_cost_CNY|parent_net_distributions_CNY|parent_net_after_calls_CNY|claim',
 ([base,v,n,s,e]+[U]*7+['U02 U04 U05 M01'] for base,v in it.product(bases,states) for n,s,e in [('t0',t,t),('stub',t+timedelta(days=1),dates[1])]+[(str(d.year),date(d.year,1,1),d) for d in dates[2:]]+[('extension','2032-01-01','open')]))
emit('Margins','tier|scenario|basis|measure|t0_and_stub_CNY|2027_31_PV_CNY|tail_PV_CNY|total_PV_CNY|verdict|claim',
 ([base,s,'full group FCFF',m]+[U]*4+['unresolved','U02 U03 U04 U05 M01'] for base,s,m in it.product(bases,[x['stress'] for x in load('../EXHIBITS/Downside.csv')],measures)))
print('Checked 56 A comparisons, 20 B timing points, 4 transfer tests, 11 trades, floors and calendar.',len(weeks),'weeks',len(routes),'funding perimeters. No company valuation.')
# Delayed qualification, normalized S2 against S1 in E7.3. No conversion to money.
def after_delay(r,years):
 return sum(df(date(y,12,31),r) for y in range(2029,2027+years))-1-df(date(2027,12,31),r)
duration=load('E7.3_boundaries.csv')
assert len(duration)==20
for x in duration:
 r=float(x['rate']); n=int(x['exposed_years'])
 check(sum(df(d,r) for d in dates[2:2+n]),x['annuity'])
 check(after_delay(r,n),x['edge_after_two_missed_years'])
lo,hi=.12,.15
assert after_delay(lo,5)>0>after_delay(hi,5)
for _ in range(60):
 mid=(lo+hi)/2
 if after_delay(mid,5)>0:lo=mid
 else:hi=mid
assert abs(after_delay(mid,5))<1e-12
emit('Qualification_switch','rate_decimal|edge_over_swap_blocks|basis|claim',[[r,round(after_delay(r,5),10),'Five-year exposure. S2 pays one at inception, receives one in 2029, 2030, 2031. S1 receives one in 2027 only. Illustration','M02'] for r in rates+[mid]])
print('20 duration checks. Illustrative rate crossover',mid)
