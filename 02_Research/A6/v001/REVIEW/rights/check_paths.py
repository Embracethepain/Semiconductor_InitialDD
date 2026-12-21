"""Reconcile v001 definitions as context. No cash, qualification, authority or live model is inferred."""
from pathlib import Path
import csv,hashlib
out=Path(__file__).resolve().parent
repo=out.parents[4]
inputs=out.parent/'.inputs'
records={}
def read(key):
    source=inputs/key if (inputs/key).is_file() else repo/key
    data=list(csv.DictReader(source.open(encoding='utf-8-sig',newline='')))
    records[key]={'file':key,'sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'rows':len(data)}
    return data
def write(name,rows):
    with (out/(name+'.csv')).open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=rows[0].keys()); writer.writeheader(); writer.writerows(rows)
def indexed(rows,k):
    data={s[k]:s for s in rows}
    assert len(data)==len(rows)
    return data
def ex(a,n):
    return read(f'02_Research/{a}/v001/EXHIBITS/{n}.csv')
def pm(w,n):
    return read(f'05_Quality_Control/WAVE{w}_REVIEW/{n}.csv')
def union(*items):
    return '|'.join(dict.fromkeys(x for i in items for x in i.split('|') if x))
ar=indexed(ex('A2','E3.4_data'),'architecture_id')
req=indexed(ex('A3','E3.10_decisions'),'id')
heat=indexed(ex('A3','E3.9_heatmap'),'control_id')
r4=indexed(ex('A4','E4.1_requirements'),'requirement_id')
c4=indexed(ex('A4','E4.1_control_map'),'control_id')
m4=indexed(ex('A4','E4.2_mechanisms'),'mechanism_id')
assert len(ex('A4','E4.1_rights'))==9
p5=indexed(ex('A5a','E5.1_profiles'),'requirement_id')
w5=indexed(pm(5,'A5B_SCREEN'),'path_id')
p6=indexed(ex('A5b','E5.5_routes'),'path_id')
q6=indexed(ex('A5b','E5.5_rights'),'structure_id')
i6=indexed(ex('A5b','E5.6_inputs'),'structure_id')
revisit=indexed(pm(6,'GA2_REVISIT'),'requirement')
variants=indexed(pm(6,'STRUCTURES'),'structure_id')
assert len(req)==8 and req.keys()==r4.keys()==p5.keys()==revisit.keys()
assert len(c4)==22 and heat.keys()==c4.keys()
assert len(p6)==38 and p6.keys()==w5.keys()
assert len(variants)==12 and variants.keys()==i6.keys()==q6.keys()
assert all(x['A6_import']=='NO' and x['nomination']=='NO' and w5[k]['A6_import']=='NO' for k,x in p6.items())
assert all(x['approved_here']=='NO' for x in pm(6,'PARTNER_DECISIONS'))
assert not ex('A5b','E5.6_eligible')
annual=indexed([dict(x,rid=(x['structure_id'],x['CY'])) for x in ex('A5b','E5.6_annual')],'rid')
assert set(annual)=={(s,str(y)) for s in variants for y in range(2027,2032)}
assert all(x['import']=='NO' and x['delta_FCFF_CNYm']=='Unknown' for x in annual.values())
paths={x['path'] for x in variants.values()}
assert paths=={k for k,x in p6.items() if x['A5b_disposition']=='Record check'}
assert len(paths)==7 and sum(x['standing']=='A5b comparator only' for x in variants.values())==5
assert {k for k,x in w5.items() if x['specialist_queue']=='INTERNAL CHECK ONLY'}==paths|{'A5a-PATH-05'}
assert {k for k,x in w5.items() if x['conservative_sensitivity']=='RECORD_CHECK'}==paths-{'A5a-PATH-16'}
for case in ex('A5b','E5.5_sensitivity'):
    ids=case['path_ids'].split('|')
    assert len(ids)==int(case['routes_to_check']) and int(case['groups_to_check'])==len({p6[k]['group_id'] for k in ids}) and case['nominated']=='0'
limits='PMO-012|PMO-020|PMO-021|PMO-022|PMO-025|PMO-026|W5-01|W5-02|W6-01|W6-02|W6-03'
details=[
('M01 expedite an approved grade. Compare independent M02, then M04 only for a named free lot or M09 through release.',
 'Match the same M04 with M05. Require earlier qualified receipts or a discount after security losses. Test M10 only for a unique enforceable floor.',
 'Yuanjie prior preference void. Verify current calls. Check Furukawa 1311 compatibility and Lumentum A8 hot output. Shijia cancellations establish no free capacity.',
 'Recheck scarce weeks. Reject payment for bins that miss the weakest hot branch or share a constrained test step.'),
('M01 exchange after current swaps. Compare approved M02 or expiring M04 for the scarce color.',
 'M03 callable color schedule only for recurring need after M02. M10 would have to secure an additional scarce-color floor net of unused minima.',
 'Furukawa or Lumentum product evidence leaves mix, date and test capacity unresolved. One central-wavelength rating cannot certify the grid.',
 'Net color-specific stock. A 100-bin purchase matching a swap earns no extra protected margin. Test surplus-color liabilities on normalization.'),
('Compare M01 for the exact part, timely M02 and M09 through qualification. Include an already approved SiPh switch in S0.',
 'M03 repeated calls after approval or dated M04 only if superior. M10 would require incremental site priority through any ownership change.',
 'Lumentum PATH-16 remains a family check only. Verify driver and package, consent, signing authority and evaluation data. Remove PATH-16 in access stress.',
 'Shift approval and arrival together. Cancel displaced EML demand and charge CW conversion once. Keep unavoidable commitments and late recoveries.'),
('M02 qualify a disjoint wafer, epitaxy, test and export route.',
 'M07 license or M08 foundry only for a proved process constraint. No ownership route evidenced.',
 'No comparison path. Sivers and SMART have no proven timely conversion for the early window.',
 'Stress a common line or permit failure across all dependent products. Attribute the lost sale to its end code once.'),
('M07 fund sample validation in stages after host selection, with test data and IP rights.',
 'M09 bridge only if an approved incumbent spans the release gap. No ownership route evidenced.',
 'Observation only. Validate thermal load and attach yield before a production right.',
 'Stop on absent host, cooling or controller bottleneck. Compare development timing with the existing program net of later catch-up.'),
('M03 service call-off with approved spare coverage once the external host is selected.',
 'M02 independent pack qualification if continuity demands it. No ownership route evidenced.',
 'Observation only. Separate active feeds, installed packs and service spares.',
 'A switch to integrated light removes external demand. Retain genuine repair obligations and stranded spares.'),
('M02 qualify an equivalent gain source against the released line mode.',
 'M07 license only if a repeatable IP or process restriction binds. No ownership route evidenced.',
 'Observation only. Verify existing internal rights before any external test.',
 'Share one service, customer and period ledger with B. Compare baseline, A, B and joint outcomes and count interaction once.'),
('M01 limited legacy call or M07 milestone test for a selected new design. Keep the two rates separate.',
 'M02 independent source only for an approved cohort with continuing need. No ownership route evidenced.',
 'Observation only. The selected rate and binding migration date are unverified.',
 'Vary migration date and remove displaced legacy units. Avoid unneeded minimums, retain unexpired liabilities.')]
rows=[]
for j,(rid,a) in enumerate(sorted(req.items())):
    b=r4[rid]; c=p5[rid]; d=revisit[rid]
    assert all(a[k]==b[k]==c[k] for k in ('control_ids','route_ids','parent_requirement'))
    assert all(x in ar for x in a['route_ids'].split('|'))
    assert d['A6_release']=='NO' and d['proposed_gate']=='DEFER'
    assert set(d['a5b_variants'].split('|'))==({k for k,v in variants.items() if v['requirement']==rid} or {'NONE'})
    assert b['first_mechanism_ids']==d['a4_first'] and b['next_mechanism_ids']==d['a4_next'] and b['contingent_only']==d['a4_contingent']
    s1,s2,limit,stress=details[j]
    rows.append(dict(crosswalk_id=f'A6-RGT-{j+1:02}',hypothesis=a['hypothesis'],parent=a['parent_requirement'],requirement_id=rid,requirement=b['requirement'],control_ids=a['control_ids'],route_ids=a['route_ids'],unit_gate_conditional=b['qualified_unit_and_threshold'],latest_test=b['cutoff_and_delivery'],S0_M00_verify=b['sq_to_reconcile'],S1_ALT_candidates_only=s1,S2_differentiated_test_only=s2,A5b_structure_ids_context=d['a5b_variants'],evidence_limit=limit,shared_scenario_test=stress,rights_tests='A4 E4.1 R1–R9',actual_residual='Unknown',best_feasible_ALT='Unknown',INIT_feasibility='Unknown',status='HOLD. No GA2 release. Working hypotheses only.',proposed_check_owner=a['proposed_owner'],claim_ids=union(a['claim_ids'],b['claim_ids'],c['claim_ids'],'A4-CLM-008|A5b-CLM-002|A5b-CLM-018|A5b-CLM-021|A5b-CLM-022'),source_ids=union(a['source_ids'],b['source_ids'],c['source_ids'],'A5b-SRC-I11|A5b-SRC-I12|A5b-SRC-I14|A5b-SRC-I29'),assumption_ids=union(a['assumption_ids'],b['assumption_ids'],c['assumption_ids'],'A5b-ASM-003|A5b-ASM-007|A5b-ASM-013'),PMO_controls=limits))
write('COUNTERFACTUALS',rows)
proof=[]
for cid,c in sorted(c4.items()):
    h=heat[cid]
    assert h['A3_residual']==c['actual_residual']=='Unknown'
    related=[k for k,x in req.items() if cid in x['control_ids'].split('|')]
    assert c['inherited_req_ids']==('|'.join(sorted(related)) or 'No A3 decision row')
    proof.append(dict(control_id=cid,control=c['control_point'],A1_anchor=c['inherited_A1'],requirement_ids=c['inherited_req_ids'],actual_residual=h['A3_residual'],latest_disposition=c['disposition'],reopen_test=c['reopen_if'],evidence_check=h['test'],route_ids=h['routes'],claim_ids=union(h['A2_claims'],h['claim_ids'],c['claim_ids']),source_ids=union(h['A2_source_ids'],h['A3_sources'],c['source_ids']),assumption_ids=c['assumption_ids'],status='No opportunity recognized'))
assert sum(c['requirement_ids']=='No A3 decision row' for c in proof)==4
write('CONTROL_PROOF',proof)
labels=['Timing only. Reverse delayed receipt.','Separate permanent loss and replacement premium.','Limit value to unserved weeks net of credit.','Subtract ST-03. Reconcile payment, draw offsets, default and recoveries once.','Verify compatible output and delivered price together.','Cut off bridge on alternate release. Charge overlap and failed trials.','Subtract incumbent exchange with identical test cap.','Subtract ST-07. Stress unpaid-for demand decline and unavoidable minima.','Exclude shared upstream losses and proration.','Compare exact bins against both exchange and ST-07.','Reverse any shifted sales. Deduct displacement and release cost.','Compare ST-11. Recheck qualification, repeat need and minimum liability.']
labels[7]='Subtract ST-07. Stress falling demand and unavoidable minima.'
variants_out=[]
for j,(sid,v) in enumerate(sorted(variants.items())):
    q=q6[sid]; i=i6[sid]
    assert all(v[k]==q[k]==i[k] for k in ('group','path','requirement','mechanism'))
    assert q['group_id']==p6[q['path']]['group_id']
    assert v['A6_import']=='NO' and i['eligibility']=='Do not import'
    assert (p6[q['path']]['mechanism']==q['mechanism'])==(v['standing']=='A5a mechanism')
    variants_out.append(dict(structure_id=sid,requirement_id=v['requirement'],physical_path=v['path'],group_id=q['group_id'],group=v['group'],mechanism=v['mechanism'],origin=v['standing'],unit=i['unit'],comparator_to_prove=v['alternative_to_verify'],required_test=v['unresolved_decision_test'],kill=v['kill'],cash_test_A6=labels[j],access_stress='Exclude in strict test' if v['path']=='A5a-PATH-16' else 'Records check only',A6_import='NO',claim_ids=q['claim_ids'],source_ids=q['source_ids'],assumption_ids=q['assumption_ids'],PMO_control='W6-01|W6-02|W6-03'))
write('STRUCTURE_TESTS',variants_out)
tests=ex('A5b','E5.6_sets')
assert len(tests)==15
for x in tests:
    test=int(x['test_ceiling']); orders=int(x['orders'])
    units=[int(x[k]) for k in 'ABCD']
    result=min(test,orders,*units); current=min(test,orders,9900); swap=min(test,orders,10000)
    assert sum(units)==int(x['total_emitters']) and (current,swap,result,result-current,result-swap)==tuple(int(x[k]) for k in ('current','swap_ALT','result','delta_vs_current','delta_vs_swap'))
    if x['action']=='Add A': assert result==swap
write('READ_FILES',list(records.values()))
print('PASS: 8 requirements, 22 unknown controls (18 linked and 4 separate), 38 routes, 8/7/6 references, 12 variants on 7 paths including 5 additional comparators, 60 annual holds, zero imports, all 15 static set tests. No operational evidence validated.')
