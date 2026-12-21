"""Run in the supplied private project. C4 only, no register changes."""
import csv, hashlib, datetime as dt, math, collections, pathlib, sys
here=pathlib.Path(__file__).resolve().parents[1]
root=here.parents[2]
ex=here/'EXHIBITS'
def read(path):
    with open(path,encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def write(path,rows):
    with open(path,'w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
def data(a,file):
    return read(root/'02_Research'/a/'v001'/'EXHIBITS'/(file+'.csv'))
def tag(rec,n,s,ass):
    return dict(**rec,c4_claim_id=f'C4-CLM-{n:03}',c4_source_id=f'C4-SRC-{s:02}',c4_assumption_id=f'C4-ASM-{ass:03}')
def pick(records,keys):
    return [{k:r[k] for k in keys.split()} for r in records]
a=data('A6','E6.1_requirements')
b=data('A6','E6.1_structures')
assert len(a)==8 and all(x['actual_residual']=='Unknown' for x in a)
assert len(b)==12 and not any(x['A6_import']!='NO' for x in b)
res=[]
for x in pick(a,'crosswalk_id hypothesis parent requirement_id requirement unit_gate_conditional latest_test S0_M00_verify S1_ALT_candidates_only actual_residual claim_ids source_ids'):
    y=[i['structure_id'] for i in b if i['requirement_id']==x['requirement_id']]
    res.append(tag(dict(**x,mapped_structures='|'.join(y) or 'None mapped in A6 screen',finance_eligible_structures=sum(1 for i in b if i['requirement_id']==x['requirement_id'] and i['A6_import']=='YES'),realized_CNY_m='Unknown'),3,4,2))
assert sum(1 for x in b if x['requirement_id'] in [v['requirement_id'] for v in a])==12
write(ex/'E14.10_A_baseline.csv',res)
pop=read(root/'05_Quality_Control/Partner_Release_v003/GB2_POPULATION.csv')
gates=data('B6','E11.1_gates')
assert len(pop)==len(set(i['opportunity_id'] for i in pop))==45
assert len(set(j for i in pop for j in i['project_ids'].split('|')))==46
assert collections.Counter(i['approved_GB2'] for i in pop)=={'CONDITIONAL':38,'EXCLUDE':7}
assert all(x['G09_release']=='NO' for x in pop)
assert len(gates)==64
for r in pop:
    g=[x for x in gates if x['opportunity_id']==r['opportunity_id']]
    if g:
        assert len(g)==8 and ''.join(x['rating'] for x in sorted(g,key=lambda z:z['gate_id']))==r['B4b_G01_G08']
    r.update(project_count=len(r['project_ids'].split('|')),purchase_screens=1,underwriting_admissions=int(r['G09_release']=='YES'),actual_demand_pairs='Unknown',attributed_sales_CNY_m='Unknown')
write(ex/'E14.12_B_population.csv',[tag(x,4,7,3) for x in pop])
write(ex/'E14.12_B_evidence.csv',[tag(r,4,8,3) for r in pick(gates,'account_id project_id opportunity_id gate_id finding rating disposition field_set judgment_as_of claim_ids source_ids b6_claim_ids')])
maps=['A01 A02 A06','A03 A01','A04 A06 A10','A07 F01 F02 F03 F04','A03 F01 F03 F04','A04 A05 A06','A08 A09 A10 A11 F05','B01 B02 C05','B02 B03','B03 B05','B04 B06 F01 F02','B07 B08 B09 B15 F03 F04','B05 B10 B11 B12 B13 B14','B16 B17 F01 F05 C07']
rules=['First profitable order. L>0, extra complete output and cash, before expiry. Hold if L=0<U. Close volume at U=0.','Indication covers upper residual by grade before freeze. Inquiry only.','Separate test authority. No critical failure. Cost and timing permit full coverage.','T01–T10 v002, F5 v002. Both net PV differences >0 and payment PV below headroom.','Verify legal consents, all caps, conditions and dated liabilities. Signature does not release a tranche.','R1–R9, upper residual covered by week. Replacement inside slack. Separate release.','Audit accepted output and cash against both paths. Reverse later catch-up. Renew on remaining merit only.','SURF 019 duplication check only. No assigned hours. Transfer existing demand.','Actual discretionary buyer and access under separately authorized route.','Written evaluation interest, process, buyer economics and residual after M0.','Exact support, lawful feasibility, positive potential cash, decision-changing test and funding. Before G09 diagnostics only.','P1–P5. Independent admission before any live economic reliance. Fresh permission for bench. Qualification and nomination separate.','Independent G09 plus matched G01–08, B6 release, new authority, actual positive contribution and collected lot.','Independent repeat with viable step costs and receiving capacity. No incremental scale spend.']
res=[]
for j,r in enumerate(data('A7','E7.1_roadmap')+data('B7','E12.1_data')):
    isa=j<7
    def get(a,b):return r[a if isa else b]
    x=dict(slide=7 if isa else 12,gate=get('gate','stage_id'),stage=r['stage'],c4_metrics=maps[j],c4_test=rules[j],proposed_owner=get('owner','accountable'),proposed_authority=get('authority_to_enter','proposed_approver'),evidence=r['evidence'],pass_to_review=get('go','go_to_next_review'),revise=r['revise'],defer=r['defer'],stop=r['stop'],indicative_timing=get('timing','elapsed_after_approval'),design_limit_only=get('incremental_CNYm_if_separately_approved','proposed_gross_cap_CNY'),cumulative_design_only=get('gross_cumulative_ceiling_CNYm','proposed_cumulative_gross_cap_CNY'),currency_scale='CNY m' if isa else 'CNY',design_hours_only=('40 maximum' if j==0 else 'Unknown') if isa else r['incremental_person_hours'],authority_now='None granted here. Timing and amounts are unapproved design inputs. T08 and F5 v002 prevail.',origin_claims=r['claim_ids'],origin_sources=r['source_ids'],origin_assumptions=r['assumption_ids'])
    res.append(tag(x,7 if isa else 8,5 if isa else 9,2 if isa else 3))
write(ex/'E14.11_gates.csv',res)
# Rebuild the isolated sensitivities, using unrounded dates and thresholds.
dt0=dt.date(2026,12,19)
def df(r,y):return (1+r)**(-(dt.date(y,12,31)-dt0).days/365)
res=[];cf=[]
for r in (.08,.1,.12,.15):
    d=[df(r,y) for y in range(2027,2032)]
    for through in range(1,6):
        pv=sum(d[:through]);q=100*(1+d[0])/pv
        f=next(t for t in data('A6','E6.3_duration') if float(t['rate'])==r and int(t['years'])==through)
        assert math.floor(q)+1==int(f['gross_set_min'])
        res.append(tag(dict(rate=r,start=2027,finish=2026+through,driver='A annual recurring sets vs S1 first-year block',discount_sum=pv,numerator=100*(1+d[0]),threshold_at_equality=q,strict_whole_units=math.floor(q)+1,unit='sets per year. Synthetic 100-set net cash block paid at inception',basis='A6 E6.3_duration, gross_set_min. No swap renewal.'),17,4,8))
    for start in range(2027,2032):
        pv=sum(d[start-2027:]);q=1e6/pv
        f=next(t for t in data('B6','E11.3_timing') if float(t['rate'])==r and int(t['first_FCFF'])==start)
        assert math.isclose(q,float(f['annual_net_FCFF_CNY_m'])*1e6,rel_tol=1e-12)
        res.append(tag(dict(rate=r,start=start,finish=2031,driver='B annual incremental cash',discount_sum=pv,numerator=1e6,threshold_at_equality=q,strict_whole_units=math.floor(q)+1,unit='CNY per year per CNY 1m paid at entry',basis='B6 E11.3_timing. No other effects. Apply independently to each comparator.'),11,8,8))
    for y in range(2026,2032):
        fac=1 if y==2026 else df(r,y)
        for k,flow,unit,src in [('A permanent loss avoided',int(y==2027),'CNY per CNY 1 cash',5),('A one-year timing gain',int(y==2027)-int(y==2028),'CNY per CNY 1 cash',5),('A first-year exchange',int(y==2027),'100-set cash blocks',4),('A renewable exchange',int(y>=2027),'100-set cash blocks',4),('A differentiated 100 sets',-1 if y==2026 else 1,'100-set cash blocks',4),('B first cash 2028',-1e6 if y==2026 else (1e6/sum(d[1:]) if y>=2028 else 0),'CNY at parity',8),('B first cash 2029',-1e6 if y==2026 else (1e6/sum(d[2:]) if y>=2029 else 0),'CNY at parity',8)]:
            cf.append(tag(dict(rate=r,test=k,date=str(dt0 if y==2026 else dt.date(y,12,31)),unit=unit,incremental_FCFF=flow,df=fac,pv=fac*flow,status='Isolated sensitivity only. Do not sum cases.'),11,src,8))
write(ex/'E14.10_thresholds.csv',res)
write(ex/'E14.12_annual_sensitivities.csv',cf)
print('Validated 8 A profiles, 12 structures, 45 B screens and 64 gate rows. Exported',len(res),'thresholds and',len(cf),'dated sensitivities.')
names=['Timing','Net demand','Architecture','Plausible purchasing discretion','Legal chain and eligibility','Technical release by need date','Incremental scope outside M0','Buyer-valued advantage']
stats=[]
for n,name in enumerate(names,1):
    g='G%02d'%n
    t=collections.Counter(x['rating'] for x in gates if x['gate_id']==g)
    assert sum(t.values())==8
    if n>=6: assert t['U']==8
    stats.append(dict(gate=g,test=name,detailed_keys=8,specific_pass=t['P'],conditional=t['C'],unknown=t['U'],contrary=t['F'],scope='Eight detailed files only. No extrapolation or weighting.',claim_ids='C4-CLM-015',source_ids='C4-SRC-08|C4-SRC-17'))
write(ex/'E14.12_gate_counts.csv',stats)
f=next(t for t in data('B7','E12.3_scale') if t['scenario']=='REF' and float(t['rate'])==.10 and int(t['first_year'])==2028 and float(t['net_fraction'])==.5 and float(t['FX_multiplier'])==1)
rate=.10;d=sum(df(rate,y) for y in range(2028,2032))
unit=float(f['illustrative_CNY_pair'])*float(f['net_fraction'])
assert int(f['strict_pairs_annual'])==math.floor(1e6/(d*unit))+1==104
assert sum(1 for x in b if x['requirement_id']=='A3-REQ-07')==0
write(ex/'E14.10_pool_limit.csv',[tag(dict(**f,entry_CNY=1e6,discount_sum=d,net_CNY_pair=unit,pool_only_sensitivity=100,annual_parity_pairs=1e6/(d*unit),conclusion='Infeasible within illustrative 100-pair pool. Neither a price nor an order.'),18,9,8)])
