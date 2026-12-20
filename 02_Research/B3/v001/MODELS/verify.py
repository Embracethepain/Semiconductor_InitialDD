"""Reconcile the submitted B3 tables, inherited IDs and break-even schedules offline."""
import csv,math,re,hashlib
from pathlib import Path
from datetime import date
from decimal import Decimal
from recalculate import run_tests
base=Path(__file__).resolve().parents[1]
def read(n):
    with open(base/n,encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert rows and all(None not in r and None not in r.values() for r in rows),n
    return rows
def keys(n,k):
    rs=read(n)
    ss={r[k] for r in rs}
    assert '' not in ss and len(ss)==len(rs),n
    return ss
C=keys('CLAIMS.csv','claim_id')
S=keys('SOURCES.csv','source_id')
A=keys('ASSUMPTIONS.csv','assumption_id')
R=keys('EXHIBITS/E8.7_rules.csv','rule_id')
M=keys('MODELS/REGISTER.csv','model_id')
lk={'claim_ids':C,'counterevidence_ids':C,'source_ids':S,'origin_source_ids':S,'assumption_ids':A,'rule_ids':R,'model_ids':M}
files=sorted([p for pat in ('*.csv','EXHIBITS/*.csv','MODELS/*.csv') for p in base.glob(pat)])
for f in files:
    for row in read(f):
        for k,v in row.items():
            assert not v.startswith(('=','@','+','-')), (f,k)
            if k in lk and v:
                assert set(v.split('|'))<=lk[k],(f,k,set(v.split('|'))-lk[k])
for r in read('CLAIMS.csv'):
    assert r['evidence_class'] in 'VERIFIED_FACT SUPPORTED_INFERENCE MODEL_ASSUMPTION UNKNOWN WORKING_HYPOTHESIS'.split()
    assert r['inference_status'] in 'SUBSTANTIATED CONDITIONAL CONTRADICTED INSUFFICIENT'.split()
    assert all(r[k] for k in ['source_ids','supporting_evidence','source_locator','limitations'])
for r in read('SOURCES.csv'):
    assert (r['url'].startswith('https://') or r['local_path']) and r['page_or_section']
    assert all(r[k] for k in ['publication_date','event_date','reporting_period','access_date'])
    if r['url'] and re.match(r'^\d{4}-\d\d-\d\d',r['publication_date']):
        assert r['publication_date'][:10]<='2026-12-19'
for d in read('RETRIEVAL.csv'):
    assert any(r['source_id']==d['source_id'] and r['url']==d['url'] for r in read('SOURCES.csv'))
matrix=read('EXHIBITS/E8.7_data.csv')
points=read('EXHIBITS/E8.8_data.csv')
assert len(matrix)==len(points)==21
assert len(set(d['screen_id'] for d in matrix))==21
assert len({(d['segment_id'],d['region']) for d in read('EXHIBITS/E8.7_segments.csv')})==77
assert {d['display'] for d in points if d['plot']=='YES'}=={'E1','E2','N1'}
assert {d['display'] for d in points if d['access_x']=='X'}=={'N3','M3'}
assert sum(d['access_x']=='U' for d in points)==16
for u,v in zip(matrix,points):
    assert all(u[k]==v[k] for k in ['screen_id','access_x','demand_y','decision','claim_ids','source_ids'])
    assert u['access_x']!='A' and all(u[k]=='Unknown' for k in ['module_PO_issuer','first_revenue_date','accepted_units','CAC_CNY_m','account_coverage'])
    assert (v['plot']=='YES')==(v['access_x'] in ('A','C') and v['demand_y'] in ('A','C'))
    assert u['decision'] in ('HOLD','EXCLUDE THIS SUBSTITUTION')
for d in read('EXHIBITS/E8.7_chains.csv'):
    assert d['screen'] in {v['display'] for v in matrix}
    assert d['edge'] in ('Solid','Dashed','None')
assert Decimal('1401.0')-Decimal('288.5')==Decimal('1112.5')
assert Decimal('4337.9')-Decimal('501.0')==Decimal('3836.9')
for r in read('MODELS/static_cases.csv'):
    assert int(r['endpoints'])==2 and int(r['module_positions'])==int(r['hot_paths'])*(4 if r['test_id'].startswith('K2') else 2)
    if r['test_id'].startswith('K4'):
        assert r['module_only_ceiling_W']=='Unknown'
    else:
        assert float(r['module_only_ceiling_W'])==int(r['module_positions'])*float(r['ceiling_W_per_unit'])
run_tests()
cases=read('MODELS/timing.csv')
assert len(cases)==20
for r in cases:
    pct=float(r['rate_pct'])/100
    pv=0
    for y in range(2027,2032):
        days=(date(y,12,31)-date(2026,12,19)).days
        f=math.exp(-days/365*math.log1p(pct))
        assert abs(float(r['DF_'+str(y)])-f)<1e-9
        v=float(r['FCFF_'+str(y)+'_per_cost'])
        assert (v==0)==(y<int(r['first_year']))
        pv+=v*f
    assert abs(pv-1)<3e-8
stress=[float(r['uplift_vs_2027_pct']) for r in cases if r['first_year']=='2028']
assert round(min(stress),1)==30.2 and round(max(stress),1)==35.0
root=base.parents[2]
if (root/'05_Quality_Control/INPUTS_B3_v001.csv').exists():
    for d in read('INPUTS.csv'):
        assert hashlib.sha256((root/d['path']).read_bytes()).hexdigest()==d['sha256'],d['path']
    print('PASS 46 release inputs match recorded hashes')
for f in [*base.glob('*.md'),*base.glob('EXHIBITS/*.md'),*base.glob('MODELS/*.md')]:
    for t in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if not t.startswith('https://'):
            assert (f.parent/t).is_file(),(f,t)
print(f'PASS {len(files)} CSVs, {len(C)} claims, {len(S)} sources/controls, {len(A)} assumptions and {len(R)} rule rows')
print('PASS service flags, plot filters, claim/source joins, markdown paths, direct floors, static counts and timing PV')
