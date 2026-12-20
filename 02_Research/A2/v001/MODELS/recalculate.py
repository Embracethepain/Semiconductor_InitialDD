"""A2-M01 • Python 3 standard library. Run from any directory. No web access."""
import csv,math
from pathlib import Path
M=Path(__file__).resolve().parent
E=M.parent/'EXHIBITS'
def read(file):
 with open(file,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def emit(file,rows):
 with open(file,'w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def usable(products,intensity,spares,net_yield):
 if None in [products,intensity,spares,net_yield]: return 'Unknown'
 if not (0<net_yield<=1 and all(n>=0 for n in (products,intensity,spares))):raise ValueError('Check denominators')
 return math.ceil((products*intensity+spares)/net_yield)
def run():
 rows=[];seen=set()
 for r in read(M/'case_inputs.csv'):
  arch,case=r['architecture_id'],r['scenario']
  assert (arch,case) not in seen;seen.add((arch,case))
  n,g,k=[int(r[j]) for j in ('lanes_or_carriers','distinct_colors','factor')]
  assert n>0 and g>0 and k>0 and n%g==0
  active=n*k if r['operation']=='multiply' else g*math.ceil((n//g)/k)
  pack=r['outputs_per_ELS'];els=math.ceil(active/int(pack)) if pack!='N/A' else 'N/A'
  assert active==int(r['expected_active']) and str(els)==r['expected_ELS']
  if r['technology']=='CPX':assert active<=8 and k>=4
  if r['technology']=='OIF':assert (active,k) in [(4,8),(8,4)]
  for year in range(2027,2032):
   if arch in ('A2-AR-12','A2-AR-13'):stage={2027:'Development stress only',2028:'Earliest issuer planning window. Verify release.',2029:'Issuer planning window. Verify production.'}.get(year,'Refresh lane design and customer approvals')
   elif arch=='A2-AR-24':stage='Separate XPO demonstration. Check samples, product code, yield and order date.'
   elif arch=='A2-AR-14':stage={2027:'H2 introduction expectation. Check samples and released PO.',2028:'Check validated yield and deployment against guidance.'}.get(year,'Refresh quote, source placement and approved customer build.')
   elif arch in ('A2-AR-27','A2-AR-15','A2-AR-16','A2-AR-17','A2-AR-18','A2-AR-21','A2-AR-22','A2-AR-23'):stage='Option only. Require design-in, customer approval and dated release.'
   else:stage={2027:'Confirm firm customer code, approved mix and BOM',2028:'Convert guidance to accepted orders, retest alternates'}.get(year,'Recheck design, PMD, qualified bins and supply commitments annually')
   timeids='A2-SRC-003|A2-SRC-004|A2-SRC-005|A2-SRC-024|A2-SRC-040'
   rows.append(dict(input_id=f'{arch}-{case}-{year}',year=year,scenario=case,architecture_id=arch,product=r['route'],active_unit=r['active_unit'],active_per_product=active,modeled_ELS_per_dedicated_product=els,die_count='Unknown',gross_requirement=usable(None,active,None,None),actual_mix='Unknown',approval='Unknown',annual_gate=stage,program_calendar_sources=timeids,program_calendar_claims='A2-CLM-015|A2-CLM-024|A2-CLM-038|A2-CLM-048',substitution_trigger=r['substitution_trigger'],evidence='Conditional per-product sensitivity only',source_ids=r['source_ids'],claim_ids=r['claim_ids'],assumption_ids=r['assumption_ids']))
 assert len(seen)==81 and len(rows)==405
 emit(E/'E3.6_annual.csv',rows)
 results=[]
 for r in read(M/'power_inputs.csv'):
  f=int(r['feeds']);nom=float(r['nominal_dBm']);tol=float(r['tolerance_dB']);cap=float(r['required_dBm']);mx=float(r['abs_max_dBm'])
  req=nom-tol-cap;hot=nom+tol-mx
  results.append({**r,'min_mW_at_TPL3':round(10**(cap/10),3),'nominal_mW_total_TPL2':round(f*10**(nom/10),3),'nominal_loss_ceiling_dB':nom-cap,'low_corner_loss_ceiling_dB':req,'min_attenuation_high_corner_dB':max(0,hot),'unregulated_static_window':'None' if req<max(0,hot) else 'Zero only' if req==0 else 'Screen further','actual_net_loss_dB':'Unknown','compliance':'Unknown'})
 assert [x['low_corner_loss_ceiling_dB'] for x in results]==[-0.5,0.0,2.5,3.0]
 emit(E/'E3.6_power.csv',results)
 assert usable(None,4,0,1)=='Unknown' and usable(10,4,0,1)==40 and usable(1,4,1,.8)==7
 print('PASS • 27 architectures × 3 cases × 5 periods. Four plane tests. Unknown and rounding tests passed.')
if __name__=='__main__':run()

def ceiling(power_mw,k,q,offset):
 # Available transfer budget. This is a relative CW-to-OMA quantity.
 if not (power_mw>0 and k>=1 and .9<=q<=3.4):raise ValueError('Outside the selected draft regime')
 return 10*math.log10(power_mw)-10*math.log10(k)-(q+offset)
def check_fanout():
 out=[]
 for arch,color,ks,b in [('A2-AR-09',1,[1,2,4],-1),('A2-AR-11',4,[1,2],-.1)]:
  for k in ks:
   for power in (70,100):
    q=2.5
    out.append(dict(test_id='A2-SPL-%02d'%(len(out)+1),architecture_id=arch,colors=color,lanes_per_emitter=k,active_emitters=8//k,assumed_hot_EOL_facet_mW=power,Q_dB=q,draft_OMAouter_min_dBm=q+b,ideal_split_dB=round(10*math.log10(k),3),max_combined_debit_dB=round(ceiling(power,k,q,b),3),actual_debit_dB='Unknown',qualification='Unknown',source_ids='A2-SRC-008|A2-SRC-009|A2-SRC-017|A2-SRC-039|A2-SRC-056|A2-SRC-059|A2-SRC-060',claim_ids='A2-CLM-004|A2-CLM-010|A2-CLM-073|A2-CLM-076|A2-CLM-077|A2-CLM-082',assumption_ids='A2-ASM-002|A2-ASM-003|A2-ASM-019|A2-ASM-020'))
 assert len(out)==10 and round(ceiling(70,4,2.5,-1),2)==10.93
 emit(E/'E3.6_split.csv',out)
if __name__=='__main__':check_fanout()

def switches():
 # One actual substitution removes one old build and installs one alternative.
 routes={(r['architecture_id'],r['scenario']):r for r in read(M/'case_inputs.csv')}
 fields=[]
 for base,alt in [(2,3),(4,5),(6,7),(8,9),(10,11),(12,13),(25,26)]:
  for case in ('DN','REF','UP'):
   old,new=[routes['A2-AR-%02d'%j,case] for j in (base,alt)]
   combine=lambda k:'|'.join(dict.fromkeys((old[k]+'|'+new[k]).split('|')))
   fields.append(dict(switch_id='A2-TX-%02d-%s'%(base,case),old_route=old['architecture_id'],replacement_route=new['architecture_id'],case=case,per='One accepted matched local product',removed_unit=old['active_unit'],removed_count=int(old['expected_active']),added_unit=new['active_unit'],added_count=int(new['expected_active']),qualification='Unknown',eligible_quantity='Unknown',rule='Use only for qualified and timely equivalents. Reverse signs to switch back. Do not net unlike units.',assumption_ids=combine('assumption_ids')+'|A2-ASM-012',source_ids='|'.join(dict.fromkeys((combine('source_ids')+'|A2-SRC-001|A2-SRC-008|A2-SRC-010|A2-SRC-018').split('|'))),claim_ids=combine('claim_ids')+'|A2-CLM-092'))
 assert len(fields)==21
 emit(E/'E3.6_migration.csv',fields)
if __name__=='__main__':switches()
