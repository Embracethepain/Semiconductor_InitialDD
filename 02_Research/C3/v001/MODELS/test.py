"""Independent arithmetic, route replay and synthetic capacity rehearsals. Run from v001."""
from prepare import *
from collections import Counter
import copy
A=ex('A6','E6.1_structures');B=read(root/(q+'Partner_Release_v003/GB2_POPULATION.csv'))
assert len(A)==12 and {a['A6_import'] for a in A}=={'NO'}
cp=ex('A7','E7.2_controls'); assert len(cp)==22 and all(i['actual_residual']=='Unknown' for i in cp)
assert len({r['opportunity_id'] for r in B})==45 and Counter(r['approved_GB2'] for r in B)=={'CONDITIONAL':38,'EXCLUDE':7} and all(r['G09_release']=='NO' for r in B)
assert len({p for r in B for p in r['project_ids'].split('|')})==46
filt=[r for r in ex('B6','E11.1_gates') if r['opportunity_id']=='B4a-OPP-019']
assert ''.join(r['rating'] for r in filt)=='CCCPCUUU'
write(E+'E14.8_purchase.csv',[{**{k:r[k] for k in ['opportunity_id','gate_id','finding','rating','disposition']},**meta([8,10,17],'C3-P4|C3-B6|C3-B7',[2,7])} for r in filt])
routes=read(root/(v+'E14.5_routes_v002.csv')); step={(r['from_node'],r['event']):r['to_node'] for r in routes};assert len(step)==23
tests=read(root/(v+'ROUTE_TESTS.csv'))
for i,name,events,end in [(11,'Pre-start repair needs recheck','conflict|prestart_resolved','RECHECK_ENTRY'),(12,'Late A','A_only|expired','HOLD'),(13,'Late B','B_only|expired','HOLD'),(14,'Expired conflict','both|collision|expired','HOLD'),(15,'Evidence failure','both|insufficient','HOLD')]:
 tests.append(dict(case_id='T'+str(i),case=name,events=events,terminal=end,expected=end))
for r in tests:
 node='00'
 for event in r['events'].split('|'):node=step[node,event]
 assert node==r['terminal']
 r.update(actual=node,check='PASS',**meta([14,15],'C3-P6|C3-D',[6,12],'SYNTHETIC'))
write('REVIEW/ROUTE_REPLAY.csv',tests)
# Discount and cash schedule calculations. No case cash supplied.
t0=dt.date(2026,12,19);dates=[dt.date(y,12,31) for y in range(2027,2032)]
def df(t,r):return (1+r)**(-(t-t0).days/365)
grid=ex('A6','E6.3_gross_grid');tim=ex('B6','E11.3_timing')
for x in grid:
 r=float(x['rate']);fac=sum(df(d,r) for d in dates[:int(x['years'])]);p=df(dates[0],r)
 assert abs(float(x['S2_minus_S1'])-(float(x['gross_S2_sets'])/100*fac-1-p))<1e-10
 assert math.floor(100*(1+p)/fac)+1==int(x['minimum_whole_S2_sets'])
for x in tim:
 assert abs(float(x['annual_net_FCFF_CNY_m'])-1/sum(df(d,float(x['rate'])) for d in dates if d.year>=int(x['first_FCFF'])))<1e-11
assert len(U('C2','MODELS/annual.csv'))==112
for x in U('C2','MODELS/annual.csv'):
 assert abs(df(dt.date.fromisoformat(x['date']),float(x['rate']))*float(x['FCFF_CNYm'])-float(x['PV_CNYm']))<1e-8
an=[];sens=[]
for r in [.08,.10,.12,.15]:
 D=[df(d,r) for d in dates];early=dates[0]-dt.timedelta(days=10)
 data=dict(restore_2027=[0,1,0,0,0,0],shift_10d=[1,-1,0,0,0,0],shift_1y=[0,1,-1,0,0,0],B_start_2028=[0,0,1,1,1,1],B_start_2029=[0,0,0,1,1,1])
 for name,vec in data.items():
  series=[early]+dates
  annual=1/sum(df(d,r)*z for d,z in zip(series,vec))
  m=meta([13,20],'C3-A6|C3-B6|C3-C2|C3-M0|C3-D',[8,9],'ISOLATED PARITY TEST')
  for d,z in zip([t0]+series,[-1]+vec):
   y=z*annual if d!=t0 else -1
   an.append(dict(test=name,rate=r,date=d,nominal_FCFF_CNYm=y,DF=df(d,r),PV_CNYm=y*df(d,r),**m))
  assert abs(sum(a['PV_CNYm'] for a in an[-7:]))<1e-10
  sens.append(dict(test=name,rate=r,PV_cost_CNYm=1,parity_flow_CNYm=annual,units='CNYm each active date with sign in annual',first_cash=next(d for d,z in zip(series,vec) if z),rule='Strictly exceed parity and economic floor. Do not combine examples.',**m))
write(E+'E14.9_annual.csv',an);write(E+'E14.9_parity.csv',sens)
# Scratch bridge for a controller to populate outside this research environment. Never infer zero.
bridge=[]
for scenario,path,state,period in it.product(['DN','REF','UP'],['SQ','ALT','INIT'],['Neither','A','B','AB'],[str(t0)]+list(map(str,dates))+['2032-12-31','2033-12-31','remaining tail by date']):
 bridge.append(dict(scenario=scenario,path=path,state=state,period=period,obligation_revision='Unknown',entity='Unknown',payer='Unknown',currency='Unknown',native_cash_m='Unknown',CNY_per_native='Unknown',after_tax_group_FCFF_before_residual_CNYm='Unknown',unbooked_cost_CNYm='Unknown',unbooked_displaced_FCFF_CNYm='Unknown',net_CNYm='Unknown',reason='No signed schedules. Replace with exact dates. Tail once only.',**meta([16,17,21],'C3-M0|C3-M3|C3-M4|C3-C1',[8,10],'UNKNOWN')))
write(E+'E14.9_cash_template.csv',bridge)
# Workday indices are synthetic, local to one hypothetical calendar. Dated slots must be supplied afresh.
split=ex('C2','E14.4_hours');base={t:sum(int(r['proposed_person_hours']) for r in split if r['file']==t and r['proposed_person_hours']!='Unknown') for t in 'AB'}
assert base=={'A':40,'B':24}
def add(x):
 if x is None:return None
 g,e=x
 if not 0<=e<=g:return None
 return g-e
def compute(t,extras,proof):
 net=[add(x) for x in extras]
 if None in net or sum(x[1] for x in extras)>base[t]:return 'Unknown','Hold'
 total=base[t]+sum(net)
 return total,('Over cap' if total>base[t] else 'Review only' if proof else 'Hold')
refs=read(root/(v+'HOURS_TESTS.csv'))
for x in refs:
 n=x['case'];ok=(1,1);inc=(1,0);a,b,c=ok,ok,ok;pa=pb=True
 if n=='missing':a=b=c=None
 if n in ('both_over','A_over'):a=inc
 if n in ('both_over','B_over'):b=c=inc
 if n=='A_over':b=c=None
 if n=='unsigned' or n=='duplicate':pa=pb=False
 if n in ('collision','revoked'):pb=False
 if n in ('missing_proof','expiry','B_over'):pa=False
 if n=='excess_overlap':c=(1,2)
 if n=='double_claim':b,c=(13,13),(12,12)
 if n=='negative':a=(-1,0)
 if n=='zero':a=b=c=(0,0)
 for t,d,permitted in [('A',[a],pa),('B',[b,c],pb)]:
  val,result=compute(t,d,permitted)
  assert str(val)==x[t+'_total'] and result==x[t+'_test'],(n,t,val,result)
  assert str('Unknown' if val=='Unknown' else base[t]-val)==x[t+'_margin']
 x.update(A_duty=str(a),B_Quality=str(b),B_sponsor=str(c),proof_A=pa,proof_B=pb,check='PASS',basis='Independent equivalent inputs (gross, embedded), not recovered workbook inputs. None is missing or invalid.')
write('REVIEW/HOURS_REPLAY.csv',refs)
# Person or facility, event, date, exact start and finish. One shared key colliding in time blocks both-file admission.
def collision(events):
 for x,y in it.combinations(events,2):
  if x['event']==y['event'] or (x['token']==y['token'] and max(x['start'],y['start'])<min(x['end'],y['end'])):return True
 return False
def schedule(which,shared=False,shift=False,blocked=False):
 events=[]
 for t in which:
  for i,r in enumerate(z for z in split if z['file']==t and z['proposed_person_hours'] not in ['0','Unknown']):
   k=r['line'];h=int(r['proposed_person_hours'])
   # Hypothetical bounded task blocks compressed to one token per line. Not an instruction to schedule staff.
   day=([1,1,2,2,3,4,1,3,5] if t=='A' else [1,2,4,2])[i];tok=t+k
   if shared and k in ('R06','3'):
    tok='CTRL'
    if t=='B' and shift:day+=1
   start=(day-1)*24+9
   events.append(dict(file=t,line=k,token=tok,event='evt-'+t+k,day=day,start=start,end=start+h,h=h))
 if blocked:events.append(dict(file='base',line='mandatory',token='AR04',event='core',day=2,start=34,end=35,h=1))
 return events
cases=[];slots=[]
for cid,which,shared,shift,blocked,deadline,proof,expected in [
 ('D0','',0,0,0,10,0,'D0'),('A_ONLY','A',0,0,0,10,1,'REVIEW ONLY'),('B_ONLY','B',0,0,0,5,1,'REVIEW ONLY'),('DUAL_DISTINCT','AB',0,0,0,10,1,'REVIEW ONLY'),('DUAL_COLLISION','AB',1,0,0,10,1,'CONFLICT'),('BACKUP_RECHECK','AB',1,1,0,10,1,'RECHECK ENTRY'),('MISSED_FREEZE','AB',1,1,0,4,1,'STOP LATE FILE'),('CORE_CONFLICT','A',0,0,1,10,1,'CONFLICT'),('NO_EVIDENCE','AB',0,0,0,10,0,'HOLD')]:
 events=schedule(which,shared,shift,blocked)
 for t in which:assert sum(e['h'] for e in events if e['file']==t)==base[t]
 coll=collision(events);late=any(e['day']>deadline for e in events)
 status='D0' if not which else 'HOLD' if not proof else 'STOP LATE FILE' if late else 'CONFLICT' if coll else 'RECHECK ENTRY' if shift else 'REVIEW ONLY'
 assert status==expected
 tags=meta([11,12,15],'C3-D|C3-M5|C3-P6',[4,5,6,13],'SYNTHETIC. NO PERMISSION')
 cases.append(dict(test=cid,files=which or 'Neither',A_h=40 if 'A' in which else 'Inactive',B_h=24 if 'B' in which else 'Inactive',illustrative_deadline_day=deadline if which else 'N/A',assumed_complete_evidence=proof,conflict=coll,late=late,disposition=status,interpretation='Slot stress only. Other duties assumed included for tests. Does not establish feasibility or workflow precedence.',**tags))
 slots.extend([dict(test=cid,**e,**tags) for e in events])
write(E+'E14.9_scenarios.csv',cases);write(E+'E14.9_slots.csv',slots)
# One economic event exactly once. Synthetic units, excluded from underwriting.
assert collision([slots[0],dict(slots[0],token='different')])
def charge(entries):
 d={}
 for k,t,x in entries:
  if k in d or x<0:raise ValueError(k)
  d[k]=(t,x)
 return {t:sum(x for j,x in d.values() if j==t) for t in 'AB'}
assert charge([('source','A',5),('adapt','B',2)])==dict(A=5,B=2)
try:charge([('reuse','A',5),('reuse','B',5)])
except ValueError:pass
else:raise AssertionError
print(len(grid),'A6 tests,',len(tim),'B6 tests, 112 C2 cash rows, 20 parity tests, 15 routes, 15 duties, 9 calendar cases and single-charge checks PASS')
