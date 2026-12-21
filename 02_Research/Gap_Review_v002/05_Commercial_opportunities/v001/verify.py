"""Read-only checks on the delivered review. Run python3 verify.py after unpacking."""
from pathlib import Path
import sys, csv, hashlib, zipfile, xml.etree.ElementTree as ET
from collections import Counter, defaultdict
sys.dont_write_bytecode=True
from sizing import calc, envelope
root=Path(__file__).resolve().parent
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.DictReader(f))
    assert rows and all(None not in row and all(x and x.strip() for x in row.values()) for row in rows),p
    return rows
def ex(n):
    return read(next((root/'EXHIBITS').glob(str(n).zfill(2)+'_*.csv')))
def unique(arr, name):
    v=[s[name] for s in arr]
    assert len(v)==len(set(v)),name
    return set(v)
sources=read(root/'SOURCES.csv')
ids=unique(sources,'source_id')
claims=read(root/'CLAIMS.csv')
cids=unique(claims,'claim_id')
j=ex(19)
assert Counter((r['claim_id'],r['source_id']) for r in j)==Counter((r['claim_id'],i) for r in claims for i in r['source_ids'].split('|'))
assert all(s['access']=='2026-12-21' for s in sources)
assert next(s['sha256'] for s in sources if s['source_id']=='CALC')==hashlib.sha256((root/'sizing.py').read_bytes()).hexdigest()
for p in root.rglob('*.csv'):
    for row in read(p):
        for field in ('source_ids','source_id'):
            if field in row:assert set(row[field].split('|'))<=ids,(p, row[field])
        assert all(not s.startswith(('=', '@', '+', '-')) for s in row.values()),p
print(len(cids),'main claims,',len(ids),'source IDs,',len(j),'claim-source links')
u,p=ex(1),ex(2)
keys=unique(u,'key')
assert keys=={'B4a-OPP-%03d'%i for i in range(1,47) if i!=4}
assert unique(p,'project_id')=={'B4a-PROJ-%03d'%i for i in range(1,47)}
assert Counter((x['project_id'],x['key']) for x in p)==Counter((q,r['key']) for r in u for q in r['project_ids'].split('|'))
assert next(x['key'] for x in p if x['project_id'].endswith('-004'))=='B4a-OPP-003'
assert {x['key'][-3:] for x in u if x['historical_flag']=='EXCLUDE'}==set('006 011 012 013 029 032 041'.split())
cond={r['key'] for r in u if r['historical_flag']=='CONDITIONAL'}
assert all(x['historical_G09']=='NO' and x['complete_purchase_key']=='NO' for x in u)
assert len(cond)==38 and sum(x['review']!='screen' for x in u)==8
assert len(ex(3))==11 and len(ex(4))==14
assert len(unique(ex(5),'claim_id'))==38
print('46 projects, 45 keys, 38 conditional, 7 exclusions, 8 detailed, 0 G09')
assert len(ex(9))==9 and all(r['rank']=='No defensible rank' for r in ex(9))
gs=ex(8)
assert len(unique(gs,'claim_id'))==312 and {g['key'] for g in gs}==cond
scopes=Counter((x['key'],x['link']) for x in ex(10))
assert len(scopes)==39 and set(scopes.values())=={1}
for k,l in scopes:
    assert sorted(g['gate'] for g in gs if (g['key'],g['link'])==(k,l))==['G%02d'%i for i in range(1,9)]
assert {r['link'] for r in ex(10) if r['key'].endswith('001')}=={'B4b-LNK-001-A','B4b-LNK-001-B'}
assert all(r['total_additional_pairs']==r['binding_state']=='Unknown' for r in ex(10))
assert Counter(r['link'] for r in ex(11))==Counter({r['link']:6 for r in ex(9)})
assert len({(r['link'],r['direction'],r['state_family']) for r in ex(11)})==54
assert len(ex(13))==10 and len(ex(14))==1 and ex(14)[0]['units_pairs']=='Unknown'
assert len(ex(15))==28 and len(ex(16))==6 and len(ex(17))==5 and len(ex(18))==62
assert {r['brief'] for r in ex(16)}=={r['id'] for r in ex(15) if not r['id'].startswith('T')}==set('B01 B02 B03 B04 B09 P02'.split())
assert sum(len(r['crosswalk_recomputed'].split('|')) for r in ex(16) if r['crosswalk_recomputed']!='None')==9
assert len(ex(21))==30 and len(ex(22))==19
assert {r['parent_claim'] for r in ex(21)}<=cids
ted=ex('05a')
assert all(r['published']<='2026-12-19' for r in ted)
assert {r['notice'] for r in ted if r['use']=='procedure match'}=={'272564-2024','537336-2024'}
print('39 scopes, 312 gate rows, 54 state checks, six brief joins, TED identifiers OK')
tests=ex(12)
for r in tests:
    n=calc(0,0,r['net_Gbit_s'],0,r['nominal_Gbit_s'],r['utilization_fraction'])[2][-1]
    assert n==int(r['expected_pairs'])==int(r['whole_pairs']) and 2*n==int(r['two_ends_if_one_unregenerated_span'])
assert calc(0,0,'116',0,400,'0.29')[2][-1]==1
assert calc(0,0,'116.000001',0,400,'0.29')[2][-1]==2
assert calc(100,10,5,120,400,'0.29')[2]==(0,0,0)
assert envelope([(120,100,2,100,400,'0.29'),(90,5,26,100,400,'0.29')])==(1,1,0,2)
assert envelope([(0,0,116,0,400,'0.29')]*2)==(0,0,1,1)
for bad in [('',1),('-1',1),('10','1.1'),('10',0),(116.0,1),(None,1)]:
    try:calc(0,0,bad[0],0,400,bad[1])
    except (ValueError,LookupError):continue
    raise AssertionError('invalid sizing input admitted')
print('Exact boundary, spare, shared pair envelope and invalid-input controls OK')
wb=root/'Decision_tables.xlsx'
if wb.exists():
    with zipfile.ZipFile(wb) as z:
        assert z.testzip() is None
        files=[f for f in z.namelist() if f.startswith('xl/tables/table') and f.endswith('.xml')]
        assert len(files)==7
        for i,v in enumerate([len(ex(15)),len(u),len(ex(5)),len(ex(6)),len(gs),len(ex(17)),len(sources)],1):
            t=ET.fromstring(z.read('xl/tables/table%d.xml'%i))
            assert t.find('{*}autoFilter') is not None
            assert t.attrib['ref'].endswith(str(v+5))
            sh=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
            assert not any(c.get('t')=='e' for c in sh.findall('.//{*}c'))
        assert b'OPP-019' in z.read('xl/worksheets/sheet3.xml')
    print('Seven workbook tables, row counts, filters, no cell error values')
if (root/'SHA256SUMS.txt').exists():
    for line in (root/'SHA256SUMS.txt').read_text().splitlines():
        checksum,file=line.split('  ',1)
        assert hashlib.sha256((root/file).read_bytes()).hexdigest()==checksum,file
    print('Package checksums OK')
