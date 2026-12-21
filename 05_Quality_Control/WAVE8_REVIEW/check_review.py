"""Reproduce the two intake checks and PMO calculations. Run at repository root with Python 3.11+."""
from pathlib import Path
import argparse, csv, io, math, hashlib, subprocess, zipfile, json
from datetime import date
from collections import defaultdict, Counter
from xml.etree import ElementTree as ET

if not __debug__:
    raise RuntimeError('Assertions must be enabled')
cli = argparse.ArgumentParser()
cli.add_argument('--work',type=Path,help='Fresh temporary bridge and Calc outputs per REPLAY.md')
cli.add_argument('--write',action='store_true',help='Write the derived comparison table')
cli.add_argument('--history',action='store_true',help='Compare historical Git blobs in a full checkout')
args = cli.parse_args()
q = Path('05_Quality_Control/WAVE8_REVIEW')
prior = q.parent/'WAVE7_REVIEW'
fix = q.parent/'WAVE7_MODEL_CORRECTIONS'
a,b,u,v = [Path('02_Research')/s/'v001' for s in ('A7','B7','A6','B6')]
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        out=list(csv.DictReader(f,strict=True))
    assert all(None not in x and None not in x.values() for x in out),p
    return out
def ex(root,name):
    return rows(root/'EXHIBITS'/('E'+name+'.csv'))
def keyed(records,*keys):
    m={tuple(r[k] for k in keys):r for r in records}
    assert len(m)==len(records)
    return m
def same(x,y):
    if x==y:return True
    try:return math.isclose(float(x),float(y),rel_tol=1e-10,abs_tol=1e-7)
    except (ValueError,TypeError):return False
def eq(x,y):
    assert same(x,y),(x,y)
def sha(d):return hashlib.sha256(d).hexdigest()
def git(*cmd):return subprocess.check_output(['git',*cmd])
def read(p):
    result={}
    with zipfile.ZipFile(p) as z:
        def xml(k):return ET.fromstring(z.read('xl/'+k+'.xml'))
        strings=[''.join(t.text or '' for t in s.iterfind('.//{*}t')) for s in xml('sharedStrings')]
        for i,tab in enumerate(xml('workbook').findall('.//{*}sheet'),1):
            values=result[tab.get('name')]={}
            for c in xml('worksheets/sheet%d'%i).iterfind('.//{*}c'):
                val=c.findtext('{*}v')
                assert c.get('t')!='e',(p,c.get('r'),val)
                if c.get('t')=='s':val=strings[int(val)]
                if c.get('t')=='inlineStr':val=''.join(t.text or '' for t in c.iterfind('.//{*}t'))
                values[c.get('r')]=(val,c.findtext('{*}f'))
    return result

for d,n,uploads,m in [(a,59,7,60),(b,52,6,85)]:
    id=d.parent.name
    receipts=rows(d/'repository/RECEIPTS.csv')
    assert len(receipts)==uploads
    for r in receipts:
        x=(d/r['matching_path_under_v001']).read_bytes()
        assert sha(x)==r['sha256'] and len(x)==int(r['bytes'])
    with zipfile.ZipFile(d/'repository'/(id+'_v001.zip')) as z:
        assert not z.testzip() and len(set(z.namelist()))==len(z.infolist())==n
        archive={k.split('/',1)[1]:z.read(k) for k in z.namelist()}
        assert all((d/k).read_bytes()==x for k,x in archive.items())
    if d==a:
        expected={r['path']:r['sha256'] for r in rows(d/'MANIFEST.csv')}
    else:
        expected={s[66:]:s[:64] for s in (d/'SHA256SUMS.txt').read_text().splitlines()}
    assert len(expected)==n-1 and all(sha(archive[k])==h for k,h in expected.items())
    inputs=rows(d/'INPUTS.csv')
    assert len(inputs)==m
    if args.history:
        changed=[]
        for r in inputs:
            path=r.get('project_path',r.get('path'))
            rev=r.get('local_snapshot',r.get('snapshot'))
            assert rev=='55e12874f28eee770d422b8400943acb3d7f0a87'
            assert sha(git('show',rev+':'+path))==r['sha256']
            if sha(git('show','6a0e1b8:'+path))!=r['sha256']:changed.append(path)
        assert changed==(['05_Quality_Control/PMO_STATUS.md'] if d==a else ['README.md']),changed
    sources=keyed(rows(d/'SOURCES.csv'),'source_id')
    claims=rows(d/'CLAIMS.csv')
    assert all((s,) in sources for r in claims for s in r['source_ids'].split('|'))
    print('PASS',id,uploads,'uploads,',n,'ZIP members,',n-1,'payload hashes,',m,'inputs',('verified at 55e1287' if args.history else 'counted'))
for line in (fix/'SHA256SUMS.txt').read_text().splitlines():
    digest,path=line.split('  ',1)
    assert sha(Path(path).read_bytes())==digest
for model,n in [(a/'A7_Gates.xlsx',160),(b/'MODELS/B7_decision.xlsx',192)]:
    orig=read(model)
    fx={(s,k):v for s,t in orig.items() for k,(v,f) in t.items() if f}
    assert len(fx)==n
    if args.work:
        other=read(args.work/'engine'/model.name)
        for (s,k),val in fx.items():eq(val,other[s][k][0])
    print('PASS',model.name,n,'formulas, no stored errors', 'and full Calc match' if args.work else '(stored results only)')

def tie(left,right,pairs,n):
    l=keyed(left,pairs[0][0]);r=keyed(right,pairs[0][1])
    assert len(l)==n and l.keys()==r.keys()
    for i in l:
        for x,y in pairs:assert l[i][x]==r[i][y],(i,x,l[i][x],r[i][y])
tie(ex(a,'7.1_requirements'),rows(prior/'GA3_REQUIREMENTS.csv'),[('requirement_id','requirement'),('A5b_structure_ids_context','a5b_structure_ids')],8)
tie(ex(a,'7.2_variants'),rows(prior/'GA3_STRUCTURES.csv'),[('structure_id','structure_id'),('physical_path','path'),('requirement_id','requirement'),('mechanism','mechanism')],12)
assert all(i['A6_import']=='NO' for i in ex(a,'7.2_variants'))
controls=ex(a,'7.2_controls')
assert len(controls)==22 and all(i['actual_residual']=='Unknown' for i in controls)
pop=ex(b,'12.2_population')
tie(pop,rows(prior/'GB3_PURCHASES.csv'),[('opportunity_id','opportunity_id'),('project_ids','project_ids'),('B4b_G01_G08','G01_G08'),('proposed_GB2','proposed_flag'),('G09_release','G09_release')],45)
assert len({p for r in pop for p in r['project_ids'].split('|')})==46
assert all(r['G09_release']=='NO' for r in pop) and sum(r['proposed_GB2']=='CONDITIONAL' for r in pop)==38
assert sum(int(r['G1_hour_ceiling']) for r in ex(a,'7.2_resources'))==40
assert sum(int(r['max_hours']) for r in ex(b,'12.1_internal'))==24
hours=cap=0
for row in ex(b,'12.1_data'):
    hours+=int(row['incremental_person_hours']);cap+=int(row['proposed_gross_cap_CNY'])
    eq(row['cumulative_person_hours'],hours);eq(row['proposed_cumulative_gross_cap_CNY'],cap)
    eq(row['authorized_new_cash_CNY'],0)
assert hours==144 and cap==100000
for r in ex(a,'7.2_peer'):
    chips=[float(r['physical_%dmW_m'%n]) for n in (70,100,200,400)]
    eq(sum(chips),r['chips_m']);eq(sum(x*y for x,y in zip(chips,[1,1,3,5])),r['weighted_m'])
    eq(min(chips[1],100),r['credited_100mW_m'])
print('PASS 8 requirements, 22 unknown controls, 12 held structures, 3 peer mixes, 46 projects / 45 decisions, no G09. Hours and caps add.')

t0=date(2026,12,19)
def df(rate,y):
    return (1+rate)**(-((date(y,12,31)-t0).days/365)) if y!=2026 else 1.
def dates(r,y):return sum(df(r,i) for i in range(y,2032))
priorA=keyed(ex(u,'6.1_annual'),'case_id','date')
annual=keyed(ex(a,'7.3_annual'),'case_id','date')
assert len(annual)==84 and priorA.keys()==annual.keys()
cash=defaultdict(list)
for key,x in sorted(annual.items()):
    old=priorA[key]
    for k,j in zip('ACT_days S0_sets S1_sets S2_sets S1_gain S1_catchup_reversal S2_gain S2_catchup_reversal S2_outlay S2_refund S2_unused S0_delta S1_delta S2_delta S2_less_S1 DF10'.split(),
                   'days S0_sets S1_sets S2_sets S1_receipt S1_reversal S2_receipt S2_reversal capital recovery unused_floor S0_FCF_index S1_FCF_index S2_FCF_index S2_minus_S1 DF10'.split()):
        eq(x[k],old[j])
    day=date.fromisoformat(x['date']);eq((day-t0).days,x['ACT_days']);eq(df(.1,day.year),x['DF10'])
    s1=float(x['S1_gain'])+float(x['S1_catchup_reversal'])
    s2=sum(float(x[k]) for k in ('S2_gain','S2_catchup_reversal','S2_outlay','S2_refund','S2_unused'))
    eq(s1,x['S1_delta']);eq(s2,x['S2_delta']);eq(s2-s1,x['S2_less_S1'])
    cash[key[0]].append((day.year,s1,s2,-float(x['S2_outlay'])-float(x['S2_unused'])))
values=ex(a,'7.3_values')
assert len(keyed(values,'case_id','rate'))==56
for x in values:
    r=float(x['rate']);sched=cash[x['case_id']]
    pv1=pv2=balance=gross=peak=0
    for y,c1,c2,calls in sched:
        pv1+=c1*df(r,y);pv2+=c2*df(r,y);balance+=c2;gross+=calls;peak=max(peak,-balance)
    for k,val in zip(('S1_PV','S2_PV','S2_less_S1','smaller_edge','annual_peak_deficit_S2','K_plus_unused_nominal'),(pv1,pv2,pv2-pv1,min(pv2,pv2-pv1),peak,gross)):
        eq(x[k],val)
    assert (pv2>max(0,pv1))==(x['economic_test']=='Positive sensitivity only')
dur=keyed(ex(u,'6.3_duration'),'rate','years')
for x in ex(a,'7.3_boundaries'):
    r=float(x['rate']);n=int(x['exposed_years']);f=sum(df(r,i) for i in range(2027,2027+n))
    eq(x['annuity'],f);eq(x['net_tie_per_unit'],1/f);eq(x['gross_tie_fraction'],(1+df(r,2027))/f)
    eq(x['gross_whole_sets'],math.floor(100*(1+df(r,2027))/f)+1)
    eq(x['gross_whole_sets'],dur[x['rate'],str(n)]['gross_set_min'])
    eq(x['edge_after_two_missed_years'],sum(df(r,i) for i in range(2029,2027+n))-1-df(r,2027))
print('PASS A7 84 annual rows versus A6, 56 independent value and gross exposure tests, 20 duration thresholds.')
# B6 v002 is the controlling test model. The fixed v001 CSV tables are reconciled separately.
b6=read(v.parent/'v002/MODELS/B6_underwriting_v002.xlsx')
b7=read(b/'MODELS/B7_decision.xlsx')
def v6(s,k):return float(b6[s][k][0])
assert all(b6['Comparison'][k][0]=='Unknown' for k in ['E6','E7','E8','E9'])
assert b7['Pilot']['B25'][0]=='Unknown'
price=v6('Controls','B8')*v6('Controls','B9')
K=v6('Controls','B7')*1000000
eq(price,6702.69);eq(K,1000000)
eq(v6('Decision','B12')*1000000,b7['Recovery']['B16'][0])
eq(v6('Decision','B14'),b7['Sensitivity']['B24'][0])
eq(v6('Threshold','H13')*1e6,50*price*dates(.1,2028)-K)
tim=keyed(ex(v,'11.3_timing'),'rate','first_FCFF')
thr=keyed(ex(b,'12.3_thresholds'),'rate','first_year')
pilot=keyed(ex(b,'12.3_pilot_recovery'),'rate','first_year')
schedule=keyed(ex(b,'12.3_timing'),'rate','first_year')
assert len(schedule)==20 and schedule.keys()==thr.keys()==tim.keys()==pilot.keys()
out=[['rate','first_cash','B6_cell','B6_CNY_m','B7_CNY','recomputed_CNY','strict_pairs_at_half','PV_104_pairs_CNY','annual_service_parity_75pct_CNY','trial_one_receipt_parity_CNY','result']]
for key,x in schedule.items():
    r=float(key[0]);y=int(key[1]);f=dates(r,y);d=df(r,y);par=K/f
    cell=chr(66+y-2027)+str(19+[.08,.1,.12,.15].index(r))
    eq(v6('Threshold',cell)*1e6,par);eq(tim[key]['annual_net_FCFF_CNY_m'],par/1e6)
    eq(tim[key]['one_off_CNY_m'],K/d/1e6)
    for k,n in [('K_CNY',K),('A',f),('periods',2032-y),('parity_net_annual_CNY',par),('parity_per_pair_100_CNY',par/100),('parity_per_module_200_CNY',par/200),('one_time_parity_CNY',K/d)]:eq(x[k],n)
    for k,n in [('hypothetical_entry_CNY',25000),('annual_net_parity_CNY',25000/f),('one_payment_parity_CNY',25000/d)]:eq(pilot[key][k],n)
    t=thr[key];units=math.floor(par/(price*.5))+1
    eq(t['A'],f);eq(t['B'],dates(r,2027));eq(t['strict_pairs_half'],units);eq(t['modules_half'],2*units)
    eq(t['NPV_104_half_CNY'],104*price*.5*f-K)
    for wins in [75,100]:eq(t[f'net_fraction_at_{wins}_wins'],par/(price*wins))
    eq(t['penetration_at_half_100_pool'],par/(50*price))
    for label,margin in [('75pct',.75),('full',1)]:
        eq(t['fixed_service_parity_'+label+'_100_wins_CNY_year'],(100*price*margin*f-K)/dates(r,2027))
    out.append([r,y,'Threshold!'+cell,v6('Threshold',cell),x['parity_net_annual_CNY'],par,units,t['NPV_104_half_CNY'],t['fixed_service_parity_75pct_100_wins_CNY_year'],25000/d,'PASS'])
old_scale={(float(x['rate']),int(x['first_cash']),float(x['cash_fraction_axis'])):x for x in ex(v,'11.3_scale') if x['benchmark_lot_links']=='50'}
sc=ex(b,'12.3_scale')
assert len(keyed(sc,'rate','first_year','net_fraction','FX_multiplier'))==240
count=0
for x in sc:
    r=float(x['rate']);y=int(x['first_year']);m=float(x['net_fraction']);fx=float(x['FX_multiplier'])
    f=dates(r,y);p=price*m*fx;units=math.floor(K/(f*p))+1;lots=math.ceil(units/50)
    assert (units-1)*p*f<=K<units*p*f
    for k,n in [('illustrative_CNY_pair',price*fx),('strict_pairs_annual',units),('modules_annual',2*units),('whole_50_pair_lots_annual',lots),('single_buyers_if_one_lot_ever',lots*(2032-y)),('penetration_parity_100_pool',K/(f*p*100)),('NPV_full_capture_100_CNY',100*p*f-K)]:eq(x[k],n)
    assert x['fits_100_pool']==str(units<=100)
    if fx==1:
        count+=1
        eq(old_scale[r,y,m]['min_pairs_per_year'],units)
        eq(old_scale[r,y,m]['min_whole_lots_per_year'],lots)
assert count==80
priorlots=keyed(ex(v,'11.3_replication'),'rate','start_year','consecutive_distinct_100_pair_orders')
cad=ex(b,'12.3_cadence')
assert len(cad)==60 and len(priorlots)==60
for x in cad:
    r=float(x['rate']);y=int(x['first_year']);n=int(x['distinct_releases'])
    f=sum(df(r,i) for i in range(y,y+n));cash=f*100*price
    assert y+n<=2032
    old=priorlots[x['rate'],x['first_year'],x['distinct_releases']]
    eq(x['gross_PV_CNY'],cash);eq(x['gross_less_entry_CNY'],cash-K);eq(x['required_fraction'],K/cash)
    eq(x['net_CNY_pair_parity'],K/(100*f));eq(old['headroom_before_other_costs_CNY_m'],(cash-K)/1e6)
flows=ex(b,'12.3_annual')
assert len(keyed(flows,'scenario','rate','cash_date'))==144
start=dict(UP=2027,REF=2028,DN=2029,LATE=2030,LAST=2031,FAIL=9999)
pv=defaultdict(float);cum=defaultdict(float)
for x in sorted(flows,key=lambda r:r['cash_date']):
    y=date.fromisoformat(x['cash_date']);r=float(x['rate']);s=x['scenario'];key=(s,r)
    count=104 if y.year>=start[s] else 0
    pay=K if y==t0 else 0;net=count*price*.5;change=net-pay;factor=df(r,y.year)
    pv[key]+=change*factor;cum[key]+=change
    for k,n in [('ACT_days',(y-t0).days),('fresh_pairs',count),('positions',count*2),('t0_outlay_CNY',pay),('net_receipt_CNY',net),('delta_FCFF_CNY',change),('DF',factor),('PV_CNY',change*factor),('cumulative_nominal_CNY',cum[key]),('cumulative_PV_CNY',pv[key])]:eq(x[k],n)
    assert x['account_revenue']==x['account_FCFF']=='Unknown'
print('PASS B6 v002 to B7: 20 timing, 20 threshold and 20 pilot cases, 240 scale (80 matched base FX), 60 repeat orders and 144 timing rows.')
buf=io.StringIO();csv.writer(buf,lineterminator='\n').writerows(out)
if args.write:(q/'TIMING_BRIDGE.csv').write_text(buf.getvalue())
assert (q/'TIMING_BRIDGE.csv').read_text()==buf.getvalue()

tests=rows(q/'BRIDGE_TESTS.csv')
assert len(tests)==17 and all(i['Actual']==i['Expected'] and i['Result']=='PASS' for i in tests)
if args.work:
    assert rows(args.work/'BRIDGE_TESTS.csv')==tests
    reg=rows(fix/'REGRESSION.csv')
    cases={i['Case']:json.loads((args.work/'tests'/(i['Case']+'.json')).read_text()) for i in reg}
    assert len(cases)==101 and len(reg)==1112
    for i in reg:eq(cases[i['Case']][i['Cell'].replace('!','.')],i['Expected'])
    print('PASS 1,112 v002 expectations in 101 fresh cases. All 17 handoff and boundary test results reproduced.')
else:print('Archived bridge statuses checked. Use --work to verify fresh workbook tests.')

for table,source,k,n in [('CLAIM_SCOPE','CLAIMS','claim_id',62),('ASSUMPTION_SCOPE','ASSUMPTIONS','assumption_id',27),('SOURCE_CROSSWALK','SOURCES','source_id',98)]:
    orig=[r[k] for d in (a,b) for r in rows(d/(source+'.csv'))]
    here=rows(q/(table+'.csv'))
    assert len(here)==n and sorted(orig)==sorted(r[k] for r in here)
    assert all(r['released']=='NO' for r in here)
assert len(rows(q/'CORRECTION_SCOPE.csv'))==14
assert {r['correction_id'] for r in rows(q/'CORRECTION_SCOPE.csv')}=={r.get('id',r.get('correction_id')) for d in (a,b) for r in rows(d/'CORRECTIONS.csv')}
gap=keyed(rows(q/'INTERIM_RECONCILIATION.csv'),'gap_id')
old=keyed(rows(Path('03_Registers/RESEARCH_GAP_REGISTER.csv')),'gap_id')
assert gap.keys()==old.keys() and len(gap)==112
for i,r in gap.items():
    assert r['prior_status']==old[i]['status']==r['recommended_status'] and r['released']=='NO'
assert Counter(r['prior_status'] for r in gap.values())==dict(OPEN=10,CLOSED=4,PARTIAL=98)
assert sum(r['priority']=='High' and r['prior_status']!='CLOSED' for r in gap.values())==39
assert Counter(r['severity'] for r in rows(q/'FINDINGS.csv'))==dict(CRITICAL=1,MATERIAL=5)
assert all(r['recorded']=='NO' for r in rows(q/'PARTNER_DECISIONS.csv'))
assert all(r['status']=='BLOCKED' for r in rows(q.parent/'TASK_TRACKER.csv') if r['assignment_id'] in ['A7','B7','C1','C5'])
print('PASS 62 claims, 27 assumptions, 98 source records, 14 corrections and all 112 prior gap statuses. One critical blocker and five material findings. No release.')
