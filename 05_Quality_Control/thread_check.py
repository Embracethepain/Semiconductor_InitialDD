"""Read-only input check. Run from a project root with Python 3.9 or later."""
from pathlib import Path
import argparse, csv, hashlib, sys, re

def require(test, why):
    if not test:
        raise ValueError(why)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('assignment')
    parser.add_argument('--expect',help='Current assignment fingerprint from the PMO launch message')
    parser.add_argument('--version',default='v001')
    args=parser.parse_args()
    root=Path.cwd().resolve()
    qc=root/'05_Quality_Control'
    require(Path(__file__).resolve().parent==qc,'Run from the root of the correct project.')
    task=args.assignment
    require(re.fullmatch(r'v[0-9]{3}',args.version),'Expected a version like v001.')
    tracker={r['assignment_id']:r for r in rows(qc/'TASK_TRACKER.csv')}
    gates={r['gate_id']:r for r in rows(qc/'GATE_LOG.csv')}
    require(task in tracker,'Unknown assignment.')
    def split(t):return t.split('|') if t else []
    t=tracker[task]
    inv=rows(qc/'INPUT_MANIFEST.csv')
    files=[r for r in inv if r['kind']=='Control' or (r['kind']=='Prompt' and r['id']==task)]
    require(len(files)==5,'Need four controls and the specific prompt.')
    content={}
    def check(rel,expected=None):
        path=(root/rel).resolve()
        require(path.is_relative_to(root) and path.is_file(),'Missing or out-of-project input '+rel)
        digest=sha(path)
        require(not expected or expected==digest,'Input changed '+rel)
        content[rel]=digest
    for r in files:check(r['path'],r['sha256'])
    for file in ('TASK_TRACKER.csv','GATE_LOG.csv','INPUT_MANIFEST.csv','CHANGE_LOG.csv'):
        check('05_Quality_Control/'+file)
    dest=root/'02_Research'/task/args.version
    require(dest.parent.is_dir() and dest.parent.resolve()==dest.parent,'Assignment folder missing or redirected.')
    require(not dest.exists() and not dest.is_symlink(),'Destination already exists. Confirm revision version.')
    print('Project',root,' | assignment',task,' | status',t['status'])
    print('Proposed output',dest)
    needs=split(t['hard_prerequisite_ids'])
    holds=[]
    if t['status'] not in ['READY','RUNNING']:holds.append('Tracker status '+t['status'])
    for dep in needs:
        prior=tracker[dep]
        if prior['status'] not in ['ACCEPTED','ACCEPTED_CONDITIONAL'] or not prior['accepted_version']:
            holds.append(dep+' has no accepted version. Check any separately authorized disposition with PMO.')
    for gate in split(t['gate_ids']):
        g=gates[gate]
        if not (g['status'] in ['ACCEPTED','ACCEPTED_CONDITIONAL','RELEASED','APPROVED'] and g['approved_by'] and g['approval_date'] and g['decision'] and g['accepted_input_versions'] and task in split(g['release_assignment_ids'])):
            holds.append('Missing recorded release at '+gate)
    if holds:raise ValueError(' / '.join(holds))
    rel='05_Quality_Control/INPUTS_'+task+'_'+args.version+'.csv'
    check(rel)
    entries=rows(root/rel)
    require(entries and all(r['sha256'] for r in entries),'Empty or incomplete input list.')
    for r in entries:check(r['path'],r['sha256'])
    for dep in needs:
        prefix='02_Research/'+dep+'/'+tracker[dep]['accepted_version']+'/'
        require(any(x.startswith(prefix) for x in content),'Missing released handover for '+dep)
    if task in ('A3','B3') and args.version=='v001':
        # These tasks have no direct entry gate. Check the three actual release decisions.
        path=qc/'Release_A3_B3_v001'/task/'decisions.csv'
        require(path.relative_to(root).as_posix() in content,'Missing scoped decisions.')
        decisions=rows(path)
        keys={'G0-D03':'00',task[0]+'1-D02':task[0]+'1',task[0]+'2-D01':task[0]+'2'}
        require(len(decisions)==3 and {r['decision_id'] for r in decisions}==set(keys),'Incomplete release decisions.')
        require(t['input_versions']=='|'.join(d+' v001' for d in needs),'Different tracker inputs.')
        for r in decisions:
            dep=keys[r['decision_id']]
            require(r['assignment_id']==dep and r['approved_by']=='Franz' and r['approval_date']
                    and r['decision_status']=='ACCEPTED_CONDITIONAL' and r['version']==tracker[dep]['accepted_version']=='v001'
                    and task in r['preferred_or_conditional_action'],'Approval or version mismatch for '+dep)
    token=hashlib.sha256(('\n'.join([task,args.version]+[p+' '+v for p,v in sorted(content.items())])).encode()).hexdigest()
    print('Snapshot',token)
    if not args.expect:raise ValueError('PMO preview only. Compare against the launch fingerprint.')
    require(token==args.expect,'Snapshot differs from the PMO launch. Obtain the current inputs.')
    print('PASS. Inputs match the launch copy. Confirm human authorization and conditions separately. Submit the versioned folder through a pull request.')
if __name__=='__main__':
    try:main()
    except (ValueError, KeyError, OSError, csv.Error) as e:
        print('HOLD:',e)
        sys.exit(2)
