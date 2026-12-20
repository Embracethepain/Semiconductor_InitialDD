"""Reproduce the two plotted series, advance criteria and date-specific decision table."""
from recalculate import *
def write_decisions():
 h={int(r['control_id'][-2:]):r for r in read(E/'E3.9_heatmap.csv')}
 rows=[]
 for n,title,control,consequence,decision in [
 (6,'DR8 CW power','Sourcing reported','Missed hot-power bin','Test weakest branch'),
 (7,'Dual FR4 wavelengths','Sourcing reported','Incomplete color sets','Match four bins'),
 (10,'200G EML','Sourcing reported','Fewer accepted lanes','Check exact code'),
 (20,'Assembly and test','Process in place','No yield from extra die','Check in parallel'),
 (22,'Customer release','Scope undisclosed','Change window closes','Establish first date'),
 (12,'NPO high-power CW','Conditional','Later program ramp','Verify on samples'),
 (18,'External laser source','Development','Host release delayed','Wait for host'),
 (15,'Tunable Tx and LO','Design evidenced','Mode release delayed','Keep in baseline')]:
  r=h[n]
  rows.append(dict(control_id=r['control_id'],control=title,A2_criticality=r['A2_ratings'].replace(' / ',''),A1_position=control,A3_residual='Unknown',conditional_consequence=consequence,decision=decision,driver=r['driver'],claim_ids=r['claim_ids'],source_ids=r['A3_sources'],A2_claims=r['A2_claims'],A1_matrix=r['A1_matrix']))
 out(E/'E3.9_slide.csv',rows)
 curves=read(E/'E3.10_thresholds.csv');plot=[]
 for y in years:
  z={r['engineering']:r for r in curves if r['market']=='REF' and int(r['year'])==y and r['event']=='Half reserved by others'}
  r=z['ENG_REF']
  plot.append(dict(year=y,units='100 mW qualifying chips/year • one per emitter if matched',modules=r['products'],need_low=z['ENG_UP']['required_active'],need_ref=r['required_active'],need_high=z['ENG_DN']['required_active'],project_plan=r['plan_chips'],retained_test_low=0,retained_test_high=r['conditional_high_if_all_remaining_fit'],ref_fraction_of_full_plan=r['qualified_min_share_of_shifted_output'],other_at_high=r['min_other_good_units_if_ceiling_realizes'],actual_access=U,actual_gap=U,claim_ids=r['claims'],source_ids=r['sources'],assumption_ids=r['assumptions']))
 out(E/'E3.10_plot.csv',plot)
 rows=[]
 for idx,(cp,ar,window,threshold,base,alt,against,owner,req,decision) in enumerate([
 ([6,4,20,22],[9],'First change freeze through next two quarters. Recheck weekly.','2–8 active CW emitters per DR8 and approved hot power on every path','Domestic and overseas sourcing, stocking and new approvals','Resequence eligible stock, expedite second source or qualify a lower-loss design','Already covered or PIC insertion loss or attach is binding','Purchasing + photonics','Hot aged power after attach, splitter loss, accepted bins and receipts','First check'),
 ([7,20,22],[11],'Each build week in next two quarters','4–8 CW emitters per dual FR4 with 1–2 per color','Approved WDM codes and existing buffers','Reallocate matching colors, retest second source','No qualified program or balanced color inventory','Product + supply quality','Four-bin yields, spare policy and approval roster','First check'),
 ([10,20,22],[8,10,4,6],'Earliest customer freeze. Challenge persistence over 2027–31.','8 EML sites per 1.6T or 4 per selected 800G, by code and wavelength','Advance buys and existing qualified vendors subject to proof','Enforce current call-off, expedite equivalent, then released CW alternative','Added 200G supply, dual platform transition or driver limitation','Sourcing + product','Die or array map, allocations, qualification dates and yield','First check'),
 ([1,2,3],[8,9,10,11],'Each export, epi and test lead time. CY28 interruption is illustrative.','Common physical parent across affected released codes','Existing domestic and overseas chains','Re-route through proven independent source','Supplier-specific permit clearance and inventory','Trade + quality','Wafer provenance, export route and common test genealogy','Trace only'),
 ([12,19],[14],'Before nomination and at sample acceptance','8–32 integrated emitters per 6.4T example','Existing internal program development','Joint sample validation under present program','Design or cooling changes, program can slip','Advanced engineering','Named host, yield, power plane and launch release','Sample only'),
 ([18],[15,16,18],'Host decision and replacement cycle','4–8 active feeds or PMF inputs per specified example. Separate pack map.','External interface activity','Validate specified host and redundant pack separately','Integrated build chosen or service architecture unresolved','Systems','Host, spare packs, wavelength and coupled output','Wait'),
 ([14,15,16,17],[19,20,21,22],'Per nominated endpoint and mode','1–2 Tx/LO per selected single carrier, 2–4 in dual-carrier example','Existing coherent capabilities and business','Use released engine and approved alternative source','No dated additional endpoint or different mode','Coherent product','SKU, oscillator sharing, mode release, source control','Baseline only'),
 ([9,11],[2,25,12],'Monitor legacy changes and 3.2T design freeze','Eight sites on selected builds. Keep 100G and 400G distinct.','Existing sources or product development','Follow approved migration','Legacy easing or next product stays in development','Roadmap','Released calendar and firm orders','Monitor')
 ],1):
  group=[h[i] for i in cp]
  combine=lambda k:'|'.join(dict.fromkeys(i for r in group for i in r[k].split('|')))
  rows.append(dict(id='A3-REQ-%02d'%idx,hypothesis='A-LAS-001',control_ids=combine('control_id'),route_ids='|'.join('A2-AR-%02d'%j for j in ar),timing_test=window,actual_duration=U,unit_test=threshold,SQ_to_verify=base,ALT_to_test=alt,strongest_rival=against,proposed_owner=owner,request=req,triage=decision,GA1='Hold',claim_ids=combine('claim_ids'),source_ids=combine('A3_sources'),A2_claims=combine('A2_claims'),assumption_ids=ids(6,17,18,19,20,21),parent_requirement='A-REQ-001'))
 out(E/'E3.10_decisions.csv',rows)
if __name__=='__main__':write_decisions()

def crosscheck():
 plan={r['year']:int(r['project_plan']) for r in read(E/'E3.10_plot.csv')}
 a=[]
 for r in read(E/'E3.8_anchor_bounds.csv'):
  if r['architecture']!='A2-AR-09':continue
  cap=plan[r['year']]
  need=int(r['active_per_1pp'])
  a.append(dict(year=r['year'],scope=r['scope'],architecture=r['architecture'],engineering=r['engineering'],denominator=r['rate_modules'],modules_per_point=round(int(r['rate_modules'])/100),chips_per_module=r['per_product'],conditional_chips_per_point=need,incremental_plan_100mW_chips=cap,required_fraction_of_plan=need/cap,actual_approved_fraction=U,actual_access=U,actual_gap=U,claim_ids=r['claims']+'|'+cl(42 if r['year']=='2028' else 43),source_ids=r['sources']+'|A3-SRC-101' if r['year']=='2029' else r['sources'],assumption_ids=r['assumptions']+'|'+aid(10)))
 out(E/'E3.10_crosscheck.csv',a)

def scenarios():
 # At constant primary design. Shock is a conditional matched-set outage after mitigation, or a switch on a previously all-EML block.
 data=read(E/'E3.8_stresses.csv')
 a=[]
 for r in data:
  if r['architecture']!='A2-AR-08':continue
  alt=0 if r['alternative_CW_added']=='N/A' else int(r['alternative_CW_added'])
  for scope in ['Global','InnoLight']:
   a.append(dict(id=r['id']+'-'+scope[0],scope=scope,year=r['year'],event=r['event'],market=r['market'],engineering=r['engineering'],starting_DR8_products=r['products'],EML_200G_sites_needed=r['post_switch_need'],CW_emitters_needed=alt,EML_sites_if_stress=r['conditional_cover'],CW_emitters_if_stress=alt,unfilled_sets_low=0,unfilled_sets_high=r['unrecovered_products_high'],actual_demand=U,actual_qualified=U,actual_access=U,actual_gap=U,unit_scope='Independent normalized 1.6T DR8 block. Same shock for SQ ALT INIT. No aggregation.',sources=r['sources'],claims=r['claims'],assumptions=r['assumptions']))
 out(E/'E3.8_scenarios.csv',a)
if __name__=='__main__':crosscheck();scenarios()
