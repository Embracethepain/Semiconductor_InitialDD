"""Independent, offline checks for B2 v001. Run with Python 3. No spreadsheet runtime required."""
from pathlib import Path
from datetime import date
import csv, re, zipfile, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent
def read(p):
    with (root/p).open(encoding='utf-8-sig',newline='') as h:
        rows=list(csv.DictReader(h))
    assert rows and all(None not in r and None not in r.values() for r in rows),p
    return rows
def keyed(f,k):
    rs=read(f+'.csv')
    d={r[k]:r for r in rs}
    assert '' not in d and len(d)==len(rs),f
    return d
sources=keyed('SOURCES','source_id')
claims=keyed('CLAIMS','claim_id')
assumptions=keyed('ASSUMPTIONS','assumption_id')
def members(r,k,d):
    ids=set(r[k].split('|'))
    assert ids<=d.keys(),(k,ids-d.keys())
    return ids
for key,r in sources.items():
    assert r['page_or_section'] and r['issuer'] and r['title']
    if r['primary_or_secondary']=='CONTROL':
        assert r['local_path']
        continue
    assert r['url'].startswith('http')
    assert all(v=='Unknown' or v<='2026-12-19' for v in (r['publication_date'],r['event_date'])),key
    assert r['publication_date']!='Unknown' or r['event_date']!='Unknown'
for r in claims.values():
    members(r,'source_ids',sources)
    if r['counterevidence_ids']: members(r,'counterevidence_ids',claims)
    assert r['claim'] and r['supporting_evidence'] and r['limitations']
    assert r['inference_status'] in ('SUBSTANTIATED','CONDITIONAL','CONTRADICTED','INSUFFICIENT')
    assert r['evidence_class'] in ('VERIFIED_FACT','SUPPORTED_INFERENCE','WORKING_HYPOTHESIS','MODEL_ASSUMPTION','UNKNOWN')
for r in assumptions.values():
    members(r,'source_ids',sources)
    members(r,'claim_ids',claims)
    if not r['value']:assert r['unknown_reason']
ex={}
for p in (root/'EXHIBITS').glob('*.csv'):
    ex[p.stem.split('_',1)[1]]=rows=read(p)
    for r in rows:
        c=members(r,'claim_ids',claims)
        members(r,'assumption_ids',assumptions)
        s=members(r,'source_ids',sources)
        assert s==set().union(*(set(claims[i]['source_ids'].split('|')) for i in c)),p.name
assert {k:len(v) for k,v in ex.items()}==dict(segments=11,applications=14,modes=6,edges=14,gates=9,benchmarks=12,record_requirements=12)
for r in ex['segments']:
    assert r['rating'] in 'CUX'
    if r['rating']!='X':assert r['actual_buyer']=='Unknown' and r['incremental']==r['edge']=='U'
    if 'X' in [r[f] for f in ('fit','access','incremental')]:assert r['rating']=='X'
assert all(r['line']=='Dashed' for r in ex['edges'] if r['kind'].startswith('Generic'))
print(len(sources),'sources and controls,',len(claims),'claims,',len(assumptions),'assumptions,',sum(len(x) for x in ex.values()),'exhibit rows. IDs and dates pass.')
with zipfile.ZipFile(root/'MODELS/B2_buyer_tests.xlsx') as z:
    assert z.testzip() is None
    tabs=ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet')
    strings=[''.join(x.itertext()) for x in ET.fromstring(z.read('xl/sharedStrings.xml'))]
    data={};formulas=0
    for i,tab in enumerate(tabs,1):
        tree=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        d=data[tab.get('name')]={}
        for el in tree.findall('.//{*}c'):
            typ=el.get('t');v=el.findtext('{*}v')
            assert typ!='e'
            if el.find('{*}f') is not None:
                formulas+=1
                assert v is not None
            if typ=='s':v=strings[int(v)]
            d[el.get('r')]=v
    assert len(data)==9 and formulas==135
    campus=data['Campus cost']
    for key in ['C17','C18','C19','C20']:assert campus[key]=='Unknown'
    for key in ['C6','E6','C7','C8']+[x+str(y) for x in 'CDEFG' for y in (11,12,13)]:assert campus.get(key) is None
    buyer=data['Buyer cost']
    for k in ('C6','C7','C38','G11','G12'):assert buyer[k]=='Unknown'
    for k in ['C8','E8']+[x+str(y) for x in 'CDEFG' for y in [16,17,18,20,21,22,26,28,29,30]]+[x+str(y) for x in 'CDE' for y in (11,12)]:assert buyer.get(k) is None,k
    assert int(buyer['G8'])==1 and int(buyer['B11'])==4 and int(buyer['B12'])==2
    assert float(buyer['G36'])==(date(2032,1,1)-date(2027,1,1)).days*24/1000==43.824
    links=data['Link cases']
    for i,r in enumerate(ex['benchmarks'],6):
        plugs=int(r['hot_paths'])*2*800//int(r['line_Gbps'])
        assert plugs==int(r['modules'])==int(links['I'+str(i)])
        assert int(r['propagation_only_RTT_us'])==10*int(r['route_km'])==int(links['L'+str(i)])
        w=r['max_W_per_module']
        if w=='Unknown': assert links['K'+str(i)]==r['module_ceiling_W']=='Unknown'
        else: assert plugs*float(w)==float(links['K'+str(i)])==float(r['module_ceiling_W'])
    for i,r in enumerate(ex['segments'],6):
        assert data['Segments']['A'+str(i)]==r['segment_id']
        assert data['Segments']['H'+str(i)]==dict(C='Conditional',U='Unknown',X='Unattractive')[r['rating']]
    assert set(r for k,r in data['Evidence'].items() if k.startswith('A') and k[1:].isdigit() and int(k[1:])>=6 and r)==set(sources)
print('Workbook passes. Nine sheets, 135 formulas with cached results, no cell errors, all commercial inputs cleared.')
assert (date(2027,12,31)-date(2026,12,19)).days==377
assert round(1401.0-288.5,1)==1112.5 and round(4337.9-501.0,1)==3836.9
assert round(1.13*8*10,1)==90.4 and round(28-24.8,1)==3.2
assert len(read('INPUT_REVIEW.csv'))==30
print('Independent arithmetic passes.')
if (root/'REPORT.md').is_file():
    t=(root/'REPORT.md').read_text()
    b,s=t.split('## Sources\n',1)
    used={i.strip() for m in re.findall(r'\[([\d, ]+)\]',b) for i in m.split(',')}
    refs=dict(re.findall(r'^\[(\d+)\] (.*)$',s,re.M))
    assert used==set(refs),(used-set(refs),set(refs)-used)
    for k,v in refs.items():
        assert any(r['url'] and r['url'] in v for r in sources.values()),(k,v)
    for p in root.rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
            if not link.startswith(('http','#')):assert (p.parent/link.split('#')[0]).exists(),(p.name,link)
    print(len(refs),'unique report citations resolve to registered original URLs. Local links pass.')
