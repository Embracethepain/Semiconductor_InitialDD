"""Recompute the illustrative B1/B2 sensitivity grids and USAC statistics.

Run python buyer_benchmarks.py in this folder. Standard library only.
No row is a quote, named account forecast or procurement release.
"""
import csv, statistics as st, collections, math
from pathlib import Path
from datetime import date
p=Path(__file__).parent
def read(n):
 with open(p/(n+'.csv'),encoding='utf-8-sig') as f:return list(csv.DictReader(f))
rows=[]
def record(gap,origin,description,unit,value,note):
 rows.append(dict(gap=gap,source_or_fixture=origin,scenario=description,unit=unit,value=round(value,6),interpretation=note))
# B2-08. Salumanus USD reference at 400G in 400G mode. The rest are assumptions.
P=16*400
for switch in (0,400,800):
 for share in (0.05,0.15,0.25):
  delivered=5200
  bid=P-switch
  maxnet=bid*(1-share)
  desc=f'USD {P} per unit, switching {switch}/unit, channel retains {100*share:g}% of buyer price'
  record('B2-08','E02',desc,'USD/unit',maxnet,'Maximum InnoLight net receipt for equal service')
  record('B2-08','E02',desc,'USD/pair',2*(delivered/(1-share)-bid),'Additional buyer benefit to break even at assumed USD 5200 cost. Negative means headroom')
# B2-04. Salumanus euro illustration. Both ends of two 400GE clients, full duplication in second case.
h=(date(2032,1,1)-date(2027,1,1)).days*24
assert h==43824
for paths in (1,2):
 m=2*paths
 energy=lambda watts:watts*h*1.4*.5/1000
 split=2*m*(6500+energy(18))
 incumbent=m*(10000+energy(25))
 for rival,basis in [('split 400ZR',split),('aggregate 800ZR',incumbent)]:
  for overhead in (0,4000,8000):
   for watts in (25,29.5,30):
    desc=f'{paths} full path(s), {rival}, {overhead} extra candidate cost per service, {watts} W per candidate'
    record('B2-04','E03, B1-S43 and N11',desc,'EUR/module',(basis-overhead)/m-energy(watts),'Conditional buyer parity, EUR 0.50/kWh and PUE 1.4. Excludes unmatched lease and terminal')
 record('B2-04','E03',f'{paths} path(s), split versus aggregate, both endpoints','EUR/service',split-incumbent,'Five-year undiscounted vendor price illustration at EUR 0.50/kWh and PUE 1.4')
# B2-06. USAC public applicant line statistics. Never add a new build to rent on the same pair by default.
rent=read('USAC_rent')
assert len(rent)==len({r['form_471_line_item_number'] for r in rent})==1205
for key in ('form_471_line_item_number','funding_request_number','ben'):
 out=collections.defaultdict(list)
 for r in rent:out[r[key]].append(float(r['total_monthly_cost']))
 medians=[st.median(v) for v in out.values()]
 for label,x in zip(['25th','50th','75th'],st.quantiles(medians,n=4,method='inclusive')):
  record('B2-06','E04',f'FY2025, {key}, {len(out)} groups, {label} percentile','USD/month',x,'Each group contributes its median. Inclusive quantiles. Unit count 1 does not prove a fiber pair.')
 for share in (0,0.25,1):
  record('B2-06','E04',f'{key}, {len(out)} groups. {share:g} rent fraction avoidable','USD/LR2',st.median(medians)*60*share/2,'Additional per-end premium versus split solely from avoided rent over 60 months. Zero against equivalent one-pair optics.')
build=read('USAC_build')
for target in (10,20):
 vals=[float(r['total_one_time_costs']) for r in build if .9*target<=float(r['reference_km'])<=1.1*target]
 for label,x in [('min',min(vals)),('max',max(vals))]:
  record('B2-06','E04 E05',f'{target} km +/-10%, {len(vals)} requests, {label}','USD/request',x,'Special construction. Different years and sites. Site-specific charges are not pair savings.')
for r in read('USAC_optics'):
 gross=float(r['total_one_time_cost'])*float(r['one_time_quantity'])
 record('B2-06' if 'LR4' in r['model_of_equipment'] else 'B2-08','E04 E05',r['form_471_line_item_number']+' '+r['model_of_equipment'],'USD/line before discounts',gross,'Funding status '+r['form_471_frn_status_name']+'. Do not substitute eligible fraction or assume fulfillment.')
# B2-05. Difference between reference ratings. Average load must be measured.
for watts,ref in [(29.5,'B1-S43'),(25,'E03'),(30,'N11')]:
 for tariff in (.1,.5):
  for duty in (.5,1):
   delta=4*18-2*watts
   record('B2-05',ref,f'One path, 800ZR {watts} W per end, EUR {tariff}/kWh, energized share {duty}','EUR/service',delta*h*1.4*tariff*duty/1000,'Delta in optics electricity only. PUE 1.4 assumed, zero use when de-energized.')
# B1-06. Rounded HK statement inputs. PRC note amounts in CNY million.
revenue=41355.212
delta=revenue-19086.492-22088.75538203
record('B1-06','S081 H45','H1 2026 HK less PRC transceiver product cost','CNY m',delta,'Product revenue minus HK gross profit minus PRC product cost')
record('B1-06','S081 H45','H1 2026 product margin gap','bp',10000*delta/revenue,'Calculated before presentation rounding')
record('B1-06','S081 H45','H1 2026 segment cost difference','CNY m',22247.711-22077.77381791,'Segment perimeter differs from product')
for period,hk,prc,tax,impair in [('2026 H1',22639.614,22454.68814044,171.86283681,13.06292618),('2025 H1',9069.897,8972.96683976,44.95776874,51.97261183)]:
 residual=hk-prc-tax-impair
 assert abs(residual)<.001
 record('B1-06','S081 H45',period+' group bridge residual','CNY m',residual,'HK cost less PRC cost, taxes and surcharges, inventory/contract impairment. Arithmetic only.')
for y in (.70,.80,.90,.95):
 record('B1-06','Assumptions',f'Gross buyer price 100, channel 15%, attempt cost 60, support plus displacement 10, yield {y:g}','index/accepted unit',85-60/y-10,'Repeat separately for P02, P03, P04. Illustrative only. No assignment to actual products.')
# B2-01 and B2-02. Decimal GB and no overhead. Remote fraction after compression.
for share in (0,.25,.5,1):
 record('B2-01','B2-SRC-019',f'OPT-66B, 10 requests/second, remote byte fraction {share:g}','Gbit/s',1.13*8*10*share,'Illustration only. P99 overlap and directional rates unknown.')
for km in (10,20,100):
 for rate in (400,800):
  s=1.13*8/rate*1000
  record('B2-02','B2-SRC-019 E06',f'{km} km one way, 1.13 GB at {rate} Gbit/s plus 1 round trip','ms',s+km*.01,'No congestion, processing or loss. Single flow must be able to use line rate.')
  record('B2-02','E06',f'{km} km one way at {rate} Gbit/s','MB in flight',km*.01*rate/8,'Bandwidth-delay product at propagation-only RTT of 10 microseconds/km')
# B2-03 protected service. Dedicated 1+1. Both routes require independent residuals. Capacity assumed fungible within a path.
for obligation in (400,800):
 for spare0,spare1 in ((0,0),(400,0),(400,400),(800,800)):
  count=sum(math.ceil(max(0,obligation-s)/400) for s in (spare0,spare1))
  record('B2-03','E07',f'Dedicated protection. {obligation} Gbit/s per direction. Uncommitted symmetric spares {spare0} and {spare1} Gbit/s','400G plugs',2*count,'Two distinct disjoint full paths. Infeasible if a shared outage disables both. Do not aggregate unrelated pairs.')
# B1-05 test station example. B2-09 steady invoices.
for y in (.8,.95):
 starts=math.ceil(104/y)
 record('B1-05','Assumptions',f'100 orders plus 4 spares, 30 min per start, yield {y:g}','hours',starts*.5,'Expected-yield sizing. One approved DSP and laser kit per start. Actual output can be below plan.')
for term in (30,75,100):
 record('B2-09','H82',f'CNY 36.5m/year invoiced evenly, collection at day {term}','CNY m',36.5*term/365,'Steady receivables, excludes acceptance and batch effects')
with open(p/'buyer_benchmarks.csv','w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print('Rows',len(rows))
