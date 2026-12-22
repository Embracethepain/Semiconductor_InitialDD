"""Verify the frozen, held v007 package only. Run at the project root."""
import csv, subprocess, sys, hashlib, zipfile, re
from pathlib import Path as P
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
q=P('05_Quality_Control')
d=P('03_Registers')
h=q/'WAVE12_RECHECK'
g=q/'Partner_Release_v007'
f=P('02_Research/C4/v002')
def rd(p):
    with open(p,encoding='utf-8-sig',newline='') as fp:return list(csv.DictReader(fp))
def idx(p,key):
    vals=rd(p)
    out={i[key]:i for i in vals}
    assert len(out)==len(vals)
    return out
def sha(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
for p in [q/'validate_setup.py',h/'verify.py']:
    subprocess.run([sys.executable,'-B',str(p)],check=True)
work=idx(q/'TASK_TRACKER.csv','assignment_id')
gates=idx(q/'GATE_LOG.csv','gate_id')
assert Counter(i['status'] for i in work.values())=={'ACCEPTED_CONDITIONAL':22,'BLOCKED':3}
assert work['C4']['accepted_version']=='v002' and work['D1']['status']=='BLOCKED'
assert gates['GC1']['status']=='ACCEPTED_CONDITIONAL' and gates['GC2']['status']=='NOT_STARTED' and not gates['GC2']['approved_by']
assert (q/'GATE_LOG.csv').read_bytes()==subprocess.check_output(['git','show','46fd87a:05_Quality_Control/GATE_LOG.csv'])
scope=idx(g/'D1_SCOPE.csv','assignment')
assert len(scope)==22 and set(scope)==set(work['D1']['hard_prerequisite_ids'].split('|'))
files=idx(q/'INPUTS_D1_v001.csv','path')
for name,i in files.items():
    p=P(name)
    assert p.resolve().is_relative_to(P.cwd().resolve()) and p.is_file() and not p.is_symlink() and sha(p)==i['sha256'],name
    assert {'.private','Restricted','.git'}.isdisjoint(p.parts)
for k,row in scope.items():
    assert row['version']==work[k]['accepted_version'] and row['sha256']==files[row['handover']]['sha256'] and row['downstream_release'].startswith('HELD')
assert len(rd(g/'D1_EXHIBITS.csv'))==4 and len(rd(g/'D1_SLIDES.csv'))==14
assert set(x['issue_id'] for x in rd(g/'D1_OPEN_ISSUES.csv'))=={x['issue_id'] for x in rd(d/'ISSUE_REGISTER.csv') if x['status']=='OPEN'}
print('PASS',len(files),'provisional input digests, 22 handovers, four exhibits, 14 slides. No released fingerprint.')
for file in [g/'README.md',g/'LAUNCH.md',h/'REVIEW.md',h/'TRANSFER_REVIEW.md',q/'LAUNCH_D1_v001.md']:
    for link in re.findall(r'\]\(([^)]+)\)',file.read_text()):
        assert (file.parent/link).is_file() or link.startswith('https://'),(file,link)
for p in rd(h/'FILE_INVENTORY.csv'): assert sha(p['path'])==p['sha256']
mf=idx(f/'MANIFEST.csv','relative_path')
assert len(mf)==50
with zipfile.ZipFile(f/'ZJI_C4_v002.zip') as arc:
    assert arc.testzip()==None and len(arc.namelist())==51
    for name in set(mf)|{'MANIFEST.csv'}:
        data=(f/name).read_bytes()
        if name in mf:assert sha(f/name)==mf[name]['sha256'] and len(data)==int(mf[name]['bytes'])
        assert data==arc.read('ZJI_C4_v002/'+name)
assert set(mf)|{'MANIFEST.csv','ZJI_C4_v002.zip'}=={p.relative_to(f).as_posix() for p in f.rglob('*') if p.is_file()}
sources=idx(d/'SOURCE_REGISTER.csv','source_id')
aliases=[rec for rec in rd(d/'SOURCE_ALIASES.csv') if rec['assignment_id']=='C4']
assert len(aliases)==31 and all(row['source_id'] in sources for row in aliases)
claims=idx(d/'CLAIM_REGISTER.csv','claim_id')
assumptions=idx(d/'ASSUMPTION_REGISTER.csv','assumption_id')
models=idx(d/'MODEL_REGISTER.csv','model_id')
decisions=idx(d/'DECISION_REGISTER.csv','decision_id')
assert len([k for k in claims if k.startswith('C4-')])==17 and 'C4-CLM-014' not in claims
assert len([k for k in assumptions if k.startswith('C4-')])==8
assert len(rd(g/'RELIANCE.csv'))==18 and len(rd(g/'APPROVALS.csv'))==3
assert models['C4-M01']['validation_status']=='DIAGNOSTIC_ONLY'
for rr in [*claims.values(),*assumptions.values(),*decisions.values()]:
    if rr['assignment_id']!='C4':continue
    for field,items in [('source_ids',sources),('claim_ids',claims),('assumption_ids',assumptions),('model_ids',models)]:
        for i in filter(None,rr.get(field,'').split('|')):assert i in items,(i,field)
for rec in models.values():
    if rec['accepted_model_path']:assert rec['accepted_model_path'] in files
issue=idx(d/'ISSUE_REGISTER.csv','issue_id')
assert all(issue['PMO-%03d'%i]['status']=='CLOSED' for i in range(47,52))
assert all(issue['PMO-%03d'%i]['status']=='OPEN' for i in (31,35,52))
print('PASS C4 v002 package, all 50 payload files and 51 ZIP entries. Claims, sources, assumptions, decisions and issues agree.')
result=subprocess.run([sys.executable,'-B',str(q/'thread_check.py'),'D1','--version','v001'],capture_output=True,text=True)
assert result.returncode==2 and 'Tracker status BLOCKED' in result.stdout and 'Missing recorded release at GC2' in result.stdout, result.stdout
print('PASS expected negative gate test.',result.stdout.strip().splitlines()[-1])
print('No D1 work initiated. This held-state check does not authorize release.')
