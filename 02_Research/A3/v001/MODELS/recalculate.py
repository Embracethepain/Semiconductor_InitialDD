"""A3-M01. Offline. Python 3 standard library. Run from any path. Inputs are local to this release."""
import math,csv,itertools,json,os
from pathlib import Path
M=Path(__file__).resolve().parent
P=M.parent
E=P/'EXHIBITS'
U='Unknown'
years=range(2027,2032)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def out(p,rows):
 with open(p,'w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def aid(n):return 'A3-ASM-%03d'%n
def cl(n):return 'A3-CLM-%03d'%n
def ids(*ns):return '|'.join(aid(i) for i in ns)
def divide(a,b):return U if U in (a,b) or not b else a/b
def gap(need,access):return U if U in (need,access) else max(0,need-access)
def good_sets(q,counts,stocks):
 if U in [q,*stocks,*counts]:return U
 assert len(stocks)==len(counts) and min(counts)>0 and min(stocks)>=0
 return min([q]+[math.floor(a/i) for i,a in zip(counts,stocks)])
def stages(installed,op,util,mix,yield_good,merchant,qualified,committed):
 # Physical units by compatible line, period and one matched pool. Yield must include both screening and the target bin.
 x=installed
 t=[]
 for f in [op,util,mix,yield_good,merchant,qualified]:
  assert f==U or 0<=f<=1
  x=U if U in (x,f) else math.floor(x*f)
  t.append(x)
 if U not in (x,committed):assert 0<=committed<=x
 return [*t,U if U in (x,committed) else x-committed]
def reconcile(demand,lot_rows,complete):
 # Each row a disjoint, same-lot, pre-netted entitlement or receipt, inventory or internal quantity. Pool cap is in accepted units.
 if demand==U or not complete or not lot_rows:return U,U
 if demand<0:raise ValueError('negative demand')
 seen=set();tot={};caps={};q=0
 for lot,pool,net,approved,timely,cap in lot_rows:
  if U in (lot,pool,net,approved,timely,cap):return U,U
  if not lot or not pool or lot in seen or min(net,approved,timely,cap)<0:raise ValueError('duplicate or invalid matched tranche')
  seen.add(lot)
  if pool in caps and caps[pool]!=cap:raise ValueError('inconsistent pool ceiling')
  caps[pool]=cap
  x=min(net,approved,timely)
  tot[pool]=tot.get(pool,0)+x
  if tot[pool]>cap:raise ValueError('shared output exceeded')
  q+=x
 return q,gap(demand,q)
def active(r):
 l=int(r['lanes_or_carriers']);g=int(r['distinct_colors']);k=int(r['factor'])
 a=l*k if r['operation']=='multiply' else g*math.ceil(l/g/k)
 z=r['outputs_per_ELS'];return a,math.ceil(a/int(z)) if z!='N/A' else 'N/A'
def produce():
 ass={r['assumption_id']:r for r in read(P/'ASSUMPTIONS.csv')}
 def v(n):return float(ass[aid(n)]['value'])
 loads=dict(zip(['DN','REF','UP'],[int(v(i)) for i in [1,2,3]]))
 shock=v(4);loss=v(5)
 routes={r['architecture_id']:r for r in read(M/'routes.csv')}
 pairs=read(M/'scenario_map.csv');cases={(s['architecture_id'],s['engineering_case']):s for s in read(M/'case_inputs.csv')}
 raw=read(M/'annual.csv');assert len(raw)==405 and len(pairs)==9 and len(cases)==81
 project=read(M/'project.csv')
 pj={(int(r['year_implied']),r['class'][:3]):round(1e6*float(r['planned_output_mn_per_year'])) for r in project}
 mix=read(M/'E3.6_migration.csv')
 scales={800:int(v(12)),1600:int(v(13))}
 d={'Global':[],'InnoLight':[]};anchors=[];events=[];cash=[];curves=[];sw=[]
 for a in raw:
  ar=a['architecture_id'];en=a['engineering_case'];c=cases[ar,en];design=routes[ar];y=int(a['year']);n=int(ar[-2:]);rate=int(c['nominal_Gbps'])
  per,els=active(c)
  assert str(per)==a['active_per_product']==c['expected_active'] and str(els)==a['modeled_ELS_per_dedicated_product']==c['expected_ELS']
  for pair in pairs:
   if en!=pair['engineering_case']:continue
   m=pair['market_scenario'];size=loads[m]
   assert size>0 and 0<shock<1 and 0<loss<1
   label={'DN':1,'REF':2,'UP':3}[m]
   r=dict(A2_input=a['input_id'],year=y,market=m,engineering=en,architecture=ar,technology=c['technology'],rate_Gbps=rate,product=c['route'],denominator=design['product_denominator'],unit=c['active_unit'],per_product=per,ELS_per_product=els)
   for lens,table in d.items():
    rid='A3-'+lens[0]+'-'+a['input_id']+'-'+m
    # Set membership means 100% of this selected block is on one route. No adoption weight for broader population.
    row=dict(id=rid,scope=lens,**r,scenario_products=size,conditional_active_need=per*size,conditional_ELS=els*size if type(els)==int else 'N/A',actual_portfolio_volume=U,actual_route_share=U,actual_gross=U,qualified_supply=U,accessible=U,actual_gap=U,decision='Conditional unit scale only',assumptions=ids(label,6)+'|'+a['assumption_ids'],claims=cl(28)+'|'+a['claim_ids'],sources='A3-INT-03|'+a['source_ids'],calendar_only=a['program_calendar_sources'])
    table.append(row)
   if n in [2,3,4,5,6,7,8,9,10,11,25,26] and y==2028 and m=='REF':
    gross=scales[rate]
    anchors.append(dict(**r,scope='Global 2028E • secondary citation',rate_modules=gross,assumed_route_share='Variable x from 0 to 1',active_floor_at_x0=0,active_per_1pp=round(gross*shock*per),active_ceiling_at_x1=gross*per,actual_mix=U,qualified_supply=U,gap=U,formula='Volume × x × per. Sum of exclusive shares <= 1 per rate. Do not combine ceilings.',claims=cl(24)+'|'+cl(28),sources='A3-SRC-101|A3-INT-01',assumptions=ids(4,6,12 if rate==800 else 13)))
   if n in (12,13) and y in (2027,2028) and m=='REF':
    u=22 if y==2027 else 23
    gross=int(v(u))
    anchors.append(dict(**r,scope=f'Global {y}E • pluggable development sensitivity',rate_modules=gross,assumed_route_share='Variable x from 0 to 1',active_floor_at_x0=0,active_per_1pp=round(gross*shock*per),active_ceiling_at_x1=gross*per,actual_mix=U,qualified_supply=U,gap=U,formula='Volume × x × per. Exclude CPO and NPO engines. No design release inferred.',claims=cl(46)+'|'+cl(28),sources='A3-SRC-101|A3-INT-01',assumptions=ids(4,6,u)))
   if n in (8,9,10,11) and y==2029 and m=='REF':
    gross=round(v(14)*v(15))
    anchors.append(dict(**r,scope='InnoLight 2029 • planned annualized all-module run rate only',rate_modules=gross,assumed_route_share='Variable x of ALL production, not a 1.6T mix',active_floor_at_x0=0,active_per_1pp=round(gross*shock*per),active_ceiling_at_x1=gross*per,actual_mix=U,qualified_supply=U,gap=U,formula='Annualized plan × utilization goal × all-output share × per. Never infer actual CY shipments.',claims=cl(25)+'|'+cl(28),sources='H82|A3-INT-01',assumptions=ids(4,6,14,15)))
   if n in (8,9,10,11):
    need=size*per
    # For the switch test start with one EML-only block, migrate eligible share to the alternative, once.
    for event,on in [('Persistent',True),('Normalization',y==2027),('Disruption',y==2028),('Substitution',y>=2028)]:
     sub=event=='Substitution'
     if sub and n in (9,11):continue
     impacted=int(round(size*shock)) if on else 0
     lost=0 if sub else impacted
     alternate=cases.get(('A2-AR-%02d'%(n+1),en)) if sub else None
     replacement=active(alternate)[0]*impacted if sub else 'N/A'
     new_need=per*(size-impacted) if sub else need
     matched=new_need-lost*per
     out_id='A3-ST-'+a['input_id']+'-'+m+'-'+event[:3]
     events.append(dict(id=out_id,**r,event=event,scope='InnoLight conditional matched block',products=size,pre_switch_need=need,post_switch_need=new_need,conditional_cover=matched,net_uncovered_if_stress=gap(new_need,matched),alternate_ar=alternate['architecture_id'] if sub else 'N/A',alternative_CW_added=replacement,alternate_cover= 'Assumed released and timely' if sub and on else 'N/A',unrecovered_products_low=0,unrecovered_products_high=lost,actual_cover=U,actual_gap=U,claims=cl(28)+'|'+cl(32),sources='A3-INT-01|A3-INT-02',assumptions=ids(label,4,6,7)))
     cash.append(dict(id=out_id,calendar_year=y,event=event,engineering=en,market=m,architecture=ar,active_unit=c['active_unit'],short_active_if_stress=lost*per,product_loss_low=0,product_loss_high=lost,contribution_CNY_per_product=U,foregone_CNYm_per_CNY1_if_all_permanent=lost/1e6,premium_CNYm_per_CNY1_if_full_replacement=lost*per/1e6,actual_CNYm=U,incremental_FCFF_CNYm=U,actual_alternative_supply=U,rule='Mutually exclusive endpoints. Reconcile displaced margin, recovery and lags. Substitution cost open.',claims=cl(32),sources='A3-INT-01|A3-INT-02',assumptions=ids(4,7,11)))
    if n==9:
     for event,lag,hold,keep in [('On plan',0,0,1),('One year ramp slip',1,0,1),('One year approval slip',0,1,1),('Two year approval slip',0,2,1),('Half reserved by others',0,0,v(9)),('Route blocked in 2028',0,0,0 if y==2028 else 1)]:
      projected=pj[y,'100'];production=pj.get((y-lag,'100'),0)
      ceiling=0 if y<2027+lag+hold else int(production*keep)
      curves.append(dict(**r,event=event,project='SJ-HEBI incremental 100mW • hypothetical single-bin DR8',plan_chips=projected,shifted_production=production,approval_block_years=hold,retained_fraction=keep,qualified_low_sensitivity=0,conditional_high_if_all_remaining_fit=ceiling,products=size,required_active=need,qualified_min_share_of_shifted_output=divide(need,production),share_of_remainder_needed=divide(need,ceiling),min_other_good_units_if_ceiling_realizes=gap(need,ceiling),additional_if_one_percent_net_scrap=math.ceil(need/(1-loss))-need,actual_eligible_supply=U,actual_residual=U,claims=cl(26)+'|'+cl(28),sources='A3-SRC-101|A3-SRC-131|A3-INT-01',assumptions=ids(label,5,6,8,9,10)))
 for z in mix:
  for m,size in loads.items():
   for y in years:
    q=round(size*shock)
    sw.append(dict(switch=z['switch_id'],year=y,market=m,engineering=z['engineering_case'],products=size,conditional_eligible=q,remove_ar=z['old_route'],remove_unit=z['removed_unit'],remove=q*int(z['removed_count']),add_ar=z['replacement_route'],add_unit=z['added_unit'],add=q*int(z['added_count']),actual_eligible=U,condition='Subject to equivalent release by deadline. No summation across years or variants for the same cohort.',claims=cl(28),assumptions=ids(4,6)+'|'+z['assumption_ids'],sources=z['source_ids']))
 for lens,rows in d.items():out(E/('E3.8_'+lens+'.csv'),rows)
 for k,t in [('8_anchor_bounds',anchors),('8_switches',sw),('8_stresses',events),('10_A6',cash),('10_thresholds',curves)]:out(E/('E3.'+k+'.csv'),t)
 suppliers=read(E/'E3.7_capacity.csv');flows=[]
 for b in suppliers:
  for y in years:
   for shockname,lag in [('Issuer timing',0),('Ramp +12 months',1),('Qualification +12 months',0),('Competing allocation',0),('Disruption',0)]:
    cls={'CW-100':'100','HP-400-COC':'400'}.get(b['technology_id']) if b['physical_pool']=='SJ-HEBI' else None
    plan=pj.get((y-lag,cls),0) if cls else U
    cap={'100':72000000,'400':12000000}.get(cls,U)
    factor=0 if ((shockname=='Disruption' and y==2028) or (shockname=='Qualification +12 months' and y==2027)) else v(9) if shockname=='Competing allocation' else 1
    flows.append(dict(record=b['record_id'],pool=b['physical_pool'],technology=b['technology_id'],year=y,scenario=shockname,unit='incremental '+cls+' mW '+('chips' if cls=='100' else 'CoCs')+'/year' if cls else b['unit'],full_design_if_known=cap,projected_output=plan,installed=U,operating=U,utilized=U,good_saleable=U,merchant=U,qualified=U,committed=U,uncommitted=U,ZJI_access=U,hypothetical_max_if_all_eligible=round(plan*factor) if cls else U,global_total=U,global_deficit=U,sources=b['source_ids'],claims=b['claim_ids'],assumptions=ids(8,9,10),note='Only SJ project has a calendar production scenario. No addition of shared rows.'))
 out(E/'E3.8_supply.csv',flows)
 colors=[]
 for a in [10,11]:
  for en in ['ENG_DN','ENG_REF','ENG_UP']:
   n=active(cases['A2-AR-%02d'%a,en])[0]//4;q=int(v(16));b=int(n*q*shock)
   alloc=[n*q-b,n*q+b,n*q,n*q]
   ok=good_sets(q,[n]*4,alloc)
   colors.append(dict(architecture='A2-AR-%02d'%a,engineering=en,modules=q,per_color=n,bin_A=alloc[0],bin_B=alloc[1],bin_C=alloc[2],bin_D=alloc[3],total_sites=sum(alloc),complete_sets=ok,short_despite_full_total=q-ok,claims=cl(29),sources='A3-INT-01|A3-SRC-136',assumptions=ids(4,6,16)))
 out(E/'E3.10_color.csv',colors)
 assert all(len(t)==1215 for t in d.values()) and len(sw)==315 and len(curves)==270 and len(cash)==630 and len(flows)==5*5*len(suppliers)
 print('Generated',len(raw),'A2 units,',len(events),'stresses,',len(curves),'thresholds,',len(flows),'supplier-year stresses')
if __name__=='__main__':produce()
