"""Independent, read-only reconciliation of C1 v001. No network or pricing inputs."""
import os,csv,hashlib,zipfile,math,re
from collections import Counter,defaultdict
from pathlib import Path
from datetime import date
import xml.etree.ElementTree as ET
os.chdir(Path(__file__).resolve().parents[1])
root=Path('../../..')
def rows(name):
    with open(name,encoding='utf-8-sig',newline='') as f:
        vals=list(csv.DictReader(f));assert all(None not in r and None not in r.values() for r in vals),name
        return vals
def keyed(f,field):
    v=rows(f); m={r[field]:r for r in v};assert len(v)==len(m),f
    return m
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
claims=keyed('CLAIMS.csv','claim_id');sources=keyed('SOURCES.csv','source_id');assume=keyed('ASSUMPTIONS.csv','assumption_id')
E=Path('EXHIBITS')
questions=keyed(E/'E14.3_questions.csv','question_id');func=keyed(E/'E14.1_functions.csv','function_id')
acts=keyed(E/'E14.1_data.csv','activity_id')
assert len(acts)==21 and len(func)==15 and len(questions)==15
assert {r['model_id'] for r in rows(E/'E14.2_data.csv')}==set('O'+str(i) for i in range(1,6))
assert Counter(r['slide_id'] for r in rows(E/'SLIDE_INPUTS.csv'))=={'14':3,'2':3}
for a,r in acts.items():
    assert set(r['function_ids'].split())<=func.keys() and r['internal_question_id'] in questions,a
for p in [*E.glob('*.csv'),*Path('.').glob('*.csv')]:
    for r in rows(p):
        for col,valid in [('claim_ids',claims),('source_ids',sources),('counterevidence_ids',claims),('assumption_ids',assume)]:
            for i in filter(None,r.get(col,'').split('|')):
                if i.startswith(('A7-ASM-','B7-ASM-')):continue
                assert i in valid,(p,col,i)
        if p.parent==E:assert r['claim_ids'] and r['source_ids'] and r['status']
assert all(r['review_status']=='PROVISIONAL' for r in claims.values())
public=[r for r in sources.values() if r['primary_or_secondary']=='PRIMARY']
assert all(r['url'].startswith('https://') and r['publication_date'][:10]<='2026-12-19' and r['page_or_section'] for r in public)
print(len(claims),'claims,',len(sources),'sources including',len(public),'original disclosures,',len(assume),'assumptions. All exhibit references resolve.')
if (root/'PROJECT_BRIEF.md').exists():
    for r in rows('INPUTS.csv'):
        assert digest(root/r['path'])==r['sha256'],r['path']
    def ex(i,p):return rows(root/'02_Research'/i/'v001'/'EXHIBITS'/p)
    assert Counter(r['A3_residual'] for r in ex('A3','E3.9_heatmap.csv'))=={'Unknown':22}
    assert not ex('A5b','E5.6_eligible.csv')
    assert Counter(r['A6_import'] for r in ex('A6','E6.1_structures.csv'))=={'NO':12}
    pops=ex('B7','E12.2_population.csv')
    assert len({i for r in pops for i in r['project_ids'].split('|')})==46
    assert Counter(r['proposed_GB2'] for r in pops)=={'CONDITIONAL':38,'EXCLUDE':7}
    assert all(r['G09_release']=='NO' for r in pops)
    assert [r['B4b_G01_G08'] for r in pops if r['opportunity_id']=='B4a-OPP-019']==['CCCPCUUU']
    assert len(ex('A7','E7.1_order_file.csv'))==16 and len(ex('B7','E12.1_record.csv'))==10
    for t in ['A7','B7']:
        keys=keyed(root/'02_Research'/t/'v001'/'ASSUMPTIONS.csv','assumption_id')
        assert all(i in keys for r in rows(E/'E14.1_hours.csv') for i in r['assumption_ids'].split('|') if i.startswith(t+'-'))
    print('Project hash checks and A/B intake counts passed.')
else:print('Source checkout unavailable. Input hashes and inherited counts not retested.')
hours=rows(E/'E14.1_hours.csv')
for col,n,v in [('track','A',40),('track','B',24),('family_comparison','Legal',7),('family_comparison','Accounts',12),('family_comparison','Finance',11),('upstream_id','R09',3)]:
    assert sum(int(r['proposed_person_hours']) for r in hours if r[col]==n and r['proposed_person_hours'].isdigit())==v
assert sum(r['proposed_person_hours']=='Unknown' for r in hours)==3
assert len(rows(E/'E14.3_states.csv'))==63 and all(r['joint_CNYm']=='Unknown' for r in rows(E/'E14.3_states.csv'))
D=date(2026,12,19)
net=defaultdict(list)
for r in rows(E/'E14.3_annual.csv'):
    f=float(r['rate_decimal']);n=(date.fromisoformat(r['date'])-D).days
    pv=float(r['delta_FCFF_CNYm'])*math.exp(-math.log1p(f)*n/365)
    assert abs(pv-float(r['PV_CNYm']))<1e-10
    net[r['isolated_test'],f].append(pv)
assert len(net)==20 and max(abs(math.fsum(v)) for v in net.values())<1.e-9
for r in rows(E/'E14.3_ratios.csv'):
    m=float(r['PV_over_K']);n=int(r['first_integer_day_above_parity']);f=float(r['rate_decimal'])
    assert m*math.expm1(n/365*math.log1p(f))>1 and m*math.expm1((n-1)/365*math.log1p(f))<=1+1e-12
    assert abs(m*float(r['probability_parity_percentage_points'])-100)<1e-10
print('Hours, 20 dated parity schedules and 16 timing / probability pairs passed.')
def auditbook(file):
    with zipfile.ZipFile(file) as z:
        sheets=[]
        for i in [1,2]:
            t=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
            assert not [c for c in t.findall('.//{*}c') if c.get('t')=='e']
            sheets.append({c.get('r'):c.findtext('{*}v') for c in t.findall('.//{*}c')})
        a,b=sheets
        for j,r in enumerate(rows(E/'E14.3_thresholds.csv'),15):
            for col,k in zip('BCDEF',['rate_decimal','recover_2027_CNYm','advance_2028_to_2027_CNYm','advance_10_calendar_days_CNYm','annual_2027_31_CNYm']):
                assert abs(float(a[col+str(j)])-float(r[k]))<1e-8
        assert b['G41']=='Unknown' and b['H41']=='Hold'
        assert all(b.get(c+str(i+k)) in (None,'') for k in (9,19,29) for c in 'BCDEFGH' for i in range(1,7))
        assert all(abs(float(a['H'+str(i)]))<1e-8 for i in [23,24,25])
        print(file,'calculation checks passed')
auditbook('MODELS/C1_Thresholds.xlsx')
if Path('review/testverified/C1_Thresholds.xlsx').exists():auditbook('review/testverified/C1_Thresholds.xlsx')
for p in [*Path('.').glob('*.md'),*E.glob('*.md'),Path('MODELS/README.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if not link.startswith('http'):assert (p.parent/link.split('#')[0]).exists(),(p,link)
print('Deliverable links passed. Unresolved economics remain on Hold.')

