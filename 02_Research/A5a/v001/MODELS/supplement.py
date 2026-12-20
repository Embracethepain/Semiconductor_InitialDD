"""Generate the search log, contrary cases, inherited treatments and decision record from stated inputs."""
from pathlib import Path
import csv,os
os.chdir(Path(__file__).resolve().parents[1])
def read(p): return list(csv.DictReader(open(p,encoding="utf-8-sig")))
def out(p,rows):
 with open(p,"w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def join(s):return '|'.join(dict.fromkeys(s))
def cs(s):return join('A5a-CLM-'+str(x).zfill(3) for x in s.split())
def ss(s):return join('A5a-SRC-'+x for x in s.split())
def asm(s):return join('A5a-ASM-'+str(x).zfill(3) for x in s.split())
groups=read('EXHIBITS/E5.1_register.csv')
rows=[]
for i,(region,nums,scope,terms,limits,cl) in enumerate([
('Mainland China','01 02 03 04 05 22','Issuer and exchange filings, financing questions, HKEX application, issuer IR, ownership, prior purchases, exports. Includes the Wuhan issuer draft and US parent of Tongmei.','连续光源 / 100mW 硅光 / 200G EML / 在手订单 / 磷化铟 / 优先购买 / 实际控制人','Anonymous A, B, C-1 and K remain unidentified. Source Photonics currently prioritizes internal output. Look through intermediate entities.','2 3 4 9 19'),
('Japan','06 07 08 23','Device catalogs, IR questions and capex plans, sale terms, buyer history in Chinese originals, finance ministry classification.','CWDM 200G PAM4 EML / DFB 100 mW / photonics investment / FEFTA','Catalog and group-wide ramps do not establish SKU timing. GaAs alternative fails material test. METI page inaccessible. Refresh export rules.','5 7 10 11 15 17'),
('United States','09 10 11 12 14 17 22','SEC annual, quarterly and merger filings, product sheets, manufacturer and investor statements, sale terms, CFR and Treasury references.','InP DFB / EML 200 Gbps / purchase commitments / capacity reservation / prior consent / force majeure','Check seller, controlled technical release and cross-border rights separately. Captive and committed pools remain unresolved.','7 8 10 11 15 20'),
('Europe','05 10 13 15 16','French InP device and licence disclosures, Swedish parent and UK operating filings, Eindhoven foundry offers, UK epitaxy, EU regulation.','InP O-band MPW / dedicated run / Glasgow DFB / epiwafer minima / IP licence / 欧洲子公司','Combined platform schedule differs from standalone. Confirm site rights and effective agreements. No assertion all tools or process data can be transferred.','9 11 14 15'),
('Taiwan','17 18 19 20','Company reports, TPEx issuer documents, component revisions, quality certificates and equity notes.','聯亞 / 光環 / 誼虹 / 雷射磊晶 / DFB bare die / EML 112 GBd','Certification addresses are not proof of wafer origin. Taiwan company registry and VPEC evidence incomplete. No adverse inference or fabricated entry.','5 7 8 14'),
('South Korea','21','OE Solutions issuer roadmap, product release and KOSCOM filing via distributor.','InP chip / CW laser / 100 GBaud EML / ELSFP / 오이솔루션','One relevant group. Roadmap pending, ELSFP incompatible with direct die substitution. Ownership pledge does not prove a transfer.','7 13'),
('Canada','24','Federal facility and NRC service records for Canadian Photonics Fabrication Centre.','CPFC / commercial photonic fabrication / InP','Service competence only. Agency eligibility and release of production process or product unresolved.','14 15'),
('Additional production and test links','06 08 09 11 13','Thailand back-end, Vietnam process exposure, Singapore sales or manufacturing and other Asian contract sites traced through group records.','Thailand FITEL / Vietnam optical device / Avago International Sales / Asian partners','Country mentions do not establish the lot route. No additional group from distributors, affiliates or unnamed subcontractors.','9 11 17')
],1):
 gs=[x for x in groups if x['counterparty_id'][-2:] in nums.split()]
 rows.append(dict(search_id=f'A5a-S{i:02}',geography=region,group_ids=join(x['counterparty_id'] for x in gs),scope=scope,representative_public_terms=terms,limits=limits,claim_ids=cs(cl),source_ids=join(k for x in gs for k in x['source_ids'].split('|') if '-I' not in k),assumption_ids=asm('5')))
out('EXHIBITS/E5.1_search.csv',rows)
hyp=[]
for i,(h,s,c,d,r,claims,status) in enumerate([
('Ordinary sourcing already covers the relevant builds.','Category breadth, stock, advances, additional suppliers and reported 2026–27 discussions.','Prior buyer claims and rising orders can constrain one grade.','Signed accepted supply floor against upper order need after credible mitigation.','Close covered cohorts. Preserve open status elsewhere.','1 2 8 13','INSUFFICIENT'),
('A mix exchange could outperform reserving more gross volume.','One-color shortfall in a complete set.','No exchange clause established. Final test or driver may bind.','Compare achievable set counts and dates before and after the same stock transfer.','Use M00 or M01 if currently exercisable and superior. Otherwise test M02.','5 6 16','CONDITIONAL'),
('Waiting for proof could lose a scarce slot.','Buyer commitments at Lumentum and Coherent, disclosed Shijia orders and long qualification.','Prior commitments may target other bins. M00 may suffice. Newly announced lines can miss the freeze.','Determine expiry, signed minimum profitable need, priority, free approved units and next-best timely option.','Review records now. Reopen expiring M04 for a bounded gap only.','4 8 11 12','CONDITIONAL'),
('A second logo removes upstream risk.','There are alternative wafer, epitaxy, die and assembly providers.','Sivers–SemiNex program, earlier Yuanjie sourcing and external epitaxy dependencies.','Trace both supply trees to the failure node and simulate loss of that node.','Credit only disjoint replacement through a released site.','9 14 17','INSUFFICIENT'),
('A stake or development agreement alone secures emergency supply.','Investment and technology arrangements alongside supply agreements exist.','Former preference void. Seller exceptions and senior claims can defeat priority.','Produce a separate enforceable delivery floor with an on-time cure under stress.','No protection credit for standalone ownership. M07/M08 only after process diagnosis.','3 8 10 14 20','CONTRADICTED'),
('Module yield, assembly, driver or test is the actual constraint.','Capped example absorbs half the apparent mix improvement.','A known shortage in a released bin with spare test capacity could instead dominate.','Trace orders to bottleneck logs with all other steps held constant.','Resolve binding operation before incremental laser procurement.','5 7 16','CONDITIONAL')],1):
 hyp.append(dict(id=f'A5a-H{i:02}',hypothesis=h,strongest_support=s,strongest_challenge=c,discriminator=d,consequence=r,claim_ids=cs(claims),evidence_class='WORKING_HYPOTHESIS',inference_status=status))
out('HYPOTHESES.csv',hyp)
corr=[]
for i,(p,old,e,t,im,cl,src) in enumerate([
('A4-D01|GA1-W01|A3-D01|A3-CLM-027','Earlier hold and A4-only waiver.','A4-D02 after A1-D04, A2-D03 and A3-D03. W4-R01 and R09.','Use scoped A5a authority only. Preserve HOLD.','No later assignment or spending.','1','I01 I02 I10'),
('A1-CLM-048|A1-CLM-079|A1-R039','Historical preference or stake mistaken for supply.','W4-R02. Issuer response §3.2 and trade schedules.','Old provisions void from inception. Current replacement, SKU and floor unknown.','Check existing calls before M02. No secured quantity.','3 19','CN02 CN08 CN09 CN10 I10'),
('A1-R030–035|A1-R036|A1-R037|PMO-012','Disputed advance aging and totals.','W4-R03 plus management sourcing remarks.','Retain sourcing behavior only.','No inferred price, new capital or grade protection.','2','CN03 CN05 CN06 CN07 I10'),
('A2-CLM-030|A3-CLM-008|A3-CLM-028','Risk of mixing market and engineering suffixes.','W4-R04 and A4 profiles.','Cases are exclusive physical tests.','No total addressable quantity from emitter choices.','5 7 16','I04 I08 I09 I10'),
('A3-CLM-012|A3-CLM-026','Cross-period order and ramp comparison.','W4-R05. CN17 design rate and CN18 multi-period coverage plus cancellation conditions.','Implied orders >28.8m chips. Do not net against ramp or assign a buyer.','Only the current named line, dated priority and weekly yield can support M04.','4','CN17 CN18 I10'),
('A3-FAB-023|A3-CLM-017','Mitsubishi 200G development and expansion.','March 2026 ML7CP73 catalog and broader EML capacity plan.','Add specific device family fit. Leave SKU shipping and site status unknown.','PATH-11 passes G1, parks at G2.','7','JP01 JP03 I12'),
('A3-FAB-037|A3-CLM-034','Greensboro acquired, conversion date unresolved.','Issuer targets mid-2028 production ramp. Transition service also reported.','Add target as plan only. Do not infer saleable or released capacity.','PATH-17 fails H1 2027 bridge. Existing lines judged separately.','11 20','NA05 NA22 I12'),
('A3-ASM-018|A3-ASM-019|A3-ASM-021|A3-CLM-032|A3-ASM-020|A3-CLM-001|A4-M01','Withheld models and unknown exposure.','W4-R06–08 and R10. PMO-020–022, 025–026.','Keep blocked. No replacement model, valuation or E3.10 financial transfer.','No A6 input. Require evidence intersections, signed comparisons and model revalidation.','1 12 13','I02 I03 I05 I10'),
('A4-CLM-016|A4-ASM-008','Unconstrained illustrative exchange.','A5a-T06 holds the same final test limit before and after exchange.','Replicate five static cases. Under 9950 cap exchange adds 50 sets.','Sensitivity only. Check downstream constraints on every proposed cure.','6 16','I07 I14')],1):
 corr.append(dict(change_id=f'A5a-R{i:02}',prior_ids=p,prior_use=old,evidence=e,treatment=t,impact=im,status='LOCAL INTERPRETATION • PMO REVIEW',claim_ids=cs(cl),source_ids=ss(src)))
out('CORRECTIONS.csv',corr)
d=dict(decision_id='A5a-D01',assignment_id='A5a',slide_ids='5',decision_question='Advance a counterparty for new laser rights?',alternatives='M00|M01|M02|M03|M04|M07|M08|M09',preferred_or_conditional_action='Keep M00. Eight records checks, no formal shortlist.',rationale='All 22 residuals unknown. No signed incremental delivery or economic advantage.',claim_ids=cs('1 2 8 12 13 18'),model_ids='A5a-M01',assumption_ids=asm('1 3 4 5 8 9 10'),strongest_counterargument='A competing buyer may take the last timely bin.',reversal_condition='Signed positive lower residual, distinct timely cure, feasible rights and credible advantage against both alternatives. PMO authorization before A5b.',required_internal_evidence='Orders, disjoint dated coverage, release, remedies, contribution, competing terms and legal review.',resource_or_capital_bound='No new commitment, outreach or nomination.',gate_id='A4-D02 (scope only)',decision_status='PROPOSED • CONDITIONAL',approved_by='Pending',approval_date='Pending',version='v001')
out('DECISIONS.csv',[d])
paths=read('EXHIBITS/E5.1_paths.csv')
rows=[]
for i,(test,ok,limit) in enumerate([
('Published gate rules',lambda x:all(t in 'PC' for t in x['rating_string'][:4]),'Conditional file checks only.'),
('Dated grade fit required at G1',lambda x:x['rating_string'][0]=='P' and all(t in 'PC' for t in x['rating_string'][1:4]),'Removes Wuhan Elite from the check queue.'),
('Remove CN20 application-date proxy',lambda x:'A5a-SRC-CN20' not in x['source_ids'] and all(t in 'PC' for t in x['rating_string'][:4]),'Tests sensitivity to the public date of the Wuhan draft.'),
('Require approved, available lots at G2',lambda x:x['rating_string'][1]=='P' and all(t in 'PC' for t in x['rating_string'][:4]),'No route identifies a timely approved free lot.'),
('Place incrementality first',lambda x:x['rating_string'][-1] in 'PC','Every route parks before resource allocation. No positive assumption about benefit.')],1):
 z=[x for x in paths if ok(x)]
 rows.append(dict(test_id=f'A5a-F{i:02}',test=test,entry_paths=len(paths),remaining_parents=len(set(x['counterparty_id'] for x in z)),remaining_pairs=len(set((x['counterparty_id'],x['requirement_id']) for x in z)),remaining_paths=len(z),path_ids=join(x['path_id'] for x in z) or 'None',formal_advances=sum(x['rating_string'][-1] in 'PC' for x in z),interpretation=limit,claim_ids=cs('12 13 18'),source_ids=ss('I04 I05 I13 I14 CN20'),assumption_ids=asm('3 4 5')))
out('EXHIBITS/E5.2_sensitivity.csv',rows)
