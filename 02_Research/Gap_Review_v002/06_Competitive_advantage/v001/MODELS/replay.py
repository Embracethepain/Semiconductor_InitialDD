"""Python 3. No network or third party dependencies. R06 buyer arithmetic only.
All economic inputs are synthetic tests, not prices, dates or probabilities.
"""
import csv,itertools,math
from pathlib import Path
out=Path(__file__).resolve().parents[1]
def write(name,head,rows):
 with (out/name).open('w',encoding='utf-8-sig',newline='') as f:
  x=csv.writer(f);x.writerow(head.split('|'));x.writerows(rows)
# One service-equivalent terminal pair, full fixed work burden, 3 flat years, euro before VAT.
runs=['Frictionless boundary','Limited change','Disruption']
factors=[
 ('A01','Elapsed service years','years',[3]*3,'Short comparison window, no forecast. Year 0 cutover and year 3 exit.'),
 ('A02','Integration and coding','hours',[0,4,12],'Additional buyer work relative to a supported reorder.'),
 ('A03','Lab, documentation and release','hours',[0,8,24],'Incremental shared qualification effort charged once.'),
 ('A04','Loaded resource cost','EUR/hour',[80]*3,'Round conversion unit, no local wage or approved burden.'),
 ('A05','Planned service impact','minutes',[0,5,30],'Net of protection. Any unacceptable interruption vetoes the route.'),
 ('A06','Value of lost service','EUR/minute',[20]*3,'Internal opportunity cost only. Excludes external claims.'),
 ('A07','Extra licence and spare pool','EUR up front',[0,100,300],'Net incremental, excludes reusable assets.'),
 ('A08','Support and assurance','EUR/year',[0,50,150],'Extra spend to match incumbent obligations.'),
 ('A09','Extra power for both ends','W per pair',[0,0,6],'Additional meter load before facility overhead. No product data.'),
 ('A10','Facility multiplier','ratio',[1.4]*3,'Illustrative multiplier.'),
 ('A11','Electricity','EUR/kWh',[0.12]*3,'Unit stress only.'),
 ('A12','Additional fiber or spectrum','EUR/year',[0,0,100],'Same span. Extra charge only if equivalent service needs additional reservations.'),
 ('A13','Extra restoration events','events in year 2',[0,0,1],'Count stress, no failure probability.'),
 ('A14','Residual service loss per event','minutes/event',[0,0,60],'Unprotected minutes after switchover and spares.'),
 ('A15','Net external penalty','EUR/event',[0,0,250],'Downstream claims after supplier credits, excluding lost use.'),
 ('A16','Unrecovered warranty and RMA','EUR/event',[0,0,100],'Freight and uncovered repair net of recovery. No duplicate spare.'),
 ('A17','Exit and write-off','EUR final year',[0,100,250],'Removal and retraining less salvage.'),
 ('A18','Added channel charge','EUR up front',[0,200,400],'Separate net fee only. Use zero if embedded in delivered bid.'),
 ('A19','Qualified partner offset','EUR up front',[0,0,0],'No incremental right assumed in unchanged-coverage test.'),
 ('A20','Delayed cutover bridge','EUR up front',[0,300,600],'Only if written extension permits same service on time. No second migration charge.'),
 ('A21','Equivalent outage avoided','minutes',[0,0,0],'Separate buyer-valued service improvement once only.'),
 ('A22','Operating hours per year','h/year',[8760]*3,'365-day convention. No seasonality.')]
write('ASSUMPTIONS.csv','id|driver|units|boundary|limited|disruption|basis|class|origin|decision_date|confidence',[(a,b,c,*d,e,'model assumption','R06-M + B6-SRC-002 unit sensitivity only' if a in ['A10','A11'] else 'R06-M','2026-12-19','arithmetic only') for a,b,c,d,e in factors])
rows=[]; annual=[]; check=[]
for j,case in enumerate(runs):
 y,ih,th,rate,cut,v,sp,sup,w,m,k,f,n,dt,pen,rm,exit,fee,offset,bridge,avoid,h=[r[3][j] for r in factors]
 eng=(ih+th)*rate; downtime=cut*v; energy=w*h*m*k/1000; risk=n*(dt*v+pen+rm)
 # OEM is deliberately charged the same burden unless a waiver is demonstrated.
 for r in ['Reuse','Incumbent reorder','Juniper alternate','P02 M0-D','P02 M0-R','P02 M0-E','P02 M2-R','P02 M2-O','P02 M2-R extended']:
  switch=r not in ['Reuse','Incumbent reorder']
  partner='M2-' in r
  upfront=(eng+downtime+sp if switch else 0)+(fee-offset if partner else 0)+(bridge if 'extended' in r else 0)
  ann=(sup+energy+f if switch else 0)
  cash=[upfront,ann,ann+(risk if switch else 0),ann+(exit if switch else 0)]
  total=sum(cash)
  assert abs(total-((eng+downtime+sp+ann*y+risk+exit if switch else 0)+(fee-offset if partner else 0)+(bridge if 'extended' in r else 0)))<1e-8
  letter={'Reuse':'R','Incumbent reorder':'I','Juniper alternate':'J','P02 M0-D':'P_D','P02 M0-R':'P_R','P02 M0-E':'P_E','P02 M2-R':'P_N','P02 M2-O':'P_O','P02 M2-R extended':'P_N with approved extension'}[r]
  rows.append([case,r,letter,'unknown','unknown',round(total,6),round(total/v,6),round(total/(y*m*k*h/1000),6),'unknown','unknown','M01 M02 M03','R06-M'])
  annual.append([case,r,*[round(x,6) for x in cash],round(total,6),'EUR per pair beyond common costs and net bid','M01','R06-M'])
  if 'M2-R' in r and 'extended' not in r:check.append((case,total))
write('EXHIBITS/Cost_ranges.csv','test|comparison_route|net_bid_symbol|actual_delivered_EUR_pair|common_service_C_EUR|extra_EUR_vs_equal_reorder_price|avoided_minutes_for_parity|W_saved_pair_for_parity|actual_ceiling_EUR|actual_risk_adjusted_TCO_EUR|claims|source',rows)
write('EXHIBITS/Annual_deltas.csv','test|comparison_route|Y0|Y1|Y2|Y3|sum|units|claims|source',annual)
print(check)
# Numerical checks retained separately from the economic tests.
a=[24.2,23.7,24.3,24.4,25.2,24.9,25.5,24.6,24.3,24.6,25.3,26.9,25,25.8,24.7,24.1,24.6,25.1,26.6,25.5,26.4,25,24.3,24.8,25,26.5,25,25.7,24,23.5,24,24.3,25.4,24.8,25.6,25.9,24.8,25.3,25.7,27.5,25.8,26.6,27.5,24.8,25.3,25.5,28,25.5,25.8]
assert len(a)==49 and sum(t>27 for t in a)==3 and a[30]==24
write('EXHIBITS/OSNR.csv','Rx|Tx|required_dB|B1_workbook_dB|corrected_minus_B1_dB|assumed_dB|raw_margin_dB|source|claims',[(rx,tx,x,24.3 if i==30 else x,-0.3 if i==30 else 0,27,round(27-x,2),'B1-S23 WB','T07') for i,((rx,tx),x) in enumerate(zip(itertools.product('ABCDEFG',repeat=2),a))])
en=lambda w:w/1000*8760*1.4*.12
write('EXHIBITS/Marketing_check.csv','comparison|pair_W|claimed_EUR_year|recomputed_EUR_year|formula|scope|source|claim',[(b,w,p,round(en(w),6),'W / 1000 × 8760 × 1.4 × 0.12','Excluded marketing illustration', 'B6-SRC-002','V02') for b,w,p in [('Transponders',120,1763),('Pluggables',44,647),('Difference',76,1116)]])
assert math.isclose(en(76),111.84768)
