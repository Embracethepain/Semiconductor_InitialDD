"""Confirm C2 acceptance, scoped C3 release and PMO remedies. Run at the v005 repository root."""
from pathlib import Path
from collections import Counter
import re, runpy, subprocess, sys
if not __debug__:
    raise RuntimeError("Run Python without -O")
z = Path(__file__).resolve().parent
q, root = z.parent, z.parents[1]
assert Path.cwd().resolve() == root
d = root/'03_Registers'
r = root/'02_Research'
e = r/'C2/v001'
w = q/'WAVE10_REVIEW'
m = root/'04_Financial_Models/Controls_v005'
tools = runpy.run_path(str(q/'Partner_Release_v003/verify.py'))
read, db, digest, sheets, compare = (tools[k] for k in ['read','db','digest','sheets','compare'])
ac = 'ACCEPTED_CONDITIONAL'
deps = '00 A6 A7 B6 B7 C1 C2'.split()
def keys(s):
    return set(s.split('|'))-{''}

def decisions():
    track = db(q/'TASK_TRACKER.csv','assignment_id')
    gates = db(q/'GATE_LOG.csv','gate_id')
    assert Counter(x['status'] for x in track.values()) == {ac:20,'READY':1,'BLOCKED':4}
    assert [k for k,x in track.items() if x['status']=='READY']==['C3']
    assert track['C3']['hard_prerequisite_ids'].split('|')==deps
    assert {k for k,x in track.items() if x['status']=='BLOCKED'}=={'C4','D1','D2','D3'}
    assert not any('Await C2' in v['blockers'] for v in track.values())
    assert gates['GC1']['status']==ac and gates['GC1']['decision'].startswith('GC1-D01 EXISTING FUNCTIONS')
    assert gates['GC1']['release_assignment_ids']=='C2'
    assert gates['GC2']['status']=='NOT_STARTED' and not any(gates['GC2'][k] for k in ['decision','approval_date','approved_by'])
    assert all(gates[k]['status']==ac for k in ('GA2','GA3','GB2','GB3'))
    assert len(db(q/'CHANGE_LOG.csv','change_id'))==55
    decisions=db(d/'DECISION_REGISTER.csv','decision_id')
    approved=db(z/'APPROVALS.csv','decision_id')
    assert set(approved)==set('C2-D01 C2-D02 C2-D03 C2-D04 C2-PMO-01 G0-D06 C3-SCOPE-01'.split())
    claims=db(d/'CLAIM_REGISTER.csv','claim_id')
    ass=db(d/'ASSUMPTION_REGISTER.csv','assumption_id')
    models=db(d/'MODEL_REGISTER.csv','model_id')
    for key,x in approved.items():
        v=decisions[key]
        assert x['decision']==v['preferred_or_conditional_action']
        assert x['status']==v['decision_status']==ac
        assert x['approved_by']==v['approved_by']=='Franz'
        assert x['approval_date']==v['approval_date']=='2026-12-21'
        for field,dbase in [('claim_ids',claims),('assumption_ids',ass),('model_ids',models)]:
            assert keys(v[field])<=dbase.keys(),(key,field)
    pairs=db(z/'DECISION_EVIDENCE.csv','claim_id')
    assert set(pairs)==set().union(*(keys(decisions[i]['claim_ids']) for i in approved))
    for k,v in pairs.items():
        assert keys(v['decisions'])=={i for i in approved if k in keys(decisions[i]['claim_ids'])}
        assert v['source_ids']==claims[k]['source_ids']
    scope=db(z/'C3_SCOPE.csv','assignment_id')
    assert list(scope)==deps
    previous=db(q/'Partner_Release_v003/DECISION_EVIDENCE.csv','claim_id')
    for k,x in scope.items():
        assert track[k]['accepted_version']==track[k]['submitted_version']==x['version']=='v001'
        assert x['status']==track[k]['status']==ac
        assert x['destination']=='C3' and x['authorization']=='C3-SCOPE-01'
        y=decisions[x['prior_decision']]
        assert y['assignment_id']==k and y['decision_status']==ac
        assert x['evidence_ids']==y['claim_ids'] and keys(y['claim_ids']) <= (claims.keys() | previous.keys())
        assert x['handover'].startswith('02_Research/'+k+'/v001/')
    print('PASS 20 conditional assignments, C3 ready, four blocked. Seven decision records and seven inputs. GC1 retained. GC2 pending.')

def evidence():
    ref=db(d/'SOURCE_REGISTER.csv','source_id')
    register=db(d/'CLAIM_REGISTER.csv','claim_id')
    assumptions=db(d/'ASSUMPTION_REGISTER.csv','assumption_id')
    aliases=[x for x in read(d/'SOURCE_ALIASES.csv') if x['assignment_id']=='C2']
    alias={x['specialist_id']:x['source_id'] for x in aliases}
    assert len(alias)==len(aliases)==54 and set(alias)==set(db(e/'SOURCES.csv','source_id'))
    assert len(ref)==484 and set(alias.values())<=ref.keys()
    assert alias['B6-SRC-001']=='B1-S66' and alias['A7-SRC-08']=='A3-SRC-105'
    assert len(register)==692 and len(assumptions)==135
    reliance=db(z/'RELIANCE.csv','claim_id')
    disp=[x for x in read(q/'CLAIM_DISPOSITIONS.csv') if x['assignment_id']=='C2']
    assert len(disp)==len(reliance)==27
    assert {x['claim_id']:x['disposition'] for x in disp}=={k:v['disposition'] for k,v in reliance.items()}
    for row in read(e/'CLAIMS.csv'):
        k=row['claim_id']
        if k in ('C2-CLM-020','C2-CLM-022'):
            assert k not in register and reliance[k]['disposition']==row['inference_status']
            continue
        x=register[k]
        assert x['review_status']==reliance[k]['disposition']==ac and x['accepted_version']=='v001'
        assert all(x[f]==row[f] for f in ('claim','evidence_class','inference_status'))
        assert keys(x['source_ids'])=={alias[v] for v in keys(row['source_ids'])}
        assert keys(x['counterevidence_ids'])<=register.keys()
    for row in read(e/'ASSUMPTIONS.csv'):
        x=assumptions[row['assumption_id']]
        assert x['review_status']==ac and x['value']==row['value']
        assert keys(x['source_ids'])=={alias[v] for v in keys(row['source_ids'])}
        assert keys(x['claim_ids'])<=register.keys()
        if x['input_class']=='UNKNOWN':assert x['unknown_reason']
    facts=db(d/'COMPANY_FACT_BOOK.csv','fact_id')
    assert len(facts)==32
    for k in ['PMO-F031','PMO-F032']:
        assert keys(facts[k]['claim_ids'])<=register.keys() and keys(facts[k]['source_ids'])<=ref.keys()
    issues=db(d/'ISSUE_REGISTER.csv','issue_id')
    assert Counter(x['status'] for x in issues.values())=={'OPEN':24,'CLOSED':17}
    assert all(issues[k]['status']=='OPEN' for k in ('PMO-031','PMO-035','PMO-037'))
    for i,x in enumerate(read(z/'REMEDIATION.csv'),1):
        assert x['finding']==f'W10-0{i}' and x['state']==issues[x['issue']]['status']=='CLOSED'
    assert set(db(z/'CORRECTIONS.csv','correction_id'))==set(db(w/'CORRECTION_SCOPE.csv','proposal_id'))
    high=[x for x in read(d/'GAP_REVIEW_STATUS.csv') if x['priority']=='High']
    assert len(high)==36 and all(x['decision_evidence']=='UNRESOLVED' for x in high)
    context,=read(z/'CONTEXT.csv')
    assert context['use']=='CONTEXT_ONLY' and context['row']=='X05'
    assert digest(root/context['path'])==context['sha256']==db(w/'SOURCE_CHECKS.csv','source_id')['C2-P13']['observed_sha256']
    assert context['path'] not in db(e/'INPUTS.csv','project_path')
    assert all(v['G09_release']=='NO' for v in read(q/'Partner_Release_v003/GB2_POPULATION.csv'))
    print('PASS 54 aliases, 25 conditional claims, 2 excluded, 12 assumptions, 2 dated facts, 9 corrections. 36 high-priority tests unresolved.')

def routes():
    rules=read(z/'E14.5_routes_v002.csv')
    graph={(x['from_node'],x['event']):x['to_node'] for x in rules}
    assert len(graph)==len(rules)==23
    terminal=set(graph.values())-{n for n,_ in graph}
    assert terminal=={'D0','HOLD','HAND_BACK','RECHECK_ENTRY','GC1_REVIEW','NEW_REQUEST'}
    tests=db(z/'ROUTE_TESTS.csv','case_id')
    assert tests.keys()==db(w/'ROUTING_TESTS.csv','case_id').keys()
    assert [x['terminal'] for x in tests.values()]=='D0 HAND_BACK HAND_BACK HAND_BACK HOLD HOLD NEW_REQUEST HOLD GC1_REVIEW HAND_BACK'.split()
    for test in tests.values():
        state='00'
        for event in test['events'].split('|'):
            state=graph[state,event]
        assert state==test['terminal']
    assert [k for k,v in graph.items() if v=='GC1_REVIEW']==[('04','exception')]
    assert all(graph[n,'expired']=='HOLD' for n in ('01','02','05'))
    assert graph['00','conflict']=='05' and graph['05','prestart_resolved']=='RECHECK_ENTRY'
    acts=db(z/'RIGHTS_v002.csv','act')
    assert len(acts)==17 and all(x['default_state']=='WITHHELD' for x in acts.values())
    assert {k for x in acts.values() for k in keys(x['source_right'])}=={f'DR-{j:02}' for j in range(1,24)}
    assert [acts[k]['stage'] for k in ['A05','A06','A07']]==['G2','S1','S2']
    questions=db(z/'OPEN_QUESTIONS_v002.csv','question_id')
    assert len(questions)==15 and all(questions[x]['priority'].startswith('P0') for x in ('Q01','Q11'))
    print('PASS 10 routing cases, 23 edges, 17 withheld actions, 23 underlying rights and Q01/Q11 priority.')

def hours():
    model=m/'C2_Hours_v002.xlsx'
    book=sheets(model)['Hours']
    assert not any(v[1]=='e' for v in book.values())
    original=read(e/'EXHIBITS/E14.4_hours.csv')
    for i,x in enumerate(original[:14],21):
        assert book['C'+str(i)][0]==float(x['proposed_person_hours']) and book['D'+str(i)][0]==x['file']
    for i,x in enumerate(original[14:],10):
        assert book['A'+str(i)][0]==x['line'] and book['G'+str(i)][0]==x['file']
    for k,v in [('5',40),('6',24)]:
        assert book['D'+k][0]==book['C'+k][0]==v
        assert book['F'+k][0]==book['G'+k][0]=='Unknown' and book['H'+k][0]=='Hold'
    for k in ['C10','C11','C12','E10','E16','E17','C16','C17']:
        assert book.get(k,(None,))[0] in (None,'')
    tests=db(z/'HOURS_TESTS.csv','case')
    assert len(tests)==15
    assert [tests['both_over'][h] for h in ('A_total','B_total')]==['41','26']
    assert all(tests['both_over'][k]=='Over cap' for k in ['A_test','B_test'])
    assert all(x[k] in ('Hold','Over cap','Review only') for x in tests.values() for k in ['A_test','B_test'])
    assert tests['unsigned']['A_test']==tests['collision']['B_test']==tests['expiry']['A_test']=='Hold'
    print('PASS C2-H01. Separate itemized totals 40 and 24. Both all-in totals unknown. Both holds preserved.')
    if len(sys.argv)>1:
        work=Path(sys.argv[1]).resolve()
        assert db(work/'HOURS_TESTS.csv','case')==tests
        assert compare(model,work/model.name)==18
        count=0
        for case in [model.stem,*tests]:
            src=work/(case+'.xlsx')
            recalc=work/'engine'/src.name
            count+=compare(src,recalc)
            x=sheets(recalc)['Hours']
            ref=tests.get(case,tests['missing'])
            for col,field in zip(['F5','G5','H5','F6','G6','H6'],list(ref)[1:]):
                value=x[col][0]
                assert value==ref[field] or (isinstance(value,(int,float)) and value==float(ref[field])),(case,col,value)
        assert count==288
        print('PASS independent office engine. 288 formula results across 16 files, including 15 synthetic cases.')

def release():
    files=db(q/'INPUTS_C3_v001.csv','path')
    assert len(files)==231
    for k,x in files.items():
        assert digest(root/k)==x['sha256'] and 'Restricted/' not in k,k
    assert {k.split('/')[1] for k in files if k.startswith('02_Research/')}==set(deps)
    assert all(x['handover'] in files for x in read(z/'C3_SCOPE.csv'))
    assert '02_Research/C2/v001/EXHIBITS/E14.5_diagram.csv' not in files
    assert all(any(k.endswith('/'+name) for k in files) for name in ('C2_Hours_v002.xlsx','B6_v003_B7_v002.xlsx','C1_Thresholds_v002.xlsx','A6_Economics_v002.xlsx'))
    token=re.search(r'--expect ([a-f0-9]{64})',(z/'LAUNCH.md').read_text())[1]
    if (r/'C3/v001').exists():
        print('C3 output present. Do not start a duplicate.')
    else:
        subprocess.run([sys.executable,'-B',str(q/'thread_check.py'),'C3','--version','v001','--expect',token],check=True)
    print('PASS C3 scoped handoff. 231 checksums.')

if __name__=='__main__':
    subprocess.run([sys.executable,'-B',str(w/'verify.py')],check=True)
    decisions()
    evidence()
    routes()
    hours()
    release()
