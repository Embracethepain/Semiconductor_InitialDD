"""Read-only replay. python3 verify.py [path to full pinned PR checkout]
With the standalone bundle, the base-tree checks are explicitly skipped.
"""
from pathlib import Path
import re,sys,csv,hashlib,zipfile,math,datetime as dt,itertools as it,collections as co
import xml.etree.ElementTree as ET
W=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else W.parents[1]
C=R/'02_Research/C3/v001'
Q=R/'05_Quality_Control'
E=C/'EXHIBITS'
BASE='125d1aa86b692ecd636f79d2c6b03e8a4b8ecafd'
PR='9a9d5a2784499bb7f6f37e4e344ebf25d617092e'
def rows(f):
    with open(f,encoding='utf-8-sig',newline='') as inp:return list(csv.DictReader(inp))
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
def ex(n):return rows(E/('E14.'+n+'.csv'))
def eq(a,b): assert math.isclose(a,b,abs_tol=1e-8,rel_tol=1e-10),(a,b)
assert __debug__
inventory=rows(W/'FILE_INVENTORY.csv')
assert len(inventory)==48 and {x['path'] for x in inventory}=={str(f.relative_to(R)) for f in C.rglob('*') if f.is_file()}
for x in inventory:
    f=R/x['path']
    assert sha(f)==x['sha256'] and x['submission']==PR and f.stat().st_size==int(x['bytes'])
man=rows(C/'MANIFEST.csv')
assert len(man)==46 and len({x['path'] for x in man})==46
for x in man:
    f=C/x['path']
    assert sha(f)==x['sha256'] and x['base_commit']==BASE and f.stat().st_size==int(x['bytes'])
with zipfile.ZipFile(C/'C3_v001.zip') as archive:
    assert not archive.testzip() and len(archive.namelist())==47
    assert set(archive.namelist())=={'C3_v001/'+x['path'] for x in man}|{'C3_v001/MANIFEST.csv'}
    for n in archive.namelist(): assert archive.read(n)==(C/n.split('/',1)[1]).read_bytes()
print('PASS   48 pinned files, 46 manifest payloads and 47 matching ZIP members incl. manifest')
for key,path,col,total in [('claim_id','CLAIM', 'CLAIMS',24),('assumption_id','ASSUMPTION','ASSUMPTIONS',13),('id','CORRECTION','CORRECTIONS',13),('source_id','SOURCE','SOURCES',38)]:
    review=rows(W/(path+('_CHECKS' if key=='source_id' else '_SCOPE')+'.csv'))
    assert len(review)==total and {x[key] for x in review}=={x[key] for x in rows(C/(col+'.csv'))}
print('PASS   Review coverage of 38 sources, 24 claims, 13 assumptions, 13 corrections')
rights=ex('8_rights')
assert len(rights)==17 and all(x['default_state']=='WITHHELD' for x in rights)
edges={(x['from_node'],x['event']):x['to_node'] for x in ex('8_routes')}
assert len(edges)==23
tests=rows(C/'REVIEW/ROUTE_REPLAY.csv')
assert len(tests)==15
for x in tests:
    node='00'
    for event in x['events'].split('|'):node=edges[node,event]
    assert node==x['terminal']==x['actual']
assert len(ex('8_crosswalk'))==21 and len(ex('8_fields'))==26
assert ''.join(x['rating'] for x in ex('8_purchase'))=='CCCPCUUU'
print('PASS   23 edges, 15 route walks, 17 withheld powers, 21 activities, 26 fields and 8 purchase checks')
gates=ex('8_gates')
assert len(gates)==len(ex('9_budget'))==14
hours=cost=0
for g,b in zip(gates,ex('9_budget')):
    assert (g['gate'],g['proposed_h'],g['proposed_step_ceiling_CNY'],g['proposed_cumulative_CNY'])==(b['gate'],b['staff_step_h'],b['gross_step_cap_CNY'],b['gross_cumulative_cap_CNY'])
    lines=[x for x in ex('9_resources') if x['gate']==b['gate']]
    assert lines and all(x['approved']=='No' and x['signed_free_hours']=='Unknown' for x in lines)
    if b['staff_step_h']!='Unknown':
        assert sum(int(x['itemized_h']) for x in lines if x['itemized_h'].isdigit())==int(b['staff_step_h'])
    if b['file']=='B':
        hours+=int(b['staff_step_h'])
        cost+=int(b['gross_step_cap_CNY'])
        assert hours==int(b['cumulative_staff_h']) and cost==int(b['gross_cumulative_cap_CNY'])
assert (hours,cost)==(144,100000)
assert len(ex('9_resources'))==74
print('PASS   14 gates match budget, 74 resource rows, B full design 144 h / CNY 100000 gross maximum, no approvals')
late=[]
for sc in ex('9_scenarios'):
    ev=[x for x in ex('9_slots') if x['test']==sc['test']]
    for x in ev:
        assert int(x['end'])-int(x['start'])==int(x['h']) and (int(x['start'])//24)+1==int(x['day'])
    clash=any(p['token']==s['token'] and max(int(p['start']),int(s['start']))<min(int(p['end']),int(s['end'])) for p,s in it.combinations(ev,2))
    assert str(clash)==sc['conflict']
    overdue={x['file'] for x in ev if int(x['day'])>int(sc['illustrative_deadline_day'])}
    assert str(bool(overdue))==sc['late']
    if overdue:late.append((sc['test'],sorted(overdue)))
assert late==[('MISSED_FREEZE',['A','B'])]
assert len(ex('9_scenarios'))==9 and len(ex('9_slots'))==88
print('PASS   9 scenarios, 88 intervals. W11-03 both files have day 5 duties after the shared day 4 freeze')
cash=ex('9_cash_template')
assert len(cash)==324 and len({(x['scenario'],x['path'],x['state'],x['period']) for x in cash})==324
assert all(x['net_CNYm']=='Unknown' for x in cash) and {x['state'] for x in cash}=={'A','B','Neither','AB'}
assert 'sequence_id' not in cash[0]
print('LIMIT  W11-04 all 324 cash rows unknown. No distinction between serial orders in AB')
def df(d,r): return (1+r)**(-(dt.date.fromisoformat(d)-dt.date(2026,12,19)).days/365)
years=[f'{y}-12-31' for y in range(2027,2032)]
annual=ex('9_annual')
assert len(annual)==140 and len(ex('9_parity'))==20
for p in ex('9_parity'):
    r=float(p['rate'])
    a,b,c,d,e=[df(date,r) for date in years]
    fac={'restore_2027':a,'shift_10d':df('2027-12-21',r)-a,'shift_1y':a-b,'B_start_2028':b+c+d+e,'B_start_2029':c+d+e}
    eq(1/fac[p['test']],float(p['parity_flow_CNYm']))
    block=[x for x in annual if x['test']==p['test'] and float(x['rate'])==r]
    assert len(block)==7
    for x in block:eq(float(x['nominal_FCFF_CNYm'])*df(x['date'],r),float(x['PV_CNYm']))
    eq(0,math.fsum(float(x['PV_CNYm']) for x in block))
print('PASS   20 ACT/365 fixed parity results, 140 dated flows, all five economic tests at four rates')
counts=[]
with zipfile.ZipFile(C/'C3_Resources.xlsx') as book:
    assert not book.testzip() and not any('externalLinks/' in f for f in book.namelist())
    for i in range(1,6):
        cells=ET.fromstring(book.read(f'xl/worksheets/sheet{i}.xml')).findall('.//{*}c')
        assert not any(c.get('t')=='e' for c in cells)
        counts.append(sum(c.find('{*}f') is not None for c in cells))
assert sum(counts)==185
stress=rows(W/'MODEL_TESTS.csv')
assert len(stress)==47 and all(x['result']=='PASS' for x in stress)
print('PASS   Saved formula counts',counts,'and 47 recorded challenge checks. Rerun test_model.mjs to repeat in memory')
assert next(x for x in rights if x['act']=='A07')['stage']=='S2' and 'A07' in gates[2]['rights_v002']
assert 'S3' not in ex('8_data')[5]['gate'] and 'S3' in ex('8_data')[6]['gate']
print('LIMIT  W11-01 G3 references S2 right A07. W11-02 S3 sits in P06, compare brief p3 and report section 4')
if not (Q/'INPUTS_C3_v001.csv').is_file():
    print('SKIP   Supply the pinned full PR checkout to verify v005 files, tracker and predecessor data')
    sys.exit(0)
inputs=rows(C/'INPUTS.csv')
release=rows(Q/'INPUTS_C3_v001.csv')
assert len(inputs)==235 and len(release)==231
assert {(x['path'],x['sha256']) for x in inputs if x['check']=='v005 match'}=={(x['path'],x['sha256']) for x in release}
for x in inputs:assert sha(R/x['path'])==x['sha256'],x['path']
for f,n in [('RIGHTS_v002','8_rights'),('E14.5_routes_v002','8_routes')]:
    orig=rows(Q/'Partner_Release_v005'/(f+'.csv'))
    assert orig==[{k:y[k] for k in orig[0]} for y in ex(n)]
tr={x['assignment_id']:x for x in rows(Q/'TASK_TRACKER.csv')}
assert tr['C4']['hard_prerequisite_ids']=='A6|A7|B6|B7|C2|C3' and tr['C4']['status']=='BLOCKED'
assert [tr[a]['status'] for a in tr['C4']['hard_prerequisite_ids'].split('|')]==['ACCEPTED_CONDITIONAL']*5+['READY']
print('PASS   Exact set of 231 released files plus four process records, v005 routing and powers, C4 5 of 6 accepted')
def prior(k,f):return rows(R/'02_Research'/k/'v001'/f)
assert all(x['A6_import']=='NO' for x in prior('A6','EXHIBITS/E6.1_structures.csv')) and len(prior('A6','EXHIBITS/E6.1_structures.csv'))==12
las=prior('A7','EXHIBITS/E7.2_controls.csv')
assert len(las)==22 and all(x['actual_residual']=='Unknown' for x in las)
pop=rows(Q/'Partner_Release_v003/GB2_POPULATION.csv')
assert len({x['opportunity_id'] for x in pop})==45 and co.Counter(x['approved_GB2'] for x in pop)=={'CONDITIONAL':38,'EXCLUDE':7} and all(x['G09_release']=='NO' for x in pop)
print('PASS   12 excluded A structures, 22 unknown A residuals, 38 conditional and 7 excluded B records, G09 none')
grid=prior('A6','EXHIBITS/E6.3_gross_grid.csv')
tim=prior('B6','EXHIBITS/E11.3_timing.csv')
annual2=prior('C2','MODELS/annual.csv')
for x in grid:
    r=float(x['rate'])
    fac=sum(df(d,r) for d in years[:int(x['years'])])
    cost=1+df(years[0],r)
    eq(float(x['S2_minus_S1']),float(x['gross_S2_sets'])*fac/100-cost)
    assert int(x['minimum_whole_S2_sets'])==math.floor(100*cost/fac)+1
for x in tim:eq(float(x['annual_net_FCFF_CNY_m']),1/sum(df(d,float(x['rate'])) for d in years if int(d[:4])>=int(x['first_FCFF'])))
for x in annual2:eq(float(x['PV_CNYm']),float(x['FCFF_CNYm'])*df(x['date'],float(x['rate'])))
print('PASS   Recalculated A6 grid / B6 timing / C2 cash rows',len(grid),len(tim),len(annual2))
bad=[(f.relative_to(C).as_posix(),loc) for f in C.rglob('*.md') for loc in re.findall(r'\]\(([^)]+)\)',f.read_text()) if not loc.startswith(('http','#')) and not (f.parent/loc.split('#')[0]).exists()]
assert sorted(bad)==[('MODELS/README.md','../../../04_Financial_Models/Controls_v00'+i+'/HANDOVER.md') for i in '345']
assert all((C/'MODELS'/'..'/loc).is_file() for f,loc in bad)
print('LIMIT  W11-05 Three specialist handover links broken, all targets present at root')
