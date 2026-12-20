"""Reproduce the independent diagnostic tables. Python 3.10+ standard library. Run from any directory.
All examples are synthetic unless explicitly tied to a source. No company valuation."""
from pathlib import Path
from datetime import date,timedelta
from collections import Counter,defaultdict
from math import floor,ceil,isfinite
import csv, json, statistics, re
root=Path(__file__).resolve().parent
def read(name):return list(csv.DictReader((root/'inputs'/name).open(encoding='utf-8-sig')))
def save(name,rows):
 with (root/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def unique(rows,key):
 t={key(r):r for r in rows}
 assert len(t)==len(rows)
 return t
def merge(*lists):return '|'.join(dict.fromkeys(x for y in lists for x in y.split('|') if x))
def join_transfers():
 transfers=read('E3.10_A6.csv')
 stress=unique(read('E3.8_stresses.csv'),lambda r:r['id'])
 grid=unique(read('E3.8_InnoLight.csv'),lambda r:(r['A2_input'],r['market']))
 annual=unique(read('annual.csv'),lambda r:r['input_id'])
 assert len(transfers)==len(stress)==len(unique(transfers,lambda r:r['id']))==630
 assert len(grid)==1215 and len(annual)==405
 assert all(x[k]=='Unknown' for x in grid.values() for k in ['actual_portfolio_volume','actual_route_share','actual_gap'])
 rows=[]
 for t in transfers:
  s=stress[t['id']];a=annual[s['A2_input']];g=grid[s['A2_input'],s['market']]
  for k in ('event','engineering','market','architecture'):assert t[k]==s[k]
  assert t['calendar_year']==s['year']==g['year']==a['year']
  assert a['active_per_product']==s['per_product']==g['per_product']
  assert t['engineering']==a['engineering_case']==g['engineering']
  assert t['architecture']==a['architecture_id']==g['architecture']
  assert s['pre_switch_need']==g['conditional_active_need']
  v=int(s['products']); c=int(s['per_product']); yr=int(s['year'])
  assert v==int(g['scenario_products']) and v*c==int(g['conditional_active_need'])
  sw=t['event']=='Substitution'; on={'Persistent':True,'Normalization':yr==2027,'Disruption':yr==2028,'Substitution':yr>=2028}[t['event']]
  hit=v//100 if on else 0
  lost=0 if sw else hit
  assert lost*c==int(t['short_active_if_stress'])==int(s['net_uncovered_if_stress'])
  assert int(s['post_switch_need'])==c*(v-(hit if sw else 0))
  assert int(t['product_loss_high'])==lost
  alts={};altid=''
  if sw:
   altid=s['A2_input'].replace(s['architecture'],s['alternate_ar']);alts=annual[altid]
   assert int(s['alternative_CW_added'])==int(alts['active_per_product'])*hit
  assumptions=merge(t['assumptions'],s['assumptions'],g['assumptions'],a['assumption_ids'],alts.get('assumption_ids',''))
  assert ('A3-ASM-00'+{'DN':'1','REF':'2','UP':'3'}[s['market']]) in assumptions and 'A3-ASM-006' in assumptions and 'A2-' in assumptions
  rows.append(dict(transfer_id=t['id'],scenario=t['event'],year=yr,market=s['market'],engineering=s['engineering'],grid_id=g['id'],architecture=s['architecture'],annual_id=s['A2_input'],load=v,unit=s['unit'],per_product=c,base_need=v*c,exposed_products_if_stress=hit,unrecovered_max=lost,alternate_input=altid or 'N/A',alternate_units=s['alternative_CW_added'],assumed_eligibility=s['alternate_cover'],actual_eligibility='Unknown',switch_cost_CNY='Unknown' if sw and on else 'N/A',unit_fate_evidence='Unknown',economic_release='BLOCK',assumptions=assumptions,claims=merge(t['claims'],s['claims'],g['claims'],a['claim_ids'],alts.get('claim_ids','')),sources_as_submitted=merge(s['sources'],g['sources'],a['source_ids'],alts.get('source_ids','')),rule='Partition affected units once. Price switches even when no loss.'))
 save('A3-11_transfer_join.csv',rows)
 print('Transfer checks',len(rows),Counter(r['scenario'] for r in rows),Counter(r['switch_cost_CNY'] for r in rows))
# One physical serial may be assigned only once across all outcomes or orders.
def disjoint(*pools):
 combined=[x for pool in pools for x in pool]
 if len(combined)!=len(set(combined)):raise ValueError('duplicate serial or outcome')
 return set(combined)
def accepted(lots,bom,limit):
 used=set();count=Counter()
 for lot_id,color,serials,qualified,timely,released,other in lots:
  if any(x is None for x in (serials,qualified,timely,released,other)):return None
  ids=set(serials);used=disjoint(used,serials)
  if not (qualified|timely|released|other)<=ids:raise ValueError('bad intersection')
  count[color]+=len((ids & qualified & timely & released)-other)
 return min([limit]+[count[k]//v for k,v in bom.items()])
def lot(start,n,color='CW',reserved=0):
 s=set(range(start,start+n));return str(start),color,s,s,s,s,set(range(start,start+reserved))
def fee(margins,quoted,gates,bank,minimum,circular=False):
 # margins are present value differences before fees, with a single common signing fee.
 if circular or set(gates)!=set(GATES) or any(v is not True for v in gates.values()):return 'BLOCK'
 if len(margins)!=2 or len(bank)!=13 or len(minimum)!=13:return 'BLOCK'
 if any(type(x) not in (int,float) or not isfinite(x) for x in [*margins,quoted,*bank,*minimum]) or quoted<0:return 'BLOCK'
 if any(x-quoted<y for x,y in zip(bank,minimum)):return 'BLOCK'
 return 'PASS' if quoted<min(margins) else 'REJECT'
GATES='firm_order positive_contribution joint_supply approved_revision signed_priority legal_release timely_delivery comparator displaced_margin after_tax_cash tail_cost provenance validated_floor downside'.split()
def controls():
 rows=[]
 def check(gap,name,actual,want):
  assert actual==want,(name,actual,want)
  rows.append(dict(gap=gap,case=name,observed=str(actual),required=str(want),check='PASS'))
 c={'CW':4};base=[lot(0,399)]
 for initial,inc,want in [(399,1,1),(396,3,0),(400,8,0)]:
  old=[lot(0,initial)]
  check('A3-09',f'{initial} plus {inc} at 4 per order, cap 100',accepted(old+[lot(1000,inc)],c,100)-accepted(old,c,100),want)
 s=set(range(100));joint=('A','CW',s,set(range(60)),set(range(40,100)),s,set())
 check('A3-09','60 timely and 60 approved with 20 overlapping',accepted([joint],{'CW':1},100),20)
 check('A3-09','unknown joint eligibility',accepted([(*joint[:3],None,*joint[4:])],c,100),None)
 try: accepted(base+[lot(398,2)],c,100);dup=False
 except ValueError:dup=True
 check('A3-09','duplicate serial in separate purchases rejected',dup,True)
 colors={i:1 for i in range(4)}
 before=[lot(20000*j,n,j) for j,n in enumerate([9900,10100,10000,10000])]
 for name,adds,cap,want in [('wrong bin',[lot(90000,100,1)],10000,0),('even split',[lot(90000+i*500,25,i) for i in colors],10000,25),('right bin',[lot(90000,100,0)],10000,100),('downstream cap',[lot(90000,100,0)],9940,40),('already reserved',[lot(90000,100,0,100)],10000,0)]:
  check('A3-09',name,accepted(before+adds,colors,cap)-accepted(before,colors,cap),want)
 # Failure scenarios use disjoint serial IDs across order allocations, also test the fate partition.
 for dup in [True,False]:
  try:x=disjoint({1,2},{2 if dup else 3},{4});rejected=False
  except ValueError:rejected=True
  check('A3-11','loss / delay / switch collision '+str(dup),rejected,dup)
 ok=dict.fromkeys(GATES,True)
 for k in GATES:check('A4-04','missing '+k,fee([1,.2],.1,{**ok,k:None},[1]*13,[.4]*13),'BLOCK')
 for name,p,b,loop,want in [('strict surplus',.19,[1]*13,False,'PASS'),('equality',.2,[1]*13,False,'REJECT'),('loses to alternative',.25,[1]*13,False,'REJECT'),('fee rebate loop',.1,[1]*13,True,'BLOCK'),('cash floor week 9',.1,[1]*8+[.45]+[1]*4,False,'BLOCK'),('missing week',.1,[1]*12,False,'BLOCK')]:
  check('A4-04',name,fee([1,.2],p,ok,b,[.4]*13,loop),want)
 save('control_tests.csv',rows);print('Synthetic checks',Counter(x['gap'] for x in rows))
def financial():
 d0=date(2026,12,19)
 df=lambda d,r:(1+r)**(-(d-d0).days/365)
 rows=[]
 for r in [.08,.10,.12,.15]:
  d1=date(2027,12,31);d2=date(2028,12,31)
  for perm in [0,.25,.5,.75,1]:
   saved=df(d1,r)-(1-perm)*df(d2,r)
   rows.append(dict(discount=r,permanent_fraction=perm,pv_per_net_yuan=round(saved,6),min_affected_net_CNY_per_1_CNY_fee=round(1/saved,5),five_year_level_net_cash_per_1_CNY=round(1/sum(df(date(y,12,31),r) for y in range(2027,2032)),6)))
 save('A4-03_wait.csv',rows)
 save('A4-03_dates.csv',[dict(delivery=str(d),assumed_total_lead_weeks=w,latest_start_excluding_earlier_freeze_or_expiry=str(d-timedelta(weeks=w)),days_from_cutoff=(d-timedelta(weeks=w)-d0).days) for d in [date(2027,3,31),date(2027,6,30)] for w in [8,12,16,26,52]])
 # A constant-unit comparison, all inputs synthetic. Complete coverage-state PV, not probability weighted.
 rows=[]
 for r in [.08,.10,.12,.15]:
  for fx in [.9,1,1.1]:
   for loss in [0,.05]:
    for delay in [0,90,365]:
     for tail in [0,.1]:
      pv=1*fx*(1-loss)*df(date(2027,12,31)+timedelta(days=delay),r)-.7-tail*df(date(2032,12,31),r)
      rows.append(dict(annual_rate=r,fx_multiplier=fx,credit_loss=loss,collection_delay_days=delay,exit_outflow_2032=tail,net_pre_FX_receipt_2027=1,signing_cost=.7,alt_pv=.1,pv_vs_continuation=round(pv,6),pv_vs_alt=round(pv-.1,6),strict_both=pv>.1,minimum_day0_headroom=.7))
 save('X-05_sensitivity.csv',rows)
 print('Synthetic PV',len(rows),sum(x['strict_both'] for x in rows),min(x['pv_vs_alt'] for x in rows),max(x['pv_vs_alt'] for x in rows))
 # Source RLC. Medians from the embedded chart at x=140+130.5*(year-2022), +/-3px. Grid bottom y=674.5. 
 out=[]
 for rate,ys,anchor in [(800,[494,460,457,483,521],58),(1600,[565,493,387.5,262,159],87)]:
  for y,v in enumerate(ys,2027):
   idx=(674.5-v)/(674.5-ys[1]); vol=anchor*idx
   for share,haircut in [(.05,.2),(.1,.1),(.2,0)]:
    out.append(dict(Gbps=rate,year=y,chart_median_pixel_y=v,chart_index_2028_100=round(100*idx,2),Citi_anchor_2028_m=anchor,synthetic_global_m=round(vol,2),illustrative_share=share,illustrative_cancellation=haircut,scenario_units_m=round(vol*share*(1-haircut),3),scope='Single-end local units. No released mix implied. Do not sum rate cases into chip demand.'))
 save('A3-02_shape.csv',out)
 print([(x['Gbps'],x['year'],x['synthetic_global_m']) for x in out[::3]])
if __name__=='__main__':join_transfers();controls();financial()
def early():
 # Illustrative timing proxy only. Group cash purchases of fixed, intangible and other long-term assets. CNY million.
 paths={'Q2 repeat':(-1567.89884460,2872.96191249),'Q3 repeat':(6208.76936247,4358.71436912),'9M average':(8008.44419449/3,9160.87556449/3)}
 rows=[]
 for path,(cfo,cap) in paths.items():
  for shock in [0,10911*(.801-.60)]:
   for w in range(1,14):
    x=w*(cfo-cap)/13-(shock if w>=8 else 0)
    rows.append(dict(scenario=path,week=w,week_end=str(date(2026,12,19)+timedelta(days=w*7)),OCF_per_week=round(cfo/13,4),cash_capex_per_week=round(cap/13,4),temporary_shortfall_in_week8_CNYm=round(shock,4),cumulative_before_financing_CNYm=round(x,4),parent_spendable='Unknown',basis='One group quarter spread evenly. Additional sensitivity holds a June top-five proxy shortfall to week 13. No financing, treasury floor or distribution inference. S081 S034 H82 F140.'))
 save('00-01_group_stress.csv',rows)
 # Matched decision dates, in CNY not millions. Replacement payments before collected margin, zero residual inventory.
 o=[]
 for probability in [.1,.25,.5,1.0]:
  for permanent in [0,.25,1]:
   for volume in [0,40,100]:
    for cost in [0,40]:
     pv=volume*(1000*(1.1**(-377/365)-(1-permanent)*1.1**(-743/365))-cost)
     # option vs a timely alternate that protects identical sets and costs 7000 now. Only if alternate really exists.
     before=probability*pv;ceiling=min(before,7000)
     o.append(dict(shortage_frequency_assumption=probability,permanent_share=permanent,extra_accepted_sets_given_shortage=volume,after_tax_CNY_per_set=1000,incremental_exercise_cash_per_set_at_signing_if_called=cost,benefit_vs_wait_pre_fee=round(before,2),benefit_vs_equivalent_alternate_pre_fee=7000,strict_upfront_fee_boundary_CNY=round(ceiling,2),scope='Assumed alternate has identical residual cash except for its fee. No approved fee or probability.'))
 save('A4-03_option_grid.csv',o)
# Note for day counts, 19 Dec 2026 to 31 Dec 2027 is 377 days, then 366 to 31 Dec 2028.
if __name__=='__main__':early()

def first_eight():
 # These cases are separate illustrations. Never use them as a joint forecast.
 from itertools import product
 release=[]
 for rescheduled,cut in product([0,.1,.25],[0,.05,.1]):
  current=100*(1-rescheduled)*(1-cut)
  release.append(dict(normalized_original_value=100,share_outside_window=rescheduled,cut_on_retained_units=cut,in_window_revenue_index=round(current,3),permanent_unit_loss='Unknown',basis='Assumed normalized release and price changes. Excluded quantities may be deferred, lost, or counted in error.'))
 save('00-09_order_realization.csv',release)
 bounds=[]
 for orders,pool,spare in product([900,950,1000,1050],[(0,0),(0,40),(40,40)],[955,1000,1100]):
  clo=min(spare,930+pool[0]);chi=min(spare,980+pool[1])
  lo=max(0,orders-chi);hi=max(0,orders-clo)
  # This is the change if the independent substitute is used in each baseline state.
  recovered=[min(orders,spare,b+a)-min(orders,spare,b) for a,b in product(range(pool[0],pool[1]+1),range(930,981))]
  assert 0<=lo<=hi<=orders and min(recovered)>=0 and max(recovered)<=pool[1]
  bounds.append(dict(assumed_profitable_firm_units=orders,baseline_usable_low=930,baseline_usable_high=980,independent_substitute_low=pool[0],independent_substitute_high=pool[1],shared_process_cap=spare,complete_capacity_low=clo,complete_capacity_high=chi,residual_misses_low=lo,residual_misses_high=hi,restored_units_low=min(recovered),restored_units_high=max(recovered),scope='Single build window. All counts assumed. No assignment to actual orders or supplier promises.'))
 save('A3-01_shortfall_bounds.csv',bounds)
 terminal=[]
 for needs_a,needs_b,copies,extra_a,extra_b in product([0,1],[0,1],[1,2],[0,1],[0,1]):
  pos_a=needs_a*copies*2*(1+extra_a);pos_b=needs_b*copies*2*(1+extra_b)
  terminal.append(dict(new_400G_wave_to_Slough=needs_a,new_400G_wave_to_Docklands=needs_b,working_and_dedicated_copies_per_leg=copies,assumed_regenerators_per_Slough_path=extra_a,assumed_regenerators_per_Docklands_path=extra_b,Slough_line_ends=pos_a,Docklands_line_ends=pos_b,total_line_ends=pos_a+pos_b,incremental_group_units='Unknown',scope='Assume up to one new 400G service per destination. Two line ends per optical span. Exclude client optics, shared protection and spares. A line end may be embedded.'))
 save('B4a-04_terminal_positions.csv',terminal)
 bid=[]
 for inc,s,c,k in product([4800,6400,8000],[0,400,800],[.05,.15,.25],[4400,5200,6000]):
  net=(inc-s)*(1-c)
  bid.append(dict(incumbent_per_end_USD=inc,switch_per_end_USD=s,channel_fraction=c,delivered_cost_USD=k,net_ceiling_at_zero_extra_value_per_end_USD=round(net,2),supplier_margin_per_end_USD=round(net-k,2),pair_improvement_to_parity_USD=round(max(0,2*(k/(1-c)-inc+s)),2),scope='400G two-end comparison. Middle price based on E02. Other prices are +/-25 percent. All switching, cost and channel levels are assumptions.'))
 save('B2-08_bid_sensitivity.csv',bid)
 print('First eight illustrative rows',len(release),len(bounds),len(terminal),len(bid))
if __name__=='__main__':first_eight()
