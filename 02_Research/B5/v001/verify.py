"""Validate the B5 v001 dossier, saved workbook and computed evidence tables. No network."""
from pathlib import Path
from xml.etree import ElementTree as XML
from datetime import date
from collections import Counter
import csv, subprocess, sys, json, zipfile, re, hashlib, math, shutil
root = Path(__file__).resolve().parent
def read(name):
    with (root/name).open(encoding='utf-8-sig',newline='') as f:
        rows=list(csv.reader(f))
    assert rows and len(set(rows[0]))==len(rows[0]),name
    assert all(len(row)==len(rows[0]) for row in rows),name
    return [dict(zip(rows[0],row)) for row in rows[1:]]
def exhibit(short):
    return read('EXHIBITS/E10.'+short+'.csv')
def unique(rows,k,n):
    assert len(rows)==len(set(r[k] for r in rows))==n,(k,len(rows))
    return {r[k]:r for r in rows}
def split(v):
    return set(v.split('|'))-{''}
claims=unique(read('CLAIMS.csv'),'claim_id',49)
sources=unique(read('SOURCES.csv'),'source_id',49)
ass=unique(read('ASSUMPTIONS.csv'),'assumption_id',30)
lineage=unique(read('research/LINEAGE.csv'),'inherited_claim_id',115)
partner=unique(exhibit('3_partners'),'partner_id',12)
config=unique(exhibit('1_configurations'),'configuration_id',9)
edges=unique(exhibit('1_edges'),'edge_id',46)
assert sum(r['original_edge_id']=='N/A' for r in edges.values())==14
for f in [*root.glob('*.csv'),*root.glob('EXHIBITS/*.csv'),*root.glob('research/*.csv'),*root.glob('MODELS/*.csv')]:
    for row in read(f):
        for k,b in [('claim_ids',claims),('counterevidence_ids',claims),('source_ids',sources),('origin_source_ids',sources),('assumption_ids',ass),('inherited_claim_ids',lineage),('original_ids',lineage),('original_claim_ids',lineage)]:
            if k in row:
                unknown=split(row[k])-b.keys()
                assert not unknown,(f,k,unknown)
        if f.parent.name=='EXHIBITS':
            assert all(row[k] for k in ('claim_ids','assumption_ids','source_ids')),f
assert all(r['url'] or r['local_path'] for r in sources.values())
assert all(r['publication_date']<='2026-12-19' or r['publication_date']=='Unknown' or k.startswith('B5-CTL-') for k,r in sources.items())
assert all(r['review_status']=='UNRELEASED' for r in claims.values())
assert all(r['willingness']==r['commercial_terms']=='Unknown' for r in partner.values())
assert {r['slide'] for r in read('SLIDE_INPUTS.csv')}=={'10','11','14'}
assert len(read('DECISIONS.csv'))==6 and len(read('CORRECTIONS.csv'))==8
print('Claim, evidence, assumption, edge, partner and inherited pointers close.')
pop=unique(exhibit('2_population'),'opportunity_id',45)
assert Counter(r['proposed_flag'] for r in pop.values())=={'CONDITIONAL':38,'EXCLUDE':7}
assert all(r['G09_release']==r['B6_import']=='NO' for r in pop.values())
assert len(set.union(*(split(r['project_ids']) for r in pop.values())))==46
assert len(exhibit('2_child_exclusions'))==14 and len(exhibit('2_segments'))==11
assert len(exhibit('2_matrix'))==len(exhibit('3_thresholds'))==8
acc=unique(exhibit('2_accounts'),'account_id',8)
assert list(acc.values())==json.loads((root/'MODELS/view.json').read_text())
assert len(set.union(*(split(r['link_ids']) for r in acc.values())))==9
gates=exhibit('2_gates')
assert len(gates)==64 and len({(r['account_id'],r['gate']) for r in gates})==64
for key,r in acc.items():
    gg=sorted((g for g in gates if g['account_id']==key),key=lambda g:g['gate'])
    assert [g['gate'] for g in gg]==['G0'+str(n) for n in range(1,9)]
    assert r['gate_vector']==''.join(g['rating'] for g in gg)==pop[r['opportunity_id']]['submitted_G01_to_G08']
    assert r['gate_vector'][4]!='P' and r['gate_vector'].endswith('UUU') and r['current']=='M0'
    assert split(r['candidate_or_comparator_ids'])-{'Unknown'}<=partner.keys()
assert {r['name'] for r in acc.values() if r['gate_vector'][3]=='P'}=={'SURF','EXATEL','CoreWeave'}
economics=unique(exhibit('3_inputs'),'record_id',32)
assert {(r['account_id'],r['model_id']) for r in economics.values()}=={(k,'M'+str(i)) for k in acc for i in range(4)}
for r in economics.values():
    assert r['approval']=='NO G09 / NO B6' and split(r['configuration'])<=config.keys()
    assert split(r['partner_or_counterparty_ids'])-{'Unknown'}<=partner.keys()
    assert list(r.values())[-32:]==['Unknown']*32
    assert all(r[k]==acc[r['account_id']][k] for k in ['opportunity_id','requirement_test_id','link_ids','project_id','network_program_id'])
assert not exhibit('3_eligible')
print('Population, eight gate vectors, option joins and empty release verified.')
subprocess.run([sys.executable,str(root/'MODELS/recalculate.py')],check=True)
def near(a,b):
    assert math.isclose(float(a),float(b),rel_tol=1e-12,abs_tol=1e-12),(a,b)
with zipfile.ZipFile(root/'MODELS/B5_thresholds.xlsx') as book:
    assert not book.testzip()
    assert not any('externalLinks/' in f for f in book.namelist())
    cells=[];count=0
    for i in range(1,5):
        xml=XML.fromstring(book.read(f'xl/worksheets/sheet{i}.xml'))
        data={}
        for el in xml.findall('.//{*}c'):
            assert el.get('t')!='e',el.attrib
            v=el.findtext('{*}v')
            if el.find('{*}f') is not None:
                count+=1
                assert v is not None
            data[el.get('r')]=v
        cells.append(data)
    assert count==198,count
    t0=date(2026,12,19)
    for i,rate in enumerate([.08,.1,.12,.15]):
        near(cells[1]['B'+str(27+i)],0)
        for j,start in enumerate(range(2027,2032)):
            y=[(date(k,12,31)-t0).days/365 for k in range(start,2032)]
            x=1/sum((1+rate)**(-n) for n in y)
            near(cells[0]['BCDEF'[j]+str(6+i)],x)
            sel=[r for r in exhibit('3_timing') if float(r['rate'])==rate and int(r['first_FCFF_year'])==start]
            assert len(sel)==1
            near(sel[0]['level_CNY_m_per_year'],x)
            if j:near(cells[0]['BCDE'[j-1]+str(13+i)],sel[0]['increase_vs_2027'])
    for n,r in enumerate(exhibit('3_terms')):near(cells[2]['F'+str(10+n)],r['delta_AR_CNY_m'])
    for n,r in enumerate(exhibit('3_tradeoff')):near(cells[2]['C'+str(19+n)],r['needed_unit_contribution_fraction'])
    for n,r in enumerate(acc.values()):assert cells[3]['C'+str(5+n)]==r['gate_vector']
print('198 cached worksheet formulas, 20 recovery values, delay, credit and contribution tests verified.')
pdf=root/'B5_Committee_Brief.pdf'
assert pdf.read_bytes().startswith(b'%PDF')
if shutil.which('pdftotext'):
    pages=subprocess.check_output(['pdftotext',str(pdf),'-']).decode().split(chr(12))
    assert len([p for p in pages if p.strip()])==6
    assert all('PROVISIONAL' in p for p in pages if p.strip())
    print('Six provisional brief pages confirmed.')
for f in [*root.glob('*.md'),*root.glob('EXHIBITS/*.md'),*root.glob('MODELS/*.md'),*root.glob('research/*.md')]:
    for t in re.findall(r'\]\(([^)]+)\)',f.read_text()):
        if '://' not in t:assert (f.parent/t).is_file(),(f,t)
manifest=root/'SHA256SUMS.txt'
if manifest.exists():
    for line in manifest.read_text().splitlines():
        digest,filename=line.split('  ',1)
        assert hashlib.sha256((root/filename).read_bytes()).hexdigest()==digest,filename
    print('Package hashes verified.')
print('B5 v001 structural checks passed. No commercial approval or valuation.')
