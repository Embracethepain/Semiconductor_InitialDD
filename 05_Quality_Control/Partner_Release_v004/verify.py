"""Validate the GC1 release and published controls, optionally including fresh synthetic engine runs."""
from pathlib import Path
from collections import Counter
import csv, hashlib, subprocess, sys, os, runpy, re
assert __debug__
z=Path(__file__).resolve().parent
q=z.parent
root=q.parent
assert Path.cwd().resolve()==root
d=root/'03_Registers'
m=root/'04_Financial_Models/Controls_v004'
r=root/'02_Research'
w=q/'WAVE9_REVIEW'
legacy=runpy.run_path(str(q/'Partner_Release_v003/verify.py'))
sheets=legacy['sheets']
compare=legacy['compare']
read=legacy['read']
db=legacy['db']
digest=legacy['digest']
status='ACCEPTED_CONDITIONAL'
def keys(s):return set(s.split('|'))-{''}
def control():
    versions=db(q/'TASK_TRACKER.csv','assignment_id')
    g=db(q/'GATE_LOG.csv','gate_id')
    assert Counter(row['status'] for row in versions.values())=={status:19,'READY':1,'BLOCKED':5}
    assert versions['C2']['status']=='READY'
    assert versions['C2']['gate_ids']=='GC1'
    assert keys(versions['C2']['hard_prerequisite_ids'])=={'A7','B7','C1'}
    for k in ['C1','C5','A7','B7']:
        x=versions[k]
        assert x['status']==status and x['submitted_version']==x['accepted_version']=='v001'
    assert {k for k,x in g.items() if x['status']=='NOT_STARTED'}=={'GC2','GD1','GD2'}
    assert g['GC1']['approved_by']=='Franz' and g['GC1']['approval_date']=='2026-12-21'
    assert g['GC1']['status']==status and g['GC1']['decision'].startswith('GC1-D01 EXISTING FUNCTIONS')
    assert g['GC1']['release_assignment_ids']=='C2' and g['GC1']['accepted_input_versions']==versions['C2']['input_versions']
    assert all(g[k]['status']==status for k in ('GA2','GA3','GB2','GB3'))
    for i in read(w/'FILE_INVENTORY.csv'):
        p=r/i['assignment']/'v001'/i['relative_path']
        assert digest(p)==i['sha256'] and p.stat().st_size==int(i['bytes'])
    assert len(read(w/'FILE_INVENTORY.csv'))==78
    assert {x['correction_id']for x in read(z/'CORRECTIONS.csv')}=={x['correction_id']for x in read(w/'CORRECTION_SCOPE.csv')}
    assert len(read(z/'CORRECTIONS.csv'))==16
    assert len(db(q/'CHANGE_LOG.csv','change_id'))==50
    assert all('C5,' not in x['blockers'] and 'C1,' not in x['blockers'] for x in versions.values())
    print('PASS 78 original files. 19 conditional assignments, C2 READY, five blocked. GC1 existing functions. All 16 corrections mapped.')
def evidence():
    ref=db(d/'SOURCE_REGISTER.csv','source_id')
    claims=db(d/'CLAIM_REGISTER.csv','claim_id')
    assumptions=db(d/'ASSUMPTION_REGISTER.csv','assumption_id')
    decisions=db(d/'DECISION_REGISTER.csv','decision_id')
    issues=db(d/'ISSUE_REGISTER.csv','issue_id')
    model=db(d/'MODEL_REGISTER.csv','model_id')['C1-M01']
    assert model['version']=='v002' and model['validation_status']=='DIAGNOSTIC_ONLY'
    assert root/model['accepted_model_path']==m/'C1_Thresholds_v002.xlsx'
    alias={(x['assignment_id'],x['specialist_id']):x['source_id'] for x in read(d/'SOURCE_ALIASES.csv') if x['assignment_id'] in ['C1','C5']}
    assert len(alias)==113 and set(alias.values())<=ref.keys()
    assert len(claims)==667 and len(assumptions)==123
    assert len(read(q/'CLAIM_DISPOSITIONS.csv'))==869
    scope=db(z/'RELIANCE.csv','claim_id')
    assert len(scope)==77 and len(scope.keys()&claims.keys())==71
    for k in ['C1','C5']:
        sub=r/k/'v001'
        for orig in read(sub/'SOURCES.csv'):
            if orig['source_id']!='INV-014':assert (k,orig['source_id']) in alias
        for orig in read(sub/'CLAIMS.csv'):
            i=orig['claim_id']
            if scope[i]['disposition']!=status:
                assert i not in claims
                continue
            row=claims[i]
            assert row['review_status']==status and row['inference_status']==orig['inference_status']
            assert row['claim']==orig['claim'] and row['accepted_version']=='v001'
            assert keys(row['source_ids'])=={alias[k,v] for v in keys(orig['source_ids'])}
            assert keys(row['counterevidence_ids'])<=claims.keys()
        for orig in read(sub/'ASSUMPTIONS.csv'):
            x=assumptions[orig['assumption_id']]
            assert x['review_status']==status and x['value']==orig['value']
            assert keys(x['source_ids'])<=ref.keys() and keys(x['claim_ids'])<=claims.keys()
            if x['input_class']=='UNKNOWN':assert x['unknown_reason']
    assert len(db(d/'COMPANY_FACT_BOOK.csv','fact_id'))==30
    for x in read(d/'COMPANY_FACT_BOOK.csv')[-3:]:
        assert keys(x['claim_ids'])<=claims.keys() and keys(x['source_ids'])<=ref.keys()
    app=db(z/'APPROVALS.csv','decision_id')
    assert set(app)==set('C1-D01 C5-D01 C5-D02 C5-D03 C1-PMO-01 C5-PMO-01 GC1-D01 C2-SCOPE-01'.split())
    for i,x in app.items():
        y=decisions[i]
        assert x['status']==y['decision_status']==status and x['approved_by']==y['approved_by']=='Franz'
        assert x['approval_date']==y['approval_date']=='2026-12-21' and x['decision']==y['preferred_or_conditional_action']
        assert keys(y['claim_ids'])<=claims.keys() and keys(y['assumption_ids'])<=assumptions.keys()
    for x in read(z/'DECISION_EVIDENCE.csv'):
        i=x['claim_id']
        assert claims[i]['source_ids']==x['source_ids']
        assert keys(x['decisions'])=={key for key in app if i in keys(decisions[key]['claim_ids'])}
    assert len(read(z/'REMEDIATION.csv'))==5
    for x in read(z/'REMEDIATION.csv'):
        assert x['state']==issues[x['issue']]['status']==('OPEN' if x['finding'] in ['W9-03','W9-05'] else 'CLOSED')
    high=[x for x in read(d/'GAP_REVIEW_STATUS.csv')if x['priority']=='High']
    assert len(high)==36 and all(x['decision_evidence']=='UNRESOLVED' for x in high)
    assert Counter(x['status'] for x in issues.values())=={'OPEN':24,'CLOSED':13}
    assert all(x['G09_release']=='NO' for x in read(q/'Partner_Release_v003/GB2_POPULATION.csv'))
    print('PASS 113 source aliases, 77 dispositions, 71 conditional claims, 26 assumptions, 3 company facts, 8 decisions. 36 high-priority tests remain unresolved.')
def model():
    path=m/'C1_Thresholds_v002.xlsx'
    book=sheets(path)
    old=r/'C1/v001/MODELS/C1_Thresholds.xlsx'
    assert list(book)==['Thresholds','Paths','Signed']
    prior=sheets(old)
    original=[(s,k,v[0]) for s,cells in prior.items() for k,v in cells.items() if v[2]]
    assert len(original)==134
    for s,k,v in original:
        assert book[s][k][2] and legacy['near'](v,book[s][k][0]),(s,k,v,book[s][k][0])
    assert not any(v[1]=='e' for sh in book.values() for v in sh.values())
    assert book['Paths']['H41'][0]==book['Signed']['B38'][0]=='Hold'
    assert book['Paths']['G41'][0]=='Unknown'
    assert 'Signed!' in book['Paths']['H41'][2]
    for key in ['B4','B5','B6','C4','B10','H35']:assert book['Paths'].get(key,(None,))[0] in ('',None)
    for key in ['B4','A32','B32','G6','H29']:assert book['Signed'].get(key,(None,))[0] in ('',None)
    tests=db(z/'C1_TESTS.csv','case')
    assert len(tests)==31
    for k,x in tests.items():
        target='PV only' if k in ['valid','resetState'] else 'No' if k in ['equal','highFloor','lateLiability','bestALT'] else 'Hold'
        assert x['expected']==x['actual']==target,k
        if target=='Hold':assert x['edge']=='Unknown'
    assert abs(float(tests['valid']['edge'])-1.5/(1.1**(377/365)))<1e-8
    print('PASS C1-M01 v002. Original 134 default formula results preserved. Signed and Paths on Hold. 31 cases including 25 holds, four No and two PV-only results.')
    if len(sys.argv)>1:
        work=Path(sys.argv[1]).resolve()
        assert read(work/'C1_TESTS.csv')==read(z/'C1_TESTS.csv')
        assert compare(path,work/path.name)==164
        for test in [path.stem,'valid','equal','placeholder','switch','tail','weeklyZero','lateLiability','missingZero']:
            source=work/(test+'.xlsx')
            calc=work/'engine'/source.name
            assert compare(source,calc)==164
            assert sheets(calc)['Paths']['H41'][0]==('Hold'if test==path.stem else tests[test]['expected'])
        print('PASS independent LibreOffice recalculation of blank model and 8 populated cases. 1476 cached formula results matched.')
def launch():
    entries=db(q/'INPUTS_C2_v001.csv','path')
    assert len(entries)==102
    for p,x in entries.items():
        assert 'Restricted/' not in p and not p.startswith('02_Research/C5/') and digest(root/p)==x['sha256'],p
    for k in ['C1','A7','B7']:assert '02_Research/'+k+'/v001/HANDOVER.md' in entries
    f=re.search(r'--expect ([a-f0-9]{64})',(z/'LAUNCH.md').read_text()).group(1)
    if not (r/'C2/v001').exists():
        subprocess.run([sys.executable,'-B',str(q/'thread_check.py'),'C2','--version','v001','--expect',f],check=True)
    else:print('C2 output exists. Never relaunch v001.')
    print('PASS 102 C2 handoff checksums. Restricted proposal excluded.')
if __name__=='__main__':
    control()
    evidence()
    model()
    subprocess.run([os.environ.get('CODEX_PRIMARY_RUNTIME_NODE','node'),str(z/'test_c5.mjs')],check=True)
    launch()
