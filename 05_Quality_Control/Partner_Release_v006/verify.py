"""Run from the root of partner release v006. No editing or network access required."""
import csv,hashlib,io,itertools,runpy,re,subprocess,sys
from collections import Counter
from pathlib import Path
if not __debug__:raise RuntimeError('Enable assertions')
v=Path(__file__).resolve().parent
q=v.parent
root=q.parent
assert Path.cwd().resolve()==root
d=root/'03_Registers'
j=root/'04_Financial_Models/Controls_v006'
u=root/'02_Research/C3/v001'
w=q/'WAVE11_REVIEW'
legacy=runpy.run_path(str(q/'Partner_Release_v003/verify.py'))
read,db,digest,sheets,compare=(legacy[k] for k in ['read','db','digest','sheets','compare'])
model=runpy.run_path(str(j/'controls.py'))
clock,screen,slots,cash=(model[k] for k in ['clock','evidence_screen','slot_test','cash_check'])
ac='ACCEPTED_CONDITIONAL'
deps='A6 A7 B6 B7 C2 C3'.split()
def keys(text):return set(text.split('|'))-{''}

def challenges():
    rows=[]
    def test(name,result,expected):
        assert result==expected,(name,result,expected)
        rows.append(dict(case=name,expected=str(expected),observed=str(result),result='PASS'))
    g3=dict.fromkeys(('G2','laser_rights','recipient_IP_expiry','protocol','quality','budget','legal'),True)
    test('B permission alone on G3',screen('G3',{'A07':True}),'HOLD')
    test('Sponsor alone on G3',screen('G3',{'sponsor':True}),'HOLD')
    test('Quality missing despite sponsor',screen('G3',dict(g3,quality=False,sponsor=True)),'HOLD')
    test('A07 cannot replace A rights',screen('G3',dict(g3,laser_rights=False,A07=True)),'HOLD')
    test('G3 evidence no permission',screen('G3',g3),'EVIDENCE_ONLY')
    s4=dict.fromkeys(('S3','new_bench_authority','customer','protocol','funding','capped_loss','sample','G09'),True)
    test('Absent S3 packet',screen('S4',dict(s4,S3=False)),'HOLD')
    test('No separate S4 decision',screen('S4',dict(s4,new_bench_authority=False)),'HOLD')
    test('G09 absent',screen('S4',dict(s4,G09=False)),'HOLD')
    test('G09 missing with approved learning case',screen('S4',dict(s4,G09=False,learning_approval=True)),'SEPARATE_LEARNING_REVIEW')
    test('No S2 clearance',screen('S3',{'packet':True,'planning_permission':True,'capacity':True}),'HOLD')
    test('S3 after S2',screen('S3',{'S2':True,'packet':True,'planning_permission':True,'capacity':True}),'EVIDENCE_ONLY')
    for day,events,want in [(100,[(80,'S2'),(90,'S3')],'S3'),(100,[(80,'S2 HOLD'),(112,'S3')],'S2 HOLD'),(100,[],'NO START')]:
        test('Day 100 records '+want,max([(n,label) for n,label in events if n<=day],default=(0,'NO START'))[1],want)
    for name,a,b,expected in [('A late',96,120,'STOP_LATE TIME_ONLY'),('B late',120,96,'TIME_ONLY STOP_LATE'),('Both late',96,96,'STOP_LATE STOP_LATE'),('Boundary',108,111,'TIME_ONLY TIME_ONLY'),('Missing freeze',None,120,'HOLD_UNKNOWN TIME_ONLY')]:
        test(name,' '.join(clock(9,f,f-9,[(limit,0)])[2] for f,limit in [(108,a),(111,b)]),expected)
    test('Downstream lead and start bind',clock(10,18,8,[(32,10),(19,2)]),(17,9,'STOP_LATE'))
    test('Missing lead',clock(10,18,8,[(30,None)])[2],'HOLD_UNKNOWN')
    ordered=[('A','Ctrl',0,4),('B','Ctrl',4,7)]
    test('Adjacent slots',slots('A_THEN_B',ordered),'SLOTS_ONLY')
    test('Reverse not interchangeable',slots('B_THEN_A',ordered),'OUT_OF_ORDER')
    test('Protected work',slots('JOINT',ordered+[('BASE','Ctrl',1,2)]),'CONFLICT')
    test('Concurrent staff clash',slots('JOINT',[('A','Ctrl',0,3),('B','Ctrl',1,2)]),'CONFLICT')
    test('Concurrent distinct staff',slots('JOINT',[('A','A1',0,3),('B','B1',1,2)]),'SLOTS_ONLY')
    test('Missing file',slots('JOINT',ordered[:1]),'HOLD')
    for sequence,limits in [('A_THEN_B','TIME_ONLY STOP_LATE'),('B_THEN_A','STOP_LATE TIME_ONLY'),('JOINT','TIME_ONLY TIME_ONLY')]:
        starts={'A_THEN_B':(0,4),'B_THEN_A':(3,0),'JOINT':(0,0)}[sequence]
        test('Separate freeze '+sequence,' '.join(clock(s,s+dur,dur,[(5,0)])[2] for s,dur in zip(starts,[4,3])),limits)
    x=dict(sequence='JOINT',scenario='REF',path='INIT',revision='R1',invoice='I1',event='E1',displacement='D1',payer='P1',date='T0',currency='CNY',owner='O1',cash_cny=8,lost_cny=2,weights=[.4,.6],already_in_path=False)
    y=dict(x,invoice='I2',event='E2',displacement='D2')
    test('One allocated invoice',cash('JOINT',[x],True),10)
    test('Two disjoint invoices',cash('JOINT',[x,y],True),20)
    test('Unsigned cash',cash('JOINT',[x]),None)
    for key,value in [('weights',[.8,.7]),('weights',[]),('invoice','I1'),('event','E1'),('displacement','D1'),('path','ALT'),('sequence','A_THEN_B'),('payer','Unknown'),('cash_cny',None),('already_in_path',True)]:
        test('Reject '+key+' '+str(value),cash('JOINT',[x,dict(y,**{key:value})],True),None)
    return rows

def admission():
    tracker=db(q/'TASK_TRACKER.csv','assignment_id')
    gates=db(q/'GATE_LOG.csv','gate_id')
    assert Counter(row['status'] for row in tracker.values())=={ac:21,'READY':1,'BLOCKED':3}
    assert [k for k,x in tracker.items() if x['status']=='BLOCKED']==['D1','D2','D3']
    assert [k for k,x in tracker.items() if x['status']=='READY']==['C4']
    assert tracker['C4']['hard_prerequisite_ids'].split('|')==deps and not tracker['C4']['gate_ids']
    assert not tracker['C4']['submitted_version'] and not tracker['C4']['accepted_version']
    assert gates['GC1']['status']==ac and gates['GC1']['decision'].startswith('GC1-D01 EXISTING FUNCTIONS')
    assert gates['GC2']['status']=='NOT_STARTED' and all(not gates['GC2'][k] for k in ('decision','approved_by','approval_date'))
    assert all(gates[k]['status']==ac for k in ['GA2','GA3','GB2','GB3'])
    assert len(db(q/'CHANGE_LOG.csv','change_id'))==60
    claims=db(d/'CLAIM_REGISTER.csv','claim_id')
    asm=db(d/'ASSUMPTION_REGISTER.csv','assumption_id')
    models=db(d/'MODEL_REGISTER.csv','model_id')
    decisions=db(d/'DECISION_REGISTER.csv','decision_id')
    approved=db(v/'APPROVALS.csv','decision_id')
    assert set(approved)=={'C3-D01','C3-D02','C3-D03','C3-PMO-01','C4-SCOPE-01'}
    for k,x in approved.items():
        dec=decisions[k]
        assert x['approved_by']==dec['approved_by']=='Franz' and x['approval_date']==dec['approval_date']=='2026-12-21'
        assert x['status']==dec['decision_status']==ac and dec['preferred_or_conditional_action']==x['decision']
        for field,items in [('claim_ids',claims),('assumption_ids',asm),('model_ids',models)]:assert keys(dec[field])<=items.keys(),(field,k)
    proof=db(v/'DECISION_EVIDENCE.csv','claim_id')
    assert set(proof)==set().union(*(keys(decisions[k]['claim_ids']) for k in approved))
    for k,x in proof.items():
        assert keys(x['decisions'])=={key for key in approved if k in keys(decisions[key]['claim_ids'])}
        assert x['source_ids']==claims[k]['source_ids']
    scope=db(v/'C4_SCOPE.csv','assignment_id')
    assert list(scope)==deps
    earlier=db(q/'Partner_Release_v003/DECISION_EVIDENCE.csv','claim_id')
    for k,x in scope.items():
        assert x['authorization']=='C4-SCOPE-01' and x['destination']=='C4' and x['approved_by']=='Franz' and x['approval_date']=='2026-12-21'
        assert x['version']==tracker[k]['submitted_version']==tracker[k]['accepted_version']=='v001'
        assert x['status']==tracker[k]['status']==ac and x['handover']==f'02_Research/{k}/v001/HANDOVER.md'
        dec=decisions[x['prior_decision']]
        assert dec['assignment_id']==k and dec['decision_status']==ac and dec['claim_ids']==x['evidence_ids']
        assert keys(x['evidence_ids'])<=claims.keys()|earlier.keys()
    for k in ('C3-M01','C3-M02'):
        assert models[k]['version']=='v002' and models[k]['validation_status']=='DIAGNOSTIC_ONLY'
        assert all((root/models[k][field]).is_file() for field in ('accepted_model_path','formula_or_script_path'))
    print('PASS 21 conditional assignments, C4 alone ready with six authorized inputs. GC1 retained. GC2 pending. D1–D3 blocked.')

def evidence():
    ref=db(d/'SOURCE_REGISTER.csv','source_id')
    cl=db(d/'CLAIM_REGISTER.csv','claim_id')
    asm=db(d/'ASSUMPTION_REGISTER.csv','assumption_id')
    assert (len(ref),len(cl),len(asm))==(500,715,148)
    alias={x['specialist_id']:x['source_id'] for x in read(d/'SOURCE_ALIASES.csv') if x['assignment_id']=='C3'}
    assert len(alias)==38 and set(alias)==set(db(u/'SOURCES.csv','source_id')) and set(alias.values())<=ref.keys()
    assert alias['B6-SRC-001']=='B1-S66' and alias['A7-SRC-08']=='A3-SRC-105'
    assert ref[alias['C3-D']]['local_path']=='02_Research/C3/v001/MODELS/prepare.py'
    disp={x['claim_id']:x['disposition'] for x in read(q/'CLAIM_DISPOSITIONS.csv') if x['assignment_id']=='C3'}
    assert disp=={k:x['disposition'] for k,x in db(v/'RELIANCE.csv','claim_id').items()} and len(disp)==24
    assert disp['C3-CLM-014']=='CONTRADICTED' and 'C3-CLM-014' not in cl
    for table,key,dest,number in [('CLAIMS','claim_id',cl,23),('ASSUMPTIONS','assumption_id',asm,13)]:
        assert sum(k.startswith('C3-') for k in dest)==number
        for item in read(u/(table+'.csv')):
            k=item[key]
            if k=='C3-CLM-014': continue
            x=dest[k]
            assert x['review_status']==ac and {alias[i] for i in keys(item['source_ids'])}==keys(x['source_ids'])
            if table=='CLAIMS':
                assert x['accepted_version']=='v001' and x['inference_status']==item['inference_status'] and keys(x['counterevidence_ids'])<=cl.keys()
            else:assert keys(x['claim_ids'])<=cl.keys() and item['input_class']==x['input_class']
    assert {k for k in cl if k.startswith('C3-') and cl[k]['inference_status']=='INSUFFICIENT'}=={'C3-CLM-'+n for n in ('012','018','019','021')}
    assert set(db(v/'CORRECTIONS.csv','correction_id'))==set(db(u/'CORRECTIONS.csv','id'))
    for x in read(d/'COMPANY_FACT_BOOK.csv')[-2:]:
        assert keys(x['claim_ids'])<=cl.keys() and keys(x['source_ids'])<=ref.keys()
    issues=db(d/'ISSUE_REGISTER.csv','issue_id')
    assert Counter(x['status'] for x in issues.values())=={'OPEN':24,'CLOSED':22}
    assert all(issues[k]['status']=='OPEN' for k in ['PMO-031','PMO-035','PMO-037'])
    rem=read(v/'REMEDIATION.csv')
    assert len(rem)==5
    for i,x in enumerate(rem,1):
        issue=issues[x['issue']]
        assert x['finding']==f'W11-0{i}' and x['state']==issue['status']=='CLOSED'
        assert keys(issue['affected_claim_ids'])<=cl.keys() and keys(issue['affected_assumption_ids'])<=asm.keys()
    high=[x for x in read(d/'GAP_REVIEW_STATUS.csv') if x['priority']=='High']
    assert len(high)==36 and all(x['decision_evidence']=='UNRESOLVED' for x in high)
    files=db(w/'FILE_INVENTORY.csv','path')
    assert len(files)==48 and all(digest(root/name)==x['sha256'] for name,x in files.items())
    print('PASS 48 original files unchanged, 38 aliases, 23 claims including four gaps, 1 exclusion, 13 assumptions, 13 reconciliations. 36 high-priority tests unresolved.')

def technical():
    gates=db(v/'E14.8_gates_v002.csv','gate')
    assert len(gates)==14 and gates['G3']['accountable']=='Engineering lead'
    assert [k for k,x in gates.items() if 'A07' in keys(x['rights_v002'])]==['S2']
    assert 'Quality' in gates['G3']['authority'] and all(gates[k]['predecessor']==pr for k,pr in [('G3','G2'),('S3','S2'),('S4','S3')])
    assert 'G09' in gates['S4']['depends_on'] and 'S3' in gates['S4']['depends_on']
    rights=db(q/'Partner_Release_v005/RIGHTS_v002.csv','act')
    budget=db(u/'EXHIBITS/E14.9_budget.csv','gate')
    for k,g in gates.items():
        assert g['clearance']=='WITHHELD' and keys(g['rights_v002'])<=rights.keys() and 'C3-CLM-014' not in keys(g['claim_ids'])
        assert all(rights[a]['default_state']=='WITHHELD' for a in keys(g['rights_v002']))
        assert (g['proposed_h'],g['proposed_step_ceiling_CNY'],g['proposed_cumulative_CNY'])==tuple(budget[k][f] for f in ('staff_step_h','gross_step_cap_CNY','gross_cumulative_cap_CNY'))
    assert all(x['stage_owner']==gates[x['gate']]['accountable'] for x in read(j/'E14.9_owners_v002.csv'))
    road=db(v/'E14.8_data_v002.csv','row')
    assert road['P05']['gate']==road['P06']['gate']=='Last evidenced gate or hold'
    clocks=read(j/'E14.9_deadlines_v002.csv')
    assert len(clocks)==13 and [(x['case_id'],x['file']) for x in clocks if x['disposition']=='STOP_LATE']==[('MISSED_FREEZE','A'),('MISSED_FREEZE','B')]
    for x in clocks:
        due,opening,outcome=clock(*[int(x[f]) for f in ('start_h','finish_h','critical_path_h')],[(int(x['freeze_h']),int(x['remaining_h']))])
        assert (due,opening,outcome)==(int(x['effective_decision_h']),int(x['latest_start_h']),x['time_result'])
    seq=db(j/'SEQUENCES.csv','sequence_id')
    assert {k:x['state'] for k,x in seq.items()}==model['SEQUENCES'] and all(x['ranking']=='WITHHELD' for x in seq.values())
    ledger=read(j/'E14.9_cash_template_v002.csv')
    grid={(x['scenario'],x['path'],x['sequence_id'],x['period']) for x in ledger}
    assert len(grid)==len(ledger)==486 and grid==set(itertools.product(['DN','REF','UP'],['SQ','ALT','INIT'],seq,{x['period'] for x in ledger}))
    assert all(x['net_CNYm']=='Unknown' and x['state']==seq[x['sequence_id']]['state'] for x in ledger)
    events=read(j/'E14.9_event_template_v002.csv')
    assert len(events)==64 and all(x['file'] in seq[x['sequence_id']]['state'] and x['time_result']=='Unknown' for x in events)
    links=re.findall(r'\]\(([^)]+)\)',(j/'HANDOVER.md').read_text())
    assert all((j/path).is_file() for path in links)
    assert {f'../Controls_v00{i}/HANDOVER.md' for i in [3,4,5]}<=set(links)
    tested=challenges()
    assert tested==read(v/'CONTROL_TESTS.csv')
    print(f'PASS W11-01–05. {len(tested)} diagnostic tests, 14 gates, 13 timing examples, 64 duty rows, 486 unpriced comparisons by period, corrected guide links.')

def workbook():
    a,b=u/'C3_Resources.xlsx',j/'C3_Resources_v002.xlsx'
    assert compare(a,b)==185
    old,new=sheets(a),sheets(b)
    expected={('Decision',cell) for cell in ('A2','A8','A21')}|{('Gates',cell) for cell in ('C7','A20','A21','A22')}
    changed=set()
    for tab in old:
        assert set(old[tab])==set(new[tab])
        for k,x in old[tab].items():
            y=new[tab][k]
            assert x[2]==y[2]
            if x[0]!=y[0]:changed.add((tab,k))
    assert changed==expected and new['Gates']['C7'][0]=='Engineering lead'
    assert [new['Decision'][k][0] for k in ['H10','F5','F6']]==['D0','Hold','Hold']
    assert len(read(v/'WORKBOOK_TESTS.csv'))==47 and read(v/'WORKBOOK_TESTS.csv')==read(w/'MODEL_TESTS.csv')
    print('PASS C3-M01 v002. Seven label edits. Five sheets and 185 formulas retained. Default D0 with two holds. 47 recorded challenge outcomes match.')

def launch():
    x=db(q/'INPUTS_C4_v001.csv','path')
    for name,row in x.items():
        p=(root/name).resolve()
        assert p.is_relative_to(root) and p.is_file() and digest(p)==row['sha256'],name
        assert 'Restricted/' not in name
    assert {s.split('/')[1] for s in x if s.startswith('02_Research/')}==set(deps)
    assert all(f'02_Research/{k}/v001/HANDOVER.md' in x for k in deps)
    assert all('03_Registers/'+k+'_REGISTER.csv' in x for k in ['SOURCE','CLAIM','ASSUMPTION','MODEL','DECISION','ISSUE'])
    launcher=(v/'LAUNCH.md').read_text()
    token,=re.findall(r'--expect ([a-f0-9]{64})',launcher)
    assert str(len(x))+'-file' in launcher
    subprocess.run([sys.executable,'-B',str(q/'thread_check.py'),'C4','--version','v001','--expect',token],check=True)
    print(f'PASS C4 launch. {len(x)} input digests matched. Research only.')

if __name__=='__main__':
    admission()
    evidence()
    technical()
    workbook()
    launch()
