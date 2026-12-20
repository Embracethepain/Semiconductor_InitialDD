"""Reproduce the v001 PMO review offline from the project tree. Read-only."""
from collections import Counter
import csv
from datetime import date
from hashlib import sha256
from itertools import product
from math import ceil, isclose
from pathlib import Path
from xml.etree import ElementTree as XML
from zipfile import ZipFile

W = Path(__file__).resolve().parent
Q, ROOT = W.parent, W.parents[1]
A, B = (ROOT / '02_Research' / k / 'v001' for k in ('A3', 'B3'))
RELEASE = Q / 'Release_A3_B3_v001'
REV = '97f45ff041b1715ccd9bef93994f75a8e5e2fa53'
YEARS = range(2027, 2032)
VOLUME = {'DN': 500000, 'REF': 1000000, 'UP': 2000000}
ENG = ['ENG_DN', 'ENG_REF', 'ENG_UP']


def read(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f))
    assert all(None not in x and None not in x.values() for x in rows), p
    return rows


def by(p, field):
    rows = read(p)
    d = {x[field]: x for x in rows}
    assert '' not in d and len(d) == len(rows), p
    return d


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def near(x, y, tol=1e-8):
    assert isclose(float(x), y, rel_tol=0, abs_tol=tol), (x, y)


def unknown(r, fields):
    for k in fields.split():
        assert r[k] == 'Unknown', (k, r[k])


def intake(p, expected, size):
    task = p.parent.name
    manifest = by(Q / f'INPUTS_{task}_v001.csv', 'path')
    supplied = by(p / 'INPUTS.csv', 'path')
    assert len(supplied) == expected and supplied.keys() == manifest.keys()
    for path, ref in manifest.items():
        assert ref['sha256'] == supplied[path]['sha256'] == digest(ROOT / path), path
    if p == A:
        m = by(A / 'MANIFEST.csv', 'path')
        assert len(m) == 59
        for path, r in m.items():
            f = A / path
            assert digest(f) == r['sha256'] and f.stat().st_size == int(r['size_bytes'])
            assert r['release_base'] == REV
        for r in read(A / 'repository/RECEIPTS.csv'):
            assert digest(A / r['matching_path_under_v001']) == r['sha256']
    else:
        lines = (B / 'SHA256SUMS.txt').read_text().splitlines()
        assert len(lines) == 28
        for line in lines:
            h, name = line.split('  ', 1)
            assert digest(B / name) == h
    with ZipFile(next((p / 'repository').glob('*.zip'))) as z:
        names = {x.split('/', 1)[1]: x for x in z.namelist()}
        assert len(names) == len(z.namelist()) == size
        for path, full in names.items():
            assert z.read(full) == (p / path).read_bytes(), path
        assert set(names) == {x.relative_to(p).as_posix() for x in p.rglob('*')
                              if x.is_file() and 'repository' not in x.parts and '__pycache__' not in x.parts}
    claims, sources = by(p / 'CLAIMS.csv', 'claim_id'), by(p / 'SOURCES.csv', 'source_id')
    assert all(set(r['source_ids'].split('|')) <= sources.keys() for r in claims.values())
    issued = RELEASE/task
    assumptions = set(by(p/'ASSUMPTIONS.csv','assumption_id')) | set(by(issued/'assumptions.csv','assumption_id'))
    refs = set(claims) | set(by(issued/'claims.csv','claim_id'))
    aliases = {} if p==B else {r['specialist_id']:r['source_id'] for r in read(A/'MODELS/source_aliases.csv')}
    for f in (p/'EXHIBITS').glob('*.csv'):
        for r in read(f):
            for field in ('source_ids','sources','A3_sources','A2_source_ids'):
                for k in filter(None,r.get(field,'').split('|')):
                    assert k in sources or aliases.get(k) in sources, (f,k)
            for cols,keys in [('claims claim_ids A2_claims',refs),('assumptions assumption_ids',assumptions)]:
                for col in cols.split():
                    assert set(filter(None,r.get(col,'').split('|'))) <= keys, (f,col)
    print(f'PASS {task} | {expected} released inputs and {size} archive members match. '
          f'{len(claims)} claims, {len(sources)} source entries, {len(read(p / "ASSUMPTIONS.csv"))} assumptions.')
    return claims, sources


def excel():
    with ZipFile(A / 'A3_model.xlsx') as z:
        sheets = XML.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
        assert len(sheets) == 14
        cells = {}
        for i, sheet in enumerate(sheets, 1):
            root = XML.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
            for c in root.findall('.//{*}c'):
                assert c.get('t') != 'e'
                f = c.find('{*}f')
                if f is not None:
                    v = c.findtext('{*}v')
                    assert v is not None and v != ''
                    cells[sheet.get('name'), c.get('r')] = (v, f.text)
        assert len(cells) == 691
        assert [cells['Checks', 'D'+str(i)][0] for i in range(6,13)] == (
            ['Pass']*4 + ['Evidence pending']*2 + ['Pass'])
        for i in range(13, 18):
            assert cells['Coverage', f'D{i}'][0] == 'Unknown'
            assert f'ROUNDDOWN(MIN(D{i},G{i})*E{i-7}/D{i-7},0)' in cells['Coverage', f'H{i}'][1]
    print('PASS A3-M01 | 14 sheets, 691 populated formula caches, five built-in passes, two evidence checks pending.')
    # Same approved bin, usable remainder, no losses, 100 orders, other limits slack.
    for stock in (396, 397, 398, 399, 400):
        add = 400 - stock
        standalone = min(400 - stock, add) // 4
        recovered = min(100, (stock + add)//4) - min(100, stock//4)
        assert recovered - standalone == int(stock in (397,398,399))
    print('LIMIT W3-01 | Coverage H13:H17 counts complete additions alone. 399 + 1 gives 0 standalone versus 1 restored.')
    eligible = set(range(60))
    on_time = set(range(40,100))
    assert len(eligible & on_time) == 20 < min(len(eligible), len(on_time)) == 60
    print('LIMIT W3-01 | 60 approved and 60 timely in 100 can overlap in 20. Require intersection before netting.')


def lasers():
    ex = A / 'EXHIBITS'
    data = lambda key: read(ex / (key+'.csv'))
    annual = by(RELEASE / 'A3/E3.6_annual.csv', 'input_id')
    assert len(annual) == 405 and annual == by(A / 'MODELS/annual.csv', 'input_id')
    paths = by(A / 'MODELS/citation_paths.csv', 'row_id')
    assert len(paths) == 49 and 'A2-SRC-016' in paths['A2-AR-09']['claim_only']
    assert all('A2-SRC-'+n in paths['A2-AR-20']['claim_only'] for n in ('015','034'))
    aliases = {r['specialist_id']:r['source_id'] for r in read(A / 'MODELS/source_aliases.csv')}
    sources = by(A / 'SOURCES.csv','source_id')
    for scope in ('Global','InnoLight'):
        cases = data('E3.8_'+scope)
        assert len(cases) == 1215
        assert {(r['A2_input'],r['market']) for r in cases} == set(product(annual,VOLUME))
        for r in cases:
            base = annual[r['A2_input']]
            assert (r['engineering'],r['year'],r['architecture']) == (
                base['engineering_case'],base['year'],base['architecture_id'])
            for k in r['sources'].split('|'):
                assert k in sources or aliases.get(k) in sources, k
            per = int(base['active_per_product'])
            vol = VOLUME[r['market']]
            assert int(r['per_product']) == per and int(r['scenario_products']) == vol
            assert int(r['conditional_active_need']) == per*vol
            if r['ELS_per_product'] != 'N/A':
                assert int(r['conditional_ELS']) == int(base['modeled_ELS_per_dedicated_product'])*vol
            unknown(r, 'actual_portfolio_volume actual_route_share actual_gross qualified_supply accessible actual_gap')
            ar = int(r['architecture'][-2:])
            if ar in (8,9,10,11):
                assert per == {8:[8]*3, 9:[8,4,2], 10:[8]*3, 11:[8,4,4]}[ar][ENG.index(r['engineering'])]
    match = {(r['A2_input'],r['market']):r for r in cases}
    for year,eng,mkt in product(YEARS,ENG,VOLUME):
        for eml,cw in ((8,9),(10,11)):
            a,b = [match[f"A2-AR-{n:02d}-{eng[4:]}-{year}",mkt] for n in (eml,cw)]
            for pct in (0,1,50,100):
                left = VOLUME[mkt]*pct//100
                right = VOLUME[mkt]-left
                assert left+right==VOLUME[mkt]
                for r,qty in ((a,left),(b,right)):
                    assert qty*int(r['per_product'])*VOLUME[mkt]==qty*int(r['conditional_active_need'])
    print('PASS PMO-015/016 | 405 annual rows × 3 loads in each scope. AR08/10 8, AR09 8/4/2, AR11 8/4/4. 49 paths.')
    cap = data('E3.7_capacity')
    supply = data('E3.8_supply')
    assert len(cap) == 41 and len({r['physical_pool'] for r in cap}) == 19
    assert len(supply) == len({(r['record'],r['year'],r['scenario']) for r in supply}) == 1025
    assert sum(r['projected_output'] != 'Unknown' for r in supply) == 50
    for r in supply:
        unknown(r, 'qualified uncommitted ZJI_access global_total global_deficit')
    heat = data('E3.9_heatmap')
    assert len(heat) == 22 and len(data('E3.9_slide')) == 8
    assert all(r['A3_residual']=='Unknown' for r in heat)
    print('PASS E3.7–9 | 41 records, 19 pool IDs, 1,025 supply rows, 50 numeric project cases. 22 unresolved controls, 8 shown.')
    plan = dict(zip(YEARS, (7200000,21600000,36000000,57600000,72000000)))
    assert plan[2027]+plan[2028] == .40*plan[2031]
    th = data('E3.10_thresholds')
    assert len(th) == len({(r['year'],r['engineering'],r['market'],r['event']) for r in th}) == 270
    for r in th:
        yr,event = int(r['year']),r['event']
        ceiling = {'On plan':plan[yr], 'One year ramp slip':plan.get(yr-1,0),
                   'One year approval slip':plan[yr] if yr>=2028 else 0,
                   'Two year approval slip':plan[yr] if yr>=2029 else 0,
                   'Half reserved by others':plan[yr]//2,
                   'Route blocked in 2028':0 if yr==2028 else plan[yr]}[event]
        need = VOLUME[r['market']]*[8,4,2][ENG.index(r['engineering'])]
        assert int(r['required_active']) == need and int(r['conditional_high_if_all_remaining_fit']) == ceiling
        assert int(r['min_other_good_units_if_ceiling_realizes']) == max(0,need-ceiling)
        assert int(r['additional_if_one_percent_net_scrap']) == ceil(need/.99)-need
        unknown(r, 'actual_eligible_supply actual_residual')
    for r in data('E3.10_crosscheck'):
        denom = {2028:87000000, 2029:90000000*.80}[int(r['year'])]
        near(r['conditional_chips_per_point'],denom*.01*[8,4,2][ENG.index(r['engineering'])])
    for r in data('E3.10_color'):
        assert min(int(r['bin_'+k]) for k in 'ABCD')//int(r['per_color']) == int(r['complete_sets']) == 9900
    assert ceil(4000000/.99)-3600000 == 440405
    print('PASS E3.10 | 270 thresholds. 55.56% of plan, 400,000 elsewhere at half retention, 440,405 with 1% loss.')
    bridge = by(ex / 'E3.10_A6.csv', 'id')
    stress = by(ex / 'E3.8_stresses.csv', 'id')
    assert len(bridge) == 630 and stress.keys() == bridge.keys()
    for k,r in stress.items():
        b = bridge[k]
        yr,ev,ar = int(r['year']),r['event'],int(r['architecture'][-2:])
        physical = match[r['A2_input'],r['market']]
        assert (r['products'],r['architecture'],r['pre_switch_need']) == (
            physical['scenario_products'],physical['architecture'],physical['conditional_active_need'])
        assert (b['calendar_year'],b['market'],b['architecture'],b['engineering'],b['event']) == (
            r['year'],r['market'],r['architecture'],r['engineering'],r['event'])
        assert set(annual[r['A2_input']]['assumption_ids'].split('|')) <= set(physical['assumptions'].split('|'))
        hit = VOLUME[r['market']]//100
        miss = hit if ev=='Persistent' or (ev=='Disruption' and yr==2028) or (
            ev=='Normalization' and yr==2027) else 0
        sites = miss*int(annual[r['A2_input']]['active_per_product'])
        if ev=='Substitution':
            intensity = {8:[8,4,2],10:[8,4,4]}[ar][ENG.index(r['engineering'])]
            assert int(r['alternative_CW_added']) == (hit*intensity if yr>=2028 else 0)
        assert int(r['net_uncovered_if_stress']) == int(b['short_active_if_stress']) == sites
        assert int(b['product_loss_high']) == miss
        near(b['foregone_CNYm_per_CNY1_if_all_permanent'],miss/1e6)
        near(b['premium_CNYm_per_CNY1_if_full_replacement'],sites/1e6)
        unknown(b, 'actual_CNYm incremental_FCFF_CNYm actual_alternative_supply')
        assert 'A3-ASM-006' in r['assumptions'] and 'A3-ASM-006' not in b['assumptions']
    print('PASS with W3-02 | 630 physical/cash joins. Preserve input and stress IDs. No standalone A6 import.')


def commercial():
    ex = B / 'EXHIBITS'
    screens = by(ex / 'E8.7_data.csv','screen_id')
    graph = by(ex / 'E8.8_data.csv','screen_id')
    rules = by(ex / 'E8.7_rules.csv','rule_id')
    index = read(ex / 'E8.7_segments.csv')
    assert len({(r['region'],r['segment_id']) for r in index}) == len(index) == 7*11
    assert len(rules) == 20 and len(read(ex/'E8.7_chains.csv')) == 16
    assert len(read(ex/'E8.7_economics.csv')) == 9 and len(read(ex/'E8.8_sensitivity.csv')) == 12
    assert len(screens)==21 and screens.keys()==graph.keys()
    points,excluded = {},set()
    for k,r in screens.items():
        g=graph[k]
        unknown(r, 'module_PO_issuer module_PO_country module_purchase_window accepted_units first_revenue_date CAC_CNY_m')
        assert r['legal_status'].startswith('U') and set(r['rule_ids'].split('|')) <= rules.keys()
        x,y = r['access_x'],r['demand_y']
        assert (g['access_x'],g['demand_y'],g['decision']) == (x,y,r['decision'])
        assert x!='A'
        show = x in ('A','C') and y in ('A','C')
        assert (g['plot']=='YES') == show
        if show:
            points[r['display']] = x+y
        if x=='X':
            assert r['decision']=='EXCLUDE THIS SUBSTITUTION'
            excluded.add(r['display'])
        else:
            assert r['decision']=='HOLD' and r['incremental_grade']==r['advantage_grade']=='U'
    assert points=={'E1':'CC','E2':'CA','N1':'CA'} and excluded=={'M3','N3'}
    assert {r['gate_id'] for r in read(RELEASE/'B3/E8.6_gates.csv') if r['stage']=='B4a'}=={'G01','G02','G03','G04'}
    assert all(r['gate_status']=='HOLD' for t in ('A3','B3') for r in read(RELEASE/t/'opportunity_holds.csv'))
    print('PASS E8.7–8 | 77 role cells, 21 screens, 16 edges, 20 rule tests. 3 plotted on HOLD, 16 other holds, 2 narrow exclusions.')
    print('LIMIT GB1 | Require a dated selectable lot and 0 remain. 21 unknown PO issuers, countries and windows.')
    checked = by(W/'ORIGINAL_CHECKS.csv','source_id')
    local_notices = 0
    for r in read(Q/'WAVE2_REVIEW/FEDERAL_REGISTER.csv'):
        assert checked['FR-'+r['fr_document']]['sha256'] == r['sha256']
        file = ROOT/r['workspace_path']
        if file.is_file():
            assert digest(file)==r['sha256']
            local_notices += 1
    if local_notices != 4:
        print(f'OFFLINE | {4-local_notices} local notice PDFs absent. Only recorded hashes compared for these notices.')
    assert len(read(Q/'WAVE2_REVIEW/FEDERAL_REGISTER.csv'))==4
    for amt,distrib,minimum in [(1401,288.5,1112.5),(4337.9,501,3836.9)]:
        near(amt-distrib,minimum)
    pos = by(B/'MODELS/static_cases.csv','test_id')
    assert len(pos)==6
    for k,r in pos.items():
        paths = int(r['hot_paths'])
        count = 2*paths*(2 if k.startswith('K2') else 1)
        assert int(r['endpoints'])==2 and int(r['module_positions'])==count
        assert int(r['km'])==100 and r['mode']=='M03'
        unknown(r,'new_units buyer_savings')
        if k.startswith('K4'):
            unknown(r,'module_only_ceiling_W')
        else:
            near(r['module_only_ceiling_W'],count*(18 if k.startswith('K2') else 29.5))
    print('PASS PMO-014/017–019 | 4 notice hashes agree. Conditional floors 1,112.5 / 3,836.9 CNY m. 6 static cases, no buyer saving.')
    days = lambda y: (date(y,12,31)-date(2026,12,19)).days
    df = lambda y,i: (1+i)**(-days(y)/365)
    be = lambda start,end,i: 1/sum(df(y,i) for y in range(start,end+1))
    tests=read(B/'MODELS/timing.csv')
    assert len(tests)==20 and {(int(r['rate_pct']),int(r['first_year'])) for r in tests}==set(product((8,10,12,15),YEARS))
    for r in tests:
        i,first = int(r['rate_pct'])/100,int(r['first_year'])
        annual = be(first,2031,i)
        near(r['annual_break_even_per_cost'],annual)
        near(r['uplift_vs_2027_pct'],(annual/be(2027,2031,i)-1)*100,.00051)
        for y in YEARS:
            assert int(r[f'days_{y}']) == days(y)
            near(r[f'DF_{y}'],df(y,i))
            near(r[f'FCFF_{y}_per_cost'],annual if y>=first else 0)
    print('PASS B3-M01 | 20 ACT/365 cases, 19 Dec 2026 base. 2027, 2028 annual CNY m per CNY 1m. Uplift, fixed vs rolling.')
    for i in (.08,.10,.12,.15):
        base,late,moved = be(2027,2031,i),be(2028,2031,i),be(2028,2032,i)
        print(f'  {i:3.0%} | {base:.6f}  {late:.6f}    {late/base-1:.3%}   {moved/base-1:.3%}')


def review_files(claims,sources):
    scope = by(W/'CLAIM_SCOPE.csv','claim_id')
    assert scope.keys()==claims.keys() and len(scope)==156
    for k,r in scope.items():
        assert r['release']=='WITHHELD' and r['submitted_inference']==claims[k]['inference_status']
        assert r['source_ids']==claims[k]['source_ids']
    checks = by(W/'ORIGINAL_CHECKS.csv','source_id')
    assert all(k in sources and len(r['sha256'])==64 and r['url'] for k,r in checks.items())
    assert len(by(W/'FINDINGS.csv','review_id'))==5
    gates = by(W/'GATE_RECOMMENDATIONS.csv','gate_id')
    assert gates.keys()=={'GA1','GB1'} and all(r['status']=='PROPOSED' and not r['approved_by'] for r in gates.values())
    print(f'PASS Review | {len(checks)} original records logged (manual checks). 156 historical dispositions and two original proposals. See the current gate log.')
    # The tracker and gate log are live. Verify the review snapshot until superseded by a formal decision.
    tracker = by(Q/'TASK_TRACKER.csv','assignment_id')
    log = by(Q/'GATE_LOG.csv','gate_id')
    if not any(log[g]['decision'] or tracker[k]['accepted_version'] for g,k in [('GA1','A3'),('GB1','B3')]):
        for k in ('A3','B3'):
            assert tracker[k]['status']=='SUBMITTED' and tracker[k]['submitted_version']=='v001'
        for g,k in [('GA1','A4'),('GB1','B4a')]:
            assert not log[g]['approved_by'] and tracker[k]['status']=='BLOCKED'
        assert Counter(r['status'] for r in tracker.values())=={'ACCEPTED_CONDITIONAL':5,'SUBMITTED':2,'BLOCKED':18}
        print('PASS Pending decision | 5 conditionally accepted, 2 submitted, 18 blocked. A4 and B4a closed.')
    else:
        print('Live governance supersedes the pending-decision snapshot. Consult the current tracker and gate log.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so checks are enabled')
    ac,asrc = intake(A,51,60)
    bc,bsrc = intake(B,46,29)
    excel()
    lasers()
    commercial()
    review_files({**ac,**bc},{**asrc,**bsrc})
