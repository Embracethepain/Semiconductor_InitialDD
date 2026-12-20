"""Recheck immutable v001 files and PMO calculations offline. No research code is run.
Use --export only to refresh the two derived review CSVs before sign-off.
"""
from pathlib import Path
from collections import Counter
import csv, hashlib, io, math, sys, zipfile
import xml.etree.ElementTree as ET

HERE = Path(__file__).resolve().parent
Q = HERE.parent
ROOT = Q.parent
A, B = (ROOT / '02_Research' / task / 'v001' for task in ('A2','B2'))

def read(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def index(p):
    data = read(p)
    out = {next(iter(r.values())): r for r in data}
    assert '' not in out and len(out) == len(data), p
    return out

def ids(s):
    return set(s.split('|')) if s else set()

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def derived(name, data):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=data[0], lineterminator='\n')
    writer.writeheader()
    writer.writerows(data)
    p = HERE / name
    if '--export' in sys.argv:
        p.write_bytes(buf.getvalue().encode())
    assert p.read_bytes() == buf.getvalue().encode(), name

def sheet_values(p, count):
    with zipfile.ZipFile(next((p / 'MODELS').glob('*.xlsx'))) as z:
        sheets = ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        out = {}
        formulas = 0
        for i,s in enumerate(sheets, 1):
            values = out[s.get('name')] = {}
            xml = ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
            for c in xml.findall('.//{*}c'):
                assert c.get('t') != 'e', c.get('r')
                v = c.findtext('{*}v')
                if c.find('{*}f') is not None:
                    assert v is not None, c.get('r')
                    formulas += 1
                values[c.get('r')] = v
        assert formulas == count
        return out

def intake(p, uploads, files, manifest, totals):
    task = p.parent.name
    package = p / 'repository'
    receipts = index(package / 'RECEIPTS.csv')
    assert len(receipts) == uploads
    for name,r in receipts.items():
        assert sha(package / name) == r['sha256']
        if not name.endswith('.zip'):
            assert sha(p / r['matching_path_under_v001']) == r['sha256']
    with zipfile.ZipFile(next(package.glob('*.zip'))) as z:
        members = [x for x in z.namelist() if not x.endswith('/')]
        assert len(members) == files
        for name in members:
            dest = (p / name.split('/',1)[1]).resolve()
            assert dest.is_relative_to(p) and dest.read_bytes() == z.read(name), name
    inputs = index(Q / f'INPUTS_{task}_v001.csv')
    assert len(inputs) == manifest
    for name,r in inputs.items():
        # The v001 launch referenced three registers subsequently updated by PMO.
        base = Q/'History/bad4f34' if name.startswith('03_Registers/') else ROOT
        assert sha(base / name) == r['sha256'], name
    if p == B:
        assert {k:r['sha256'] for k,r in inputs.items()} == {k:r['sha256'] for k,r in index(B/'INPUT_REVIEW.csv').items()}
        for line in (p/'SHA256SUMS.txt').read_text().splitlines():
            h, name = line.split(maxsplit=1)
            assert sha(p/name) == h
    s,c,a = (index(p / (k+'.csv')) for k in ('SOURCES','CLAIMS','ASSUMPTIONS'))
    assert [len(x) for x in (s,c,a)] == totals
    checks = dict(source_ids=s,claim_ids=c,assumption_ids=a,program_calendar_sources=s,program_calendar_claims=c)
    for path in [p/'CLAIMS.csv',p/'ASSUMPTIONS.csv',*p.glob('EXHIBITS/*.csv'),*p.glob('MODELS/*.csv')]:
        for row in read(path):
            for field, pool in checks.items():
                assert not ids(row.get(field)) - pool.keys(), (path,field)
            if path.parent.name == 'EXHIBITS':
                assert row['claim_ids'] and row['source_ids']
                if p == B:
                    assert ids(row['source_ids']) == set().union(*(ids(c[k]['source_ids']) for k in ids(row['claim_ids'])))
    print(task, 'PASS | uploads, members, launch files:',uploads,files,manifest,'| sources, claims, assumptions:',*totals)
    print(task, 'submitted inference labels:',dict(Counter(r['inference_status'] for r in c.values())))
    return c

def architecture():
    x = A/'EXHIBITS'
    routes = index(x/'E3.4_data.csv')
    controls = index(x/'E3.5_data.csv')
    context = index(Q/'Inputs_v001/A2_E3.1.csv')
    matrix = index(ROOT/'02_Research/A1/v001/repository/data/E3.3.csv')
    assert len(routes)==27 and len(controls)==22
    assert {r['A1_matrix_id'] for r in controls.values()} == matrix.keys()
    book = sheet_values(A,130)
    cases = {}
    for r in read(A/'MODELS/case_inputs.csv'):
        k = r['architecture_id'],r['scenario']
        assert k not in cases
        n,g,f = (int(r[t]) for t in ('lanes_or_carriers','distinct_colors','factor'))
        assert n>0 and g>0 and f>0 and not n%g
        assert r['operation'] in ('multiply','divide per color')
        active = n*f if r['operation']=='multiply' else g*((n//g+f-1)//f)
        out = r['outputs_per_ELS']
        pack = 'N/A' if out=='N/A' else str(math.ceil(active/int(out)))
        assert (str(active),pack) == (r['expected_active'],r['expected_ELS'])
        cases[k] = (active,pack)
    assert len(cases)==81
    for i,(k,r) in enumerate(routes.items(),5):
        assert ids(r['A1_context_record_ids']) <= context.keys() and ids(r['A1_matrix_ids']) <= matrix.keys()
        u = [cases[k,t][0] for t in ('DN','REF','UP')]
        assert u == [int(book['Routes'][col+str(i)]) for col in 'JKL']
        assert [min(u),u[1],max(u)] == [int(r['count_'+t]) for t in ('low','ref','high')]
    annual = index(x/'E3.6_annual.csv')
    assert len(annual) == 405
    assert {(r['architecture_id'],r['scenario'],int(r['year'])) for r in annual.values()} == {(k,t,y) for k,t in cases for y in range(2027,2032)}
    for r in annual.values():
        k = r['architecture_id']
        assert cases[k,r['scenario']] == (int(r['active_per_product']),r['modeled_ELS_per_dedicated_product'])
        assert r['active_unit']==routes[k]['active_unit']
        assert all(r[j]=='Unknown' for j in ('die_count','gross_requirement','actual_mix','approval'))
        for f in ('source_ids','claim_ids','assumption_ids'):
            assert ids(r[f]) == ids(routes[k][f]), (k,f)
    changes = index(x/'E3.6_migration.csv')
    assert len(changes)==21
    for r in changes.values():
        for side,field in [('old','removed'),('replacement','added')]:
            k = r[side+'_route']
            assert cases[k,r['case']][0] == int(r[field+'_count'])
            assert r[field+'_unit'] == routes[k]['active_unit']
        assert r['eligible_quantity']=='Unknown'
    assert len(index(A/'MODELS/coverage_fields.csv'))==82
    print('A2 PASS | A1 context and matrix IDs, 27 routes, 22 controls, 81 cases, 405 annual rows, 21 switches, 82 coverage fields')
    return routes, controls

def trace(claims,routes,controls):
    data=[]
    for exhibit,table in [('E3.4',routes),('E3.5',controls)]:
        for k,r in table.items():
            direct = ids(r['source_ids'])
            related = set().union(*(ids(claims[c]['source_ids']) for c in ids(r['claim_ids'])))
            assert direct & related
            data.append(dict(exhibit=exhibit,row_id=k,claim_ids=r['claim_ids'],row_sources=r['source_ids'],
                             claim_only='|'.join(sorted(related-direct)),row_only='|'.join(sorted(direct-related)),
                             annual_rows_with_same_links=15 if exhibit=='E3.4' else 0))
    derived('A2_SOURCE_LINKS.csv',data)
    print('A2 REVIEW | differing row and linked claim source sets:',dict(Counter(r['exhibit'] for r in data if r['claim_only'] or r['row_only'])))

def optics():
    book = sheet_values(A,130)
    splits = index(A/'EXHIBITS/E3.6_split.csv')
    power = index(A/'EXHIBITS/E3.6_power.csv')
    assert (len(splits),len(power))==(10,4)
    for i,r in enumerate(splits.values(),5):
        k,p,q = [float(r[key]) for key in ('lanes_per_emitter','assumed_hot_EOL_facet_mW','Q_dB')]
        oma = q - (1 if r['architecture_id']=='A2-AR-09' else .1)
        debit = 10*math.log10(p/k)-oma
        assert round(debit,3)==float(r['max_combined_debit_dB']) and math.isclose(oma,float(r['draft_OMAouter_min_dBm']))
        assert math.isclose(debit,float(book['CW budget'][f'I{i}']))
    for i,r in enumerate(power.values(),5):
        p,t,required,peak = [float(r[j]) for j in ('nominal_dBm','tolerance_dB','required_dBm','abs_max_dBm')]
        lo,hi = max(0,p+t-peak),p-t-required
        assert [lo,hi]==[float(r[j]) for j in ('min_attenuation_high_corner_dB','low_corner_loss_ceiling_dB')]
        assert [lo,hi]==[float(book['External'][col+str(i)]) for col in 'IJ']
        assert r['compliance']=='Unknown'
        print(r['test_id'],'static floor/ceiling dB',lo,hi,'| floor with full 1 dB peak',max(0,p+t+1-peak))
    print('A2 PASS | 10 split tests, 4 external tests, 130 formula caches present. Split deficit dB',round(10*math.log10(2*70/100),3))

def commercial(routes):
    x = B/'EXHIBITS'
    for k,n in [('E8.4_applications',14),('E8.4_modes',6),('E8.6_gates',9),('E8.6_record_requirements',12)]:
        assert len(index(x/(k+'.csv')))==n
    edges = read(x/'E8.6_edges.csv')
    assert Counter(r['line'] for r in edges)=={'Solid':5,'Dashed':8,'None':1}
    segments = index(x/'E8.5_segments.csv')
    assert Counter(r['rating'] for r in segments.values())=={'C':7,'U':1,'X':3}
    for r in segments.values():
        if r['rating']!='X':
            assert r['edge']==r['incremental']=='U' and r['actual_buyer']=='Unknown'
    book = sheet_values(B,135)
    assert book['Buyer cost']['C6']==book['Campus cost']['C17']=='Unknown'
    bench = index(x/'E8.6_benchmarks.csv')
    assert len(bench)==12
    data=[]
    for i,(k,r) in enumerate(bench.items(),6):
        lines = math.ceil(int(r['nominal_Gbps_each_way'])/int(r['line_Gbps']))
        plugs = lines * 2 * int(r['hot_paths'])
        assert [lines,plugs,int(r['route_km'])*10]==[int(r[j]) for j in ('circuits_per_path','modules','propagation_only_RTT_us')]
        assert [lines,plugs,int(r['route_km'])*10]==[int(book['Link cases'][col+str(i)]) for col in 'FIL']
        w = r['max_W_per_module']
        if w=='Unknown':
            assert book['Link cases'][f'K{i}']==r['module_ceiling_W']=='Unknown'
        else:
            assert float(w)*plugs == float(r['module_ceiling_W']) == float(book['Link cases'][f'K{i}'])
        route = {'K2':'19','K3':'20','K4':'20','K6':'22'}.get(k[:2])
        if route:
            ar = 'A2-AR-'+route
            a = routes[ar]
            assert a['active_unit']=='Tx/LO oscillators'
            data.append(dict(case_id=k,mode=r['test'],benchmark=r['part'],hot_paths=r['hot_paths'],plugs=plugs,
                        illustrative_route=ar,oscillators_min=plugs*int(a['count_low']),oscillators_max=plugs*int(a['count_high']),
                        qualification='Unknown',use='Sensitivity only. One variant per service. No BOM, demand or allocation.'))
    derived('SERVICE_BRIDGE.csv',data)
    assert sum(24*(365+(y==2028)) for y in range(2027,2032))==43824
    print('B2 PASS | 78 exhibit rows. 7 conditional, 1 unknown, 3 exclude. 12 benchmarks. 135 formula caches present. 8 illustrative joins.')


def review_scope():
    a,b = (index(p/'SOURCES.csv') for p in (A,B))
    all_sources = {**a,**b}
    pairs = {(k,h) for k,x in a.items() for h,y in b.items() if
             (x['url'].startswith('http') and x['url']==y['url']) or
             (x['local_path'] and x['local_path']==y['local_path'])}
    assert pairs == {(r['a2_source_id'],r['b2_source_id']) for r in read(HERE/'COMMON_ORIGINS.csv')}
    originals = index(HERE/'ORIGINAL_CHECKS.csv')
    assert len(originals) == 30
    for k,r in originals.items():
        assert r['source_url_or_path'] in (all_sources[k]['url'],all_sources[k]['local_path'])
        assert len(r['checked_sha256']) == 64
        if r['checked_project_copy']:
            assert sha(ROOT / r['checked_project_copy']) == r['checked_sha256']
    scope = index(HERE/'CLAIM_SCOPE.csv')
    claims = {**index(A/'CLAIMS.csv'),**index(B/'CLAIMS.csv')}
    assert claims.keys() == scope.keys()
    for k,r in scope.items():
        assert r['submitted_inference'] == claims[k]['inference_status']
        assert r['source_ids'] == claims[k]['source_ids']
        assert r['release'] == 'PENDING_FRANZ' and r['required_limit']
        if r['submitted_inference'] in ('CONTRADICTED','INSUFFICIENT'):
            assert r['proposed_use'] in ('REBUTTAL_ONLY','GAP_ONLY')
    assert len(index(HERE/'RECONCILIATION.csv'))==12
    assert len(index(HERE/'FEDERAL_REGISTER.csv'))==4
    assert Counter(r['severity'] for r in index(HERE/'FINDINGS.csv').values()) == {'MATERIAL':4,'MINOR':1}
    print('PMO PASS | 168 proposed claim scopes, 13 shared source paths, 30 original check records, 12 reconciliations, 5 findings')

def notices():
    for k,r in index(HERE/'FEDERAL_REGISTER.csv').items():
        inv = index(Q/'SOURCE_INVENTORY.csv')[k]
        assert inv['filename_or_url']==r['url'] and inv['publication_date']==r['publication_date']
        assert r['sha256'] in inv['notes'] and r['url'] in (B/'RETRIEVAL_EXCEPTIONS.md').read_text()
        p = ROOT/inv['local_path']
        if p.exists():
            assert sha(p)==r['sha256']
            print(k,'PASS | local original matches inventory')
        else:
            print(k,'LOCAL ORIGINAL ABSENT | metadata only')

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions required')
    claims = intake(A,11,30,28,[67,100,20])
    intake(B,12,28,30,[67,68,14])
    routes,controls = architecture()
    trace(claims,routes,controls)
    optics()
    commercial(routes)
    review_scope()
    notices()
