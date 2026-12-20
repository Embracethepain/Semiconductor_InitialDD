"""Reconcile the submitted static evidence package. Run Python 3 without -O."""
from pathlib import Path
from collections import Counter
import csv, subprocess, hashlib, re, sys, shutil
if not __debug__:
    raise SystemExit('Run without -O')
home=Path(__file__).resolve().parent
def read(name):
    with open(home/name,encoding='utf-8-sig',newline='') as inp:
        rr=csv.DictReader(inp)
        assert len(rr.fieldnames)==len(set(rr.fieldnames)), name
        d=list(rr)
        for a in d:
            assert None not in a and None not in a.values(),name
            if (home/name).is_relative_to(home):
                assert not any(v.startswith(('=','+','-','@')) for v in a.values()),name
        return d
def ids(rows,key,n):
    out={x[key] for x in rows}
    assert '' not in out and len(out)==len(rows)==n,(key,len(out),len(rows))
    return out
def tokens(s):
    return set(s.split('|'))-{''}
def table(k):
    return read('EXHIBITS/E'+k+'.csv')
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
claims=read('CLAIMS.csv')
sources=read('SOURCES.csv')
cids=ids(claims,'claim_id',79)
sids=ids(sources,'source_id',94)
short=ids(sources,'short_key',94)
aids=ids(read('ASSUMPTIONS.csv'),'assumption_id',10)
assert all(x['source_locator'] and x['supporting_evidence'] and x['source_ids'] and x['limitations'] and not x['accepted_version'] for x in claims)
assert all(x['page_or_section'] and x['issuer'] and x['title'] and (x['url'] or x['local_path']) for x in sources)
assert len([x for x in sources if x['access_status'] not in ['INDEX_ONLY','RELEASE_CONTROL']])==83
for x in sources:
    if x['access_status']=='RELEASE_CONTROL':continue
    for ds in re.findall(r'20\d\d-\d\d-\d\d',x['publication_date']):
        assert ds<='2026-12-19',(x['short_key'],ds)
    assert x['access_date']=='2026-12-20'
    if x['access_status']!='INDEX_ONLY':
        assert re.fullmatch('[a-f0-9]{64}',x['sha256_retrieved_or_note']),x['short_key']
for folder in [home,home/'EXHIBITS',home/'MODELS']:
    for f in folder.glob('*.csv'):
        for row in read(f):
            for col,valid in [('claim_ids',cids),('source_ids',sids),('control_source_ids',sids),('counterevidence_ids',cids|sids),('origin_source_ids',sids),('assumption_ids',aids)]:
                other=tokens(row.get(col,''))-valid
                assert not other,(f,col,other)
            if folder.name=='EXHIBITS':
                assert all(row[k] for k in ('claim_ids','assumption_ids','source_ids')),f
print('PASS evidence IDs, metadata, source origins, ISO publication screen and row references')
pop=table('9.5_population')
pop_ids=ids(pop,'opportunity_id',45)
projects=[k for r in pop for k in r['projects'].split('|')]
assert len(projects)==len(set(projects))==46
assert [r['opportunity_id'] for r in pop if '|' in r['projects']]==['B4a-OPP-003']
assert Counter(r['model_entry'] for r in pop)=={'CONDITIONAL':38,'EXCLUDE':7}
assert all(x['B6_import']=='NO' for x in pop)
assert Counter(x['B4b_scope'] for x in pop)=={'Full':5,'Reserve':3,'Carry only':37}
for x in table('9.5_funnel'):
    assert sum(int(x[k]) for k in ['passed','conditional_or_held','failed_or_excluded','unknown'] if x[k]!='N/A')==int(x['count'])
cases=table('9.5_data')
watch=ids(cases,'opportunity_id',8)
assert watch=={x['opportunity_id'] for x in pop if x['B4b_scope']!='Carry only' and x['B4a_decision']=='HOLD'}
assert [x['opportunity_id'][-3:] for x in cases]==['019','001','008','009','031','020','015','007']
for k in ['9.4_data','9.4_roles','9.4_jurisdictions','9.6_data','9.6_discovery','9.6_validation']:
    assert watch==ids(table(k),'opportunity_id',8)
edges=table('9.4_edges')
ids(edges,'edge_id',43)
assert Counter(r['line'] for r in edges)=={'solid':30,'dashed':5,'?':8}
assert {r['opportunity_id'] for r in edges if r['line']=='?'}==watch
gates=table('9.5_gates')
assert len(gates)==64
for r in cases:
    sub=sorted((g for g in gates if g['opportunity_id']==r['opportunity_id']),key=lambda g:g['gate_id'])
    assert [g['gate_id'] for g in sub]==['G%02d'%j for j in range(1,9)]
    assert ''.join(g['rating'] for g in sub)==r['G01_to_G08']
    old=next(x for x in pop if x['opportunity_id']==r['opportunity_id'])
    assert ''.join(g['previous_B4a'] for g in sub[:4])==old['B4a_vector']
    assert all(g['rating']!='P' for g in sub[4:])
assert [(g['opportunity_id'][-3:],g['gate_id']) for g in gates if g['rating']=='P']==[('019','G04'),('008','G04'),('015','G04')]
print('PASS 46 projects, 45 purchases, 38 holds, 7 exclusions, 8 rechecks, 64 ratings, 43 relationships')
req=table('9.6_data')
links=table('9.6_links')
mapping={x['requirement_test_id']:x['opportunity_id'] for x in req}
assert len(mapping)==8
ids(links,'link_id',9)
for x in links:
    assert x['status']=='CONDITIONAL' and x['opportunity_id']==mapping[x['parent_test_id']]
    assert all(x[k]=='Unknown' for k in ('direction_A_to_B_net_Gbps','direction_B_to_A_net_Gbps','span_km','latency_us_one_way','residual_net_Gbps','buyer','incremental_accessible_units'))
assert Counter(x['opportunity_id'] for x in links)==Counter(list(watch)+['B4a-OPP-001'])
for x in req:
    assert x['classification']=='CONDITIONAL' and x['release']=='HOLD'
    assert all(x[k]=='Unknown' for k in ['actual_component_PO','confirmed_overlap_modules','share_low_pct','share_high_pct','net_accessible_modules','net_ASP_per_accepted_module_low','net_ASP_per_accepted_module_high','approved_part_rev','need_date'])
exc=table('9.6_exclusions')
ids(exc,'exclusion_id',14)
assert all(x['opportunity_id'] in watch and x['classification']=='EXCLUDE' for x in exc)
assert not table('9.6_include')
assert (home/'EXHIBITS/E9.6_include.csv').read_bytes().splitlines()[0]==(home/'EXHIBITS/E9.6_data.csv').read_bytes().splitlines()[0]
print('PASS 9 non-additive link checks, 14 scoped child negatives, 0 import rows')
subprocess.run([sys.executable,str(home/'MODELS/recalculate.py')],check=True)
root=home.parents[2]
control=root/'05_Quality_Control'
if (control/'INPUTS_B4b_v001.csv').exists():
    released={a['path']:a['sha256'] for a in read(control/'INPUTS_B4b_v001.csv')}
    assert released=={a['release_path']:a['sha256'] for a in read('INPUTS.csv')} and len(released)==85
    for k,d in released.items():
        assert sha(root/k)==d,k
    for k in ['CLAIMS','ASSUMPTIONS','DECISIONS','SOURCES']:
        schema=list(read(control/'Release_A5a_B4b_v001/B4b'/(k.lower()+'.csv'))[0])
        assert list(read(k+'.csv')[0])[:len(schema)]==schema
    pre=root/'02_Research/B4a/v001/EXHIBITS'
    original={r['opportunity_id']:r for r in read(pre/'E9.2_keys.csv')}
    assert set(original)==pop_ids
    for r in pop:
        x=original[r['opportunity_id']]
        assert r['projects']==x['projects'] and r['B4a_decision']==x['decision']
        assert r['B4a_vector']==''.join(x['G0'+str(i)] for i in range(1,5))
        assert x['claim_ids']==r['inherited_claim_ids']
    for r,q in zip(table('9.5_funnel'),read(pre/'E9.2_data.csv')):
        assert [r[k] for k in ('count','passed','conditional_or_held','failed_or_excluded')]==[q[k] for k in ('denominator','passed','conditional_hold','fail')]
        assert r['unknown']==q['unknown_hold'] or r['test']=='decision'
    print('PASS 85 released input hashes, four ledger schemas, original keys, decisions, gate vectors and funnel')
else:
    print('SKIP release comparison outside project. The authenticated project is required for this check.')
for folder in [home,home/'EXHIBITS',home/'MODELS']:
    for path in folder.glob('*.md'):
        for dest in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
            if not dest.startswith(('http','#')):
                assert (path.parent/dest.split('#')[0]).is_file(),(path,dest)
pdf=home/'EXHIBITS/B4b_Slide9_and_dossiers.pdf'
if shutil.which('pdfinfo'):
    info=subprocess.check_output(['pdfinfo',str(pdf)]).decode()
    assert re.search(r'Pages:\s+7\b',info)
    print('PASS seven-page exhibit PDF and local document links')
from xml.etree import ElementTree as elem
from zipfile import ZipFile
with ZipFile(home/'EXHIBITS/B4b_review.xlsx') as z:
    assert z.testzip() is None
    assert not any('externallinks' in x.lower() or 'vbaproject' in x.lower() for x in z.namelist())
    assert all(b'TargetMode="External"' not in z.read(x) for x in z.namelist() if x.endswith('.rels'))
    for i,expected in enumerate([14,49,68,47,13,12,83,98],1):
        tree=elem.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
        assert not tree.findall('.//{*}c[@t="e"]')
        assert len(tree.findall('.//{*}row'))==expected
        f={c.get('r'):c.findtext('{*}v') for c in tree.findall('.//{*}c') if c.find('{*}f') is not None}
        assert len(f)=={1:5,6:24}.get(i,0)
        if i==1:
            assert [int(f[k+'4']) for k in 'BCDEF']==[46,45,38,7,0]
        if i==6:
            for j,row in enumerate(read('MODELS/structural.csv'),5):
                for k,field in [('D','payload_each_direction_Gbps'),('H','lines_each_path'),('J','positions_all_paths')]:
                    assert int(f[k+str(j)])==int(row[field])
print('PASS 8 worksheets, 29 cached formulas, 0 error cells or external dependencies')
if (home/'SHA256SUMS.txt').exists():
    for line in (home/'SHA256SUMS.txt').read_text().splitlines():
        h,f=line.split('  ',1)
        assert sha(home/f)==h,f
    print('PASS file integrity')
