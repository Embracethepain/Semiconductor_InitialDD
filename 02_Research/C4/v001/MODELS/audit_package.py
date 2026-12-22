"""Validate C4 cross-references, CSVs, financial exhibits and handoff files."""
from pathlib import Path
import math, csv, re,hashlib,zipfile,json,collections
from openpyxl import load_workbook
p=Path(__file__).resolve().parents[1]
def read(n):
    with open(p/n,encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def sha(f): return hashlib.sha256(f.read_bytes()).hexdigest()
for f in p.rglob('*.md'):
    for path in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if not path.startswith('http'):assert (f.parent/path).is_file(),(f,path)
for f in p.rglob('*.csv'):
    rows=list(csv.reader(f.open(encoding='utf-8-sig')))
    assert rows and all(len(r)==len(rows[0]) for r in rows),f
    assert all(not c.startswith(('=','+','@')) for r in rows for c in r),f
for v in read('INPUTS.csv'):
    f=p.parents[2]/v['project_relative_path']
    assert sha(f)==v['sha256']
for v in read('SOURCES.csv'):
    if v['local_path']:assert (p.parents[2]/v['local_path']).exists()
    if v['url']:assert v['publication_date']<='2026-12-19'
ids=set()
for f,field in [('CLAIMS','claim_id'),('ASSUMPTIONS','assumption_id'),('SOURCES','source_id'),('DECISIONS','decision_id'),('EXHIBITS/E14.10_dictionary','metric_id')]:
    rows=read(f+'.csv');new=set(r[field] for r in rows)
    assert len(new)==len(rows)
    ids.update(new)
for f in list(p.rglob('*.csv'))+list(p.rglob('*.md')):
    for i in re.findall(r'C4-(?:CLM-\d{3}|SRC-\d{2}|ASM-\d{3}|[ABFC]\d{2})\b',f.read_text(encoding='utf-8-sig')):
        assert i in ids,(i,f)
for f in p.glob('EXHIBITS/*.csv'):
    for v in read(f):
        for key in ['c4_metrics','metric_ids','metrics','metric_id','leading_metrics','lagging_metrics']:
            if key in v:
                for token in v[key].split():assert token in ids or 'C4-'+token in ids,(f,token)
        assert any(k in v and 'C4-CLM-' in v[k] for k in ['claim_ids','c4_claim_id']),f
        assert any(k in v and len(v[k]) for k in ['source_ids','c4_source_id']),f
flows=collections.defaultdict(list)
for r in read('EXHIBITS/E14.12_annual_sensitivities.csv'):flows[r['rate'],r['test']].append(float(r['pv']))
assert len(flows)==28
for (r,n),v in flows.items():
    assert len(v)==6
    if n.startswith('B '):assert abs(math.fsum(v))<1e-8
x=load_workbook(p/'MODELS/C4_measurement.xlsx',data_only=True)
assert len(x.worksheets)==7 and x['Review']['B16'].value=='Hold' and x['Review']['B10'].value==0
assert not any(c.data_type=='e' for s in x for row in s for c in row)
for s in ('Cash','Laser','Case'):
    assert x[s]['B7'].value is None
assert len(read('REVIEW/workbook_tests.csv'))==12
assert all(v['result']=='PASS' for v in read('REVIEW/workbook_tests.csv'))
check=json.loads((p/'REVIEW/presentation_checks.json').read_text())
assert check['finalSha256']==sha(p/'C4_decision.pptx')
with zipfile.ZipFile(p/'C4_decision.pptx') as z:
    assert z.testzip()==None
    for i in range(1,6):assert b'<a:tbl>' in z.read('ppt/slides/slide%d.xml'%i)
print('Passed project input hashes, public cutoff, Markdown links, tabular integrity, KPI and claim links, 28 isolated annual schedules, delivered workbook and five editable slides.')
