"""Evidence lineage build. Requires referenced internal project and local public-source vault. No network use."""
import csv,hashlib,datetime,glob,json,shutil,re
from pathlib import Path
from decimal import Decimal
R=Path('../../..'); newer=Path('REVIEW/.inputs'); V=Path('REVIEW/vault'); docs=V/'research/notes'
sha='765507179ee30b0eb38023e79148b51eac77b472'; local='7080f7c86941264a8ab175a406e486f46c153fe6'
def write(p,head,rows):
 with open(p+'.csv','w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(head.split())
  for r in rows:
   assert len(r)==len(head.split()),(p,len(r),len(head.split()))
   w.writerow(r)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
def base(p):return newer/p if (newer/p).exists() else R/p
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
used=set(x['file'] for x in read('REVIEW/rights/READ_FILES.csv'))
used.update(['AGENTS.md','PROJECT_BRIEF.md','RESEARCH_PLAN.md','SLIDE_BLUEPRINT.md','04_Financial_Models/MODEL_DICTIONARY.md','02_Research/A1/v001/repository/A1_Handover_v2.0.md'])
for p in ['01_Prompts/*_A6_*','00_Sources/*FY_Report.pdf','00_Sources/*HY1_Report.pdf','00_Sources/*Q3_Report.pdf','03_Registers/*.csv','02_Research/A*/v001/HANDOVER.md','05_Quality_Control/WAVE4_REVIEW/REVIEW.md','05_Quality_Control/THREAD_WORKFLOW.md','02_Research/A3/v001/EXHIBITS/E3.9_controls.csv','02_Research/A3/v001/EXHIBITS/E3.8_scenarios.csv','02_Research/A5a/v001/SOURCES.csv']:
 used.update(str(q.relative_to(R)) for q in R.glob(p) if '/A6/' not in str(q))
for p in ['05_Quality_Control/GATE_LOG.csv','05_Quality_Control/TASK_TRACKER.csv','05_Quality_Control/WAVE6_REVIEW/FINDINGS.csv','05_Quality_Control/WAVE6_REVIEW/REVIEW.md','05_Quality_Control/WAVE6_REVIEW/RECONCILIATION.csv','03_Registers/RESEARCH_GAP_REGISTER.csv','02_Research/A5b/v001/HANDOVER.md','02_Research/A5b/v001/ASSUMPTIONS.csv','02_Research/A5b/v001/SOURCES.csv','02_Research/A5b/v001/CLAIMS.csv','02_Research/A5b/v001/MODELS/README.md','02_Research/A5b/v001/EXHIBITS/E5.6_spec.md','02_Research/A5b/v001/EXHIBITS/E5.6_timing.csv','02_Research/A5b/v001/EXHIBITS/E5.6_break_even.csv','02_Research/A5b/v001/EXHIBITS/E5.6_backlog.csv']:used.add(p)
data='02_Research/00/v001/repository/data/'
for n in ['E00.4_PV','E00.1_Capital','E00.1_Proceeds','E00.1_Repurchases','E00.3_Plan','Handover_Guide','E00.4_Sources']:used.add(data+n+'.csv')
write('INPUTS','relative_path source_commit sha256 scope',[(p,sha if base(p)==newer/p else local,hashfile(base(p)),'Selected passages or rows for A6. Receipt and indexing do not imply release.') for p in sorted(used)])
def fetch(p):return read(base(p))
need=fetch('02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv')
assert len(need)==22 and all(s['A3_residual']=='Unknown' for s in need)
st=read('REVIEW/rights/STRUCTURE_TESTS.csv');assert len(st)==12 and len({x['physical_path'] for x in st})==7 and all(x['A6_import']=='NO' for x in st)
u=fetch('02_Research/A5b/v001/EXHIBITS/E5.6_annual.csv');assert len(u)==60 and all(x['qualified_low']=='Unknown' for x in u)
assert not fetch('02_Research/A5b/v001/EXHIBITS/E5.6_eligible.csv')
assert len([x for x in fetch('03_Registers/OPPORTUNITY_REGISTER.csv') if x['opportunity_id']=='A-LAS-001' and x['gate_status']=='HOLD'])==1
for f,name in [('COUNTERFACTUALS','requirements'),('STRUCTURE_TESTS','structures'),('CONTROL_PROOF','controls')]:
 shutil.copyfile('REVIEW/rights/'+f+'.csv','EXHIBITS/E6.1_'+name+'.csv')
shutil.copyfile(base('02_Research/A4/v001/EXHIBITS/E4.1_rights.csv'),'EXHIBITS/E6.3_rights.csv')
# Keep full origin links only for the inherited IDs actually used in the three crosswalks.
source_ids=set();claim_ids=set();asm=set()
for r in st+read('REVIEW/rights/COUNTERFACTUALS.csv')+read('REVIEW/rights/CONTROL_PROOF.csv')+read('EXHIBITS/E6.3_rights.csv'):
 for a,b in [(source_ids,'source_ids'),(claim_ids,'claim_ids'),(asm,'assumption_ids')]:a.update(r[b].split('|'))
for k,f,field,ids in [('claims','CLAIM_REGISTER','claim_id',claim_ids),('assumptions','ASSUMPTION_REGISTER','assumption_id',asm),('sources','SOURCE_REGISTER','source_id',source_ids)]:
 rows={}
 for path in ['03_Registers/'+f+'.csv']+['02_Research/'+a+'/v001/'+k.upper()+'.csv' for a in ('A2','A3','A4','A5a','A5b')]:
  if not base(path).exists():continue
  for r in fetch(path):
   if r.get(field) in ids and r[field] not in rows:
    rows[r[field]]=[r[field],path,r.get('claim') or r.get('title') or r.get('input_name'),r.get('issuer') or r.get('evidence_class') or r.get('input_class'),r.get('publication_date') or r.get('period'),r.get('page_or_section') or r.get('source_locator') or r.get('definition'),r.get('url') or r.get('local_path') or r.get('source_ids'),r.get('notes') or r.get('limitations') or r.get('unknown_reason')]
    if k=='claims':source_ids.update(r.get('source_ids','').split('|'))
    used.add(path)
 for i in sorted(ids-set(rows)-{''}):rows[i]=[i,'See input owner','No standalone row resolved','Hold','','','','No promotion']
 print(k,len(rows),'unresolved',sorted(ids-set(i for i,v in rows.items() if v[1]!='See input owner'))[:8])
 write('REVIEW/INHERITED_'+k.upper(),'id owner_table claim_title_or_name issuer_or_status publication_or_period locator_or_definition url_path_or_ids limitation',rows.values())
write('INPUTS','relative_path source_commit sha256 scope',[(p,sha if base(p)==newer/p else local,hashfile(base(p)),'Selected passages, joins or rows for A6. Receipt and indexing do not imply release.') for p in sorted(used)])
pub={}
for p in docs.glob('*.md'):
 t=p.read_text()
 m=re.search(r'^source: (https?://\S+)',t,re.M)
 if m and 'fetch_provider: builtin' in t:pub[m[1]]=p
rep=[]
for i,x in enumerate(fetch(data+'E00.1_Repurchases.csv')):
 u=x['HKEX return'];t=pub[u].read_text()
 assert format(float(x['Price paid, CNY']),',.2f').rstrip('0').rstrip('.') in t and format(int(x['Shares']),',') in t
 rep.append([x['Trade / filing'],int(x['Shares']),Decimal(x['Price paid, CNY']),x['Source'],u,hashfile(pub[u]),'A6-CLM-016','A6-SRC-'+str(30+i)])
assert sum(x[2] for x in rep)==Decimal('401944718.94')
write('EXHIBITS/E6.1_buybacks','reported_trade shares price_paid_CNY origin url note_sha256 claim_ids source_ids',rep)
for i,n in [(0,'2026_HY1_Report.pdf'),(1,'2026_Q3_Report.pdf')]:
 p=V/'verify0.pdf' if i==0 else next(V.glob('69b9*.pdf'))
 assert hashfile(p)==hashfile(R/'00_Sources'/n)
ss=[]
def src(n,title,publisher,date,event,period,loc,url,excerpt,status,parents):
 ss.append(['A6-SRC-'+str(n).zfill(2),publisher,title,date,event,period,'2026-12-20',loc,url,excerpt,status,parents,hashfile(pub[url]) if url in pub else 'See INPUTS or related table'])
def pr(n,title,locator,link,note,ids):
 src(n,title,'InnoLight DD project','2026-12-20 internal','Project control','Through 19 Dec 2026',locator,link,note,'Administrative or analytical context only. Not a post-cutoff market fact.',ids)
pr(1,'Shared financial and operating definitions','MD01–18, G0-D01','04_Financial_Models/MODEL_DICTIONARY.md','Nominal CNY m, dated five years, separate investment leg. No hurdle.','00-ASM-001–005')
pr(2,'00 v001, capital and scale checks','E00.4_PV, E00.1_Capital K05–23, Proceeds, Plan','02_Research/00/v001/repository/data/','100 upfront is a scale unit. Existing supply and factory plans already compete for funds.','00-CLM-003|00-CLM-013')
pr(3,'Architecture, existing rights and synthetic set test','A1 handover I02–03, A2 handover, A3 E3.9, A4 E4.1, A5b E5.6_sets T01–15','INPUTS.csv','22 unresolved residuals. Same four-color vectors and equal release for the fixed test only.','A1-ASM-001|A4-ASM-008|A5b-ASM-004|A5b-ASM-016')
pr(4,'Wave 6 review, release controls and interim gap review','W6-01–03, GA2_REVISIT, STRUCTURES, PARTNER_DECISIONS, GATE_LOG, A3-09 and A4-04','05_Quality_Control/WAVE6_REVIEW/','GA2 not started. No downstream pricing. Actual gates require evidence beyond arithmetic.','GA1-W01|A4-D02|W6-02')
pr(5,'Screen and structure files v001','A5a HANDOVER and A5b E5.5_sensitivity, E5.6_eligible, E5.6_annual and HANDOVER','02_Research/A5b/v001/','Five groups in submitted screening, four under dated treatment. None nominated.','A5a-CLM-001|A5b-CLM-005|A5b-CLM-006|A5b-CLM-022')
pr(6,'A6 independent calculation','E6.1–3, case_id and rate columns','MODELS/diagnostics.py','Normalized year-end cash and release tests. No observed price or volume.','A6-M01')
urls=(V/'urls.txt').read_text().splitlines()
names=['中际旭创股份有限公司2026年半年度报告','中际旭创股份有限公司2026年第三季度报告','投资者关系活动记录表 2026-009','Announcement in relation to the repurchase of shares','Global Offering','NVIDIA Announces Strategic Partnership with Lumentum to Develop State-of-the-Art Optics Technology','Lumentum Holdings Inc. Form 10-Q','Terms of Sale, Worldwide Transactions','关于河南仕佳光子科技股份有限公司向特定对象发行股票的审核中心意见落实函的回复']
meta=[
('2026-08-22 index, exact date unresolved','2026-06-30','H1 2026','pp.22,24,60,97–98,128,171,184','Long contracts and advances. Signed asset commitments CNY 8,804.103744m. Signature 24 Aug differs from index.','S081'),
('2026-10-30','2026-09-30','9M 2026','pp.3–4,9,13–14','Operating cash 8,008.444194m less long asset purchases 9,160.875564m CNY. Financing cash separate.','S034'),
('2026-10-29','2026-10-29','Q3 and 2027–28','Q4,10,11,13','Shipment timing after flood, domestic and foreign CW, group tax outlook, PO versus guidance.','S036'),
('2026-11-06','2026-11-06','Q3 and outlook','p.2 §II','Management attributes mitigation to stocking, contracts, advances and supplier introductions.','H23'),
('2026-07-22','2026-07-14 latest practicable','2023–Q1 2026 and plan','pp.178,271–275','At least three qualified suppliers per key category. About 7% targeted for supply partnerships with a 40/30/30 split.','H82'),
('2026-03-02','2026-03-02','Multiyear','8-K Ex 99.1, first paragraphs','Purchase commitment and future access rights described separately from USD 2bn investment.','A5a-SRC-NA04'),
('2026-11-03','2026-03-02 share issuance','Quarter to 26 Sep 2026','Note 13, Series A preferred stock','Reported USD 2.0bn cash issue, USD 695.31 per preferred share. Separate financial asset.','A5a-SRC-NA05'),
('Unknown. Oct 2025 edition, A5b reports 13 Dec 2026 last-modified','2025-10','Template only','§§12.5 and 12.8','Dates estimates absent signed VP-level undertaking. Force majeure can allow proration while payment survives. Excluded as actual terms.','A5b-SRC-US10'),
('2026-12-17','2026-11-30 orders','Delivery windows Dec 2026–Oct 2028','Question 1, pp.7-1-6 to 7-1-8','CNY 85,274.71 ten-thousands for 100 mW CW DFB. C-1 can adjust, with certain costs inside 30 days. No free slot.','A5b-SRC-CN18')]
for i,(dt,ev,per,loc,b,id) in enumerate(meta):
 pubname=['Zhongji InnoLight']*5+['NVIDIA and Lumentum via SEC','Lumentum Holdings via SEC','Lumentum Operations LLC','Shijia Photons and Huatai United']
 url=urls[i]
 if i<2:url=['https://disc.static.szse.cn/disc/disk03/finalpage/2026-08-22/037d5232-a9bd-4ec3-a28e-e446195d65d9.PDF','https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-10-30/69b9a643-5429-4811-90b8-1e90f6b02bbd.PDF'][i]
 src(i+7,names[i],pubname[i],dt,ev,per,loc,url,b,'SZSE verified identical to local' if i<2 else 'Original text reviewed. Company assertion or stated terms only.',id)
src(16,'关于陕西源杰半导体科技股份有限公司首次公开发行股票并在科创板上市申请文件的第二轮审核问询函的回复','Yuanjie and Guotai Junan','2022-09-21','2022-06-16','2018 agreement','§3.2 joint clarification','https://pdf.dfcfw.com/pdf/H2_AN202209211578567434_1.pdf','Former preference confirmed void from inception. Replacement contract unknown.','Issuer reply via mirror','A1-CLM-048|A5b-SRC-CN08')
src(17,'中际旭创股份有限公司 回购报告书 2026-112','Zhongji InnoLight','2026-11-25','2026-11-23','Second buyback plan','重要提示 and §一','https://vip.stock.finance.sina.com.cn/corp/view/vCB_AllBulletinDetail.php?id=12722342&stockid=300308','CNY 2–4bn subject to plan terms. CNY 600 maximum per share.','Issuer text via mirror checked. Official locator in S020.','S020')
src(18,'中际旭创股份有限公司 2025年年度报告','Zhongji InnoLight','2026-03-31','2025-12-31','FY25','pp.11,20','00_Sources/2025_FY_Report.pdf','High-rate EML import exposure at reporting. No deadline or lost sale.','Issuer original, local','A2-SRC-001')
src(19,'中际旭创股份有限公司 关于股份回购事项的公告','Zhongji InnoLight','2026-11-06','2026-11-06','Q3 and outlook','§二 business update','https://disc.static.szse.cn/disc/disk03/finalpage/2026-11-06/2f157d83-5aaf-486b-be0b-b9c0f01bf8e6.PDF','签订长协、预付款、导入新供应商. Same message as H23.','Chinese original, count once with A6-SRC-10','H23')
for i,(dt,num,cash,ident,url,h,*_) in enumerate(rep):
 src(30+i,'Next Day Disclosure Return','Zhongji InnoLight via HKEX',dt,dt,'A-share repurchase','Section II, price paid',url,str(num)+' shares, CNY '+str(cash),'Matched reported shares and aggregate price to E00.1_Repurchases',ident)
write('SOURCES','source_id publisher title publication_date event_date reporting_period access_date page_or_section url_or_project_path support access_and_limit parent_id public_note_sha256',ss)
logs=[]
for p in sorted(V.glob('*.log')):
 if p.stem.startswith('search'):continue
 try:
  s=p.read_text();m=json.loads(s[s.index('{'):]);q=m.get('data',{});logs.append([p.stem,q.get('provider','builtin'),q.get('topic',m.get('error_code','Direct public URLs')),q.get('total_fetched',int(m.get('ok',False))),len(q.get('failed_urls',[])),m.get('timestamp',''),m.get('error','Discovery only. Cite original records.')])
 except Exception:continue
write('REVIEW/SEARCH','run provider public_query_or_mode records failed execution_utc limit',logs)
