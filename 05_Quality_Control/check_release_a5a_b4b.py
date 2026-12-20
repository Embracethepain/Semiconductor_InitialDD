"""Verify the A5a/B4b launch snapshot on a clean checkout before either assignment starts."""
import csv
from collections import Counter
from pathlib import Path
import re
import subprocess
import sys

Q = Path(__file__).resolve().parent
ROOT = Q.parent
R = ROOT / '03_Registers'
OUT = Q / 'Release_A5a_B4b_v001'
OK = 'ACCEPTED_CONDITIONAL'


def rows(p):
    with p.open(encoding='utf-8-sig', newline='') as f:
        data = list(csv.DictReader(f, strict=True))
    assert data and all(None not in x and None not in x.values() for x in data), p
    return data


def index(p):
    records = rows(p)
    d = {next(iter(r.values())): r for r in records}
    assert '' not in d and len(d)==len(records), p
    return d


def ids(s):
    return set(s.split('|')) - {''}


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    t = index(Q/'TASK_TRACKER.csv')
    g = index(Q/'GATE_LOG.csv')
    issues = index(R/'ISSUE_REGISTER.csv')
    assert Counter(r['status'] for r in t.values())=={OK:9,'READY':2,'BLOCKED':14}
    assert {k for k in g if g[k]['decision']}=={'G0','GA1','GB1'}
    assert g['GA1']['status']=='RELEASED' and 'SKIPPED' in g['GA1']['decision']
    assert g['GB1']['status']==OK
    assert issues['PMO-015']['status']=='CLOSED'
    for gate in g.values():
        assert all(issues[k]['status']=='OPEN' for k in ids(gate['open_issue_ids']))
    assert all(issues[f'PMO-0{n}']['status']=='OPEN' for n in range(18,30))
    assert all(r['gate_status']=='HOLD' and not r['actual_buyer_id'] for r in rows(R/'OPPORTUNITY_REGISTER.csv'))
    assert all(not r['accepted_model_path'] for r in rows(R/'MODEL_REGISTER.csv'))
    ledger = index(R/'CLAIM_REGISTER.csv')
    scope = index(Q/'WAVE4_REVIEW/CLAIM_SCOPE.csv')
    dispositions = {r['claim_id']:r for r in rows(Q/'CLAIM_DISPOSITIONS.csv')}
    assert len(scope)==243 and len(ledger)==596 and len(dispositions)==792
    for k,r in scope.items():
        assert ledger[k]['inference_status']==r['submitted_inference']
        assert r['required_limit'] in ledger[k]['limitations']
        assert dispositions[k]['disposition']==OK
    print('PASS 9 accepted conditionally, 2 ready, 14 blocked. GA1 skipped for A4 only. GB1 screen only.')
    start = (Q/'START_A5a_B4b_v001.md').read_text()
    tokens = dict(re.findall(r'thread_check.py (A5a|B4b) --version v001 --expect ([a-f0-9]{64})',start))
    assert len(tokens)==2 and len(set(tokens.values()))==2
    assert g['GA1']['release_assignment_ids']=='A4' and g['GB1']['release_assignment_ids']=='B4a'
    assert g['GA2']['status']==g['GB2']['status']=='NOT_STARTED'
    for task,prior,keys in [('A5a','A4','A1-D04 A2-D03 A3-D03 A4-D02'),
                            ('B4b','B4a','B1-D04 B2-D03 B3-D02 B4a-D02')]:
        f=OUT/task
        deps=t[task]['hard_prerequisite_ids'].split('|')
        assert not t[task]['gate_ids'] and t[task]['status']=='READY'
        assert len(deps)==4 and t[prior]['submitted_version']=='v001'
        assert {r['assignment_id'] for r in rows(f/'decisions.csv')}==set(deps)
        questions=index(f/'questions.csv')
        assert len(questions)==8 and all(r['status']=='HOLD' for r in questions.values())
        assert all(r['recipient']==task for r in rows(f/'controls.csv') + rows(f/'treatments.csv'))
        assert {r['issue_id'] for r in rows(f/'controls.csv')} <= ids(g['GA2' if task=='A5a' else 'GB2']['open_issue_ids'])
        assert t[task]['input_versions']=='|'.join(d+' v001' for d in deps)
        assert all(t[d]['accepted_version']=='v001' and t[d]['status']==OK for d in deps)
        assert set(index(f/'decisions.csv'))==set(keys.split())
        for d in rows(f/'decisions.csv'):
            assert d['approval_date']=='2026-12-20' and d['approved_by']=='Franz'
            assert d['decision_status']==OK and task in d['preferred_or_conditional_action']
        tables={}
        for name,register in [('claims','CLAIM'),('sources','SOURCE'),('assumptions','ASSUMPTION'),
                              ('facts','COMPANY_FACT_BOOK'),('opportunity_holds','OPPORTUNITY'),('decisions','DECISION')]:
            master=index(R/(register+('_REGISTER' if name!='facts' else '')+'.csv'))
            sub=index(f/(name+'.csv'))
            assert all(master[k]==r for k,r in sub.items()),name
            tables[name]=sub
        assert set(tables['claims']) & scope.keys() == {k for k in scope if k.startswith(prior+'-')}
        for row in [r for sub in tables.values() for r in sub.values()]+rows(f/'source_aliases.csv'):
            for key,table in [('claim_ids','claims'),('counterevidence_ids','claims'),('source_id','sources'),
                              ('source_ids','sources'),('origin_source_ids','sources'),('assumption_ids','assumptions')]:
                assert ids(row.get(key,''))<=tables[table].keys(), (task,key,row.get(key))
        manifest=index(Q/f'INPUTS_{task}_v001.csv')
        for path in manifest:
            assert not path.endswith(('.xlsx','.zip','E3.10_A6.csv')) and '/Restricted/' not in path
            if path.startswith('02_Research/'):
                assert path.split('/')[1] in deps
            if path.startswith('05_Quality_Control/Release_A5a_B4b_v001/'):
                assert path.split('/')[2]==task
        assert all(str(p.relative_to(ROOT)) in manifest for p in f.glob('*.csv'))
        for test in ('A5a','B4b'):
            args=[sys.executable,str(Q/'thread_check.py'),task,'--expect',tokens[test]]
            result=subprocess.run(args,cwd=ROOT,capture_output=True,text=True)
            if task==test:
                assert result.returncode==0 and 'PASS.' in result.stdout, result.stdout
            else:
                assert result.returncode==2 and 'Snapshot differs' in result.stdout, result.stdout
        print(f"PASS {task} | {len(manifest)} inputs, {len(tables['claims'])} bounded claims. Cross-thread fingerprint rejected.")


if __name__=='__main__':
    main()
