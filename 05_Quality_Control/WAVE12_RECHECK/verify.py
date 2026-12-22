"""Repeat the C4 v002 gate tests from the project root using the reviewed Git objects."""
import subprocess, hashlib, csv, io, re, sys, json, zipfile, math, runpy
from pathlib import Path as P
from datetime import date
from collections import Counter
if not __debug__: raise RuntimeError("Enable assertions")
q=P('05_Quality_Control')
h=q/'WAVE12_RECHECK'
w=q/'WAVE12_REVIEW'
v=q/'Partner_Release_v006'
root=P('02_Research/C4')
a=root/'v001'
f=root/'v002'
x=f/'EXHIBITS'
s=f/'REVIEW'
base='46fd87a9111b884e4ff215f4cbcd99ab5a3dd69f'
def rd(p):
    with open(p,encoding='utf-8-sig',newline='') as inp:return list(csv.DictReader(inp))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def by(p,k):
    src=rd(p)
    table={r[k]:r for r in src}
    assert len(table)==len(src)
    return table
inputs=rd(f/'INPUTS.csv')
assert len(inputs)==271 and inputs==rd(q/'INPUTS_C4_v001.csv')
for p in inputs:
    src=P(p['path'])
    if sha(src)!=p['sha256']:
        assert str(src).startswith(('03_Registers/','05_Quality_Control/PMO_STATUS.md','05_Quality_Control/TASK_TRACKER.csv','05_Quality_Control/CLAIM_DISPOSITIONS.csv'))
        assert hashlib.sha256(subprocess.check_output(['git','show',base+':'+str(src)])).hexdigest()==p['sha256']
assert len(rd(s/'changed_inputs.csv'))==10
assert {i['path'] for i in rd(w/'INPUT_DELTA.csv') if i['change']=='CHANGED'}=={i['path'] for i in rd(s/'changed_inputs.csv')}
assert {i['assignment_id'] for i in rd(s/'six_handover_links.csv')}==set('A6 A7 B6 B7 C2 C3'.split())
assert all(sha(P(i['handover']))==i['sha256'] for i in rd(s/'six_handover_links.csv'))
assert all(sha(P(i['path']))==i['sha256'] for i in rd(w/'FILE_INVENTORY.csv'))
assert 'C2 and C3 remain outstanding' not in (x/'E14.11_slides.json').read_text()
assert 'C4 remains blocked' not in (f/'CLAIMS.csv').read_text()
print('W12-01 PASS. 271 frozen inputs, six handovers, ten deltas, all prior files unchanged.')
approved=by(v/'E14.8_gates_v002.csv','gate')
gates=by(x/'E14.11_gates.csv','gate')
assert len(gates)==14 and gates.keys()==approved.keys()
acts=by(q/'Partner_Release_v005/RIGHTS_v002.csv','act')
for k,r1 in gates.items():
    for field,field2 in [('proposed_owner','accountable'),('reserved_acts','rights_v002'),('activity_ids','activity_ids'),('depends_on','depends_on'),('design_limit_only','proposed_step_ceiling_CNY'),('cumulative_design_only','proposed_cumulative_CNY'),('design_hours_only','proposed_h')]:
        assert r1[field]==approved[k][field2],(k,field)
    assert 'Q01' in r1['entry'] and 'Q11' in r1['entry']
    assert all(acts[z]['default_state']=='WITHHELD' for z in r1['reserved_acts'].split('|'))
assert 'A07' not in gates['G3']['reserved_acts'] and 'A07' in gates['S2']['reserved_acts']
assert 'B05' not in gates['S2']['c4_metrics'] and 'B05' in gates['S3']['c4_metrics']
assert 'independent Quality' in gates['G3']['evidence'] and 'Signed S3' in gates['S4']['evidence']
print('W12-02 PASS. 14 gates match v006, reserved acts withheld. S2 cannot earn B05.')
for name in ['sequence_checks','admission']:
    subprocess.run([sys.executable,'-B',str(f/'MODELS'/(name+'.py'))],check=True)
assert len(rd(s/'sequence_tests.csv'))==90 and len(rd(s/'admission_tests.csv'))==85
assert [z['test'] for z in rd(w/'INTEGRATION_TESTS.csv')]==[z['test'] for z in rd(s/'sequence_tests.csv')[:24]]
assert 'No automatic termination' in rd(x/'E14.11_review.csv')[-1]['expiration']
assert 'two independent recurring' in rd(f/'DECISIONS.csv')[-1]['reversal_condition']
print('W12-03 PASS. Snapshot, stop and higher owner tests reproduced.')
for mode,n in [('cash',486),('event',576)]:
    rows=rd(x/('E14.12_'+mode+'_template.csv'))
    assert len(rows)==n and all(y['credit']=='WITHHELD' for y in rows)
    combos={(y['sequence_id'],y['scenario'],y['path']) for y in rows}
    assert len(combos)==(54 if mode=='cash' else 45)
    assert ('NONE','REF','SQ') in combos if mode=='cash' else 'NONE' not in {z[0] for z in combos}
print('W12-04 PASS. Six sequences, 54 comparison cells, 486 cash buckets. NONE has no new duty.')
for p in f.rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        assert path.startswith('https://') or (p.parent/path).is_file(),(p,path)
for p in f.rglob('*.csv'):
    rows=list(csv.reader(io.StringIO(p.read_text(encoding='utf-8-sig'))))
    assert all(len(rr)==len(rows[0]) for rr in rows),p
sources=by(f/'SOURCES.csv','source_id')
claims=by(f/'CLAIMS.csv','claim_id')
assumptions=by(f/'ASSUMPTIONS.csv','assumption_id')
kpis=by(x/'E14.10_dictionary.csv','metric_id')
assert len(kpis)==41 and sum(y['observed_status']=='Unknown' for y in kpis.values())==39
assert len(claims)==18 and len(assumptions)==8 and len(sources)==31
assert claims['C4-CLM-014']['inference_status']=='CONTRADICTED'
for rec in sources.values():
    if rec['url']:assert rec['publication_date']<='2026-12-19'
    if rec['local_path']:assert P(rec['local_path']).exists(),rec
for path in [*x.glob('*.csv'),*f.glob('*.csv')]:
    for row in rd(path):
        for key in ('metric_ids','metrics','c4_metrics','leading_metrics','lagging_metrics','metric_id'):
            for tok in row.get(key,'').split():assert tok in kpis or 'C4-'+tok in kpis,(path,tok)
        for val in row.values():
            for code in re.findall(r'C4-(?:CLM-\d{3}|SRC-\d{2}|ASM-\d{3})',val):assert code in (sources|claims|assumptions),(path,code)
screen=rd(x/'E14.12_B_population.csv')
assert len(screen)==45 and all(rec['G09_release']=='NO' for rec in screen)
assert Counter(y['approved_GB2'] for y in screen)=={'CONDITIONAL':38,'EXCLUDE':7}
flows=rd(x/'E14.12_annual_sensitivities.csv')
assert len(flows)==168
def factor(rate,when):return (1+rate)**(-(when-date(2026,12,19)).days/365)
for y in flows:
    df=factor(float(y['rate']),date.fromisoformat(y['date']))
    assert math.isclose(df*float(y['incremental_FCFF']),float(y['pv']),rel_tol=1e-10,abs_tol=1e-9)
parity=rd(x/'E14.10_thresholds.csv')
assert len(parity)==40
for y in parity:
    rate=float(y['rate'])
    pv=sum(factor(rate,date(n,12,31)) for n in range(int(y['start']),int(y['finish'])+1))
    v0=(100*(1+factor(rate,date(2027,12,31))) if y['driver'].startswith('A') else 1e6)/pv
    assert math.isclose(v0,float(y['threshold_at_equality']),rel_tol=1e-11) and int(v0)+1==int(y['strict_whole_units'])
assert len(rd(s/'public/PUBLIC_CHECKS.csv'))==12
assert all(sha(p)==sha(a/p.relative_to(f)) for p in [s/'public/PUBLIC_CHECKS.csv',x/'E14.12_B_evidence.csv',x/'E14.12_B_population.csv',x/'E14.10_A_baseline.csv'])
for p in [f/'MODELS/C4_measurement.xlsx',f/'C4_decision.pptx']:
    with zipfile.ZipFile(p) as arc:
        assert arc.testzip()==None and all(b'TargetMode="External"' not in arc.read(n) for n in arc.namelist() if n.endswith('.rels'))
deck=json.loads((s/'presentation_checks.json').read_text())
assert sha(f/'C4_decision.pptx')==deck['finalSha256'] and not deck['presentationLayout']['finding_count']
book=runpy.run_path(str(q/'Partner_Release_v003/verify.py'))['sheets'](f/'MODELS/C4_measurement.xlsx')
assert len(book)==8 and sum(bool(c[2]) for sh in book.values() for c in sh.values())==240
assert book['Case']['B25'][0]=='Hold' and book['Case']['B39'][0]==book['Case']['B40'][0]=='Withheld'
assert all(c[1]!='e' for sh in book.values() for c in sh.values())
assert all(book['Metrics']['A'+str(i)][0]==k for i,k in enumerate(kpis,5))
tests=rd(s/'workbook_tests.csv')
assert len(tests)==48 and all(k['result']=='PASS' and k['authority']==k['credit']=='Withheld' for k in tests)
assert [y['test'] for y in tests[:20]]==[y['test'] for y in rd(w/'MODEL_TESTS.csv')]
assert len(rd(h/'CALC_REPLAY.csv'))==9 and all(i['value_differences']=='0' for i in rd(h/'CALC_REPLAY.csv'))
assert Counter(zz['assessment'] for zz in rd(h/'TRANSFER_TESTS.csv'))=={'PASS':45,'UPSTREAM LIMIT':3}
assert all(by(s/'admission_tests.csv','test')[z['case']]['observed']=='HOLD' for z in rd(h/'TRANSFER_TESTS.csv') if z['assessment']=='UPSTREAM LIMIT')
print('W12-05 PASS for research design only. 240 formulas, 48 workbook outcomes, 9 Calc replays and 3 upstream exceptions held independently.')
print('All five findings retested. No external authority, realized value, GC2 approval or D1 release.')
