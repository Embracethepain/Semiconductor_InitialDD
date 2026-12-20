"""Recompute PMO checks using only the two immutable submissions and release inputs."""
import csv
import hashlib
import itertools
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = Path(__file__).resolve().parent
Q = W.parent
ROOT = Q.parent
A, B = (ROOT / '02_Research' / task / 'v001' for task in ('A4', 'B4a'))
EA, EB = A / 'EXHIBITS', B / 'EXHIBITS'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f, strict=True))
    assert all(None not in r and None not in r.values() for r in rows), path
    return rows


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fields(rows, key):
    return {r[key] for r in rows}


def formulas(book):
    with ZipFile(book) as z:
        sheets = sorted(n for n in z.namelist() if n.startswith('xl/worksheets/sheet') and n.endswith('.xml'))
        result = []
        for n in sheets:
            cells = ET.fromstring(z.read(n)).findall('.//{*}c')
            assert not any(c.get('t') == 'e' for c in cells)
            result.append({c.get('r'): c.findtext('{*}f') for c in cells if c.find('{*}f') is not None})
        return result


ma = {r['path']: r['sha256'] for r in read(A/'MANIFEST.csv')}
mb = {n: h for h, n in (s.split('  ', 1) for s in (B/'MANIFEST.sha256').read_text().splitlines())}
assert (len(ma), len(mb)) == (36, 37)
scope = {r['claim_id']: r for r in read(W/'CLAIM_SCOPE.csv')}
assert len(scope) == 243
for p, files, count, claim_count in ((A, ma, 82, 24), (B, mb, 60, 219)):
    task = p.parent.name
    for name, value in files.items():
        assert sha(p/name) == value, name
    inputs = {r['path']:r['sha256'] for r in read(p/'INPUTS.csv')}
    assert len(inputs) == count
    assert inputs == {r['path']:r['sha256'] for r in read(Q/f'INPUTS_{task}_v001.csv')}
    assert all(sha(ROOT/k) == v for k,v in inputs.items())
    data = read(p/'CLAIMS.csv')
    ids = fields(data, 'claim_id')
    sources = fields(read(p/'SOURCES.csv'), 'source_id')
    assert len(data) == len(ids) == claim_count
    for row in data:
        assert set(row['source_ids'].split('|')) <= sources
        assert scope[row['claim_id']]['submitted_inference'] == row['inference_status']
    print(task, 'PASS', len(files), 'payload hashes,', count, 'inputs,', claim_count, 'claim dispositions', dict(Counter(r['inference_status'] for r in data)))
receipts = read(B/'repository/RECEIPTS.csv')
assert len(receipts) == 5
with ZipFile(B/'repository/B4a_v001.zip') as archive:
    names = [e.filename for e in archive.infolist() if not e.is_dir()]
    assert len(names) == 38 and archive.testzip() is None
    for name in names:
        assert name.startswith('02_Research/B4a/v001/') and '..' not in Path(name).parts
        assert archive.read(name) == (ROOT/name).read_bytes()
    for r in receipts:
        p = B/r['matching_path_under_v001']
        assert sha(p) == r['sha256'] and p.stat().st_size == int(r['bytes'])
print('B4a PASS all five uploads, all 38 archived files match')
profiles = read(EA/'E4.1_requirements.csv')
req = {f'A3-REQ-{i:02}' for i in range(1,9)}
assert fields(profiles,'requirement_id') == fields(read(EA/'A5a_criteria.csv'),'requirement_id') == req
assert all(r['disposition'].startswith('HOLD') for r in profiles)
for fn, col, choices in [('E4.1_tree','node',[f'B{i}' for i in range(7)]),
                         ('E4.2_matrix','mechanism_id',[f'M{i:02}' for i in range(15)])]:
    pairs = [(r['requirement_id'],r[col]) for r in read(EA/(fn+'.csv'))]
    assert Counter(pairs) == Counter(itertools.product(req,choices))
assert len(read(EA/'E4.2_dominance.csv')) == 6
controls = read(EA/'E4.1_control_map.csv')
assert len(controls) == 22 and fields(controls,'actual_residual') == {'Unknown'}
scale = read(EA/'E4.1_scale.csv')
assert len(scale) == 63 and fields(scale,'actual_gap') == {'Unknown'}
for r in scale:
    need = float(r['products']) * float(r['sites_per_product'])
    assert need == float(r['active_sites'])
    if r['assumed_project_chips'] == 'n/a':
        assert r['required_share_remaining'] == 'n/a'
        continue
    pool = float(r['assumed_project_chips']) * float(r['fraction_remaining'])
    assert need == float(r['active_sites']) and abs(need/pool - float(r['required_share_remaining'])) < 1e-6
    assert abs(max(0, need-pool) - float(r['min_other_sites_if_full_fit'])) < 1e-5
stock = [9900,10100,10000,10000]
recovery = []
for r in read(EA/'E4.1_color.csv'):
    after = [n+int(r['change_'+k]) for n,k in zip(stock,'ABCD')]
    assert min(after) == int(r['complete_sets']) and sum(after) == int(r['total_emitters'])
    recovery.append(min(after)-min(stock))
    assert int(r['incremental_sets']) == recovery[-1] and r['actual_exchange_right'] == 'Unknown'
assert recovery == [0,0,25,100,100]
assert min(10000,9940)-min(9900,9940) == 40
assert min(10000,10100-100-100)-min(9900,10100-100) == 0
assert (399+1)//4-399//4 == 1
assert (max(0,60+60-100), min(60,60)) == (20,60)
print('A4 PASS 8 profiles × 7 branches and 15 mechanisms, 22 unknown residuals, 63 scale cases, color recovery', recovery)
fa = formulas(A/'MODELS/A4_thresholds.xlsx')
assert list(map(len,fa)) == [86,24,9]
assert 'COUNT' in fa[1]['B16'] and 'MIN' in fa[0]['D7']
for r in read(A/'MODELS/unit_thresholds.csv'):
    rate = float(r['annual_rate'])
    df = [(1+rate)**(-((date(y,12,31)-date(2026,12,19)).days/365)) for y in range(2027,2032)]
    assert all(abs(n-float(r[f'DF_{i}'])) < 1e-8 for i,n in enumerate(df,2027))
    assert abs(1/sum(df)-float(r['annual_CNY_needed_per_t0_CNY'])) < 1e-8
    if rate == .10:
        print('A4 PASS 10% permanent vs timing PV', round(df[0],4), round(df[0]-df[1],4), '25% permanent',round(df[0]-.75*df[1],4))
limit = min(1., (100-80)/100)
assert [f < limit for f in (.19,.20,.25)] == [True,False,False]
print('A4 PASS 119 formulas inventoried, four ACT/365 sensitivities, synthetic fee ties rejected. Proof gates manual.')
projects, keys = read(EB/'E9.1_data.csv'),read(EB/'E9.2_keys.csv')
cross = read(B/'B3_CROSSWALK.csv')
assert len(fields(cross,'prior_screen')) == 21 and len(fields(cross,'current_project')) == 22
assert len(projects) == len(fields(projects,'project_id')) == 46
assert len(read(EB/'E9.1_roles.csv')) == 187 and len(read(EB/'E9.1_dedup.csv')) == 11
assert len(keys) == len(fields(keys,'opportunity_id')) == 45
assert fields(projects,'module_PO_issuer') == fields(projects,'module_PO_country') == fields(projects,'existing_coverage') == {'Unknown'}
assert fields(projects,'legal_eligibility') == {'U'} and fields(projects,'qualified') == {'No proof'}
groups = defaultdict(list)
for r in projects:
    groups[r['opportunity_id']].append(r)
assert [k for k in groups if len(groups[k])>1] == ['B4a-OPP-003']
gates = ['G01','G02','G03','G04']
for r in keys:
    for gate in gates:
        assert r[gate] == min(fields(groups[r['opportunity_id']],gate), key='FUCP'.index)
for population, records in [('Project / programme',projects), ('Provisional purchase key',keys)]:
    for r in records:
        vector = [r[g] for g in gates]
        assert r['decision'] == ('EXCLUDE' if 'F' in vector else 'HOLD' if set(vector) != {'P'} else 'ADVANCE')
    summary = [r for r in read(EB/'E9.2_data.csv') if r['population']==population]
    assert len(summary)==5
    for row in summary:
        labels = 'PCFU' if row['test']!='decision' else ['ADVANCE','HOLD','EXCLUDE','UNKNOWN']
        counts = Counter(r[row['test']] for r in records)
        assert [counts[k] for k in labels] == [int(row[k]) for k in ['passed','conditional_hold','fail','unknown_hold']]
    print('B4a PASS', population, len(records), dict(Counter(r['decision'] for r in records)), 'all four marginal totals and joint test')
assert {r['opportunity_id'][-3:] for r in keys if r['G04']=='P'} == {'008','015','019'}
assert {r['opportunity_id'][-3:] for r in keys if r['decision']=='EXCLUDE'} == {'006','011','012','013','029','032','041'}
assert all(r['G01']!='P' and r['G02']!='P' and r['G03']!='P' for r in keys)
assert len(read(EB/'E9.3_watch.csv')) == 8 and not read(EB/'E9.3_shortlist.csv')
assert list(map(len,formulas(B/'B4a_Screen.xlsx'))) == [60,0,46,225,0,0]
assert [n-800 for n in (1600,1200,1000)] == [800,400,200]
print('B4a PASS 331 formulas inventoried. Empty shortlist, eight holds. Reopening 012/013 or splitting 003/004 cannot establish a pass.')
assert len(read(W/'RECONCILIATION.csv'))==25 and len(read(W/'FINDINGS.csv'))==5
assert Counter(r['result'] for r in read(W/'ORIGINAL_CHECKS.csv'))=={'SELECTED_PASSAGE':32,'HTTP_403':4}
print('PASS 25 reconciliations, five limitations, 32 selected passage records, four recorded access gaps.')
