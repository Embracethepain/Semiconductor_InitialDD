"""Read-only PMO verification for the A3/B3 v001 publication. Run at release."""
import csv
import hashlib
import itertools
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

if not __debug__:
    raise RuntimeError('Assertions required')
Q = Path(__file__).resolve().parent
ROOT = Q.parent
R = ROOT / '03_Registers'
O = Q / 'Release_A3_B3_v001'
W = Q / 'WAVE2_REVIEW'
OK = 'ACCEPTED_CONDITIONAL'


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        data = list(csv.DictReader(f, strict=True))
    assert data and all(None not in r and None not in r.values() for r in data), path
    return data


def by(path,key=None):
    data = rows(path)
    result = {(r[key] if key else next(iter(r.values()))): r for r in data}
    assert '' not in result and len(result) == len(data), path
    return result


def ids(s):
    return set(s.split('|')) - {''}


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def release_checks():
    tracker = by(Q/'TASK_TRACKER.csv')
    assert Counter(t['status'] for t in tracker.values()) == {OK:5, 'READY':2, 'BLOCKED':18}
    assert {t for t,r in tracker.items() if r['status']=='READY'} == {'A3','B3'}
    for t in ('00','A1','B1','A2','B2'):
        r=tracker[t]
        assert r['status']==OK and r['accepted_version']==r['submitted_version']=='v001'
    gates = by(Q/'GATE_LOG.csv')
    assert 'G0-D03' in gates['G0']['decision']
    for k in ('GA1','GB1'):
        assert gates[k]['status']=='NOT_STARTED' and not gates[k]['approved_by']
    issues = by(R/'ISSUE_REGISTER.csv')
    assert [issues[f'PMO-0{i}']['status'] for i in range(15,20)]==['OPEN','CLOSED','CLOSED','OPEN','OPEN']
    assert all(r['gate_status']=='HOLD' and not r['actual_buyer_id'] for r in rows(R/'OPPORTUNITY_REGISTER.csv'))
    models=by(R/'MODEL_REGISTER.csv')
    assert models['B2-M01']['validation_status']=='WORKBOOK_HELD'
    assert all(not m['accepted_model_path'] for m in models.values())
    claims = by(R/'CLAIM_REGISTER.csv')
    scope = by(W/'CLAIM_SCOPE.csv')
    dispositions = by(Q/'CLAIM_DISPOSITIONS.csv','claim_id')
    for k,r in scope.items():
        assert claims[k]['inference_status']==r['submitted_inference']
        assert r['required_limit'] in claims[k]['limitations']
        assert claims[k]['review_status']==dispositions[k]['disposition']==OK
        assert r['proposed_use'] in dispositions[k]['permitted_scope']
        assert claims[k]['accepted_version']=='v001'
    sources = by(R/'SOURCE_REGISTER.csv')
    for k,r in sources.items():
        assert ids(r['origin_source_ids']) <= sources.keys()
        if r['local_path']:
            assert (ROOT/r['local_path']).is_file()
        if r['publication_date']>'2026-12-19':
            assert r['access_status']=='CONTROL_ONLY'
    originals=by(W/'ORIGINAL_CHECKS.csv')
    mapping=defaultdict(set)
    for r in rows(R/'SOURCE_ALIASES.csv'):
        mapping[r['specialist_id']].add(r['source_id'])
    for k,r in originals.items():
        assert len(mapping[k])==1
        ref=sources[next(iter(mapping[k]))]
        assert ref['access_status']=='PMO_SELECTED_PAGES'
        if r['checked_project_copy']:
            assert digest(ROOT/r['checked_project_copy']) == r['checked_sha256']
    for r in rows(W/'COMMON_ORIGINS.csv'):
        assert len(mapping[r['a2_source_id']])==1
        assert mapping[r['a2_source_id']]==mapping[r['b2_source_id']]
    assert mapping['B2-SRC-033']=={'FR-2026-22840','FR-2026-25537'}
    for r in rows(W/'FEDERAL_REGISTER.csv'):
        notice=sources['FR-'+r['fr_document']]
        assert notice['publication_date']==r['publication_date']
        assert notice['url']==r['url'] and notice['page_or_section']==r['locator']
    assert 'positions 6 upper' in claims['B1-CLM-008']['supporting_evidence']
    assert 'fixed service endpoints' in claims['B2-CLM-037']['claim']
    assert ids(claims['B2-CLM-063']['source_ids']) == mapping['B2-SRC-033']
    print('PASS  Five conditional acceptances, 168 preserved limits, common origins, four notices, no later gate or model release')


def engineering():
    d=O/'A3'
    a=ROOT/'02_Research/A2/v001'
    pairs=[(r['engineering_case'],r['market_scenario']) for r in rows(d/'scenario_map.csv')]
    markets=['DN','REF','UP']
    eng=['ENG_'+k for k in markets]
    assert len(pairs)==9 and set(pairs)==set(itertools.product(eng, markets))
    runs=Counter()
    for name,sub,key,n in [('case_inputs','MODELS','scenario',81),('E3.6_migration','EXHIBITS','case',21),('E3.6_annual','EXHIBITS','scenario',405)]:
        raw=rows(a/sub/(name+'.csv'))
        data=rows(d/(name+'.csv'))
        assert len(raw)==len(data)==n
        for orig,r in zip(raw,data):
            assert r['market_scenario']=='UNASSIGNED' and key not in r
            assert 'ENG_'+orig.pop(key)==r['engineering_case']
            assert all(r[k]==v for k,v in orig.items())
            if name!='E3.6_annual':
                continue
            for ec,mc in pairs:
                if ec != r['engineering_case']:
                    continue
                runs[(ec,mc)]+=1
                k=r['architecture_id']
                if k in ('A2-AR-09','A2-AR-11'):
                    case=[8,4,2] if k=='A2-AR-09' else [8,4,4]
                    assert int(r['active_per_product'])==case[eng.index(ec)]
    assert len(runs)==9 and set(runs.values())=={135}
    links=rows(d/'citation_paths.csv')
    assert len(links)==49
    cs=by(d/'claims.csv')
    for src,r in zip(rows(W/'A2_SOURCE_LINKS.csv'),links):
        assert all(r[k]==v for k,v in src.items())
        assert ids(r['canonical_claim_sources'])==set().union(*(ids(cs[k]['source_ids']) for k in ids(r['claim_ids'])))
    print('PASS  81 inputs, 405 annual rows, 21 substitutions, 49 citation paths and 1,215 independent scenario combinations')


def package(t):
    d=O/t
    side=t[0]
    allowed={'00',side+'1',side+'2'}
    manifest=by(Q/f'INPUTS_{t}_v001.csv')
    allowed_files=set()
    for name,row in manifest.items():
        f=(ROOT/name).resolve()
        assert f.is_relative_to(ROOT) and digest(f)==row['sha256']
        assert f.suffix not in ('.zip','.xlsx','.pptx','.html')
        assert 'Restricted' not in f.parts and 'History' not in f.parts
        if name.startswith('02_Research/'):
            assert name.split('/')[1] in allowed
        if name.startswith('05_Quality_Control/Release_A3_B3_v001/'):
            assert f.parent==d
        if f.suffix=='.csv':
            assert not re.search(r'\b(00-CLM-012|A1-CLM-099|A1-SRC-R6|B1-S58|A1-SRC-00|G-ORG-001)\b',f.read_text()),name
        allowed_files.add(f)
    assert set(d.iterdir())<=allowed_files
    for name,reg in [('decisions','DECISION_REGISTER'),('claims','CLAIM_REGISTER'),('facts','COMPANY_FACT_BOOK'),
                     ('opportunity_holds','OPPORTUNITY_REGISTER'),('sources','SOURCE_REGISTER'),('assumptions','ASSUMPTION_REGISTER')]:
        master=by(R/(reg+'.csv'))
        released=by(d/(name+'.csv'))
        assert all(r==master[k] for k,r in released.items()),name
        if name in ('claims','assumptions'):
            assert set(released)=={k for k,r in master.items() if r['assignment_id'] in allowed}
    claims,assumptions,sources=[by(d/(name+'.csv')) for name in ['claims','assumptions','sources']]
    aliases=rows(d/'source_aliases.csv')
    assert all(r['source_id'] in sources for r in aliases)
    src=set(sources)|{r['specialist_id'] for r in aliases}
    for path in allowed_files:
        if path.suffix!='.csv':
            continue
        for r in rows(path):
            for key,valid in [('claim_ids',claims.keys()),('program_calendar_claims',claims.keys()),('counterevidence_ids',claims.keys()),
                              ('assumption_ids',assumptions.keys()),('source_ids',src),('program_calendar_sources',src),
                              ('canonical_row_sources',sources.keys()),('canonical_claim_sources',sources.keys())]:
                assert ids(r.get(key,'')) <= valid,(path,key)
    if t=='B3':
        assert Counter(r['rating'] for r in rows(d/'E8.5_segments.csv'))=={'C':7,'U':1,'X':3}
        assert all(r['status']=='UNKNOWN' for r in rows(d/'eligibility.csv'))
        assert len(by(d/'E8.6_gates.csv'))==9 and len(by(d/'E8.6_record_requirements.csv'))==12
        for path in allowed_files:
            if path.name.startswith('E8.') and path.suffix=='.csv':
                assert 'B2-SRC-033' not in path.read_text()
    start=(Q/'START_A3_B3_v001.md').read_text()
    token=re.search(r'thread_check.py '+t+r' --version v001 --expect ([a-f0-9]{64})',start)[1]
    assert start.count(token)==2
    cmd=[sys.executable,str(Q/'thread_check.py'),t,'--version','v001','--expect']
    for expected in [token,'0'*64]:
        result=subprocess.run(cmd+[expected],cwd=ROOT,text=True,capture_output=True)
        if expected==token:
            assert result.returncode==0 and 'PASS.' in result.stdout, result.stdout
        else:
            assert result.returncode==2 and 'Snapshot differs' in result.stdout
    print('PASS ',t,len(allowed_files),'files,',len(claims),'claims,',len(assumptions),'assumptions. Valid fingerprint accepted, invalid rejected.')


if __name__=='__main__':
    release_checks()
    engineering()
    for task in ('A3','B3'):
        package(task)
