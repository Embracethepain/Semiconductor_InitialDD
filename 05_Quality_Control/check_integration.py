"""Reproduce the v001 management review checks. No network, writes or release authority."""
import csv
import hashlib
import re
import zipfile
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from xml.etree import ElementTree as ET

if not __debug__:
    raise RuntimeError("Run without -O so assertions are active")
q = Path(__file__).resolve().parent
root = q.parent
reg = root / '03_Registers'


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        rows = list(csv.DictReader(f, strict=True))
    assert rows and all(None not in row and None not in row.values() for row in rows), path
    return rows


def by(path, key):
    rows = read(path)
    index = {r[key]: r for r in rows}
    assert '' not in index and len(index) == len(rows), path
    return index


def folder(a):
    return root / '02_Research' / a / 'v001/repository'


def table(a, name):
    return read(folder(a) / 'data' / (name + '.csv'))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def ids(s):
    return set(s.split('|')) - {''}


def formulas(a, n):
    with zipfile.ZipFile(next(folder(a).glob('*.xlsx'))) as z:
        xml = ET.fromstring(z.read(f'xl/worksheets/sheet{n}.xml'))
        cells = xml.findall('.//{*}c')
        assert not any(c.get('t') == 'e' for c in cells)
        return {c.get('r'): c.findtext('{*}f') for c in cells if c.find('{*}f') is not None}


for row in read(q / 'A1_B1_RECEIPTS.csv'):
    assert sha(root / row['repository_path']) == row['repository_sha256']
submitted = set()
for a in ('00', 'A1', 'B1'):
    key = 'ID' if a == '00' else 'Claim ID'
    cl = table(a, 'E00.4_Claims' if a == '00' else 'Claims')
    assert len({r[key] for r in cl}) == len(cl)
    submitted.update(r[key] for r in cl)
    if a == '00':
        continue
    sources = {r['Source ID'] for r in table(a, 'Sources')}
    for r in cl:
        assert set(s.strip() for s in r.get('Source IDs', r.get('Source ID')).split(',')) <= sources
    for p in (folder(a) / 'data').glob('*.csv'):
        assert set(re.findall(a + r'-CLM-\d+', p.read_text())) <= submitted, p

# Verify the baseline at its original publication, separately from current register links.
archive = q / 'History/bad4f34'
prior = archive / '03_Registers'
assert sha(prior / 'CLAIM_REGISTER.csv') == 'fa4aeb3fa5c8c48971e4e35d8bf96f42307e490402acb5457ddd56c2b3feff1d'
historical = by(prior / 'CLAIM_REGISTER.csv','claim_id')
ledger = by(reg / 'CLAIM_REGISTER.csv', 'claim_id')
src = by(reg / 'SOURCE_REGISTER.csv', 'source_id')
asm = by(reg / 'ASSUMPTION_REGISTER.csv', 'assumption_id')
disposition = by(q / 'CLAIM_DISPOSITIONS.csv', 'claim_id')
assert len(submitted) == 225 and submitted == {k for k,r in disposition.items() if r['assignment_id'] in ('00','A1','B1')}
assert set(historical)=={k for k in submitted if disposition[k]['disposition'] not in ('REFERENCE_ONLY','EXCLUDED')}
for k,old in historical.items():
    for field,v in old.items():
        if (k,field) != ('B1-CLM-008','supporting_evidence'):
            assert ledger[k][field]==v,(k,field)
for task in ('A2','B2'):
    submitted.update(by(root/'02_Research'/task/'v001/CLAIMS.csv','claim_id'))
assert len(submitted)==393
for task in ('A3','B3'):
    submitted.update(by(root/'02_Research'/task/'v001/CLAIMS.csv','claim_id'))
assert len(submitted)==549
for task in ('A4','B4a'):
    submitted.update(by(root/'02_Research'/task/'v001/CLAIMS.csv','claim_id'))
assert len(submitted)==792 and set(disposition)==submitted
assert set(ledger) == {k for k, r in disposition.items() if r['disposition'] not in ('REFERENCE_ONLY', 'EXCLUDED')}
assert not {'00-CLM-012','A1-CLM-099'} & set(ledger)
assert set(by(q / 'ORIGINAL_CHECKS.csv','source_id')) == set(by(prior / 'SOURCE_REGISTER.csv','source_id')) <= set(src)
for r in by(prior / 'SOURCE_REGISTER.csv','source_id').values():
    if r['local_path']:
        assert sha(root / r['local_path']) == by(q / 'ORIGINAL_CHECKS.csv','source_id')[r['source_id']]['sha256']
for p in reg.glob('*.csv'):
    for r in read(p):
        for field in ('source_ids','source_id'):
            assert ids(r.get(field,'')) <= set(src), p
        for field in ('claim_ids','counterevidence_ids'):
            assert ids(r.get(field,'')) <= set(ledger), p
        assert ids(r.get('assumption_ids','')) <= set(asm), p
cross = by(q / 'RECONCILIATION.csv','row_id')
assert set(cross) == {f'A1-B0{i}' for i in range(1,9)} | {'COR1','COR2','COR3'}
for r in cross.values():
    assert ids(r['baseline_claims']) | ids(r['additional_claims']) <= submitted
print('PASS   792 claim dispositions, 11 baseline handover rows, current evidence and source links')

flows = {r['metric']: D(r['recalculated_CNY']) for r in read(q / 'G0_SPOT_CHECK.csv') if r['2026_period']=='9M'}
assert flows['Operating cash flow'] - flows['Cash purchases of long-term assets'] == D('-1152431370')
f = {int(r['Data ID'][-2:]): D(r['Value']) for r in table('A1','Checks') if r['Value'] != 'Unknown'}
expected = {
    4:f[1]+f[2]+f[3], 6:round(f[4]/1000)-f[5], 7:f[1]+f[2], 9:f[8]-f[4],
    14:f[12]+f[13], 16:f[14]*f[15], 18:f[16]*f[17], 20:f[16]*f[19],
    22:f[16]*f[21], 23:f[16]-f[18]-f[20]-f[22],
    26:(f[24]*(1+f[25])).quantize(D('1'),rounding=ROUND_HALF_UP),
    28:f[27]-f[26], 30:f[27]/f[29], 35:f[32]+f[33]+f[34]-f[31],
    38:f[36]+f[37], 41:f[39]+f[40], 43:f[1]-f[42], 45:f[44]-f[43]
}
assert {f'C{k+4}' for k in expected} == set(formulas('A1',5))
for k, n in expected.items():
    assert abs(f[k]-n) < D('1e-14'), k
assert f[9]==D('446129845.77') and f[45]==D('808647872.93')
plan = {r['Mandate']:D(r['Full model']) for r in table('00','E00.1_Proceeds')}
assert f[14]==plan['Total'] and f[16]+f[14]*D('.03')==plan['Supply and sales']
assert plan['Strategic investment']==f[14]*D('.15')
assert all(r['Protected units / quarter']=='Unknown' for r in table('A1','E3.1'))
assert all(r['Protected units']=='Unknown' for r in table('A1','Allocation'))
assert all('COUNTIF' in s and 'MIN(' in s and 'Unknown' in s for s in formulas('A1',6).values())
assert (15-8)-(15-10)==2 and (15-10)+2==15-8
print('PASS   Cash proxy, proceeds, 18 A1 calculations, unknown allocations and savings sign example')

for r in table('B1','E8.1 OSNR'):
    x = [D(r[f'Tx {k} dB']) for k in 'ABCDEFG']
    assert [min(x),max(x),max(x)-min(x)] == [D(r[k+' dB']) for k in ('Min','Max','Spread')]
rel = {r['Map ID']:r['Group revenue RMB m'] for r in table('B1','E8.2 Relationships')}
assert [D(rel['R04'+s])-D(rel['R08'+s]) for s in ('','a')] == [D('1112.5'),D('3836.9')]
b = {r['Parameter ID']:r['Value'] for r in table('B1','Baseline')}
assert round((1-D('22088755382.03')/D('41355212182.06'))*100,2)==D(b['B09'])
assert round(D(19086492)/41355212*100,1)==D(b['B25'])
assert round((D('41355212182.06')-D('22088755382.03'))/1000000-D('19086.492'),3)==D('179.965')
modes = {r['Test ID']:r['Application and service'] for r in table('B1','E8.1 Tests')}
assert 'aggregate' in modes['M03'] and 'Native' in modes['M04']
cash = formulas('B1',2)
assert all('B$4-$B$4+1' in cash[cell] for cell in ('B24','B42','B60'))
assert 'B68-MAX(B66:B67)' in cash['B69']
print('PASS   B1 modes, seven anonymous spreads, two channel floors, both gross margins and local cash conventions')

for task, prior in [('A2','A1'),('B2','B1')]:
    entries = by(q / f'INPUTS_{task}_v001.csv','path')
    for rel, r in entries.items():
        p = ((archive if rel.startswith('03_Registers/') else root) / rel).resolve()
        assert p.is_relative_to(root) and sha(p)==r['sha256'], rel
        if p.suffix == '.csv':
            assert not re.search(r'\b(00-CLM-012|A1-CLM-099|A1-SRC-R6|B1-S58|A1-SRC-00|G-ORG-001)\b',p.read_text()),rel
    for a in ('00',prior):
        assert any(p.startswith('02_Research/'+a+'/v001/') for p in entries)
    assert any(p.startswith('01_Prompts/ZJI_DD_'+task+'_') for p in entries)
    included = by(q/'Inputs_v001'/(task+'_claims.csv'),'claim_id')
    assert included == {k:r for k,r in historical.items() if r['assignment_id'] in ('00',prior)}
    print('PASS  ',task,len(entries),'historical launch hashes. Integrity only. Check releases separately.')
