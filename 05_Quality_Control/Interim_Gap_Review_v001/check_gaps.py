"""Read-only, offline checks for the v001 interim evidence and PMO snapshot.

Run at the intake revision. Later changes to the registers require reconciliation.
The checker does not run code, macros or links from the supplied package.
"""
from collections import Counter
import csv
import hashlib
from math import isclose
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = Path(__file__).resolve().parent
ROOT = W.parents[1]
R = ROOT / '03_Registers'
D = ROOT / '02_Research'
A = D / 'Interim_Gap_Closing/v001'
P = A / 'InnoLight_workpapers'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def index(file, col):
    values = rows(file)
    result = {v[col]: v for v in values}
    assert '' not in result and len(result) == len(values), file
    return result


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def receipt():
    files = rows(A / 'repository/RECEIPTS.csv')
    assert len(files) == 3
    for f in files:
        p = ROOT / f['project_path']
        assert digest(p) == f['sha256'] and p.stat().st_size == int(f['bytes']), p
    with ZipFile(A / 'repository/Interim_Research_Gap_Closing.zip') as archive:
        names = [e.filename for e in archive.infolist() if not e.is_dir()]
        assert len(names) == 66
        assert set(names) == {p.relative_to(A).as_posix() for p in P.rglob('*') if p.is_file()}
        for name in names:
            assert archive.read(name) == (A / name).read_bytes(), name
    manifest = (P / 'sha256.txt').read_text(encoding='utf-8-sig').splitlines()
    assert len(manifest) == 65
    for line in manifest:
        sha, name = line.split('  ', 1)
        assert sha == digest(P / name), name
    paths = {'A2_assumptions.csv': D / 'A2/v001/ASSUMPTIONS.csv',
             'A3_assumptions.csv': D / 'A3/v001/ASSUMPTIONS.csv',
             'SOURCE_ALIASES.csv': R / 'SOURCE_ALIASES.csv'}
    for path in (P / 'inputs').iterdir():
        name = path.name
        target = ('EXHIBITS/' if name.startswith('E3.') else 'MODELS/') + name.removeprefix('A3_')
        assert digest(path) == digest(paths.get(name, D / 'A3/v001' / target)), name
    assert len(list((P / 'inputs').iterdir())) == 10
    print('PASS  Two uploads and original register · 66 archive files · 65 manifest digests · 10 prior inputs')


def questions():
    baseline = rows(W / 'Baseline_112.csv')
    submission = index(P / 'gap_register.csv', 'id')
    register = index(R / 'RESEARCH_GAP_REGISTER.csv', 'gap_id')
    first = index(P / 'first_eight.csv', 'id')
    assert len(baseline) == len(register) == 112 and list(submission) == list(register)
    mapping = {'Closed': 'CLOSED', 'Partially closed': 'PARTIAL', 'Open': 'OPEN'}
    for i, (k, row) in enumerate(register.items()):
        title, gap, _, _, priority, question = baseline[i].values()
        v = submission[k]
        assert title == k + ' · ' + row['topic'] and gap == row['original_gap']
        assert gap.startswith(row['prior_type']) and row['prior_type'] == v['prior_issue']
        assert row['original_question'] == v['question'] == question, k
        assert row['priority'] == v['priority'] == priority and row['status'] == mapping[v['status']]
        assert row['original_sequence'] == str(i+1) and row['report_page'] == str(7+i//2)
        assert row['prior_review_page'] == str(2+i//4) == v['review_page']
        assert row['submitted_finding'] == v['finding'] and row['evidence_limit'] == v['confidence_and_limit']
        assert row['reported_confidence'] == v['confidence'] and row['calculation_or_test'] == v['calculation_or_test']
        assert row['grants_release'] == 'NO' and row['first_eight'] == str(k in first)
        assert row['source_keys'] == v['source_keys'].replace(' | ', '|')
        for path in row['workpaper_paths'].split('|'):
            assert (P / path).is_file(), (k, path)
    assert Counter(row['status'] for row in register.values()) == {'OPEN':10, 'PARTIAL':98, 'CLOSED':4}
    closed = {k for k, v in register.items() if v['status'] == 'CLOSED'}
    assert closed == set(index(W / 'CLOSURES.csv', 'gap_id')) == {'A3-09','A4-04','B2-07','A2-10'}
    actions = index(W / 'PRIORITY_ACTIONS.csv', 'gap_id')
    assert list(first) == list(actions)[:8] and len(first) == 8
    assert len(actions) == 39 and set(actions) == {k for k,v in register.items()
        if v['priority'] == 'High' and v['status'] != 'CLOSED'}
    assert {k for k,v in actions.items() if v['status'] == 'OPEN'} == {'A3-01','A1-01','A2-01','B2-03'}
    controls = index(W / 'CONTROL_CROSSWALK.csv', 'control_id')
    assert len(controls) == 24
    for control, v in controls.items():
        assert v['decision_status'] == 'UNCHANGED'
        assert set(v['related_gaps'].split('|')) == {k for k,x in register.items()
            if control in x['related_controls'].split('|')}
    print('PASS  All 112 questions, sequence, priorities, findings, limits and workpaper links reconciled')
    print('PASS  4 scoped closures · 98 partial · 10 open · 39 unresolved high priority · 24 unchanged controls')
    return register


def sources(register):
    source = index(P / 'sources.csv', 'id')
    catalog = index(W / 'SOURCE_MAP.csv', 'interim_key')
    links = rows(P / 'gap_to_sources.csv')
    pairs = {(l['gap'], l['key']) for l in links}
    assert len(pairs) == len(links) == 513 and len(catalog) == len(source) == 312
    assert pairs == {(k, key) for k,v in register.items() for key in v['source_keys'].split('|')}
    counts = Counter(k for g, k in pairs)
    assert set(catalog) - set(counts) == {'FDEC','J137','R42','S090'}
    for i, (key, v) in enumerate(catalog.items()):
        assert v['url'] == source[key]['url'] and int(v['directory_page']) == 63+i//8
        assert int(v['gap_links']) == counts[key]
    for link in links:
        gap = register[link['gap']]
        entry = catalog[link['key']]
        assert gap['report_page'] == link['report_page'] and gap['prior_review_page'] == link['review_page']
        assert entry['directory_page'] == link['directory_page'] and entry['url'] == link['url']
    access = rows(W / 'WAVE5_ACCESS.csv')
    assert len(access) == 10 and sum(bool(x['checked_alternative_keys']) for x in access) == 2
    print('PASS  513 gap–source pairs · 308 cited keys · 4 directory-only keys · 10 previous access exceptions mapped')


def engineering():
    exhibits = D / 'A2/v001/EXHIBITS'
    architectures = index(exhibits / 'E3.4_data.csv', 'architecture_id')
    trace = rows(P / 'Engineering/architecture_trace.csv')
    keys = {'A2-AR-09','A2-AR-11','A2-AR-20'}
    assert len(trace) == 78 and {(x['route'],x['field']) for x in trace} == {
        (k,field) for k in keys for field in architectures[k]}
    for x in trace:
        assert x['original_value'] == architectures[x['route']][x['field']] and x['export_footnote']
    annual = [x for x in rows(exhibits / 'E3.6_annual.csv') if x['architecture_id'] in keys]
    assert Counter(x['architecture_id'] for x in annual) == dict.fromkeys(keys,15)
    for x in annual:
        assert all(x[col] == architectures[x['architecture_id']][col]
                   for col in ['assumption_ids','claim_ids','source_ids'])
    old = index(D / 'B1/v001/repository/data/E8.1 OSNR.csv', 'Receiver ID')
    new = index(W / 'B1_E8.1_OSNR_corrected.csv', 'Receiver ID')
    assert set(old) == set(new) == set('ABCDEFG')
    delta = [(rx,tx,float(old[rx][tx]),float(new[rx][tx])) for rx in old
             for tx in ('Tx '+k+' dB' for k in old) if float(old[rx][tx]) != float(new[rx][tx])]
    assert delta == [('E','Tx C dB',24.3,24.0)]
    print('PASS  A2-10 · 78 fields and 45 annual rows traced. B1-04 · 1 of 49 anonymous cells corrected')


def buyer():
    book = P / 'Buyer_economics/original_B2_buyer_tests.xlsx'
    assert digest(book) == digest(D / 'B2/v001/MODELS/B2_buyer_tests.xlsx')
    formulas = {}
    with ZipFile(book) as z:
        sheets = ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        for n, sheet in enumerate(sheets, 1):
            xml = ET.fromstring(z.read(f'xl/worksheets/sheet{n}.xml'))
            formulas[sheet.get('name')] = {c.get('r'): c.findtext('{*}f') for c in xml.iterfind('.//{*}c')}
    cost = formulas['Buyer cost']
    assert 'LEN(E8)=3' in cost['C6'] and '/B12' in cost['C6']
    assert 'C8' not in cost['C32'] and 'C23-C31' in cost['C32']
    assert formulas['Link cases']['F12'] == 'ROUNDUP($B$20/E12,0)'
    reg = index(P / 'Buyer_economics/buyer_regression.csv', 'case')
    assert len(reg) == 13
    inc = 4*1000 + 1000 + 500 + 72*43824*1.2*0.1/1000
    alt = 2*1700 + 1400 + 300 + 59*43824*1.2*0.1/1000
    for case in ('control','invalid-currency'):
        assert isclose(float(reg[case]['unit ceiling C6']),1700+(inc-alt)/2)
    assert reg['zero-demand']['unit ceiling C6'] == reg['zero-line-rate']['candidate modules B12'] == '#DIV/0!'
    assert isclose(float(reg['failed-eligibility']['2027 saving C32']),13.6656)
    assert isclose(float(reg['double-path-only']['savings C7']),inc-alt+600)
    assert isclose(float(reg['double-path-matched']['savings C7']),2*(inc-alt))
    print('PASS  B2-07 · Original workbook matched. Checked formulas and sample arithmetic against supplied 13-case log')


def restrictions():
    controls = rows(P / 'control_tests.csv')
    assert Counter(x['gap'] for x in controls) == {'A3-09':11, 'A4-04':20, 'A3-11':2}
    assert all(x['observed'] == x['required'] and x['check'] == 'PASS' for x in controls)
    transfers = index(P / 'A3-11_transfer_join.csv','transfer_id')
    assert len(transfers) == 630 and sum(x['switch_cost_CNY']=='Unknown' for x in transfers.values()) == 72
    assert all(x['economic_release']=='BLOCK' and x['actual_eligibility']=='Unknown' for x in transfers.values())
    earlier = index(W.parent / 'WAVE5_REVIEW/GB2_DISPOSITIONS.csv','opportunity_id')
    buyers = index(P / 'Procurement/buyer_audit.csv','Opportunity')
    holds = index(P / 'X-02_held_services.csv','key')
    assert len(buyers) == 45 and set(buyers) == set(earlier)
    assert all(x['G01–04 baseline']==earlier[k]['inherited_G01_to_G04'] for k,x in buyers.items())
    assert len(holds) == 38 and set(holds) == {k for k,x in earlier.items() if x['proposed_flag']=='CONDITIONAL'}
    assert all(x['prior_gates']==buyers[k]['G01–04 baseline'] and float(x['underwritten_increase'])==0
               for k,x in holds.items())
    check = index(P / 'X-06_claim_check.csv','claim_id')
    claims = index(R / 'CLAIM_REGISTER.csv','claim_id')
    assert len(check) == 596 and all(r['claim']==claims[k]['claim'] for k,r in check.items())
    assert sum(bool(x['repeated_family']) for x in check.values()) == 27
    print('PASS  33 synthetic checks · 630 blocked transfers including 72 substitutions of unknown cost')
    print('PASS  45 purchase tests · 38 held cases with no incremental credit · 596 claim texts matched')
    print('LIMIT  Snapshot checks only. No live workbook certification, external revalidation or decision release.')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so all assertions are enabled.')
    receipt()
    sources(questions())
    engineering()
    buyer()
    restrictions()
