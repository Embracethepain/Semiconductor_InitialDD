"""Read-only PMO verification at the 14ac5af intake. Python 3.9+. No specialist code or web access."""
import csv
import hashlib
import math
from collections import Counter, defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = Path(__file__).resolve().parent
Q = W.parent
ROOT = Q.parent
R = ROOT / '03_Registers'
D = ROOT / '02_Research'
H = Q / 'WAVE5_REVIEW'
A = D / 'A5b/v001'
B = D / 'B5/v001'
G = D / 'Interim_Gap_Closing/v001/InnoLight_workpapers'
if not __debug__:
    raise SystemExit('Run without -O to keep integrity checks enabled.')


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        data = list(csv.DictReader(stream, strict=True))
    assert all(None not in row and None not in row.values() for row in data), path
    return data


def idx(path, col=None):
    data = rows(path)
    out = {v[col] if col else next(iter(v.values())):v for v in data}
    assert '' not in out and len(out)==len(data), path
    return out


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def exhibit(folder, name):
    return folder / 'EXHIBITS' / ('E' + name + '.csv')


def intake(folder, n, payload, receipt_count, inputs, counts):
    name = folder.parent.name
    stored = [p for p in folder.rglob('*') if p.is_file()]
    assert len(stored)==n
    original = folder / (name+'_v001.zip')
    assert sha(original)==sha(folder/'repository'/original.name)
    receipts = rows(folder/'repository/RECEIPTS.csv')
    assert len(receipts)==receipt_count
    for v in receipts:
        f=folder/v['matching_path_under_v001']
        assert f.stat().st_size==int(v['bytes']) and sha(f)==v['sha256']
    with ZipFile(original) as z:
        files=[v for v in z.infolist() if not v.is_dir()]
        assert len(files)==payload and z.testzip() is None
        for v in files:
            parts=Path(v.filename).parts
            assert '..' not in parts and parts[0] in ('A5b','B5_v001')
            rel=Path(*parts[2 if name=='A5b' else 1:])
            assert (folder/rel).read_bytes()==z.read(v), rel
    if name=='A5b':
        hashes={v['file']:v['sha256'] for v in rows(folder/'MANIFEST.csv')}
    else:
        hashes={s[66:]:s[:64] for s in (folder/'SHA256SUMS.txt').read_text(encoding='utf-8-sig').splitlines()}
    assert len(hashes)==payload-1 and all(sha(folder/f)==h for f,h in hashes.items())
    paths=rows(folder/'INPUTS.csv')
    assert len(paths)==inputs
    for v in paths:
        path=v.get('input_path') or v['project_path']
        assert sha(ROOT/path)==v['sha256'], path
        assert 'interim_gap' not in path.lower() and 'RESEARCH_GAP_REGISTER' not in path
    tables={k:idx(folder/(k.upper()+'S.csv')) for k in ('claim','source','assumption')}
    assert tuple(map(len,tables.values()))==counts
    for v in tables['claim'].values():
        assert v['source_locator'] and not v['accepted_version']
        assert set(v['source_ids'].split('|'))<=tables['source'].keys()
    for f in (folder/'EXHIBITS').glob('*.csv'):
        for row in rows(f):
            for k,table in tables.items():
                assert set(row[k+'_ids'].split('|'))<=table.keys(),(f,k)
    for book in list(folder.rglob('*.xlsx'))+list(folder.rglob('*.pptx')):
        with ZipFile(book) as z:
            assert z.testzip() is None
            if book.suffix=='.pptx':
                t=' '.join(e.text or '' for e in ET.fromstring(z.read('ppt/slides/slide1.xml')).iterfind('.//{*}t'))
                assert '24 supplier groups' in t and 'Technical fit 24 11 9 1 3 20' in t
                continue
            sheets=ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
            formulas={}
            for i,sh in enumerate(sheets,1):
                doc=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
                formulas[sh.get('name')]={c.get('r'):(c.findtext('{*}f'),c.findtext('{*}v')) for c in doc.findall('.//{*}c') if c.find('{*}f') is not None}
                assert not doc.findall('.//{*}c[@t="e"]')
            assert sum(map(len,formulas.values()))==(176 if name=='A5b' else 198)
            if name=='A5b':
                for j in range(14,18):
                    fee=formulas['Fee test']
                    assert f'MIN(B{j}:C{j})' in fee['D'+str(j)][0]
                    assert f'D{j}>0' in fee['E'+str(j)][0] and fee['E'+str(j)][1]=='Hold'
            else:
                assert 'ISNUMBER' in formulas['Channel']['E10'][0]
    print(f'PASS {name} | {n} files, {receipt_count} receipts, {payload} archived files, {inputs} input hashes. Claims/sources/assumptions {counts}.')


def supply():
    assert Counter(z['A3_residual'] for z in rows(exhibit(D/'A3/v001','3.9_heatmap')))=={'Unknown':22}
    routes=idx(exhibit(A,'5.5_routes'))
    prev=idx(H/'A5B_SCREEN.csv')
    assert len(routes)==38 and routes.keys()==prev.keys()
    for k,v in routes.items():
        for new,old in [('group_id','parent_id'),('requirement','profile'),('A5a_G1_G5','submitted_G1_to_G5'),('PMO_stress','conservative_sensitivity')]:
            assert v[new]==prev[k][old],(k,new)
        assert v['nomination']==v['A6_import']=='NO'
    funnel=rows(exhibit(A,'5.5_funnel'))
    assert len(funnel)==45
    for j,case in enumerate(rows(exhibit(A,'5.5_sensitivity'))):
        live={k:v['A5a_G1_G5'] for k,v in routes.items()}
        if j: live['A5a-PATH-05']='U'+live['A5a-PATH-05'][1:]
        if j==1:
            for i in [16,17]:
                k=f'A5a-PATH-{i}'
                live[k]=live[k][0]+'U'+live[k][2:]
        for n in range(5):
            keep={k:v for k,v in live.items() if v[n] in 'PC'}
            for basis in ['Parent','Parent-profile','Path']:
                group=defaultdict(list)
                for k,v in live.items():
                    r=routes[k]
                    unit={'Parent':r['group_id'],'Parent-profile':(r['group_id'],r['requirement']),'Path':k}[basis]
                    group[unit].append(v[n])
                totals=Counter(min(letters,key='PCUF'.index) for letters in group.values())
                rec,=[x for x in funnel if x['case']==case['case'] and x['gate']==f'G{n+1}' and x['count_basis']==basis]
                assert len(group)==int(rec['reviewed'])
                assert [totals[t] for t in 'PCFU']==[int(rec[t]) for t in ['pass','conditional','fail','unknown']]
                assert int(rec['continuing'])==totals['P']+totals['C']
                assert set(rec['surviving_paths'].split('|'))==(set(keep) or {'None'})
            live=keep
            if n==3:assert set(live)==set(case['path_ids'].split('|')) and len(live)==[8,6,7][j]
        assert not live
    chain=idx(exhibit(A,'5.4_chain'))
    assert len(chain)==12 and len({c['group_id'] for c in chain.values()})==4
    for fname in ['5.5_rights','5.6_inputs','5.6_break_even']:
        table=idx(exhibit(A,fname))
        assert set(chain)==set(table)
        for k,v in table.items():
            assert all(v[f]==chain[k][f] for f in ['group_id','path','mechanism','requirement'])
    assert {v['path'] for v in chain.values()}=={k for k,v in routes.items() if v['A5b_disposition']=='Record check'}
    ann=rows(exhibit(A,'5.6_annual'))
    assert len(ann)==60 and {(v['structure_id'],int(v['CY'])) for v in ann}=={(k,y) for k in chain for y in range(2027,2032)}
    assert all(v['import']=='NO' and v['delta_FCFF_CNYm']=='Unknown' for v in ann)
    assert not rows(exhibit(A,'5.5_cards')) and not rows(exhibit(A,'5.6_eligible'))
    assert len(rows(exhibit(D/'A4/v001','4.1_requirements')))==8
    for v in rows(exhibit(A,'5.6_sets')):
        limit=int(v['test_ceiling'])
        sets=min(limit,int(v['orders']),*(int(v[k]) for k in 'ABCD'))
        assert sets==int(v['result']) and sets-min(limit,9900)==int(v['delta_vs_current'])
        assert sets-min(limit,10000)==int(v['delta_vs_swap'])
    assert min(9940,10000)-min(9940,9900)==40 and 400//4-399//4==1 and 399//4-396//4==0
    assert len(rows(G/'A3-11_transfer_join.csv'))==630 and all(v['economic_release']=='BLOCK' for v in rows(G/'A3-11_transfer_join.csv'))
    print('PASS A | Rebuilt all 45 funnel rows. 8 / 6 / 7 internal checks, 0 nominations. 12 structures, 60 annual holds. 15 mix tests and 630 blocked transfers.')


def sales():
    pop=idx(exhibit(B,'10.2_population'))
    prev=idx(H/'GB2_DISPOSITIONS.csv')
    assert len(pop)==45 and pop.keys()==prev.keys()
    for k,v in prev.items():assert all(pop[k][f]==v[f] for f in v),k
    assert len({k for x in pop.values() for k in x['project_ids'].split('|')})==46
    assert all(x['G09_release']==x['B6_import']=='NO' for x in pop.values())
    held=idx(G/'X-02_held_services.csv')
    assert len(held)==38 and set(held)=={k for k,v in pop.items() if v['proposed_flag']=='CONDITIONAL'}
    assert all(float(v['underwritten_increase'])==0 for v in held.values())
    accounts=idx(exhibit(B,'10.2_accounts'))
    bb=D/'B4b/v001'
    prior={(z['account_id'],z['gate_id']):z['rating'] for z in rows(exhibit(bb,'9.5_gates'))}
    gates={(z['account_id'],z['gate']):z['rating'] for z in rows(exhibit(B,'10.2_gates'))}
    assert gates==prior and len(gates)==64 and len(accounts)==8
    links=rows(exhibit(bb,'9.6_links'))
    assert len(links)==9
    for k,x in accounts.items():
        vector=''.join(gates[k,f'G0{i}'] for i in range(1,9))
        assert x['gate_vector']==vector==pop[x['opportunity_id']]['submitted_G01_to_G08']
        assert set(x['link_ids'].split('|'))=={v['link_id'] for v in links if v['account_id']==k}
        assert vector[-3:]=='UUU' and x['current']=='M0'
    assert {k[-3:] for k,g in accounts.items() if g['gate_vector'][3]=='P'}=={'019','008','015'}
    children=idx(exhibit(B,'10.2_child_exclusions'),'exclusion_id')
    old=idx(exhibit(bb,'9.6_exclusions'),'exclusion_id')
    assert len(children)==14 and children.keys()==old.keys()
    for k,x in children.items():assert all(x[t]==old[k][t] for t in ['scope','opportunity_id','reason','classification'])
    inputs=rows(exhibit(B,'10.3_inputs'))
    assert len(inputs)==32 and {(x['account_id'],x['model_id']) for x in inputs}=={(k,'M'+str(j)) for k in accounts for j in range(4)}
    for x in inputs:
        assert x['approval']=='NO G09 / NO B6' and x['opportunity_id']==accounts[x['account_id']]['opportunity_id']
        assert all(x[k]=='Unknown' for k in ['eligible_modules','share_fraction','incremental_NPV','actual_PO_issuer','actual_group_seller'])
    assert not rows(exhibit(B,'10.3_eligible'))
    assert all(x['willingness']=='Unknown' for x in rows(exhibit(B,'10.3_partners')))
    assert Counter(v['proposed_flag'] for v in pop.values())=={'CONDITIONAL':38,'EXCLUDE':7}
    print('PASS B | 46 projects, 45 unique tests, 64 inherited ratings, 9 links, 14 scoped exclusions. 32 options on 8 cases. No G09 or B6 import.')


def economics():
    def df(r,year):
        return (1+r)**(-(date(year,12,31)-date(2026,12,19)).days/365)
    for v in rows(exhibit(A,'5.6_timing')):
        y=int(v['CY'])
        rate=float(v['sensitivity'])
        assert math.isclose(df(rate,y),float(v['PV_per_CNY_preserved']))
        if y<2031:assert math.isclose(df(rate,y)-df(rate,y+1),float(v['PV_per_CNY_one_year_earlier']))
    sale=rows(exhibit(A,'5.6_backlog'))[0]
    assert math.isclose(852.7471/(72*.40),float(sale['average_book_value_CNY_per_chip_lt']))
    assert math.isclose(45.17+41.47,float(sale['C1_K_value_share_pct']))
    scenarios=defaultdict(list)
    for row in rows(exhibit(B,'10.3_annual')):
        y=int(row['date'][:4])
        r=float(row['rate'])
        start=int(row['first_FCFF_year'])
        cash=-1 if y==2026 else (1/sum(df(r,i) for i in range(start,2032)) if y>=start else 0)
        pv=cash if y==2026 else cash*df(r,y)
        assert math.isclose(pv,float(row['PV_CNY_m']))
        scenarios[r,start].append(pv)
    assert len(scenarios)==20 and all(len(v)==6 and abs(sum(v))<1e-10 for v in scenarios.values())
    for z in rows(exhibit(B,'10.3_terms')):
        assert math.isclose(float(z['delta_AR_CNY_m']),(float(z['distributor_days'])-float(z['direct_days']))/365)
    for z in rows(exhibit(B,'10.3_tradeoff')):
        assert math.isclose(float(z['needed_unit_contribution_fraction'])*int(z['total_volume_multiple']),1)
    assert Decimal('1401.0')-Decimal('288.5')==Decimal('1112.5')
    lift=[sum(df(r,y) for y in range(2027,2032))/sum(df(r,y) for y in range(2028,2032))-1 for r in (.08,.10,.12,.15)]
    print(f'PASS Cash | ACT/365 at 19 Dec 2026. Preserve {df(.10,2027):.4f} vs accelerate {df(.10,2027)-df(.10,2028):.4f}. 20 recovery cases, 120 rows balance. Delay effect {min(lift):.1%} to {max(lift):.1%}.')
    assert 'ceil(max(0,a-c,b-d)/(payload*load))' in (D/'B4b/v001/MODELS/recalculate.py').read_text()
    cases=[115,116,117]
    fp=[math.ceil(z/(400*.29)) for z in cases]
    exact=[math.ceil(z/(400*Decimal(".29"))) for z in cases]
    assert exact==[1,1,2] and fp==[1,2,2]
    print('HOLD W5-05 | At 29% of 400, decimal 115/116/117 -> 1/1/2. Floating ceiling -> 1/2/2. No live sizing.')


def records():
    claims=idx(W/'CLAIM_SCOPE.csv')
    sources=idx(W/'SOURCE_CROSSWALK.csv','source_id')
    assumptions=idx(W/'ASSUMPTION_SCOPE.csv')
    assert len(claims)==194 and len(sources)==159 and len(assumptions)==46
    assert sum(v['submitted_class']=='UNKNOWN' for v in assumptions.values())==31
    for folder in (A,B):
        for k,row in idx(folder/'CLAIMS.csv').items():
            assert claims[k]['submitted_inference']==row['inference_status']
            assert claims[k]['source_ids']==row['source_ids']
            assert claims[k]['proposition_read_with_disposition']==row['claim']
            assert claims[k]['release']=='NO'
        for k,row in idx(folder/'ASSUMPTIONS.csv').items():
            assert assumptions[k]['input_name']==row['input_name'] and assumptions[k]['release']=='NO'
        for k,row in idx(folder/'SOURCES.csv').items():
            assert sources[k]['url_or_project_path']==(row['url'] or row['local_path'])
    assert Counter(z['edition'] for z in sources.values())=={'CONTROL':51,'MATCH':75,'CHANGED':6,'NO_SUBMITTED_DIGEST':19,'NO_COMPARISON':8}
    assert len({z['url_or_project_path'] for z in sources.values() if z['edition']!='CONTROL'})==104
    assert sum(z['targeted_passage_checked']=='YES' for z in sources.values())==33
    assert sum(bool(z['unavailable_source_ids']) for z in claims.values())==12
    assert sum(z['pmo_access']=='HTTP_403' for z in sources.values())==8
    for z in sources.values():
        if z['edition']=='MATCH':
            assert len(z['pmo_sha256'])==64 and z['submitted_sha256']==z['pmo_sha256']
    prior={x['url']:x for x in rows(G/'external_retrieval.csv')}
    for k in ['A5b-SRC-US07','A5b-SRC-US08']:
        assert prior[sources[k]['url_or_project_path']]['sha256']==sources[k]['submitted_sha256']
    assert set(idx(W/'RECONCILIATION.csv'))==set(idx(A/'CORRECTIONS.csv'))|set(idx(B/'CORRECTIONS.csv'))
    gaps=idx(W/'INTERIM_RECONCILIATION.csv')
    original=idx(R/'RESEARCH_GAP_REGISTER.csv')
    assert len(gaps)==112 and set(gaps)==set(original)
    for k,v in gaps.items():
        assert v['status_after_review']==v['prior_status']==original[k]['status']
        assert v['evidence_page']==original[k]['report_page'] and v['release']=='NO'
    assert sum(v['priority']=='High' and v['prior_status']!='CLOSED' for v in gaps.values())==39
    assert {k for k,v in gaps.items() if v['prior_status']=='CLOSED'}=={'A2-10','A3-09','A4-04','B2-07'}
    options=idx(W/'STRUCTURES.csv')
    assert options.keys()==idx(exhibit(A,'5.4_chain')).keys() and all(v['A6_import']=='NO' for v in options.values())
    needs=idx(W/'GA2_REVISIT.csv')
    assert len(needs)==8 and all(v['A6_release']=='NO' for v in needs.values())
    assert {k for z in needs.values() for k in z['a5b_variants'].split('|') if k!='NONE'}==set(options)
    gb=idx(W/'GB2_REVISIT.csv')
    prior=idx(H/'GB2_DISPOSITIONS.csv')
    assert gb.keys()==prior.keys()
    for k,z in gb.items():
        assert z['proposed_flag']==prior[k]['proposed_flag'] and z['G09_release']==z['B6_import']=='NO'
    assert len(idx(W/'FINDINGS.csv'))==5
    decisions=rows(W/'PARTNER_DECISIONS.csv')
    assert len(decisions)==8 and all(v['approved_here']=='NO' for v in decisions)
    assert all(idx(Q/'GATE_LOG.csv')[k]['status']=='NOT_STARTED' for k in ['GA2','GB2'])
    assert all(idx(Q/'TASK_TRACKER.csv')[k]['status']=='BLOCKED' for k in ['A5b','B5','A6','B6'])
    print('PASS Scope | 194 claims, 159 sources, 46 assumptions, 15 corrections, 112 interim IDs. 8 access exceptions on 12 claims.')
    print('PASS Controls | 8 A4 requirements, 12 structures and 45 purchase flags. No new acceptance, gate or release.')
    print('LIMIT Snapshot and arithmetic checks only. Selected passages checked manually. No Excel engine run or live case validation.')


if __name__=='__main__':
    intake(A,51,47,7,44,(145,110,16))
    intake(B,52,45,50,68,(49,49,30))
    supply()
    sales()
    economics()
    records()
