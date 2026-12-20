"""Read-only validation of the A5b v001 distribution. Standard library only."""
import csv, hashlib, re, zipfile, datetime as dt, math
from xml.etree import ElementTree as ET
from pathlib import Path
from collections import Counter, defaultdict
from decimal import Decimal as D
root=Path(__file__).resolve().parents[1]
def read(n):
    p=root/(n+'.csv')
    with p.open(encoding='utf-8-sig',newline='') as f:
        rd=csv.DictReader(f)
        assert len(set(rd.fieldnames))==len(rd.fieldnames),p
        rows=list(rd)
        assert all(None not in r and None not in r.values() for r in rows),p
        return rows
def ex(n):return read('EXHIBITS/E5.'+n)
def index(rows,k):
    result={r[k]:r for r in rows}
    assert '' not in result and len(result)==len(rows)
    return result
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
claims=index(read('CLAIMS'),'claim_id')
sources=index(read('SOURCES'),'source_id')
asm=index(read('ASSUMPTIONS'),'assumption_id')
inherited=index(read('INHERITED_LOCATORS'),'inherited_id')
assert (len(claims),len(sources),len(asm),len(inherited))==(145,110,16,99)
for s in sources.values():
    assert all(s[k] for k in ['issuer','title','publication_date','event_date','reporting_period','page_or_section','supporting_record','access_date'])
    assert re.fullmatch('[0-9a-f]{64}',s['retrieved_sha256'])
    if s['url'] and 'exclude' not in s['access_status']:
        assert s['publication_date'][:10]<='2026-12-19',s['source_id']
        assert s['url'].startswith(('http://','https://'))
for n in list(root.glob('*.csv'))+list((root/'EXHIBITS').glob('*.csv')):
    rows=read(str(n.relative_to(root).with_suffix('')))
    for r in rows:
        for key,allowed in [('source_ids',sources),('claim_ids',claims),('counterevidence_ids',claims),('assumption_ids',asm),('inherited_source_ids',inherited)]:
            if key in r and r[key]:
                assert set(r[key].split('|'))<=set(allowed),(n,key,set(r[key].split('|'))-set(allowed))
        if n.parent.name=='EXHIBITS':
            assert all(r[k] for k in ['source_ids','claim_ids','assumption_ids'])
        for val in r.values():
            assert not val.startswith(('=','+','@')),(n,val[:20])
assert len(read('HYPERRESEARCH_RETRIEVAL'))==45 and len(read('HYPERRESEARCH_SEARCH'))==24
assert sum(r['result']=='Fetched' for r in read('HYPERRESEARCH_RETRIEVAL'))==44
assert all(c['review_status']=='PROVISIONAL' and not c['accepted_version'] for c in claims.values())
assert len([s for s in sources.values() if s['url']])==69
print('PASS   source, claim, method and assumption links')
rs=ex('5_routes')
assert len(index(rs,'path_id'))==38 and len(set(x['group_id'] for x in rs))==24
assert len(set((x['group_id'],x['requirement']) for x in rs))==34
assert Counter(next(t for t in r['A5a_G1_G5'] if t in 'UF') for r in rs)=={'U':32,'F':6}
assert all(x['A6_import']==x['nomination']=='NO' for x in rs)
funnel=ex('5_funnel')
assert len(funnel)==45
for case,overrides,n in [('A5a submitted',{},8),('PMO strict',{5:'UCCCU',16:'PUCCU',17:'CUUCU'},6),('A5b dated',{5:'UCCCU'},7)]:
    for mode in ('Parent','Parent-profile','Path'):
        alive=rs[:]
        for j in range(5):
            out=next(r for r in funnel if r['case']==case and r['count_basis']==mode and r['gate']=='G'+str(j+1))
            status=defaultdict(set)
            kept=[]
            for x in alive:
                key={'Parent':x['group_id'],'Parent-profile':(x['group_id'],x['requirement']),'Path':x['path_id']}[mode]
                v=overrides.get(int(x['path_id'][-2:]),x['A5a_G1_G5'])[j]
                status[key].add(v)
                if v in ('P','C'):kept.append(x)
            counter=Counter(next(k for k in 'PCUF' if k in y) for y in status.values())
            assert [counter[k] for k in 'PCFU']==[int(out[k]) for k in ['pass','conditional','fail','unknown']]
            assert int(out['reviewed'])==sum(counter.values()) and int(out['continuing'])==counter['P']+counter['C']
            alive=kept
            ids=set(x['path_id'] for x in alive)
            assert ids==set(out['surviving_paths'].split('|'))-{'None'}
            if j==3:
                cc=next(c for c in ex('5_sensitivity') if c['case']==case)
                assert len(ids)==n and ids==set(cc['path_ids'].split('|')) and int(cc['nominated'])==0
        assert not alive
print('PASS   38 paths, 34 pairs, 24 parents, 45 funnel rows, checks 8 / 6 / 7, no nominations')
st=index(ex('6_inputs'),'structure_id')
assert len(st)==12 and len(ex('4_dossiers'))==4
assert set(x['path'] for x in st.values())==set(x['path_id'] for x in rs if x['A5b_disposition']=='Record check')
for dataset in ['4_chain','5_rights','6_break_even']:
    cmp=index(ex(dataset),'structure_id')
    assert set(cmp)==set(st)
    assert all(cmp[k][a]==st[k][a] for k in st for a in ('group_id','path','requirement','mechanism'))
assert not ex('6_eligible') and not ex('5_cards')
annual=ex('6_annual')
assert len(annual)==60 and {(r['structure_id'],int(r['CY'])) for r in annual}=={(x,t) for x in st for t in range(2027,2032)}
for r in annual:
    assert r['import']=='NO' and all(v=='Unknown' for v in list(r.values())[4:16])
for r in st.values():
    assert all(r[k]=='Unknown' for k in ['minimum','maximum','qualification_date','price_native','capex_CNYm','advance_CNYm','WC_CNYm','probability'])
assert all(x['eligibility']=='Do not import' for x in st.values())
print('PASS   four groups, twelve structure joins, 60 annual holds, zero imports')
metrics=ex('4_metrics')
assert len(index(metrics,'metric_id'))==46
for r in metrics:
    assert claims[r['claim_ids']]['unit']==r['unit'] and claims[r['claim_ids']]['value'].lstrip('~>')==r['value']
for j,x in enumerate(ex('4_financials')):
    assert [D(x[c]) for c in ['consolidated_revenue_m','profit_m','operating_cash_m','investment_cash_out_m']]==[D(t['value']) for t in metrics[j*4:j*4+4]]
q=ex('6_sets')
assert len(q)==15
for r in q:
    bins=[int(r[z]) for z in 'ABCD']
    floor=min(int(r['orders']),int(r['test_ceiling']),*bins)
    assert sum(bins)==int(r['total_emitters']) and floor==int(r['result'])
    assert floor-min(9900,int(r['test_ceiling']))==int(r['delta_vs_current'])
    assert floor-min(10000,int(r['test_ceiling']))==int(r['delta_vs_swap'])
assert [int(r['delta_vs_current']) for r in q if r['action']=='Add A']==[100,50,0]
assert 400//4-399//4==1 and 399//4-396//4==0
assert len(set(range(60))&set(range(40,100)))==20
for r in ex('6_timing'):
    t=int(r['CY'])
    def df(y):
        return math.exp(-math.log1p(float(r['sensitivity']))*(dt.date(y,12,31)-dt.date(2026,12,19)).days/365)
    assert abs(df(t)-float(r['PV_per_CNY_preserved']))<1e-12
    if t<2031:assert abs(df(t)-df(t+1)-float(r['PV_per_CNY_one_year_earlier']))<1e-12
    else:assert r['PV_per_CNY_one_year_earlier']=='Extension required'
bb=ex('6_backlog')[0]
assert D(bb['ordered_m_gt'])==D('28.8') and D(bb['C1_K_value_share_pct'])==D('86.64')
assert D(bb['average_book_value_CNY_per_chip_lt'])==D('852.7471')/D('28.8')
assert D(bb['implied_product_plan_revenue_CNYm_lt'])==D('852.7471')/D('.80')
print('PASS   46 linked metrics, 15 mix tests, timing coefficients, inventory and coverage bounds')
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
with zipfile.ZipFile(root/'A5b_Thresholds.xlsx') as z:
    assert z.testzip() is None
    tabs=[];total=0
    for i in range(1,7):
        a=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
        total+=len(a.findall('.//'+ns+'f'))
        assert not any(c.get('t')=='e' for c in a.iter(ns+'c'))
        tabs.append({c.get('r'):c.findtext(ns+'v') for c in a.iter(ns+'c')})
    assert total==176
    assert [tabs[0]['G'+str(i)] for i in range(5,10)]==list('20 13 13 5 0'.split())
    assert [tabs[2]['I'+str(i)] for i in (10,13,16)]==['100','50','0']
    assert [tabs[2]['J'+str(i)] for i in (10,13,16)]==['0']*3
    assert round(float(tabs[3]['B9']),4)==.9062 and round(float(tabs[3]['B15']),4)==.0826
    assert all(tabs[4]['D'+str(i)]=='Unknown' and tabs[4]['E'+str(i)]=='Hold' for i in range(14,18))
    assert all(tabs[4].get(col+str(i)) in (None,'') for col in 'BCDEFG' for i in (6,7,8))
    assert abs(float(tabs[5]['E13'])-float(bb['average_book_value_CNY_per_chip_lt']))<1e-10
with zipfile.ZipFile(root/'A5b_Slide_5.pptx') as z:
    assert z.testzip() is None
    slides=[v for v in z.namelist() if re.fullmatch('ppt/slides/slide[0-9]+.xml',v)]
    assert len(slides)==1
    tbl=ET.fromstring(z.read(slides[0])).findall('.//{*}tbl')
    assert len(tbl)==1
    data=[[ ''.join(tt.itertext()) for tt in rr.findall('{*}tc')] for rr in tbl[0].findall('{*}tr')]
    for j,row in enumerate(data[1:]):
        assert row[1:]==[funnel[j][k] for k in ('reviewed','pass','conditional','fail','unknown','continuing')],row
print('PASS   native table agrees with funnel, six workbook sheets and 176 formulas, fee fields blocked')
repo=root.parents[2] if len(root.parents)>2 else root
if (repo/'05_Quality_Control/TASK_TRACKER.csv').exists():
    assert len(read('INPUTS'))==44
    for x in read('INPUTS'):
        assert sha(repo/x['project_path'])==x['sha256'],x['project_path']
    prior=repo/'02_Research/A5a/v001'
    with (prior/'SOURCES.csv').open(encoding='utf-8-sig') as f:
        prev=index(list(csv.DictReader(f)),'source_id')
    for src,alias in [('US07','NA22'),('US08','NA23')]:
        assert sources['A5b-SRC-'+src]['retrieved_sha256']==prev['A5a-SRC-'+alias]['retrieved_sha256']
    with (prior/'CLAIMS.csv').open(encoding='utf-8-sig') as f:
        pc=index(list(csv.DictReader(f)),'claim_id')
    assert all(set(r['inherited_claim_ids'].split('|'))<=set(pc) for r in rs)
    print('PASS   44 local input fingerprints, prior path claims, recovered NA22 and NA23 hashes')
else:print('SKIP   original repository unavailable. Standalone joins and model checks completed.')
for p in [*root.glob('*.md'),*root.glob('*/*.md')]:
    for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf8')):
        if '://' not in link:assert (p.parent/link.split('#')[0]).exists(),(p,link)
if (root/'MANIFEST.csv').exists():
    files=read('MANIFEST')
    for r in files:
        assert sha(root/r['file'])==r['sha256'],r['file']
    print('PASS   file manifest and relative links')
