from calculate import *
def write(n,h,rows):save(P/n,[dict(zip(h.split(),row,strict=True)) for row in rows])
a=[]
def asm(i,n,d,v,u,r,src,cl,lo='',hi='',s='DN|REF|UP',cc='CNY',yr='t0 19 Dec 2026 and 31 Dec 2027–31'):
 a.append([f'B6-ASM-{i:03d}','B6','B6-M01|B6-M02',n,d,s,v,lo,hi,u,cc,yr,'Consolidated worldwide / no regional forecasts',src,'|'.join(f'B6-CLM-{x:03d}' for x in cl),'UNKNOWN' if v=='Unknown' else 'MODEL_ASSUMPTION',r,r if v=='Unknown' else '',r,'v001','PROVISIONAL','E11.1–4'])
asm(1,'Entry and identity','Require same obligation and independent G09. Count intersection by operator, unordered endpoints, service and overlapping date once.','HOLD','decision','No admission of unreleased lots. No zeros for missing coverage.','B6-CTL-02|B6-CTL-03|B6-CTL-04',[1,2],cc='')
asm(2,'New transparent span','Integer directional residual × 10000 divided by payload × utilization bp, round up, compare with fixed slot count. Sum distinct equipped ends.','2 ends / new line','positions','Only full-duplex P2P plug designs. One or two equipped paths and slot examples only.','B6-CTL-03|B6-CTL-07|B1-S19',[9,10],cc='')
asm(3,'Irreversible entry normalization','PV of extra pilot or entry cost relative to selected comparator. No partner fee duplicated.',1,'million at t0','Rescale linearly in the absence of volume steps. Cash net of all other costs. No terminal value.','B6-CTL-01|B6-CTL-04',[11,13],s='DN|REF|UP|FAIL')
asm(4,'Timing and rates','ACT/365 fixed, first comparable cash DN 2029, REF 2028, UP 2027. FAIL has no cash after sunk K.','8%|10%|12%|15%','nominal sensitivity','All five first-year options calculated. Timing brackets only. No weights.','B6-CTL-01|B6-CTL-08',[11],s='DN|REF|UP|FAIL')
asm(5,'End-customer price ruler','Approximate example per GBC OpenZR+ pair. Exclude transponder savings and services.','1000','USD/pair','No transfer to a group ASP. Remove comparator to rely solely on cash parity.','B6-SRC-002|B6-SRC-004',[12],cc='USD')
asm(6,'Route economics','Use net sell-in for resale, fee once for agency. M3 external service only. Matched SKU, territory and time.','Unknown','CNY/accepted unit and CNY m','B5 fields have no numeric inputs. Require bid, PO, support and cost cards.','B6-CTL-04|B6-CTL-09',[2,19])
asm(7,'Factory cost and warranty','Weighted average issued cost at normal overhead. Accrual to GP, cash adjustment accrual less paid.','Unknown','CNY/good module and CNY m','Need SKU, yield, D&A, fixed costs, claims history and run-off. Verify assurance versus service.','S081|B6-SRC-005',[16])
asm(8,'Net investment and tax','Economic EBIT + D&A + accrual − warranty paid − tax − cash capex − change OWC − other + recoveries.','Unknown','CNY m at cash dates','With/without entity cash tax, asset register, collectibility, advances and withholding. No presumed tax shield or recovery.','B6-CTL-01|B6-CTL-09',[16,17,19],yr='2026–31 + explicit run-off 2032–33 and extend as necessary')
asm(9,'Recurring scale and axes','Replace buyer example by verified all-in cash. 10, 50, 100 independent pairs once or as distinct orders every active year.','0|10|25|50|75|100%','capture × cash retention axes','No assigned probability or share. One approved account or design may unlock several non-overlapping lots.','B6-SRC-002|B6-CTL-08',[12,13,14],0,1)
asm(10,'Terms stress','Assume invoice receipt at issue Dec 31. Use full receipt and include final cash next year. Alternative AR snapshot = sales × days / 365.','M1 30–75 | M2 30–100','days','No double count of collection lag and AR. M2 band only for analogous distributor terms.','H82|B6-CTL-08',[4,15],30,100,yr='2027–31 plus last receipt 2032')
asm(11,'FX fallback','18 Dec CNY/USD close held flat for public illustration only.','6.70269','CNY per USD','±10% unhedged. Replace by booking rates, contracted hedges and treasury curves.','B6-SRC-003|B6-CTL-01',[12],6.032421,7.372959)
asm(12,'Release and liquidity','Parent remittance net of minority, controls, withholding, commitments and monthly liquidity minimum.','Unknown','CNY m','No entity schedule, discretionary funding or approved materiality hurdle.','B6-CTL-01|B6-CTL-05',[17,19])
asm(13,'Deterministic shocks','Half availability, penetration, mix or performance. 90% price or 75% retained after support, full closure and slipped dates.','boundary tests only','fractions and calendar years','One-at-a-time elasticities and one joint restriction. No probabilities or sampled adoption.','B6-CTL-08',[13,14])
write('ASSUMPTIONS.csv','assumption_id assignment_id model_id input_name definition scenario_id value low high unit currency period geography source_ids claim_ids input_class rationale unknown_reason sensitivity version review_status dependent_outputs',a)
write('DECISIONS.csv','decision_id assignment_id slide_ids decision_question alternatives preferred_or_conditional_action rationale claim_ids model_ids assumption_ids strongest_counterargument reversal_condition required_internal_evidence resource_or_capital_bound gate_id decision_status approved_by approval_date version',[['B6-DEC-001','B6','1|10|11|12|14','Does a separate route add material repeatable cash?','M0|M1|M2|M3','Defer separate build. Retain M0.','No approved distinct lot, costs or repeat mechanism.','B6-CLM-001|B6-CLM-013|B6-CLM-019|B6-CLM-020','B6-M01|B6-M02','B6-ASM-001|B6-ASM-003|B6-ASM-006','Private platform could allow recurring procurement.','G01–09, dated positive NPV versus both paths, repeat access and approved liquidity','Call-off, seller and part, costs, tax, M0 aliases, delivery and repeat evidence','No authorization or approved amount','GB3','PROPOSED','','','v001']])
write('CORRECTIONS.csv','correction_id old_ids finding treatment impact status',[
['B6-REV-001','B1-S66|B1-CLM-033|B5-CLM-001','CNINFO B6-SRC-001 p1 Q2 matches mirror Q3 pp1–2. Question numbering differs.','Use official Q2. Count one management statement.','M0 unchanged. Correct page citations across B1–B7.','PROPOSED'],
['B6-REV-002','B4b-M01|W5-05','116 Gbps at 29% of 400 equals one line. Float helper may give two.','Use integer input units and basis points. Independent tests 115/116/117 = 1/1/2.','Local remedy, no general B4b release.','LOCAL ONLY'],
['B6-REV-003','B4b-SRC-NW|B4b-CLM-040','HyperResearch recovered dated body despite separate 403.','Retain as attributed. Ignore conflicting header. No connection to a component PO.','Newport remains held.','CONFIRM LIMIT'],
['B6-REV-004','B5-CLM-045|B5-ASM-005','H82 p181 credit from invoice vs p182 from receipt of invoice.','Add transit lag if any. Include the last receipt beyond 2031 once.','Terms example only. No route preference.','REFINEMENT'],
['B6-REV-005','B2-CLM-040|B2-CLM-042|B3-CLM-020','Named 400G selection evidence exists, new buyer edge missing.','Keep P02 M02 document check ahead of general aggregate tests. No financial reranking.','Revisit at GB3. No change to held commercial hypotheses.','PROPOSED']])
write('MODELS/REGISTER.csv','model_id assignment_id version accepted_model_path input_register_version valuation_date currency forecast_period scenario_ids cash_flow_perimeter baseline_id formula_or_script_path validation_status reviewer limitations',[[n,'B6','v001','','v001 unreleased','2026-12-19','nominal CNY m','2027–31 + applicable tail','DN|REF|UP|FAIL','Group unlevered, parent remittance unknown','M0',f,'Conditional arithmetic only','B6 internal check, PMO pending',l] for n,f,l in [('B6-M01','MODELS/calculate.py','Exact link tests and normalized conditional comparisons only'),('B6-M02','MODELS/B6_underwriting.xlsx','Single service annual paths. No approved data. See build.mjs')]])
write('SLIDE_INPUTS.csv','slide owner proposed_title evidence_one evidence_two evidence_three claim_ids dataset status',[
[1,'D1','Retain existing channels pending evidence of a distinct buying decision','Zero released purchases','Cash value unknown','No separate authorization','B6-CLM-001|B6-CLM-019','E11.1_population','Provisional'],
[10,'B5','Pay a channel only for added access or better net delivery','M0 includes planned coverage','M2-R at SURF and M1-D at EXATEL are tests','Require margin after repricing and service costs','B6-CLM-004|B6-CLM-005|B6-CLM-020','E11.2_accounts|E11.2_routes','Provisional'],
[11,'B6','Defer a separate sales effort until repeat orders can recover its cost','No released purchase across 45 tests','At 10% and 2028 start each CNY 1m requires CNY 348k net cash annually through 2031','One 100-pair lot misses by CNY 448k even at full illustrative buyer spend','B6-CLM-001|B6-CLM-011|B6-CLM-013','E11.2_bridge|E11.3_replication|E11.3_heatmap|E11.3_timing|E11.3_payback','Provisional'],
[12,'B7','Require a dated second purchase path before funding scale','Check the call-off','Prove buyer preference and timely supply','Cap exposure from incremental cash vs both comparators','B6-CLM-006|B6-CLM-013|B6-CLM-014','E11.3_scale|E11.3_terms','Provisional'],
[14,'C3/C4','Use existing owners to establish whether a resource gap remains','Track incremental accepted positions','Reconcile service burden and overlap','Test after-tax collections and capacity displacement','B6-CLM-005|B6-CLM-016|B6-CLM-017|B6-CLM-021','E11.2_resources|E11.3_fixed|E11.4_data','Provisional']])
bridge=[]
for i,(l,u,f,d) in enumerate([('Required','new line-side positions','Unique mapped span ends after spare, slots and simultaneous states','Validate topology and procurement window'),('Eligible','same SKU positions','Retain compatible modes and timely release','Host, plant and product code required'),('Accessible','same SKU positions','Intersect procurement right and lawful chain','PO issuer, authority and end use'),('Beyond M0','same SKU positions','Remove union of covered positions within accessible','Keep separately identified switch units'),('Supplier','accepted good modules','Bound wins and retained units by released lots and acceptance','Qualification, ramp, inventory and control transfer'),('Net sales','CNY m','Sum Q × net ASP / 1e6 + external service per path','Separate M0, M1, M2 and M3'),('Delta sales','CNY m','Program less M0, repeated vs ALT','Full price and mix on both paths'),('Cash','CNY m','Economic EBIT to unlevered cash after taxes and investment','Use dated settlement schedules')],1):
 bridge.append(dict(sequence=i,layer=l,unit=u,calculation=f,required_proof=d,qualified_value=U,reason='No G09-approved lot',**ids([1,2,16,19],[1,2,6,7,8],'B6-CTL-01|B6-CTL-03|B6-CTL-04|S081')))
emit('E11.2_bridge',bridge)
scale=[]
for period,sid,rev,ocf,cap,sell in [('FY2025','A2-SRC-001',38239.93564067,10896.12616003,2759.99469591,U),('9M 2026','S034',69547.05772209,8008.44419449,9160.87556449,231.23792156)]:
 scale.append(dict(period=period,scope='Group PRC • historical CNY m, no annualization',sales=rev,operating_cash=ocf,long_lived_asset_purchases=cap,proxy=round(ocf-cap,8),selling_expense_if_used=sell,one_bp_sales=rev/1e4,strict_pairs_for_1bp_if_full_reference_sales=strict(rev*100/pair),**ids([12,17],[5,11],sid+'|B6-SRC-002|B6-SRC-003')))
emit('E11.3_company',scale)

full=[]
for link in read(E/'E11.1_data.csv'):
 for path in read(E/'E11.2_routes.csv'):
  if path['account_id']!=link['account_id']: continue
  rec={k:link[k] for k in ('account_id','opportunity_id','link_id','project_id','scenario','year','nominal_test','status','A_B_Gbps','B_A_Gbps','reach_km','usable_circuit_Gbps','load_bp','active_paths','standby_equipped','endpoints')}
  rec.update(route_id=path['record_id'],model=path['model_id'],configuration=path['configuration'],unit='positions until accepted, CNY net / accepted unit',unique_key='|'.join([link['link_id'],path['record_id'],link['scenario'],link['year']]),dedup='Do not sum by account. Unresolved shared path, service and buying right.',release='NO')
  rec.update({k:U for k in 'M0_units new_eligible new_accessible overlap_union new_pool share accepted_path_units incremental_units net_ASP_CNY M0_ASP_CNY net_revenue_CNY_m'.split()})
  full.append(dict(rec,**ids([1,2,19],[1,2,6],'B6-CTL-02|B6-CTL-03|B6-CTL-04')))
assert len(set(x['unique_key'] for x in full))==len(full)==540
emit('E11.1_path_link',full)
reps=[]
for r,y in itertools.product(rates,years):
 a=ann(r,y);c=K/a
 for j in [1,2,3,4,5]:
  if y+j>2032:continue
  # Each block is a new independent order of 100 distinct pairs, one per year.
  f=sum(df(r,t) for t in range(y,y+j))
  reps.append(dict(rate=r,start_year=y,consecutive_distinct_100_pair_orders=j,PV_factor=f,minimum_cash_per_pair_CNY=K/100/f,required_fraction_of_buyer_spend=K/100/f/pair,max_entry_full_reference_CNY_m=100*f*pair/K,headroom_before_other_costs_CNY_m=100*f*pair/K-1,PV_new_cash_if_half_retained_CNY_m=50*f*pair/K,**ids([11,12,13,14],[3,4,5,9])))
emit('E11.3_replication',reps)

# Scale cost derivatives. These are unit sensitivities and are never added to the K test without evidence.
fixed=[]
for r,y,q in itertools.product(rates,years,[10,50,100]):
 D=ann(r,y);F=ann(r,2027)
 fixed.append(dict(rate=r,first_receipt=y,new_pairs_per_active_year=q,modules_per_active_year=2*q,
      receipt_factor=D,annual_burden_factor_2027_to_2031=F,
      required_CNY_per_module_per_CNY_m_entry=K/(D*2*q),
      additional_CNY_per_module_per_CNY_m_annual_fixed_from_2027=K*F/(D*2*q),
      additional_CNY_per_module_per_CNY_m_annual_fixed_from_first_receipt=K/(2*q),
      additional_annual_CNY_m_per_CNY_m_extra_PV_cost=1/D,
      max_annual_fixed_CNY_m_from_2027_at_full_reference_after_unit_entry=(q*pair*D/K-1)/F,
      actual_fixed_cost='Unknown',basis='Derivatives per CNY m of unembedded cash burden only. Negative headroom means entry alone fails. No supplier price or cost inferred.',
      **ids([11,12,13,14,21],[3,4,5,9])))
emit('E11.3_fixed',fixed)
openq=[]
for i,(owner,subject,required,hard_stop,cls,asmx) in enumerate([
('PMO and project sponsor','Scope and release','Accepted B4b and B5 versions, GB2 decision, dated same-lot G01–08 and G09','No live intake without release',[1,2],[1]),
('Sales operations','Customer and contract identity','Normalize actual PO issuer, aliases, OEM, private label, service and end use. Deduplicate 017/019 and 001 legs','No incremental volume on unmatched accounts',[1,2,4],[1,6]),
('Network engineering','Directional need','Span graph, client and state routing, usable spare and BOM at each physical terminal','Hold without a protected net requirement or evidenced replacement',[9,10,18],[2]),
('Product and quality','Timely qualification','Supported SKU, mode, host, release, site, test, yield and lot before freeze','Missed window removes current release',[2,9],[1,2]),
('Legal and channel operations','Ability to procure','Buyer right, contract scope, support recourse, affiliate, origin, end use, sanctions and export review','Stop prohibited chain and retest only an independently lawful alternative',[2,6,7,8],[1,6]),
('Controller','Revenue and channel fees','Recognized units by control date, group sell-in net of price deductions, contract consideration and fee basis','Withhold sales and margin absent price or control transfer',[4,16],[6,7]),
('Plant finance and service','Cost and capacity','Issued cost, variable share, displaced margin, field hours, warranty reserve to actual claims and exit','Block margin if costs repeat or capacity is unallocated',[16],[7,8]),
('Treasury and tax','Working capital and tax','Invoice and receipt dates, supplier advances, inventory, AP, cash tax with and without, capex, tail','No mechanical working capital release or loss shield',[15,16,17],[8,10,11]),
('Treasury','Parent liquidity','Monthly entity and currency liquidity after commitments, permitted transfers and funding floors','No spend amount while peak and trough unknown',[17,19],[12]),
('A6 and B6 controllers','Single economic owner','Join site, laser lot, BOM, module serial or batch, customer and date. Reconcile profit lost or preserved and embedded savings','No separate A6 margin on a B6 unit or savings counted twice',[1,19],[1,7,8]),
('Commercial and finance leads','Competitive alternative','Cost and time the best other whole path on the same demand, including capacity displaced','Hold if comparator infeasible to establish or lower advantage non-positive',[19,20],[6,8]),
('Committee','Repeatability and materiality','Supported follow-on releases, full scale cost steps and acceptable risk, return and resource use','Defer scale while no second path or no committee materiality decision',[13,14,19,20],[3,4,9,12])
],start=1):
 openq.append(dict(check_id='B6-OPEN-%02d'%i,proposed_owner=owner,test=subject,required_evidence=required,stop=hard_stop,result='OPEN',**ids(cls,asmx,'B6-CTL-01|B6-CTL-02|B6-CTL-03|B6-CTL-04|B6-CTL-09')))
emit('E11.4_open',openq)
