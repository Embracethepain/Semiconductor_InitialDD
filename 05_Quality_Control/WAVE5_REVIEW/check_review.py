"""Offline checks for the Wave 5 PMO review of frozen v001. Run with Python 3.10+ without -O."""
import csv
import hashlib
import runpy
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from math import ceil
from pathlib import Path
from xml.etree import ElementTree as XML
from zipfile import ZipFile

if not __debug__:
    raise SystemExit('Run without -O')
W = Path(__file__).resolve().parent
Q = W.parent
ROOT = Q.parent
R = ROOT / '02_Research'
A, B = (R / name / 'v001' for name in ['A5a', 'B4b'])
EA, EB = A / 'EXHIBITS', B / 'EXHIBITS'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        assert len(set(reader.fieldnames)) == len(reader.fieldnames)
        result = list(reader)
        assert all(None not in x and None not in x.values() for x in result), path
        return result


def index(path, key):
    tab = rows(path)
    out = {x[key]: x for x in tab}
    assert '' not in out and len(out) == len(tab), path
    return out


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tokens(value):
    return set(value.split('|')) - {'', 'None'}


def check_archive(folder, name, n, payload, manifest):
    expected = (folder / manifest).read_text().splitlines()
    assert len(expected) == payload
    for line in expected:
        sha, file = line.split(maxsplit=1)
        assert digest(folder / file) == sha
    receipt = rows(folder / 'repository/RECEIPTS.csv')
    assert len(receipt) == 5
    for rec in receipt:
        p = folder / rec['matching_path_under_v001']
        assert digest(p) == rec['sha256'] and p.stat().st_size == int(rec['bytes'])
    with ZipFile(next((folder / 'repository').glob('*.zip'))) as z:
        assert len(set(z.namelist())) == n == len(z.namelist()) and z.testzip() is None
        for member in z.namelist():
            assert member.startswith(name + '_v001/')
            path = member.split('/', 1)[1]
            if path == 'SUBMISSION.md':
                path = 'repository/' + path
            assert z.read(member) == (folder / path).read_bytes()
    with ZipFile(next(folder.rglob('*.xlsx'))) as z:
        assert z.testzip() is None
        sheets = [XML.fromstring(z.read(f)) for f in z.namelist()
                  if f.startswith('xl/worksheets/sheet') and f.endswith('.xml')]
        assert len(sheets) == 8
        cells = [c for s in sheets for c in s.findall('.//{*}c')]
        formulas = [c for c in cells if c.find('{*}f') is not None]
        assert all(c.get('t') != 'e' for c in cells)
        assert all(c.findtext('{*}v') for c in formulas)
        assert len(formulas) == (630 if folder == A else 29)
    print(f'{name} PASS {payload} payload hashes, 5 receipts, {n} ZIP entries, 8 sheets, {len(formulas)} cached formulas')


check_archive(A, 'A5a', 49, 48, 'MANIFEST.sha256')
check_archive(B, 'B4b', 37, 35, 'SHA256SUMS.txt')
scope = index(W / 'CLAIM_SCOPE.csv', 'claim_id')
aliases = index(W / 'SOURCE_CROSSWALK.csv', 'source_id')
audit = index(W / 'ORIGINAL_CHECKS.csv', 'source_id')
for folder, name, n, m, c in [(A, 'A5a', 104, 141, 199), (B, 'B4b', 85, 94, 79)]:
    manifest = index(Q / f'INPUTS_{name}_v001.csv', 'path')
    field = 'path' if folder == A else 'release_path'
    supplied = index(folder / 'INPUTS.csv', field)
    assert len(manifest) == n and len(supplied) == n + (11 if folder == A else 0)
    assert {k for k, v in supplied.items() if v.get('manifest') != 'Supplemental'} == set(manifest)
    for k, v in supplied.items():
        assert digest(ROOT / k) == v['sha256'] == manifest.get(k, v)['sha256'], k
    sources = index(folder / 'SOURCES.csv', 'source_id')
    claims = index(folder / 'CLAIMS.csv', 'claim_id')
    assert len(sources) == m and len(claims) == c
    assert len(index(folder / 'ASSUMPTIONS.csv', 'assumption_id')) == 10
    for k, v in claims.items():
        assert tokens(v['source_ids']) <= sources.keys()
        assert all(sources[s]['access_status'] not in ['INDEX_ONLY', 'DISCOVERY ONLY'] for s in tokens(v['source_ids']))
        assert scope[k]['submitted_inference'] == v['inference_status']
        assert scope[k]['status'] == 'NOT_RELEASED'
        assert tokens(scope[k]['unavailable_citations']) == {
            s for s in tokens(v['source_ids']) if s in audit and audit[s]['result'] == 'NO_TEXT'}
    for k, v in sources.items():
        assert aliases[k]['location'] == (v['url'] or v['local_path'])
        if k in audit:
            t = audit[k]
            assert t['url'] == v['url'] and t['scope']
            assert (t['result'] == 'NO_TEXT') == (not t['pmo_sha256'])
            if t['result'] == 'HASH_MATCH':
                assert t['pmo_sha256'] == (v.get('retrieved_sha256') or v['sha256_retrieved_or_note'])
    print(f'{name} PASS {n} released inputs, {len(supplied)-n} context files, {m} sources, {c} claims, 10 assumptions')
assert len(scope) == 278 and len(aliases) == 235
assert Counter(r['result'] for r in audit.values()) == {'HASH_MATCH': 40, 'PASSAGE_ONLY': 9, 'NO_TEXT': 10}
assert sum(t['proposed_treatment'] == 'ALIAS' for t in aliases.values()) == 51
assert Counter(t['method'] for t in audit.values()) == {
    'Prior local original':22, 'Public URL':27, 'HTTP 202':2, 'HTTP Error 403: Forbidden':8}
print('PASS 59 selected source checks logged. 40 matching hashes, 9 matching passages, 10 unavailable. 51 URL aliases.')

# Each surviving path must clear its own prior stages. Never splice group strengths.
paths = index(EA / 'E5.1_paths.csv', 'path_id')
pmo = index(W / 'A5B_SCREEN.csv', 'path_id')
assert paths.keys() == pmo.keys() and len(paths) == 38
profiles = index(EA / 'E5.1_profiles.csv', 'requirement_id')
upstream = index(R / 'A4/v001/EXHIBITS/A5a_criteria.csv', 'requirement_id')
assert profiles.keys() == upstream.keys() and len(profiles) == 8
for k, r in profiles.items():
    for field in ['parent_requirement', 'control_ids', 'route_ids']:
        assert r[field] == upstream[k][field]
heat = index(R / 'A3/v001/EXHIBITS/E3.9_heatmap.csv', 'control_id')
assert len(heat) == 22 and all(t['A3_residual'] == 'Unknown' for t in heat.values())
assert set(heat) - set.union(*(tokens(r['control_ids']) for r in profiles.values())) == {
    'A2-CP-05','A2-CP-08','A2-CP-13','A2-CP-21'}
assert set(index(EA / 'E5.1_register.csv', 'counterparty_id')) == {v['counterparty_id'] for v in paths.values()}
ratings = rows(EA / 'E5.2_gates.csv')
gates = {(r['path_id'], r['gate']):r for r in ratings}
assert len(gates) == len(ratings) == 190
stops = Counter()
for k, t in paths.items():
    seq = ''.join(gates[k, f'G{j}']['status'][0] for j in range(1,6))
    assert seq == t['rating_string'] == pmo[k]['submitted_G1_to_G5'] and seq[-1] == 'U'
    first = next(j for j, v in enumerate(seq) if v in 'FU')
    assert t['first_stop'] == f'G{first+1}'
    stops[seq[first]] += 1
    assert pmo[k]['A5b_nomination'] == pmo[k]['A6_import'] == 'NO'
    for j in range(5):
        assert (gates[k, f'G{j+1}']['entered_in_funnel']=='YES') == (j <= first)
assert stops == {'F':6, 'U':32}
members = rows(EA / 'E5.2_members.csv')
checked = 0
for cumulative in [True, False]:
    table = rows(EA / ('E5.2_funnel.csv' if cumulative else 'E5.2_full_review.csv'))
    assert len(table) == 15
    for line in table:
        basis, gate = line['basis'], line['gate']
        j = int(gate[-1])-1
        groups = defaultdict(list)
        for k,r in paths.items():
            if cumulative and any(v in 'FU' for v in r['rating_string'][:j]):
                continue
            unit = {'Parent':r['counterparty_id'], 'Parent-profile':r['counterparty_id']+' / '+r['requirement_id'], 'Path':k}[basis]
            groups[unit].append(k)
        assert len(groups) == int(line['reviewed']) == int(line['entry'])
        tally = Counter()
        for u, ids in groups.items():
            best = min((gates[k,gate]['status'] for k in ids), key=lambda x:'PCUF'.index(x[0]))
            tally[best[0]] += 1
            if cumulative:
                member, = [v for v in members if (v['basis'], v['gate'], v['unit_id']) == (basis,gate,u)]
                assert member['status'] == best and tokens(member['entering_paths']) == set(ids)
                assert tokens(member['continuing_paths']) == {k for k in ids if gates[k,gate]['status'][0] in 'PC'}
                checked += 1
        assert [tally[c] for c in 'PCFU'] == [int(line[f]) for f in ('passed','conditional','failed','unknown')]
        assert tally['P']+tally['C'] == int(line['pass_or_conditional'])
assert checked == len(members)
queue = {k for k,r in paths.items() if r['first_stop']=='G5'}
assert queue == set(index(EA / 'E5.3_matrix.csv','path_id'))
assert set(index(EA / 'E5.3_parked.csv','path_id')) == set(paths) - queue
assert len(queue) == 8 and all(t['formal_shortlist']=='NO' for t in rows(EA / 'E5.3_matrix.csv'))
strict = queue - {'A5a-PATH-05','A5a-PATH-16'}
assert strict == {k for k,t in pmo.items() if t['conservative_sensitivity']=='RECORD_CHECK'}
assert len({paths[k]['counterparty_id'] for k in strict}) == 4
assert not any(gates[k,'G2']['status']=='PASS' for k in paths)
print(f'A PASS 22 unknowns, 18 controls mapped to 8 profiles, 190 gates, 30 funnel rows, {checked} memberships. First stops F6/U32.')
print('A PASS 8 records across 5 groups, 6 across 4 under joint sensitivity, 0 advances under either test.')
gain = []
for r in rows(EA / 'E5.3_sets.csv'):
    stock = [9900,10100,10000,10000]
    cap = min(int(r['order_sets']),int(r['test_cap_sets']))
    after = [q+int(r['delta_'+c]) for c,q in zip('ABCD',stock)]
    assert after == [int(r['available_'+c]) for c in 'ABCD']
    n = min(cap,*after) - min(cap,*stock)
    assert n == int(r['incremental_sets'])
    gain.append(n)
assert gain == [0,0,25,100,100,50] and min(9900,10000)-min(9900,9900) == 0
assert 7200*10000*40//100 == 28800000
print('A PASS six set gains',gain,'and 0 with a binding 9900 test cap. Shijia reference 28.8m, strict > in filing.')

# Reconcile parallel screens to the two distinct B4a populations.
prior = R / 'B4a/v001/EXHIBITS'
projects = index(prior / 'E9.2_ratings.csv','project_id')
keys = index(prior / 'E9.2_keys.csv','opportunity_id')
pop = index(EB / 'E9.5_population.csv','opportunity_id')
flags = index(W / 'GB2_DISPOSITIONS.csv','opportunity_id')
assert len(projects) == 46 and len(keys) == 45 and keys.keys() == pop.keys() == flags.keys()
assert Counter(p for t in pop.values() for p in tokens(t['projects'])) == Counter(projects.keys())
assert tokens(pop['B4a-OPP-003']['projects']) == {'B4a-PROJ-003','B4a-PROJ-004'}
watch = index(EB / 'E9.5_data.csv','opportunity_id')
assert len(watch) == 8
assert Counter(v['B4b_scope'] for v in pop.values()) == {'Full':5, 'Reserve':3, 'Carry only':37}
for k,t in pop.items():
    assert t['projects'] == keys[k]['projects'] == flags[k]['project_ids']
    assert all(projects[p]['opportunity_id'] == k for p in tokens(t['projects']))
    assert t['B4a_vector'] == ''.join(keys[k][f'G0{i}'] for i in range(1,5))
    assert t['B4a_decision'] == keys[k]['decision']
    assert t['model_entry'] == flags[k]['proposed_flag'] == {'HOLD':'CONDITIONAL','EXCLUDE':'EXCLUDE'}[keys[k]['decision']]
    assert flags[k]['B6_import'] == t['B6_import'] == flags[k]['G09_release'] == 'NO'
    assert (t['B4b_scope'] != 'Carry only') == (k in watch)
assert Counter(t['model_entry'] for t in pop.values()) == {'CONDITIONAL':38,'EXCLUDE':7}
for t in rows(EB / 'E9.5_funnel.csv'):
    records = projects if t['population'] == 'Projects' else keys
    assert int(t['count']) == len(records)
    tally = Counter(x[t['test']] for x in records.values())
    if t['test']=='decision':
        assert tally == {'HOLD': len(records)-7, 'EXCLUDE':7} and int(t['passed'])==0
    else:
        assert [tally[k] for k in 'PCFU'] == [int(t[c]) for c in ('passed','conditional_or_held','failed_or_excluded','unknown')]
assert not any(t['B4a_vector']=='PPPP' for t in pop.values())
g = rows(EB / 'E9.5_gates.csv')
ratings = {(v['opportunity_id'],v['gate_id']):v['rating'] for v in g}
assert len(g) == len(ratings) == 64
for k,t in watch.items():
    vec = ''.join(ratings[k,f'G0{i}'] for i in range(1,9))
    assert vec == t['G01_to_G08'] == flags[k]['submitted_G01_to_G08']
    assert vec[:4] == ('CUUC' if k.endswith('007') else pop[k]['B4a_vector'])
    assert vec[5:]=='UUU' and 'P' not in vec[4:]
    assert 'P' not in vec[:3]
assert {k[-3:] for k,t in watch.items() if t['G01_to_G08'][3]=='P'} == {'019','008','015'}
assert Counter(t['status'] for t in index(EB/'E9.4_edges.csv','edge_id').values()) == {
    'CONFIRMED_DISCLOSURE':30, 'INFERRED':5, 'UNKNOWN':8}
orders = index(EB/'E9.6_data.csv','opportunity_id')
assert orders.keys() == watch.keys() == index(EB/'E9.6_validation.csv','opportunity_id').keys()
assert orders.keys() == index(EB/'E9.6_discovery.csv','opportunity_id').keys()
for k,t in orders.items():
    assert t['release']=='HOLD' and t['actual_component_PO']==t['net_accessible_modules']=='Unknown'
links = index(EB/'E9.6_links.csv','link_id')
assert len(links) == 9
assert Counter(t['opportunity_id'] for t in links.values()) == Counter(orders.keys()) + Counter(['B4a-OPP-001'])
for t in links.values():
    assert t['parent_test_id'] == orders[t['opportunity_id']]['requirement_test_id']
assert len(index(EB/'E9.6_exclusions.csv','exclusion_id')) == 14
assert not rows(EB/'E9.6_include.csv')
print('B PASS 46 projects, 45 keys, 38 conditional (5 full, 3 reserve, 30 carried), 7 excluded, 0 included.')
print('B PASS 64 ratings, 43 edges, 9 link checks, 14 child exclusions. G04 precedent only 019/008/015. All G06–08 unknown.')
pos = []
for r in rows(B/'MODELS/structural.csv'):
    n = int(r['clients_400GE'])
    assert int(r['payload_each_direction_Gbps']) == n*400
    slots = int(r['client_slots_per_line'])
    positions = 2*int(r['fully_equipped_paths'])*((n+slots-1)//slots)
    assert positions == int(r['positions_all_paths'])
    pos.append(positions)
assert pos == [4,8,2,4,2,4,2,4]
assert (date(2032,1,1)-date(2027,1,1)).days*24 == 43824
print('B PASS fixed positions',pos,'and five-year energy of 43.824 kWh per continuous W.')
need = runpy.run_path(str(B/'MODELS/recalculate.py'))['need']
assert need([(800,400,0,0),(400,800,0,0)],400,1)==2
assert need([(800,400,800,400)],400,1)==0
assert need([(800,400,None,0)],400,1) is None
loads = [115,116,117]
exact = [ceil(Decimal(x)/(400*Decimal('0.29'))) for x in loads]
actual = [need([(x,x,0,0)],400,0.29) for x in loads]
assert exact == [1,1,2] and actual == [1,2,2]
print('EXCEPTION W5-05 reproduced at 29% loading, 400 Gbit/s, loads',loads,'expected',exact,'v001',actual)
print('Static examples unaffected. No permission for live sizing or model import.')
changes = index(W/'RECONCILIATION.csv','review_id')
assert len(changes) == 22
assert {r['submission_change'] for r in changes.values()} == {'PMO'} | {
    r['change_id'] for f in (A,B) for r in rows(f/'CORRECTIONS.csv')}
assert len(index(W/'FINDINGS.csv','review_id')) == 5
print('PASS 18 submitted changes and 4 PMO adjustments. Five findings. Review only.')
