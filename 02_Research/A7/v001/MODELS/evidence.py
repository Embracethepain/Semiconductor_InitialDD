"""Rebuild source, claim and input registers from the project root snapshot and the A7 retrieval log."""
from pathlib import Path as P
import csv,hashlib,glob,os
os.chdir(P(__file__).resolve().parents[1])
root=P('../../..')
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
def write(p,h,rows):
 with open(p,'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(h.split(' ') if isinstance(h,str) else h)
  for r in rows:
   assert len(r)==len(h.split(' ') if isinstance(h,str) else h),(p,r)
   w.writerow(r)
def sig(p):return hashlib.sha256(P(p).read_bytes()).hexdigest()
inp=[]
def include(sub,why):
 for s in sub.split():
  ls=list(root.glob(s));assert ls,s
  for p in ls:inp.append([str(p.relative_to(root)),sig(p),why,'55e12874f28eee770d422b8400943acb3d7f0a87','Context only. No A7 release.'])
include('AGENTS.md PROJECT_BRIEF.md RESEARCH_PLAN.md SLIDE_BLUEPRINT.md 01_Prompts/*A7*','Mandate, assignment, decision gates, output contract and slide requirements')
include('05_Quality_Control/PMO_STATUS.md 05_Quality_Control/TASK_TRACKER.csv 05_Quality_Control/GATE_LOG.csv 05_Quality_Control/WAVE{X}_REVIEW/FINDINGS.csv'.replace('{X}','6')+' 05_Quality_Control/WAVE6_REVIEW/GA2_REVISIT.csv 05_Quality_Control/WAVE6_REVIEW/STRUCTURES.csv 05_Quality_Control/WAVE6_REVIEW/INTERIM_RECONCILIATION.csv 05_Quality_Control/WAVE3_REVIEW/FINDINGS.csv 05_Quality_Control/WAVE4_REVIEW/FINDINGS.csv 05_Quality_Control/WAVE2_REVIEW/FEDERAL_REGISTER.csv','A-related rows, release scope, conduct, stress and notice locators')
include('04_Financial_Models/MODEL_DICTIONARY.md 02_Research/00/v001/repository/data/E00.1_Proceeds.csv 02_Research/A1/v001/repository/A1_Handover*md 02_Research/A2/v001/HANDOVER.md 02_Research/A2/v001/EXHIBITS/E3.4_substitution.csv 02_Research/A2/v001/EXHIBITS/E3.4_data.csv','Shared definitions, A1 decisions, A2 switching tests and selected engineering cases')
include('00_Sources/2026_HY1_Report.pdf 00_Sources/2026_Q3_Report.pdf','H1 pp.22,24 and signature. Q3 pp.3–4. Matched online issuer filings.')
for k in ['A3','A4','A5a','A5b','A6']:include('02_Research/'+k+'/v001/HANDOVER.md','Decision, rights, reversal and source boundaries')
for k,g in {'A3':'EXHIBITS/E3.9_heatmap.csv EXHIBITS/E3.9_controls.csv','A4':'EXHIBITS/E4.1_rights.csv EXHIBITS/E4.2_mechanisms.csv','A5a':'EXHIBITS/E5.1_register.csv','A5b':'SOURCES.csv QA_REPORT.md HYPERRESEARCH_SEARCH.csv HYPERRESEARCH_RETRIEVAL.csv EXHIBITS/E5.4_legal.csv EXHIBITS/E5.5_sensitivity.csv EXHIBITS/E5.6_eligible.csv EXHIBITS/E5.6_questions.csv EXHIBITS/E5.6_annual.csv','A6':'REPORT.md OPEN_QUESTIONS.md ASSUMPTIONS.csv SOURCES.csv MODELS/README.md MODELS/cases.json A6_Economics.xlsx EXHIBITS/E6.1_annual.csv EXHIBITS/E6.1_quote_fields.csv EXHIBITS/E6.1_controls.csv EXHIBITS/E6.1_structures.csv EXHIBITS/E6.1_requirements.csv EXHIBITS/E6.1_scenarios.csv EXHIBITS/E6.3_summary.csv EXHIBITS/E6.3_gross_grid.csv EXHIBITS/E6.3_rates.csv EXHIBITS/E6.3_matched_terms.csv EXHIBITS/E6.3_delay.csv'}.items():
 for s in g.split():include('02_Research/'+k+'/v001/'+s,{'A3':'Control, residual and provenance fields','A4':'R1–R9 and M00–14','A5a':'Screen perimeter and comparison with new peer','A5b':'Selected sources, search method, routes, legal scope and empty finance interface','A6':'Selected mechanism, cash terms, scenario data and tests. Workbook formula inspection of Quote and Access.'}[k])
write('INPUTS.csv','project_path sha256 review_scope local_snapshot usage',inp)
rows=[]
def add(i,issuer,title,pub,event,per,loc,evidence,url='',parent='',kind='Public original',lim='Verified text only. Applicability and delivery unknown.',local='',sha=''):
 rows.append(['A7-SRC-'+i,issuer,title,kind,'PRIMARY' if url else 'PROJECT',pub,event,per,'2026-12-21',url,local,loc,parent,'Original checked' if url else 'Scoped review','Internal analysis only',lim,evidence,sha])
def internal(i,path,loc,text,date='2026-12-20'):
 add(i,'InnoLight DD project',path.split('/')[-1],date+' administrative','Research control or analysis','Public evidence to 19 Dec 2026',loc,text,kind='Internal project record',lim='No later market facts. Use as provisional context only.',local=path,sha=sig(root/path))
for i,path,loc,summary in [
('I1','05_Quality_Control/TASK_TRACKER.csv','A3–A7','A3 and A4 scoped. A5a ready. A5b, A6, A7 blocked.'),
('I2','05_Quality_Control/GATE_LOG.csv','GA1–GA3','GA1-W01 for A4 only. GA2/GA3 not started.'),
('I3','05_Quality_Control/WAVE6_REVIEW/FINDINGS.csv','W6-01..03','Separate releases, commercialization, mechanical ceilings and scope.'),
('I4','05_Quality_Control/WAVE3_REVIEW/FINDINGS.csv','W3-01, W3-03','Weekly entitlement intersections, two quarters and earlier of hard deadline or 10 authorized working days.'),
('I5','04_Financial_Models/MODEL_DICTIONARY.md','MD01–18','CNY m, matched cash, ACT/365, MD17 liquidity.'),
('I6','02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv','A2-CP-01..22 • A3_residual','22 unresolved rows.'),
('I7','02_Research/A4/v001/EXHIBITS/E4.1_rights.csv','R1–R9','Required rights and failure tests.'),
('I8','02_Research/A5b/v001/EXHIBITS/E5.5_sensitivity.csv','All three cases','Zero nominations, different path universes.'),
('I9','02_Research/A5b/v001/EXHIBITS/E5.6_eligible.csv','Header only','No finance-ready variant.'),
('I10','02_Research/A6/v001/EXHIBITS/E6.1_structures.csv','A5b-ST-01..12','Seven physical paths include five extra comparisons.'),
('I11','02_Research/A6/v001/EXHIBITS/E6.1_requirements.csv','A6-RGT-01..08','Contingent order of tests by architecture.'),
('I12','02_Research/A6/v001/EXHIBITS/E6.1_scenarios.csv','REF, UP-M/X and DN subcases','Synthetic conditions. Cross-check E6.1_annual, E6.3_summary and gross_grid.'),
('I13','02_Research/A6/v001/A6_Economics.xlsx','Quote B6, C94, F8 and Access B19','Readiness and annual aggregation need external evidence.'),
('I14','02_Research/A2/v001/EXHIBITS/E3.4_substitution.csv','A2-SW-01..04','Code, source, component and design changes require distinct evidence.'),
('I15','05_Quality_Control/WAVE6_REVIEW/GA2_REVISIT.csv','A3-REQ-01..08','All deferred in proposed ordering.'),
('I16','02_Research/A5b/v001/EXHIBITS/E5.4_legal.csv','CN, US, JP and parked paths','Scope checklist only.'),
('I17','02_Research/A6/v001/MODELS/README.md','Quote and valuation','Weekly upstream matching, separate equity leg and actual cash dates.'),
('I18','02_Research/A6/v001/EXHIBITS/E6.3_matched_terms.csv','Switch after one and normalization','Exposure can exceed annual net funding.'),
('I19','02_Research/A2/v001/EXHIBITS/E3.4_data.csv','A2-AR-09/11 and EML cases','Engineering examples only.'),
('I20','05_Quality_Control/WAVE6_REVIEW/INTERIM_RECONCILIATION.csv','A3-09 / A4-04','Closed test method only. No live engine release.')]:internal(i,path,loc,summary)
internal('I21','02_Research/A4/v001/EXHIBITS/E4.2_mechanisms.csv','M00–14','Definitions of sourcing, rights and capital mechanisms.')
internal('I22','02_Research/A6/v001/EXHIBITS/E6.1_controls.csv','A2-CP-01..22','Control crosswalk and downstream limits.')
internal('I23','02_Research/A5b/v001/EXHIBITS/E5.6_annual.csv','All 60 rows','Five years per structure. Incremental FCFF unknown.')
internal('I24','02_Research/A6/v001/EXHIBITS/E6.1_annual.csv','84 case dates','Illustrative physical and cash paths.')
internal('I25','02_Research/A6/v001/EXHIBITS/E6.3_summary.csv','56 sensitivity rows','PV comparison and annual net deficit.')
internal('I26','02_Research/A6/v001/EXHIBITS/E6.3_gross_grid.csv','120 threshold rows','Gross set boundary tests.')
add('A7','A7 research team','Proposed execution controls and independent checks','2026-12-21 analytical','Standalone return','Dec 19 evidence boundary','E7.1–3, MODELS and QA','A7 design, counterexamples and calculations only.',kind='A7 contribution',lim='No authority or actual forecast.',local='02_Research/A7/v001/')
logs={x['key']:x for x in read('REVIEW/RETRIEVAL.csv')}
up={x['source_id']:x for k in ['A6','A5b'] for x in read('../../'+k+'/v001/SOURCES.csv')}
for l in """01~A6-SRC-11~pp.40, 47, 177–178, 203, 274–275~Qualification risk and allocation discretion. Typical master agreement plus PO. At least three qualified suppliers per key category. Trade controls and issuer position. About 7% of anticipated proceeds for supply, 40/30/30 split.~Issuer descriptions and intentions only. No current funding balance.
02~A6-SRC-07~pp.22, 24 and signature~Cross-functional product introduction, multi-year frameworks, traceability and early supply locks.~SZSE index 22 Aug differs from 24 Aug signature. Exact release uncertain, both pre-cut. Local PDF byte match.
03~A6-SRC-08~pp.3–4~Prepayments linked to materials. No laser attribution.~CNINFO and SZSE copies identical to local Q3 report.
04~A6-SRC-09~§II and Q10, Q13~CW sources domestic and overseas. Management differentiates orders and guidance.~Issuer investor record via mirror.
05~A6-SRC-19~§二~备料、签订长协、预付款、导入新供应商. Mitigants already in plan.~Count once with 06.
06~A6-SRC-10~p.2 §II~Stocking, prepayments, contracts and new suppliers.~English version of 05.
07~A6-SRC-16~§3.2 printed 8-1-2-70–72~June 16 clarification confirms prior preference void from inception.~Issuer response via mirror. Later contracts unknown.
08~A6-SRC-15~Question 1 pp.7-1-6–8~100 mW CW DFB order book CNY 85,274.71 ten-thousands at 30 Nov. K booked through October 2028. C-1 can adjust subject to costs in some cases.~Issuer response via mirror. No evidence of free lots.
09~A6-SRC-12~8-K exhibit 99.1 opening~Separate purchase commitment, future capacity rights and USD 2bn investment announced.~Analogue only.
10~A6-SRC-14~§§12.5 and 12.8 pp.5–6~Dates estimates without signed VP or higher agreement. Possible proration, payment carve-out.~Posting date unresolved. Excluded as actual terms or base fact. Scenario checklist only.
11~A5b-SRC-US11~§§3.2, 4.3 pp.1–2~Site-limited evaluation. Evaluation information may vest with Lumentum.~Exact publication unknown. Server timestamp only. Checklist only.
12~A5b-SRC-US06~Annex A §5.1(a) pp.A-40 ff.~Interim conduct provisions, exceptions and written consent route.~No inference of closing or consent requirement for a specific order.
13~A5b-SRC-JP13~Main product specifications~100 mW, 1271/1291/1311/1331 nm, −5 to 75 °C, SMSR min 35 dB.~Catalog reference only.
14~A5b-SRC-US02~Overview HL13A8CPxx-Ln~Over 100 mW at 1311 nm and over 70 mW across grid.~Date from page metadata. Catalog only.
15~A5b-SRC-JP14~Details and overview~Proposed Iwate site and Thai inspection and assembly.~Announced plan only.
16~A5b-SRC-RG01~Arts.2, 14~Dual-use goods, technical data and licensing scope.~Counsel must classify current transfer.
17~A5b-SRC-CMA~Arts.2–4~Control by contract and thresholds, possible below-threshold review.~No conclusion that a sourcing amendment is a concentration.
18~A5b-SRC-JP36~Arts.25, 26–27 and 48~Specified technology transactions, inward investment and goods exports differ.~Confirm entity, sector, exemptions and operative date.
19~A5b-SRC-JP27~Implementation dates~Announced 4 Jan and 3 Feb 2027 dates.~Prospective only. Check applicable phase.
20~A5b-SRC-RG04~§§734.3, .4, .9, .13–16~Scope, de minimis, foreign direct product and transfers.~Annual edition only. Update for amendments and date of transaction.
21~A5b-SRC-USL~§§744.11, .21, .23 and Supp.4~End use and end user controls.~Annual edition only, no party clearance.
22~A5b-SRC-RG02~Opening FIRRMA discussion~Certain non-controlling investments within CFIUS scope.~Counsel to check actual rights and current law.
23~A5b-SRC-USAC~pp.1–2~Aggregate indirect and direct blocked ownership guidance.~Check current owners, jurisdiction and program.
24~A5b-SRC-JP31~pp.8–9 subsidiaries~Separate optical device entity listed.~Operating entity must be confirmed.
25~A5b-SRC-JP32~pp.5–6 business and agreements~FFOC absorption decision names optical components subsidiary.~Do not equate with FFOD die operation.""".splitlines():
 i,k,loc,ev,lim=l.split('~');s=up[k];log=logs['CNINFO' if i=='03' else k]
 add(i,s.get('issuer',s.get('publisher')),s['title'],s['publication_date'],s['event_date'],s['reporting_period'],loc,ev,log['url'],k+'|'+s.get('parent_id',s.get('origin_source_ids','')),lim=lim,sha=log['sha256'])
for n,s in enumerate(read(root/'05_Quality_Control/WAVE2_REVIEW/FEDERAL_REGISTER.csv')[1:],26):
 log=logs[s['inventory_id']]
 add(str(n),'US Department of Defense via Federal Register',('Notice of Chinese Military Companies Operating in the United States • ' if n==26 else 'Notice of Removal of Designated Chinese Military Company • ')+s['fr_document'],s['publication_date'],'2026-06-08 per issuer' if n==26 else 'Unknown separately',s['publication_date'],s['locator'],s['observation'],s['url'],s['inventory_id']+'|'+s['source_link'],lim='Historical notice only. Check current status and exact procurement chain.',sha=log['sha256'])
for i,k,title,pub,event,loc,ev in [
('29','PEER1','关于购买股权资产的公告 临2026-057','2026-12-04','2026-12-03 agreement','PDF pp.1–3, 10–11, 13–15','Proposed 20% acquisition for CNY 1,520m. 390/910/220 conditional tranches. Last linked to both FY27 audited revenue above CNY 1,200m and supply priority. Separate 2027 procurement amendment and weighted example.'),
('30','PEER2','关于收到上海证券交易所《关于购买股权资产事项的问询函》的公告 临2026-058','2026-12-04','2026-12-03 receipt','Questions 1–4, pp.1–3','SSE asks why minority ownership is necessary alongside existing supply and increased orders, and questions price, funding and conditions.'),
('31','PEER3','关于延期回复上海证券交易所《关于购买股权资产事项的问询函》的公告 临2026-062','2026-12-18','Extension request, exact date unknown','p.1','Issuer reports applying for five additional trading days to reply. No inference of approval.')]:
 log=logs[k];add(i,'上海剑桥科技股份有限公司 (603083) via CNINFO',title,pub,event,'Proposed deal and 2027 terms as announced',loc,ev,log['url'],k,lim='Separate peer only. Board notice 057 dated 4 Dec. See 3 Dec overseas cover in A7-SRC-32. No inference of completion, delivery or price precedent.',sha=log['sha256'])
alt=logs['PEERalt']
add('32','CIG Shanghai Co., Ltd. (6166 / 603083)','海外監管公告 關於購買股權資產的公告','2026-12-03','2026-12-03 agreement and overseas cover','Proposed deal and 2027 supply terms','Cover p.1, attached 057, PDF p.16','Overseas announcement attaches the same 057 issuer disclosure with the weighted example.',alt['url'],'PEERalt|A7-SRC-29',lim='Date bridge only. Count once with 29.',sha=alt['sha256'])
write('SOURCES.csv','source_id issuer title source_type primary_or_secondary publication_date event_date reporting_period access_date url local_path page_or_section origin_source_ids access_status license_or_use_limit notes supporting_record sha256',rows)

