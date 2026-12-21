"""Verify the frozen A7 v001 files with the Python standard library. Run from v001."""
from pathlib import Path
import hashlib,csv,zipfile,json,math,re,sys,xml.etree.ElementTree as ET
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig',newline='')))
def digest(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
def keys(f,k):
 r=read(f);s={z[k] for z in r};assert len(s)==len(r) and '' not in s;return s
def eq(a,b):assert abs(float(a)-float(b))<1e-8,(a,b)
results={}
src=keys('SOURCES.csv','source_id');cl=keys('CLAIMS.csv','claim_id');a=keys('ASSUMPTIONS.csv','assumption_id')
assert len(src)==59 and len(cl)==27 and len(a)==13
d=keys('DECISIONS.csv','decision_id')
assert d==keys('EXHIBITS/E7.3_decisions.csv','decision_id')
for f in Path('.').rglob('*.csv'):
 for r in read(f):
  assert None not in r and None not in r.values(),(f,r)
  for col,s in [('source_ids',src),('claim_ids',cl),('assumption_ids',a),('counterevidence_ids',cl)]:
   if col in r:assert set(r[col].split('|'))<=s,(f,col,r[col])
  if f.parent.name=='EXHIBITS':
   assert r['claim_ids'] and r['source_ids'] and r['assumption_ids']
results['exhibits']=len(list(Path('EXHIBITS').glob('*.csv')))
results['exhibit_rows']=sum(len(read(f)) for f in Path('EXHIBITS').glob('*.csv'))
assert results['exhibits']==21 and results['exhibit_rows']==318
inputs=read('INPUTS.csv')
assert len(inputs)==len(set(r['project_path'] for r in inputs))==60
if '--project' in sys.argv:
 for r in inputs:assert digest(Path('../../..')/r['project_path'])==r['sha256']
 results['project_files_checked']=len(inputs)
logs={r['url']:r['sha256'] for r in read('REVIEW/RETRIEVAL.csv') if r['http']=='200'}
for r in read('SOURCES.csv'):
 if r['url']:
  assert logs[r['url']]==r['sha256']
  assert r['publication_date'][:10]<='2026-12-19' or r['publication_date'].startswith('Unknown')
 elif r['source_id']!='A7-SRC-A7':
  assert r['local_path'] in {q['project_path'] for q in inputs},r['local_path']
results['public_source_hashes']=len([r for r in read('SOURCES.csv') if r['url']])
assert len(read('REVIEW/HYPERRESEARCH.csv'))==27
assert len(read('REVIEW/PUBLIC_SEARCH.csv'))==19
assert all(r['result']=='Pass' for r in read('REVIEW/CHECKS.csv'))
assert all(r['actual_residual']=='Unknown' for r in read('EXHIBITS/E7.2_controls.csv'))
assert all(r['A6_import']=='NO' for r in read('EXHIBITS/E7.2_variants.csv'))
assert sum(int(r['G1_hour_ceiling']) for r in read('EXHIBITS/E7.2_resources.csv'))==40
assert [r['gate'] for r in read('EXHIBITS/E7.1_roadmap.csv')]==['G'+str(i) for i in range(1,8)]
assert all(r['value']=='Unknown' for r in read('EXHIBITS/E7.1_order_file.csv'))
for r in read('EXHIBITS/E7.2_peer.csv'):
 z=[int(r['physical_'+n+'mW_m']) for n in ('70','100','200','400')]
 eq(sum(z),r['chips_m']);eq(sum(w*n for w,n in zip([1,1,3,5],z)),r['weighted_m']);eq(r['weighted_m'],100);eq(min(100,z[1]),r['credited_100mW_m'])
tr=read('EXHIBITS/E7.2_consideration.csv')
eq(sum(float(r['share']) for r in tr),1);eq(sum(float(r['CNY_m']) for r in tr),1520)
annual=read('EXHIBITS/E7.3_annual.csv');summary=read('EXHIBITS/E7.3_values.csv')
assert len(annual)==84 and len(summary)==56
for r in summary:
 rows=[z for z in annual if z['case_id']==r['case_id']];assert len(rows)==6
 for s in ['S1','S2']:
  eq(sum(float(x[s+'_delta'])*math.exp(-int(x['ACT_days'])/365*math.log1p(float(r['rate']))) for x in rows),r[s+'_PV'])
 eq(r['smaller_edge'],float(r['S2_PV'])-max(0,float(r['S1_PV'])))
 assert r['actual_CNYm']=='Unknown'
test=json.load(open('REVIEW/Workbook_tests.json'))
assert len(test)==14
for row in test:
 rec=next(r for r in summary if r['case_id']==row[0] and r['rate']=='0.1')
 for name,v in zip(['S1_PV','S2_PV','S2_less_S1','smaller_edge','annual_peak_deficit_S2','K_plus_unused_nominal'],row[1:]):eq(rec[name],v)
results['revalued_paths']=len(summary)*2
with zipfile.ZipFile('A7_Gates.xlsx') as z:
 assert z.testzip() is None
 tabs=[ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)) for i in range(1,5)]
 cnt=0
 for tab in tabs:
  assert not tab.findall('.//{*}c[@t="e"]')
  cnt+=len(tab.findall('.//{*}f'))
 assert cnt==160,cnt
 results['workbook_formulas']=cnt
 def val(i,c):return tabs[i-1].find('.//{*}c[@r="'+c+'"]').findtext('{*}v')
 eq(val(1,'D13'),0.08260116920493);eq(val(1,'D16'),-1);assert val(1,'D20')=='Reject'
 assert val(4,'D11')=='Hold' and val(4,'E19')=='Unknown'
 assert not any('externalLinks/' in f for f in z.namelist())
receipt=json.load(open('REVIEW/Slide_validation.json'))
assert digest('A7_Chairman.pptx')==receipt['finalSha256']
assert receipt['packageIntegrity']['status']=='pass' and receipt['presentationLayout']['warning_count']==0
with zipfile.ZipFile('A7_Chairman.pptx') as z:
 assert z.testzip() is None
 for n in range(1,6):
  nt=ET.fromstring(z.read('ppt/notesSlides/notesSlide%d.xml'%n))
  assert 'A7-SRC-' in ''.join(nt.itertext())
  sl=ET.fromstring(z.read('ppt/slides/slide%d.xml'%n))
  assert len(sl.findall('.//{*}tbl'))==int(n in (2,3,4))
results['slides_checked']=5
links=0
for f in Path('.').rglob('*.md'):
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
  if link.startswith('https://'):
   assert link in logs,link
  else:assert (f.parent/link.split('#')[0]).exists(),(f,link)
  links+=1
results['links_resolved_or_logged']=links
print(json.dumps(results,indent=2))
