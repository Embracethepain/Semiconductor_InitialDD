"""Rebuild C1 tables in the matching project checkout, offline. Public log retained if vault absent."""
from pathlib import Path
import csv, json, hashlib, os, math
from datetime import date,timedelta
from collections import Counter
os.chdir(Path(__file__).resolve().parents[1])
root=Path('../../..')
def rows(p):
    with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def save(p,head,data):
    if isinstance(head,str):head=head.split()
    with open(p,'w',encoding='utf-8',newline='') as f:
        w=csv.writer(f);w.writerow(head)
        for r in data:
            assert len(r)==len(head),(p,r,len(head));w.writerow(r)
def hdr(k):return (root/('03_Registers/'+k+'_REGISTER.csv')).read_text(encoding='utf-8-sig').splitlines()[0].split(',')
def txt(f,s):Path(f).write_text(s,encoding='utf-8')
def lines(s):return [r.split('~') for r in s.strip().splitlines() if r]
def ids(s):return '|'.join('C1-CLM-%03d'%int(i) for i in s.split())
def asm(s):return '|'.join('C1-ASM-%03d'%int(i) for i in s.split())
def key(s):return s.replace(' ','|')
def sh(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
post='2026-12-21'
E='EXHIBITS/'
z='02_Research/00/v001/repository/data/'
a='02_Research/A7/v001/'
b='02_Research/B7/v001/'
w='05_Quality_Control/WAVE8_REVIEW/'
g='05_Quality_Control/RESEARCH_GAP_REVIEW_v002/'
pub={row[0]:row for row in csv.reader(open(root/(z+'E00.4_Sources.csv'),encoding='utf-8-sig'))}
other={r['source_id']:r for x in [a,b] for r in rows(root/(x+'SOURCES.csv'))}
def hr():
    log=[]
    for i,p in enumerate(sorted(Path('public').glob('search*.log')),1):
        d=json.loads(p.read_text())['data']
        for r in d['notes_created']:
            if not r.get('url'):continue
            u=r['url']; log.append([f'C1-HR-{i:02}',post,d['provider'],d['topic'],u,'Opened issuer PDF independently' if any(k in u for k in ['a04b6391','11940505.PDF','1225643955','1225669449']) else 'Discovery only. Excluded'])
    if log:save('review/HyperResearch.csv','query_id run_date provider public_terms public_lead treatment',log)
hr()
S=[];fmap={};ip={}
def source(i,issuer,title,dt,event,period,loc,note,url='',path='',rel='',typ='Issuer disclosure',level='PRIMARY',access='Original checked, selected passages'):
    S.append([i,issuer,title,typ,level,dt,event,period,post,url,path,loc,rel,access,'Internal analysis only',note])
for i,event,period,loc,note in lines("""
S167~2025-11-20 and 21, FY25~Year ended 2025-12-31~pp23–24, 36–38, 42–43, 46, 67–68~Committee and related-party TeraHop capital increase precedent. Historical group roles only.
S081~2026-06-30~H1 2026~pp11–12, 22–25, 28, 30, 33, 48, 156–158, 184~Supplier and customer processes, dedicated team, outlook, subsidiaries. CNINFO date 22 Aug vs signature 24 Aug. Exact first public day unresolved. Same period as H45.
S034~2026-09-30~Q3 and 9M 2026~p4 other non-current assets, p10 signatories~Prepayments for upstream materials, no grade allocation. Unaudited.
S211~2026-01-12 document, 2026-01-28 vote~Jan 2026 regime~pp1–4, 8 arts 5–15, 23–26, 52–55~Review group, implementation, delegation, budget. Article 6 boundary needs legal resolution. See C1-SRC-01.
S024~2026-11-13 announcement~Fund subscription proposal~pp1, 19 items 7–8, 2026-108~Shanghai investment subsidiary proposed as LP. Manager appoints decision committee. President approval scope cited. No claim of paid funding.
S040~2026-09-29 transfer, confirmed 30 Sep~2026-099 registration~p1 §§I–II~September share registration reported. Same transaction as S082.
S029~2026-10-29 approval~Securities policy~pp1–8 arts 3–5/8/10–18/22/27~Investment Department and separate management committee for covered securities. Scope exceptions and listing checks.
S099~2026-06-12~Sixth board appointments~pp1–2 §§I–II, 2026-067~Executive titles. Same action as C1-SRC-02. Issuer PDF via Eastmoney.
S082~2026-08-13 agreement~2026-078 specific transaction~p1 special notice items 1–3~President approval cited for the named share purchase only. No inference of closing.
S036~2026-10-29~Q3 call 2026-009~p6 Q10~Management reports domestic and foreign CW sources. Eastmoney issuer copy.
H78~Board approval date unknown~HKEX listing materials~pp1–2 arts 4, 8–11 and p4 arts 27–29~Chair convenes. Committee recommends to Board. No routine purchasing authority follows.
H82~Latest practicable date 2026-07-14~FY23 to Q1 2026 plus updates~Printed pp40, 165, 171–172, 177–181, 187, 189, 209, 213, 220, 274–275~Supply risks, executives, sourcing workflow, customer acquisition, quality, staffing, strategy and intended use of proceeds.
H23~2026-11-06 statement~Q3 2026 and forward plans~p2 §II and signature~Long agreements, inventories, prepayments, new suppliers, preparation for 2027. Company view only.
"""):
    _,issuer,dt,title,_,channel,url=pub[i]
    path={'S167':'2025_FY_Report.pdf','S081':'2026_HY1_Report.pdf','S034':'2026_Q3_Report.pdf'}.get(i)
    if i=='S081':dt='2026-08-22 archive / 24 signature'
    if path:ip['00_Sources/'+path]=loc
    else:fmap[i]=i+'.pdf'
    source(i,issuer,title,dt,event,period,loc,note,url,('00_Sources/'+path if path else ''),{'S167':'A2-SRC-001','S081':'P12','S034':'P14'}.get(i,''),channel)
source('C1-SRC-01','中际旭创股份有限公司','2026 年第一次临时股东会决议公告 (2026-011)','2026-01-29','2026-01-28','2026 first EGM','pp1, 9 resolution 8.05','No resolutions rejected. Investment rules approved. Issuer PDF via Sina.','https://file.finance.sina.com.cn/211.154.219.97:9494/MRGG/CNSESZ_STOCK/2026/2026-1/2026-01-29/11940505.PDF')
source('C1-SRC-02','中际旭创股份有限公司','第六届董事会第一次会议决议公告 (2026-065)','2026-06-12','2026-06-12','Sixth board, first meeting','pp1–2 motions I–VII','Chair, President, EVP, CFO, VPs, Secretary and memberships. SZSE.','https://disc.static.szse.cn/download/disc/disk03/finalpage/2026-06-12/a04b6391-7a07-4b08-acf4-bbe77c5cb144.PDF',rel='S099')
source('C1-SRC-03','中际旭创股份有限公司','第六届董事会第五次会议决议公告 (2026-102)','2026-10-30','2026-10-29','Sixth board fifth meeting','pp1–2 item II','Approval of securities investment rules. CNINFO.','https://static.cninfo.com.cn/finalpage/2026-10-30/1225643955.PDF')
fmap['C1-SRC-03']='vote.pdf'
fmap.update({'C1-SRC-01':'egm.pdf','C1-SRC-02':'board.pdf'})
for i,file,loc,note in lines("""
H45~H45.pdf~Printed pp2, 9, 11, 15–16, 31, 42~Committee, customer certification, introduction team, localization, investment and venture plans, group employees and governance deviation. Same interim period as S081. Governance updated after listing.
B6-SRC-001~SALES.pdf~p1 Q2~Issuer reports overseas coherent DCI sales. Count once irrespective of mirror numbering.
B4a-SRC-C33~SURF.pdf~pp2–3 §§5.1.3–5.1.5, 6.1.2 and p5~Nomios award. Four years estimated, three initial plus one optional. Exercise and last call date unknown. EUR 40m ceiling for equipment etc.
B7-SRC-003~B7-SRC-003.txt~Status and preceding migration steps~17 of 46 metro locations with chassis and access rings migrated. Customer ports are a separate step.
B7-SRC-006~B7-SRC-006.txt~Opening and Continued collaboration with Nomios~Operator names HPE, Salumanus for coherent transceivers and Nomios for integration. Does not close every future release.
A7-SRC-08~SHIJIA.pdf~Question 1 pp7-1-6 to 7-1-7~Issuer response via Eastmoney. 100 mW CW DFB booked windows into October 2028. Publication anchor from A7. No buyer mapping.
"""):
    r=other[i];fmap[i]=file
    source(i,r['issuer'],r['title'],r['publication_date'],('2026-06-30 interim, 21 Aug governance update cutoff' if i=='H45' else r['event_date']),r['reporting_period'] if i!='B4a-SRC-C33' else 'Framework award 2024',loc,note,r['url'],rel=r['origin_source_ids'],typ=r['source_type'])
def proj(i,path,sec,note,dt=post):
    ip[path]=sec
    source(i,'ZJI DD project team',Path(path).name,dt,'Administrative or analysis only','Cutoff 2026-12-19',sec,note,path=path,typ='Project record',level='PROJECT',access='Selected scope. No company authorization')
for i,path,sec,note in [
('P01','05_Quality_Control/TASK_TRACKER.csv','00, A7, B7, C1','Status snapshot and limits'),
('P02','05_Quality_Control/GATE_LOG.csv','G0, GA2–3, GB2–3, GC1','No reliance by implication'),
('P03',w+'PARTNER_DECISIONS.csv','1–7','Proposed only, recorded NO'),
('P04',w+'FINDINGS.csv','W8-00–05','Scope, overrides, control and staffing dependencies'),
('P05',w+'REVIEW.md','§§1–5','Joint counterfactual and scope. Term language qualified by C07'),
('P06',g+'RESEARCH_QUEUE.csv','B01, B02, X01, X05','Priority internal questions'),
('P07',g+'CONTROL_ACTIONS.csv','C07','Recheck framework term'),
('P08','PROJECT_BRIEF.md','§§1–6, especially §2','Indirect concept only. No candidate conclusions'),
('P09','05_Quality_Control/SOURCE_INVENTORY.csv','INV-014','Offline listing only. Not the proposal'),
('P10','04_Financial_Models/MODEL_DICTIONARY.md','MD01–18','Corrected MD09 governs'),
('P11',z+'E00.3_Residual.csv','A-LAS-001, B-COH-001, B-LIT-001, G-ORG-001','00 v001 working definitions only'),
('P12',z+'E00.4_Rules.csv','G01–03, G05','Outside-in governance prior'),
('P13',z+'E00.1_Entities.csv','ENT00–10','Historical entity IDs'),
('A1',a+'HANDOVER.md','A7-D01–04 and decision limits','Proposed, including unverified internal resources'),
('A2',a+'EXHIBITS/E7.2_resources.csv','R01–R10','Proposed role hours and responsibilities'),
('A3',a+'EXHIBITS/E7.1_order_file.csv','A7-ORD-01–16','Unfilled record, all values unknown'),
('A4',a+'EXHIBITS/E7.1_roadmap.csv','G1–G7','Unreleased stages'),
('A5',a+'EXHIBITS/E7.1_decision_tests.csv','T01–T10','T08 weekly wording excluded'),
('A6','02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv','A2-CP-01–22','Count of unresolved control points only'),
('A7','02_Research/A6/v001/EXHIBITS/E6.1_structures.csv','A5b-ST-01–12','Structure rows, not independent sellers'),
('A8','02_Research/A6/v002/HANDOVER.md','Access and Quote instructions','Model correction only'),
('A9','02_Research/A6/v001/MODELS/README.md','Cash economics, execution and equity','Scope of embedded costs'),
('A10',a+'REPORT.md','§§1, 3, 7','Timing, scope and ownership test'),
('B1',b+'HANDOVER.md','B7-DEC-001','M0 and S0 request'),
('B2',b+'EXHIBITS/E12.1_internal.csv','Steps 1–4','Proposed existing hours only'),
('B3',b+'EXHIBITS/E12.1_record.csv','B7-F01–10','No signed data'),
('B4',b+'EXHIBITS/E12.1_data.csv','S0–S6','Stage proposals only'),
('B5',b+'EXHIBITS/E12.2_population.csv','All 45 keys','Eligibility, not sales'),
('B6',b+'REPORT.md','§§1, 3, 5','Milestones, day 2/5/10 and recurrence'),
('B7',b+'EXHIBITS/E12.3_data.csv','All states, esp. final row','Trigger for dedicated coverage, no appointment'),
('B8','02_Research/B6/v002/HANDOVER.md','Cash and path checks','Cost sign correction only'),
('B9','02_Research/B6/v001/MODELS/README.md','Cash +22 to +55','Payroll, support, trial, tax, working capital and closure'),
('B10',b+'EXHIBITS/E12.1_spec.md','Calculation and interpretation','Total includes leads. No unused transfers'),
('B11',b+'EXHIBITS/E12.2_accounts.csv','019','B4b-ACC-019 identity and P02 comparison'),
('B12',b+'ASSUMPTIONS.csv','B7-ASM-003, 011','Proposals only'),
('P14','SLIDE_BLUEPRINT.md','Slides 2, 14','C1 scope and limits'),
('P15',z+'E00.4_Claims.csv','00-CLM-006, 007, 012','Baseline limits and role hypothesis')]:
    dt='2026-12-20' if i in ['P01','P10','P11','P12','P13','P15'] else ('Version 1.0, date unknown' if i in ['P08','P14'] else 'Snapshot 2026-12-21, issue date unknown' if i in ['P02','P09','A6','A7','A9','B9'] else post)
    proj('C1-'+i,path,sec,note,dt)
source('INV-014','Restricted','董事长特别助理岗位方案（讨论稿）','Unknown','Unknown','Unknown','None checked','Unavailable. Local inventory and brief only. No proposal content used as primary evidence.',path='00_Sources/Restricted/INV-014.pdf',typ='Unavailable proposal',level='PROJECT',access='UNAVAILABLE')
save('SOURCES.csv',hdr('SOURCE'),S)
if Path('review/raw/H82.pdf').exists():
    save('review/retrieval.csv','source_id access_date local_check_sha256 scope',[(i,post,sh('review/raw/'+f),'PDF bytes' if f.endswith('.pdf') else 'public web text after HTML stripping') for i,f in fmap.items()])
def extra(p,scope): ip.setdefault(p,scope)
for p in ['AGENTS.md','RESEARCH_PLAN.md','05_Quality_Control/PMO_STATUS.md','05_Quality_Control/ASSIGNMENT_CHECKS.csv','03_Registers/SOURCE_REGISTER.csv',str(next(root.glob('01_Prompts/*C1*')).relative_to(root))]:
    extra(p,'Assignment governance, control or source IDs. C1 scope')
for p in ['E00.4_Sources','E00.3_Plan','Handover_Guide','Slide_14_display','E00.4_Rates']:extra(z+p+'.csv','Selected 00 definitions, locators, scope and forward baseline')
for d in [a,b]:
    for p in ['SOURCES','CLAIMS','ASSUMPTIONS','DECISIONS']:extra(d+p+'.csv','Scoped verification of inherited fields, qualifiers and IDs')
for p in ['E7.1_requirements','E7.2_controls','E7.2_rights','E7.2_finance']:extra(a+'EXHIBITS/'+p+'.csv','Control tests and named evidence fields, no promotion')
extra('02_Research/A5b/v001/EXHIBITS/E5.6_eligible.csv','Intake header check')
extra(b+'research/METHOD.md','Access and public discovery method')
save('INPUTS.csv','path scope sha256',[(p,ip[p],sh(root/p)) for p in sorted(ip)])

C=[];sources={}
classes={'F':'VERIFIED_FACT','H':'WORKING_HYPOTHESIS','I':'SUPPORTED_INFERENCE','U':'UNKNOWN','M':'MODEL_ASSUMPTION'}
statuses={'S':'SUBSTANTIATED','C':'CONDITIONAL','X':'CONTRADICTED','I':'INSUFFICIENT'}
for r in lines("""
01~FS~C1-P01 C1-P02 C1-P03 C1-P04~Tracker 00/A7/B7/C1 and W8-00~Formal downstream reliance is blocked.~00 scope limited. A7/B7/C1 blocked. GA3, GB3 and GC1 not started.~Permission to perform this assessment changes no recorded gate.~C1~PMO record 21 Dec~
02~FS~C1-P08 C1-P09 C1-P03~Brief §2 and INV-014 entry~Only an indirect role summary was available here.~The brief describes opportunity identification, validation and execution. Inventory marks proposal offline.~No review of INV-014, candidate evidence or actual reporting line.~G-ORG-001~21 Dec access~
03~FS~C1-SRC-02 S099 H45 H23~Motions I–VII, H45 pp2/42, H23 p2~The same executive held the Chairman and CEO functions.~Liu Sheng elected Chair and appointed President on 12 June. H45 describes combined role under C.2.1. H23 signed in both capacities.~Board rationale for speed is a company view. Confirm current hats and delegations.~G-ORG-001~Jun–Nov 2026~
04~FS~H82 C1-SRC-02 S099~H82 pp209/213, motions IV–VII~Existing executives have relevant management, finance and investment duties.~Wang Xiaodong assists the President on management and business development. Wang Xiaoli covers finance. Wang Jun covers Board, securities and investment matters.~No file-specific sponsor or signatory established. Past assistant title on p209 is historical.~G-ORG-001~Jun–Jul 2026~
05~FS~H78 H45~Arts 4/8–11, H45 p2~The Strategy Committee recommends matters for Board decision and reviews implementation.~Liu convenes with Wang Xiaodong and Cheng Bo as members. Remit includes product, market, R&D and major investments.~Committees do not thereby own ordinary buyer or supplier decisions.~G-ORG-001~Jul–Sep 2026~
06~FS~S211 C1-SRC-01~Arts 8–15/23/25–26/55, resolution 8.05 p9~The external investment framework expressly covers screening and implementation.~28 Jan vote passed. Committee organizes a screening group and project pool. President may form an implementation team. Finance, audit and secretary have distinct roles.~Policy design does not demonstrate an active team on these files. Recheck operative amendments.~G-ORG-001~Jan 2026~
07~IC~S211 S082 S167 C1-P12~Arts 5–6/23/52–55, 2026-078 p1, FY25 pp23/46/67–68~Transaction approval must be checked case by case.~Article 6 ten-percent wording conflicts internally and with art 53. One transaction cites President authority. Related TeraHop funding went to shareholders.~No inference of general President or Chair power. Confirm aggregation, conflicts, delegation and both listing regimes.~A-LAS-001~FY25 to Aug 2026~
08~FS~H82 S081~H82 pp177/180, H1 pp11–12~Issuer describes an existing Sales, Product and Procurement workflow.~Sales supplies market inputs, Product Management builds demand plan, Procurement negotiates. Master orders, supplier approval, tracking and receipt are disclosed.~No specific allocation, available hours or call authority.~A-LAS-001~Jul–Aug 2026 filings~
09~FS~S034 H23 S036~Q3 p4, H23 §II, Q10~Company reports active supply mitigation and mixed CW sourcing.~Stock, prepayments, new suppliers, long agreements and domestic and overseas sources. Current plan includes evidenced commitments.~No split by grade or enforceable shortfall remedy. Management account only.~A-LAS-001~Sep–Nov 2026~13
10~FS~S081 H82 H45~H1 pp11–12/22–24, H82 pp165/171/187, H45 p11~Disclosed engineering and manufacturing processes cross functions.~Dedicated coherent R&D, project operations within R&D, multidisciplinary new-product introduction, order planning, incoming and outgoing quality checks.~No group program office or released customer code follows.~A and B~H1 2026 and July filing~
11~FS~H82 S081 B6-SRC-001~pp181/274, pp11–12/24, p1 Q2~International selling and coherent products predate the proposal.~Issuer reports overseas coherent DCI sales in 2024, direct-led acquisition, customer and product-code approvals, support, 400G ZR+ offering and LR2 demonstration.~No SURF relationship or sales inferred. Coherent-lite demonstration is a separate stage.~B-COH-001 / B-LIT-001~Apr 2024 to H1 2026~
12~FS~H82 H45 S081~pp274–275, pp15–16, p25~Plans already cover both types of expansion.~Disclosed intentions include supplier equipment and agreements, field expansion, local R&D support, selective strategic investments and venture incubation.~Test actual funding, hires, execution and realistic dates. Plans confer no rights.~A and B~2026 disclosures, forward~
13~IC~H82 A7-SRC-08~p40, pp7-1-6/7~A deadline risk is plausible from disclosed allocation risk and supplier bookings.~Shijia reports 100 mW CW DFB deliveries extending into Oct 2028. Issuer warns suppliers may reallocate.~No InnoLight attribution, availability, missed decision or size implied.~A-LAS-001~30 Nov 2026 backlog~09
14~FS~S081 H45 C1-P13~pp28/30/156–158, p15, ENT01/07–10~Relevant production, investment and trade entities are disclosed.~Suzhou operating company, Shanghai investment entity and TeraHop Pte, Thailand and US have distinct activities. Singapore chain includes minorities.~No designation of account, payer or cash access. Reconfirm current perimeter.~ENT01/07/08/09/10~30 Jun 2026~
15~FS~H82 H45~Employees p189 and emolument policy p31~Functional resources exist at group level.~31 Mar full-time group staff by function include 135 sales and marketing, 2485 technical including 2292 R&D, 87 finance. 30 Jun total employees 16659.~Different dates. No international split, utilization or available specialist capacity.~Group~Mar and Jun 2026~
16~FS~C1-A6 C1-A7 C1-A1~A3_residual and A6_import, A7-CLM-002–003~The A file lacks a validated residual and finance-ready structure.~22 of 22 control points unknown. None of 12 overlapping structures marked for A6 import.~Counts measure the submitted evidence only. Existing cover could suffice or fall short.~A-LAS-001 / A-REQ-001~v001 snapshot~13
17~FS~C1-B5 C1-B11 C1-B1~Population, 019 account and B7-CLM-002~The B file lacks a released purchase.~45 keys from 46 projects. 38 conditional and 7 scoped exclusions. All G09 releases NO. 019 CCCPCUUU.~A research lead could contain a private opening. No revenue inference.~B-COH-001 / B-LIT-001 portfolio and 019~v001 snapshot~25
18~IC~B4a-SRC-C33 B7-SRC-003 B7-SRC-006~§§5–6, Status, opening~Incumbents and implementation make duplicate B coverage plausible.~SURF identifies Nomios, Salumanus coherent selection and 17 of 46 metro locations with chassis and rings migrated by 23 Nov.~Neither site progress nor framework identifies a contestable terminal line. AI end use unverified.~B4a-OPP-019~2024–Nov 2026~25
19~FS~C1-A1 C1-A2 C1-A3 C1-A4 C1-A5 C1-A10~A7-D01, G1, R01–10, ORD-01–16~A7 limits the proposed first step to one internal file.~40 existing person-hours including three for coordination. Ten authorized working days maximum, stop earlier on expiry. CNY 0 new spend or liability.~An administrative ceiling, no budget or proven capacity. No named live case.~A-LAS-001~After permission, next two quarters~
20~FS~C1-B1 C1-B2 C1-B3 C1-B4 C1-B6 C1-B10~S0, B7-F06/F10, B7-DEC-001~B7 proposes a single 5–10 business day check with at most 24 person-hours.~8 Account/Sales Ops, 6 Product, 6 Controller and 4 Counsel. Quality owns the calendar and the sponsor signs the disposition. No separate hours appear for them.~Leads included. May use existing signed records or clarify allocations. No work approved.~B4a-OPP-019~After permission~
21~IC~C1-A2 C1-B2 C1-P04 C1-B3 C1-A4~W8-05 and proposed work splits~Reconcile specialist calendars and sign-offs before starting either file.~At most 64 gross proposed hours across two separate caps. Account, Finance and Legal families span 12, 11 and 7 proposed hours respectively.~Potential overlap by skill, not proven identity, savings or net incremental workload. Permission time unresolved.~G-ORG-001~Conditional first checks~19 20
22~UI~C1-P06 C1-A3 C1-B3 C1-P04~X01/X05 and empty working files~Named incumbents, authority, available time and preventable lost cash remain unknown.~No matched delegation, roster, critical-path log and counterfactual cash record in the reviewed evidence.~No inference of either failure or sufficiency from silence.~G-ORG-001~Through cutoff~08 10
23~IC~C1-A10 C1-B6 C1-P04 H82 S211~A7 §7, B7 §§3/5, W8-05, pp180/213, art 11~Existing line owners with ordinary escalation are the minimum credible first test.~Tasks map to evidenced recurring processes. Defer if capacity or permissions fail. Use unit owner if both levers sit in one unit.~No demonstrated ranking of financial returns. A real time-critical conflict could warrant a short team.~G-ORG-001~GC1 proposal~13 21 25
24~HI~C1-P15 C1-A10 C1-B7 C1-B12 H45~00-CLM-012, A7 §7, B7-ASM-011, H45 p42~A dedicated Chairman-sponsored role would materially improve outcomes.~No verified recurring failures, measurable improvement over a sponsor or costed workload. Combined offices reduce the presumption of a new escalation path.~Unpriced, not disproved. Test unique access, recovery and duration.~G-ORG-001~GC1 proposal~03 04 06 16 17 19 32
25~HC~C1-A5 C1-B6 C1-P06 A7-SRC-08~T01, B7 §3, X05 and delivery table~An expiring profitable option could justify temporary escalation.~Only if missing ownership consumes avoidable critical time after prerequisites are ready and an existing executive cannot resolve it in time.~External, eligibility, laboratory or technical waits confer no coordination credit.~G-ORG-001~Hypothetical~16 17 18
26~HX~S211 H78 S081~Arts 5–15/25, arts 8–10, H1 p12~Chair sponsorship itself transfers technical, customer, signing or capital authority.~Investment routing and customer approvals must remain separate from coordination.~A separately valid delegation could authorize defined actions. Sponsorship alone cannot.~G-ORG-001~At decision~05 06 07 10 32
27~MC~C1-P10 C1-A9 C1-B9 C1-P05~MD01/04/09/12/14–18 and W8 §4~A proposed owner must beat both whole paths after unique costs.~Matched joint external cash, less unembedded cost and displacement, discounted once. Four-state interaction is diagnostic.~Actual differences, materiality, time saved and quality effects unknown.~G-ORG-001~19 Dec 2026 to last liability~
28~FS~B4a-SRC-C33 C1-P07 C1-P05~p2 §§5.1.3–4 vs W8 §3, C07~Public award text gives three years initially and one optional year.~Estimated duration four years. Maximum one extension. Do not append a fifth year.~Term start, exercise, amendment and actual freeze unknown.~B4a-OPP-019~2024 award~
29~IC~C1-A8 C1-B8 C1-P04 C1-A5~A6 Access, B6 Cash, W8-01–03~Live funding or pilot validation cannot be inherited.~Weekly surplus must clear zero and B needs a signed one-obligation cash bridge to avoid counting the trial twice.~Neither corrected tool authenticates evidence or permission.~A and B~v002 control~
30~MC~C1-P10~MD01, MD14, MD18 and C1-M01~The value needed for timing alone can be much larger than for loss prevention.~At 10% per CNY 1m present cost, parity is about CNY 422.026741m moved ten calendar days earlier from end 2027 or CNY 1.103452m otherwise permanently lost at end 2027. Compare unrounded amounts.~Arithmetic illustration, no implied employer cost, loss or timing gain. Test unrounded values.~G-ORG-001~19 Dec 2026 valuation~
31~IC~C1-B7 C1-B12 C1-A10 C1-P04~B7-ASM-011, E12.3 final row, A7 §7~Recurring work warrants retesting the model only after lighter remedies lose.~B proposes two independent recurring buying chains or a binding multi-release equivalent, plus a measured gap. A needs repeated avoidable misses.~Policy screen, no automatic appointment or permanent role.~G-ORG-001~Conditional later gates~16 17
32~FS~S029 C1-SRC-03~Arts 3–5/8/10–18/22/27, 2026-102 item II~Covered securities have a named Investment Department and President-chaired committee.~Board adopted the policy 29 Oct. Department originates, screens, coordinates diligence and monitors. Five-member committee requires majority plus higher approvals where triggered.~Securities remit does not establish a laser deal desk. Check exclusions, group approval, own funds, strict listing tests and latest delegations.~G-ORG-001~Oct 2026~
33~FS~S082 S040 S024~078 p1, 099 p1, 108 pp1/19~The issuer reports examples of operating investment routes, including president-level review.~Share transfer signed in August registered 29 Sep. Shanghai subsidiary proposed as a fund LP in November. The manager selects fund decision makers.~Different structures. Neither proves purchasing rights, staff availability, general signing power or execution of the fund payment.~ENT00 / ENT07~Aug–Nov 2026~
"""):
    n,cl,ss,loc,claim,support,limit,scope,period,contra=r
    sources[int(n)]=ss.split()
    unit,amount={
        7:('percent of latest audited total assets, equity investment boundary to resolve','10'),
        13:('mW nominal CW DFB, supplier booking example','100'),
        15:('employees, group at 30 Jun 2026','16659'),
        16:('A3 control points with unknown residual','22'),
        17:('G09 releases among 45 purchase keys','0'),
        18:('metro sites with chassis and access rings migrated out of 46','17'),
        19:('proposed G1 person-hours ceiling','40'),
        20:('proposed S0 person-hours ceiling','24'),
        21:('gross sum of separate proposed person-hour ceilings','64'),
        22:('avoidable cash loss, group nominal CNY m','Unknown'),
        24:('attributable PV net of opportunity cost, group CNY m','Unknown'),
        28:('initial years plus one optional year','3'),
        30:('CNY m end-2027 FCFF at timing parity per CNY 1m PV cost, 10% and 10 days','422.026740550247'),
        31:('proposed recurring B chains absent binding equivalent','2'),
        32:('Securities Investment Committee members under policy','5')
    }.get(int(n),('Qualitative','See claim and supporting evidence'))
    C.append([ids(n),'C1','v001','14|2',claim,classes[cl[0]],statuses[cl[1]],'ENT00 group lens',scope,period,'Netherlands' if scope=='B4a-OPP-019' else 'Group / as cited',unit,amount,key(ss),loc,support,ids(contra),'High on text only' if cl=='FS' else ('Unresolved' if cl[1]=='I' else 'Conditional on stated bounds'),limit,'C2|C3|C4|D1|D2|D3','PROVISIONAL',''])
save('CLAIMS.csv',hdr('CLAIM'),C)
def src(n):return '|'.join(dict.fromkeys(i for x in n.split() for i in sources[int(x)]))
def ex(file,head,body,kind='SUPPORTED_INFERENCE / CONDITIONAL'):
    arr=[]
    for r in lines(body):
        *d,n=r
        arr.append(d+[ids(n),src(n),kind,'PROVISIONAL'])
    if file=='E14.1_functions':arr.sort(key=lambda r:r[0])
    save(E+file+'.csv',head+' claim_ids source_ids assessment status',arr)

ex('E14.1_functions','function_id function disclosed_coverage evidence_scope unverified_boundary claims_locator',"""
F01~Executive management~Liu Sheng holds Chairman and President roles. Wang Xiaodong assists on management and business development.~Issuer-reported posts and responsibilities~Proposed sponsor to test first is an existing delegated executive. No delegation inferred from title.~H82 pp209/213, H45 p42, 065 I–IV~03 04
F02~Corporate strategy~Liu, Wang Xiaodong and Cheng Bo sit on Strategy Committee. Committee recommends strategy and major proposals to Board and reviews execution.~Written rules and membership~No demonstrated operating ownership of procurement or a Dutch account.~H78 arts 4,8–11 and H45 p2~05
F03~Investment screening~Departments and subsidiaries can surface long-term projects. Investment review group screens and develops a project pool for Strategy Committee.~Policy approved in January~Verify operating team, current queue, foreign coverage, conflicts and deal competence.~S211 arts 9–10/23/55, 011 item 8.05~06 07
F04~Investment execution~President accountable for implementation may organize an execution team. Wang Jun covers investments, approval procedure and disclosure.~Defined investment remit~No project, mandate, signing power, independent legal opinion or operating sales remit inferred.~S211 arts 11/14/23/25, H82 p213~04 06 26
F05~Finance and control~CFO Wang Xiaoli leads financial strategy. Finance evaluates investments and funding. Audit Committee reviews benefits and audits.~Executive responsibilities and policy~Controller and Treasury file appointments, budget, approvals, borrowing and remittance unknown.~H82 p213, S211 arts 12–14~04 06 29
F06~Procurement and suppliers~Sales feeds market information to Product Management. Procurement negotiates against plan and manages supplier and purchase controls.~Issuer process and mitigation~Check exact PO, remedies, lot eligibility, call expiry and remaining allocation.~H82 pp177/180, H23 p2, S081 p11~08 09
F07~Engineering and product~Issuer names CTO Yuzhou Sun, R&D VP Xiangzhong Wang and institute director Xuezhe Zheng. Coherent team and four R&D departments include Project Operations.~Issuer descriptions at filing~File-specific design lead, decision power and ability to run another project unknown.~H82 pp165/171, S081 pp12/22~10
F08~Planning, manufacturing and Quality~Order-led planning, multidisciplinary product introduction, internal manufacturing inspection and incoming/outgoing quality controls. Multiple production bases.~Issuer process~Verify usable slots, yield, released revision, site and customer sign-off separately.~S081 pp12/22–24, H45 pp11/15, H82 p187~10 14
F09~International sales and support~Issuer identifies Osa Mok as CMO, domestic and international direct-led teams, some distribution and planned field support. Coherent DCI sales reported.~Issuer history and intentions~No confirmed 019 owner, specific access, EU rights, service gap or coherent-lite order.~H82 pp165/181/274, B6-SRC-001 Q2~11 12
F10~Operating and investing entities~ENT01 Suzhou InnoLight designs, makes and sells. ENT07 Shanghai 旭创投资 is a disclosed investment entity.~H1 2026 perimeter~Identify contracting company, beneficial owner and reserved decisions for each case.~S081 pp30/156–157~14
F11~Overseas subsidiaries~ENT08 TeraHop Pte and ENT10 US cover investment, trade and services. ENT09 Thailand covers design, R&D and production. Pte reported 66.31% indirect interest at H1.~H1 2026 perimeter~Check minorities, current control, seller, tax, inventory and remittance. Presence confers no Dutch mandate.~S081 pp28/157–158~14
F12~Specialist access~Legal, trade, data stewards, customer engineers, Treasury and a joint controller are proposed interfaces in work plans.~Inferred assignments only~Establish availability, restrictions, authorized record custodians and individual signers.~A7 R01–10, B7 F01–10, W8-05~19 20 21 22
F14~Covered securities~Investment Department initiates, collects diligence and monitors. President chairs a five-member Securities Investment Committee including Finance and Investment heads and two relevant VPs or directors. Majority required plus applicable approvals.~29 Oct policy. Finance handles funds, Audit supervises, Secretary discloses.~Verify scope and exclusions. Separate from Board Strategy Committee, ENT07 subsidiary and any commercial deal team.~S029 arts 3–5/12–18/22/27, 102 item II~32
F15~Executed vs proposed investments~Issuer reports registration of an August share transfer on 29 Sep and a proposed Shanghai subsidiary LP subscription in November. Fund manager selects decision committee.~Named transactions only~No inferred supplier priority, broader approval or direct LP management right.~S082 and S040 p1, S024 pp1/19~07 33
F13~Group resource context~31 Mar 2026 full-time headcounts include 135 sales and marketing, 2485 technical including 2292 R&D, and 87 finance. 30 Jun total employees 16659.~Two snapshots. Do not mix denominators.~No spare capacity, hourly cost, international staffing or account coverage derived.~H82 p189 and H45 p31~15
""",'VERIFIED_FACT on stated disclosures or file design only. Live coverage UNKNOWN')
ex('E14.1_data','activity_id initiative gate_time upstream_task_ids owner_and_status function_ids authority_to_verify decision_and_output dependencies resources_or_relationships potential_gap_or_rival confidence_owner internal_question_id',"""
C1-X01~A+B~Before any file access~W8-00/05~Existing executive and unit heads, proposed~F01 F05 F12~Corporate officer plus functional and data owners within delegations. PMO release separate.~Name approver, records perimeter, controller, stop time and backup. Decline if unavailable.~Legal, HR, security, Treasury~Existing executive route and data systems to verify~Possible missing permission. No evidence that a new report would help.~Low on individuals~Q01~01 03 04 21 22
C1-A01~A~G1 day zero~A7-ORD-01/03/04~Procurement lead with Account, proposed~F06 F09~Account confirms order, Procurement validates call dates. No exercise.~Select first positive-contribution order at risk within two quarters and compute last safe action time.~Planning, Finance and Legal~Order, PO, framework and customer freeze records sought~Deadline may precede review. An expired right is not a staffing problem.~Medium functional fit~Q02~08 13 16 19
C1-A02~A~G1 before analysis~A7-ORD-02/08/15~Procurement with Legal, proposed~F06 F12~Counsel and record owner clear internal use only~Reconcile enforceable calls, amendments, stock, priority, expiry and lawful alternatives.~Treasury and supplier quality~Existing relationships and prepayments disclosed. Individual rights unknown.~Missing right or blocked disclosure may explain delay.~Medium~Q02~07 08 09 19
C1-A03~A~G1 before freeze~A7-ORD-05/06~Photonics and Quality, proposed~F07 F08~Design and quality owners plus customer where required retain veto~Match grade, wavelength, site, process, released revision and actual lot to product and customer.~Manufacturing, customer engineering~Product introduction and incoming quality processes. No new sample.~Unapproved bin or customer release cannot be solved by escalation alone.~Medium~Q03~10 16 19
C1-A04~A~G1 by build week~A7-ORD-07/09/10/11~Operations planning, proposed~F06 F08~Planning certifies feasibility. No line booking.~Match disjoint net cover to need bounds and compute marginal accepted whole sets after DSP, yield, test and competing builds.~Procurement, Product and Quality~Order-led planning and production sites~A shared tester or other constraint can remove all benefit.~Medium~Q03~08 10 16 19
C1-A05~A~G1 before expiry~A7-ORD-12/13/14~Procurement and commercial Finance, proposed~F05 F06~Finance validates cash. Treasury checks payer. No funding release.~Compare amendment M01 with independent M02 and S0. Distinguish cancelled vs delayed contribution after displacement and exposure.~Account, Operations, Treasury~Current advance and payer records required~Catch-up or an equivalent swap may eliminate permanent loss.~Medium~Q04~09 16 19 27 29
C1-A06~A~G1 first binding limit~A7-ORD-16 and R09~Procurement accountable, existing coordinator proposed~F01 F06~Sponsor decides whether to seek G2. Coordinator has no sign-off authority.~Issue one documented close, hold or G2 request with evidence, dissent and expiry.~All file leads~Three of 40 person-hours earmarked for coordination~Competing owners may stall return. Existing log may suffice.~Medium~Q05~19 21 23 25
C1-B01~B~S0 by day 2~B7-F01/02/03~International account director and Sales Ops, proposed~F09 F10 F11~Business sponsor and unit head approve scope and owner under verified remits~Identify one 019 terminal line, sites, actual selector, seller, issuer, payer, decision date and AI connection if any.~Counsel, customer records~Existing sales channel. SURF has named suppliers. No InnoLight relationship inferred.~No open line or existing account coverage could explain apparent whitespace.~Low on named account~Q06~11 17 18 20 28
C1-B02~B~S0 by day 5~B7-F04/08~Controller and account lead, proposed~F05 F09~Controller reconciles M0 and best feasible route. No quote.~Match 017 and 019, aliases, OEM part numbers, existing bids, inventory, plans and prior call-offs. Deduct union once.~Sales Ops, planning, Finance~Existing CRM and order files sought, access unknown~Duplicate end use or no switch benefit could close file.~Medium~Q06~11 17 18 20 27
C1-B03~B~S0 by day 5~B7-F05/06~Transport Product with Quality, proposed~F07 F08~Engineering and Quality verify support calendar. Customer approvals remain external.~Check 400GE client P02 candidate, both hosts, peer, spare, fault remedy, supply and qualification lead before freeze.~Service and planning~Coherent team and offering. No verified 019 supported code.~Quality calendar has no separate hours. Incompatible host or unavailable stock is a different constraint.~Medium~Q07~10 11 20 21
C1-B04~B~S0 before decision~B7-F07~Counsel with account director, proposed~F09 F12~Legal and channel consent required. No current external mandate.~Determine substitution rights, terms, origin, end use, privacy and allowed route from lawfully held records.~Seller and contract owner~TenderNed framework and disclosed Nomios route~Actual option or call-off not shown. No workaround through a new contact.~Low~Q08~18 20 28
C1-B05~B~S0 by day 10 or earlier freeze~B7-F09/10~Account director compiles, business sponsor signs proposed disposition~F01 F05 F09~Sponsor and unit head. Separate S1 permission required.~Reconcile effort, contribution and authority. Close, hold with dated trigger or ask for one controlled discovery.~Product, Quality, Finance, Counsel~24-hour total includes leads. Sponsor effort not separately identified.~An unreconciled sign-off is a planning question. Narrow or hold if cap fails.~Medium~Q05~17 20 21 23
C1-X02~A+B~Before concurrent work and at handoff~X01 / W8-05~Joint controller and functional managers, proposed~F01 F05 F08 F12~Existing executive arbitrates authorized priorities only~Reserve mandatory work. Reconcile people, equipment, funding and four cash states. Escalate a real conflict or sequence files.~Treasury, HR, account, site and owners~Distinct teams or common staff unknown~Conflict only if same scarce resource and deadline collide. Defer lower value task if unresolved.~Low~Q09~21 22 23 27
C1-A07~A~G2 withheld until positive G1~A7-D02~Procurement, proposed~F06 F12~Named engagement executive plus Legal clearance. NDA requires separate signature.~If permitted, ask one named source for timely nonbinding evidence of lot, priority and price bounds.~Compliance, security and account~Existing supplier route first~Cross-border sourcing specialist only if existing channels cannot reach a specific source lawfully.~Conditional~Q10~19 23 25 26
C1-A08~A~G3 before tests, G6 before release. Both withheld~A7-D03 / R04–05~Engineering and Quality, proposed~F07 F08~Separate test budget, IP and protocol approval. Customer and Quality release retained.~Design bounded screen, qualify repeat output and verify replacement within slack. Stop on failure.~Operations, lab, customer engineering~Existing product introduction staff. Slots unknown.~Test latency or unavailable engineers require a resource solution.~Conditional~Q03~10 19 26
C1-A09~A~G4–5 withheld before quote expiry~A7-D04 / R1–9~Finance leads diligence, business sponsor presents~F02 F03 F04 F05 F14 F15~Determine transaction type, approving body, disclosure and signatory before any agreement~Price enforceable rights vs both paths, cap downside and funding. Route investment separately if relevant.~Procurement, legal, tax, trade, Treasury and Secretariat~Review group under policy, no file staffing demonstrated~Multiple jurisdictions may merit temporary coordination. Unfundable exposure closes route.~Conditional~Q11~05 06 07 26 29 32 33
C1-A10~A~G7 withheld to last call~A7 G7~Operations, proposed~F05 F06 F08~Delegated owner in signed limits. Changes return to competent body.~Track lot fill, quality, cash, refund, exit and expiry. Transfer to routine operations.~Procurement, Quality, Audit and Treasury~Recurring lot processes~Operational failure or supplier default distinct from missing program ownership.~Conditional~Q12~19 23 27
C1-B06~B~S1–2 withheld before decision freeze~B7 S1/S2~Account director then Product, proposed~F07 F09 F12~Delegated Sales and Legal, channel consent, separate approval before indications~If authorized, validate one permissible intermediary route then written specifications, buyer preference and payer. No parallel approach.~Applications, contracts and Finance~Test Nomios route only if permission confirmed~No selector discretion, no addressable access. Distinct origination capability must be demonstrated.~Conditional~Q08~17 18 20 26
C1-B07~B~S3–4 withheld before bench~B7 S3/S4~Coherent engineering then Qualification, proposed~F05 F07 F08~Separate budget, test and customer consents. No pilot authority.~Price support and bounded test. Record technical pass separately from nomination. No inventory release.~Field, lab, Legal, Treasury~Team exists. Support commitments and trial slot unknown.~Testing or OEM remedies may bind even with a coordinator.~Conditional~Q07~10 20 26 29
C1-B08~B~S5–6 withheld through collection and repeat~B7 S5/S6~Unit sales head then unit GM, proposed~F05 F09 F11~Independent G09 plus financial gates and separate signatory. New decision for scale.~Verify enforceable call, shipment, acceptance and cash. Handoff service obligations. Reopen for independent repeat only.~Credit, service, operations and legal~Existing channels and planned support~Repeat demand and costed coverage gap unverified. Outsourced service may suffice.~Conditional~Q12~12 17 20 29 31
C1-X03~A+B~Only after documented misses~X05 / G-ORG-001~Existing executive sponsor, proposed~F01 F02 F05~Managers authorize time. Reserved rights stay in line. No new office by implication.~Reconstruct avoidable queue time, displaced work and response of lighter models. End at disposition or expiry.~HR, controller and process owners~Decision logs requested, not available~Only recurring unrepaired loss could justify retesting direct access.~Low~Q13~03 22 23 24 25 31
""")
ex('E14.2_data','model_id model scope_owner coordination_internal coordination_external speed_and_accountability specialist_access overhead_and_management opportunity_cost authority value_mechanism disruption_risk handoff_sustainability decision_criterion',"""
O1~Existing functions / SQ~Keep supply S0 and sales M0. Procurement and one account director if separately permitted.~Reuse existing meetings and evidence log. Controller checks common order.~Only existing authorized relationships. No contact in checks.~Least setup. Separate returns, escalation may queue.~Line specialists by verified slot~R09 inside A. B sign-offs and approval time to confirm.~Crowds current orders if no slack~Functional delegations, no added power~Avoid duplicate activity and preserve context~Split ownership across files may hide conflict~File closes into line records. Sustainable if service levels met.~Default. Defer the checks if no record, authority or available time. Reverse on documented collision.~08 10 19 20 21 23
O2~Business unit ownership~One verified unit GM controls relevant product and order economics. P&L perimeter to establish.~GM reconciles planning, Product and Sales on one schedule.~Maintains authorized account and supplier channels.~Clear local accountability if levers coincide. Slower across entities.~Good within unit, shared lab and trade expertise still booked~GM review plus control reconciliation~Displaced customer capacity and local margin bias~Local delegation only, parent and minority rights reserved~Trade off inventory, margin and support on one order~Local optimum or duplication where entity boundaries differ~GM takes collection, warranty and recurring delivery. Natural long-run home.~Best conditional alternative for one common P&L. Reject if control sits elsewhere.~14 21 23 27
O3~Temporary cross-functional task force~Second an existing lead for one named interdependent decision only.~One clock, evidence owner, conflict register and expiring decision date~No second external voice. Route through authorized account or buyer.~Shortens avoidable handoffs only. One compiler, explicit line sign-offs.~Reserve named hours across functions. No substitute for scarce test resources.~Setup, sponsor review, minutes, reconciliation and handback~Backfill or lost core work plus switching time~Can convene and escalate only within written terms~Remove a documented ready-to-decide queue before freeze~Parallel meetings and unclear vetoes can add delay~Dissolve at decision, first hard limit or lost need. No automatic renewal.~First escalation for a real collision that ordinary scheduling cannot fix. Must beat resequencing. No standing team.~06 19 21 23 25
O4~Existing executive-sponsored program~Delegated executive leads recurring cross-unit decisions with line owners.~Arbitrate priorities and funding conflicts using current governance.~Single authorized external lead for each workstream and market~Faster conflict resolution if sponsor has reach, slower when calendar binds.~Cross-unit allocations subject to manager approval~Executive preparation, recurring reviews, functional reporting~Competes with core ramp, strategic calls and oversight~Policy-based implementation for approved investments. Commercial decisions retain separate authority.~Avoid repeat misallocation of scarce capacity or missed deadlines~Sponsor bottleneck and functional disengagement~Transfer stable work to units. Retain only unresolved exceptions. Sunset when queue clears.~Preferred comparator to O5 for recurring work if temporary coordination fails. Verify delegation and cost first.~03 04 05 06 23
O5~Dedicated Chairman-sponsored Special Assistant or project mandate~Only recurring material failures or a separately proved time-limited need beyond O3/O4. No presumption of direct reporting.~Named integrator, single evidence trail, guaranteed escalation window only if separately agreed.~Origination only with demonstrably unique lawful access, channel owner consent and written mandate.~One preparation owner. No evidence of faster formal decisions. Onboarding may miss window.~Same technical, procurement, customer, counsel and finance vetoes~Loaded mandate, management and specialist time, travel, compliance, transition and termination~Forgone executive attention, duplicated sourcing and lost engineering slots~No inherent approval, hiring, spending, negotiation or signing rights~Only incremental avoided losses or access above best feasible option~Shadow authority, conflict, dependency and bypass of controls~Named unit accepts records, reporting and tail. Fixed expiry first. Permanent seat needs separate recurring case.~Withhold. Require eligible work, traced failures, failed lighter remedies, positive dual PV above materiality and unique sponsor benefit. Test direct line separately.~02 03 04 06 22 24 26 27 31
""")

ex('E14.3_questions','question_id priority proposed_interview question records decision_effect',"""
Q01~P0 before access~PMO, company sponsor, records owners and Secretariat~Which scoped approvals, delegated roles, data permissions and expiry apply separately to each file?~Accepted extracts, role input if available, entity matrix, conflict checks, written access and signing schedule~Without permissions keep both hypothetical. Existing completed work replaces duplicate checks.~01 02 07
Q02~P0 first clock~Procurement and account lead~What is the first profitable irreversible order decision, and what is the last safe start in local time?~Dated PO and amendments, partial stock, calls net of prior claims, freeze, customer recovery and execution leads~Escalate immediately through existing line if slack is short. No timely decision means close that case.~08 09 13 19
Q03~P0 A feasibility~Photonics, Planning and Quality~Which released serials and sites cover the week after yield, other orders, line, DSP and test limits?~Bill of material, process change, customer approvals, line diary and accepted output with and without action~No extra whole accepted sets means no volume claim. If the true constraint is lab access, address it directly.~10 16 19
Q04~P0 A cash~Order controller and Treasury~What collection is permanently lost, delayed or replaced by other profitable work?~Order margin, cancellation, rebooking, advances, native cash dates, taxes and competing builds~Reverse catch-up. No marginal cash means no claimed organizational benefit.~19 27 29
Q05~P0 both ceilings~Line managers, Quality and business sponsor~Who can prepare and sign each record within its cap? Where do F06, F10 and executive permissions fit?~Named staff, time slots, prior signed records, input custodians, displaced work, backfill, substitute and approval evidence~Reconcile inside each cap or narrow or defer. Count the same executive minute once.~19 20 21
Q06~P0 B identity~Account director, Sales Ops and controller~Does one uncovered 400GE release remain after 017, prior nominations, white labels and approved plans?~Local CRM and invoice reconciliation by alias, both sites, service, issuer, payer, code, serial, open quantity and date~Close covered line with no margin or timing advantage. Hold unmatched data. Validate AI linkage independently.~11 17 18
Q07~P0 B feasibility~Product, Quality and service lead~Can the exact P02 build be supported at both ends and qualified before the real freeze?~Host, port, firmware, peer, spare and support matrices, lab calendar, replacement terms and installed configuration~Hard incompatibility closes route. Missing timing blocks progression. Separate evidence check from bench work.~10 11 20
Q08~P0 B access~Contracts, channel owner and counsel~Which contract, option, substitution right, consent and last decision date could permit a change?~Executed terms, amendments, release log, legal entity, origin, end use, agent and data constraints~No right closes route. Unclear terms mean hold. No approach authorized.~17 18 28
Q09~P0 scheduling~Operations, controller and HR~Which person, instrument, facility or funded line is shared by week and what work would it displace?~Unique event and staff tokens, signed time sheet, current queue, reserved capacity, counterfactual schedule and costs~Sequence when scarce. Compare neither, A, B and joint. Decline displacement of more valuable work.~21 22 27
Q10~P1 origination~Head of international sales and strategic sourcing~Which specific lawful introduction or supplier capability lies beyond incumbent, subsidiary and partner routes?~Dated opportunity source, prior owner attempts, consent, non-overlap, price of alternate specialist or local partner~No privileged advantage from a title. Buy narrow expertise only if it resolves a verified barrier economically.~08 11 12 25
Q11~P1 authority~Board Secretary, counsel, review group and CFO~Which mechanism requires which review, budget and authorized signature?~Current articles, investment rules, one-year aggregation, written delegations, connected-party and exchange tests, approvals, funding and expiry~Resolve exact 10% and President precedent before relying on authority. No signature if unclear.~05 06 07 29 32 33
Q12~P1 recurrence~Unit GMs, service and Finance~Are there repeated protected orders or independent recurring buyers and a named receiving team?~Collected orders, warranty tail, test reuse, recurring calendar, service quote and acceptance of handover~One ordinary order transfers to line. Document permanent need separately. B recurrence screen is unapproved.~23 31
Q13~P1 causation~EVP or delegated sponsor, process owners, controller~Which eligible profitable decisions missed a deadline only because nobody could resolve a handoff?~Time-stamped complete-file, escalation, decision, external freeze and receipt logs for failed and timely comparable cases, including rejections~Remove technical, buyer and legal wait. No recoverable critical delay means no staffing credit.~22 24 25
Q14~P1 economics~CFO, HR, Treasury and independent reviewer~How do fully costed current, unit, task force, executive and proposed paths compare under identical assumptions?~Common scope, dated FCFF, attributable hours, avoided loss, signed cost bridge, hurdle, downside, materiality and liquidity~Hold on unknown inputs, nonpositive difference, inadequate materiality or unfunded downside.~21 27 29
Q15~P2 only after failure of lighter remedies~President, Chairman office and Secretariat~What unique decision would direct reporting change beyond a delegated sponsor with scheduled escalation?~Replayed decision, actual response time, executive diary, conflicts, alternative routing, appointment costs, time limit and handback~Test direct access independently of staffing. Same decision or worse net outcome rules it out.~03 04 24 26
""",'PROPOSED ONLY / NOT CONDUCTED')
txt('OPEN_QUESTIONS.md','# C1 v001 · Proposed internal checks\n\nNo interviews conducted. No data access requested from the company. Start with permission and the earliest expiry. P0 applies only to the relevant surviving file. P1 and P2 test escalation, subject to fresh authority.\n\n'+'\n\n'.join('**{question_id} · {priority} · {proposed_interview}**  \n{question}  \nEvidence requested — {records}.  \n{decision_effect}'.format(**r) for r in rows(E+'E14.3_questions.csv')))
ex('E14.3_mechanisms','mechanism_id mechanism baseline_and_attribution rule_for_parity falsifier_or_exclusion assumption_ids',"""
V01~Accelerate a decision or qualification~Ready-to-decide timestamps, earliest ordinary decision, consent and test critical path, final cash dates~For unchanged receipt F due at T require F × [DF(T−d)−DF(T)] > K. Parity days = 365 ln(1+K/(F × DF(T)))/ln(1+r).~If only meeting date moves, value from timing is nil. No credit for fixed reliability, factory or buyer waits.~C1-ASM-004|C1-ASM-005~25 27 30
V02~Avoid permanent shipment or tender loss~Signed cancellation or expiring eligibility, allocated lot, otherwise lost collection, substitutes and recovery~Required irreversible dated FCFF > K/DF(T). Show loss vs delay branches separately.~No avoided loss if future collection catches up. Do not add accelerated cash on same sale.~C1-ASM-004|C1-ASM-008~13 19 27
V03~Improve conversion or decision quality~Matched eligible cases under each owner and signed payoff spread V between success and failure, PV after common costs~Probability increase > K/V if V positive. Feasible only below 1−p0 at strict hurdle. Use probability units consistently.~No assumed conversion. Selection, different pricing or better technical readiness confounds attribution. No second credit for expected cash already changed.~C1-ASM-006|C1-ASM-010~22 27 30
V04~Avoid a bad commitment~Document proposed spend that would otherwise clear existing reviews, failure exposure, recoveries and value missed by false rejection~Incremental expected avoided loss PV net of foregone good decisions and later remedies > K. For one error class require error reduction > K/net avoidable loss PV.~With both commitments already deferred, declining them again creates no incremental avoidance. Do not use face amount.~C1-ASM-008|C1-ASM-010~06 16 17 27
V05~Originate genuinely new business~Deduplicated pipeline vs planned direct and partner channels, proof of access, qualified assets, service costs, displacement and collections~For equal eligible net annual cash, annual parity K/sum(DF active years). For identical opportunities, minimum count floor(K/net PV per opportunity)+1.~Calls, site counts and designs are not orders. No count without independent net opportunity economics.~C1-ASM-002|C1-ASM-004~11 12 17 27
V06~Reduce coordination cost~Named paid overtime avoided or released scarce hours demonstrably redeployed to value after onboarding and supervision~For PV value w per hour in same currency, hours saved > K/w. Upper limit for deleting only A R09 is 3 hours gross before replacement.~Salaried time without productive reuse is not cash saved. No duplicate wage and displaced margin. Specialist work still required.~C1-ASM-007|C1-ASM-011~19 20 21 27
""",'WORKING_HYPOTHESIS / INSUFFICIENT for realized benefit')
hours=[]
for track,rs,col,n in [('A',rows(root/(a+'EXHIBITS/E7.2_resources.csv')),'G1_hour_ceiling','19 21'),('B',rows(root/(b+'EXHIBITS/E12.1_internal.csv')),'max_hours','20 21')]:
    for r in rs:
        j=r.get('resource') or r['sequence']
        func=r.get('function') or r['owner']
        fam={'R02':'Accounts','R06':'Finance','R07':'Legal','1':'Accounts','3':'Finance','4':'Legal'}.get(j,'Distinct or unresolved')
        hours.append([track,'G1' if track=='A' else 'S0',j,func,int(r[col]),fam,'Unknown','Unknown','Unknown',r['assumption_ids'],ids(n),src(n),'Proposed ceiling only'])
for t,task,role,n in [('A','A7-ORD-02','Executive and records permission','19 21'),('B','B7-F06','Quality calendar','20 21'),('B','B7-F10','Unit authorization and sponsor return','20 21')]:
    hours.append([t,'G1' if t=='A' else 'S0',task,role,'Unknown','Confirm inside cap or defer','Unknown','Unknown','Unknown',asm('7'),ids(n),src(n),'Unitemized, never additive'])
save(E+'E14.1_hours.csv','track stage upstream_id function proposed_person_hours family_comparison actual_owner available_hours displaced_CNYm assumption_ids claim_ids source_ids status',hours)
A=[]
for n,name,defn,case,val,lo,hi,unit,period,cl,reason,sens in lines("""
01~Anchor~ACT/365 fixed from 19 Dec 2026 to each 31 Dec~All~2026-12-19~NA~NA~date~2027–31~27~MD01, MD15~Re-date actual stubs and tails
02~Discount rate~Annual nominal CNY sensitivity, never a hurdle~All~0.10~0.08~0.15~decimal annual~At valuation~27~MD14 grid~0.08, 0.10, 0.12, 0.15
03~Economic path~Same obligation, dates, eligibility and demand. SQ, best feasible ALT, proposed INIT~DN/REF/UP~Unknown~Unknown~Unknown~path~All dates~22 27~No signed matched states~Re-rank alternatives by case
04~K~Present incremental resource cost per comparator. Unit sensitivity only~Unit~1~NA~NA~CNY m PV~t0~27 30~Scale identity, no assumed salary or budget~Linear for cash thresholds
05~Timing~Unchanged receipt moved earlier from 31 Dec 2027, illustrative calendar days~Unit~10~NA~NA~calendar days~2027~30~Distinct from working day review caps~Also compare permanent and 2028 to 2027
06~Exposure multiple~Late cash PV divided by K for time test or success minus failure PV divided by K for probability test~Unit~100~10~100~multiple~At valuation~30~Independent scale illustrations only~10x, 20x, 50x, 100x
07~Time and cost~Unique person-event-week hours, marginal cash and displaced FCFF after netting embedded items~Live~Unknown~Unknown~Unknown~hours and CNY m~Per payer and date~21 22~No roster or signed costs~Executive, specialists, owner and backfill
08~Operating states~Group FCFF after embedded expenses. Enter neither, A only, B only and both for each organization~Live~Unknown~Unknown~Unknown~CNY m~t0 and 2027–31 plus tail~27 29~Unreleased paths~Match order, site and receipt. No zero defaults
09~Boundary~Unit cases have no other flows, terminal or residual value~Unit~0~NA~NA~CNY m~All unit dates~27 30~Explicit isolation of a single mechanism~Live closure and recoveries stay unknown
10~Probability and spread~Base and proposed win or decision quality, and PV spread conditional on same outcome~Live~Unknown~Unknown~Unknown~decimal and CNY m~Matched cohort~22 27~No matched transitions~No probability-weighted result
11~A7-ASM-001–003~Proposed G1 only. First deadline, ≤10 working days, CNY 0 new cost or liability limit~Conditional~40~NA~NA~person-hours cap~One check~19~A7 proposal only~Stop at first bound
12~B7-ASM-003~Proposed S0 only. 5–10 business days, CNY 0 new cash limit~Conditional~24~NA~NA~person-hours cap~One check~20~B7 proposal only~No transfer
13~B7-ASM-011~Separate commercial owner screening condition. Binding multi-release equivalent also testable~Conditional~2~NA~NA~independent recurring chains~After repeat~31~B7 policy proposal~Still require measured loss and failed alternatives
14~Materiality~Required incremental PV over both comparators separately from liquidity, legal and loss limits~Live~Unknown~Unknown~Unknown~CNY m PV~t0~27 29~No company policy supplied~Strict positive and verify threshold
15~Tail~Any excluded cash after 2031 valued separately on same dates for each path. Include any later obligations~Live~Unknown~Unknown~Unknown~CNY m PV~As of t0~27 29~No reconciled tail~No terminal multiple
"""):
    A.append([asm(n),'C1','C1-M01',name,defn,case,val,lo,hi,unit,'CNY' if 'CNY' in unit or n=='02' else 'N/A',period,'Group',src(cl),ids(cl),'UNKNOWN' if val=='Unknown' else 'MODEL_ASSUMPTION',reason,reason if val=='Unknown' else 'N/A',sens,'v001','PROVISIONAL','E14.3|C3|C4|D1'])
save('ASSUMPTIONS.csv',hdr('ASSUMPTION'),A)
origin=date(2026,12,19); dates=[origin]+[date(y,12,31) for y in range(2027,2032)]
grid=[];sched=[];rat=[]
for r in [.08,.1,.12,.15]:
    df=lambda d:(1+r)**(-(d-origin).days/365)
    D=[df(d) for d in dates]
    targets=[1/D[1],1/(D[1]-D[2]),1/(df(dates[1]-timedelta(days=10))-D[1]),1/sum(D[1:]),1/sum(D[2:])]
    grid.append([r,1,*targets,asm('1 2 4 5 9'),ids('27 30'),src('27'),'Unit parity only'])
    for m in [10,20,50,100]:
        x=365*math.log1p(1/m)/math.log1p(r)
        rat.append([r,m,x,math.floor(x)+1,100/m,asm('1 2 4 6 9'),ids('27 30'),src('27'),'Two separate tests, no assumed rates of success'])
    for j,k in enumerate(['permanent_2027','advance_2028_to_2027','advance_10_calendar_days','annual_2027_31','annual_2028_31']):
        flows={d:0 for d in dates};flows[origin]=-1
        if j==0:flows[dates[1]]=targets[j]
        if j==1:flows[dates[1]]=targets[j];flows[dates[2]]=-targets[j]
        if j==2:flows[dates[1]-timedelta(days=10)]=targets[j];flows[dates[1]]=-targets[j]
        if j in (3,4):
            for d in dates[j-2:]:flows[d]=targets[j]
        assert abs(sum(v*df(d) for d,v in flows.items()))<1e-10
        for d,v in sorted(flows.items()):
            sched.append([k,r,d,(d-origin).days,v,df(d),v*df(d),asm('1 2 4 5 9'),ids('27 30'),src('27'),'Unit parity, named isolation zeros'])
save(E+'E14.3_thresholds.csv','rate_decimal K_CNYm_PV recover_2027_CNYm advance_2028_to_2027_CNYm advance_10_calendar_days_CNYm annual_2027_31_CNYm annual_2028_31_CNYm assumption_ids claim_ids source_ids status',grid)
save(E+'E14.3_annual.csv','isolated_test rate_decimal date actual_days delta_FCFF_CNYm discount_factor PV_CNYm assumption_ids claim_ids source_ids status',sched)
save(E+'E14.3_ratios.csv','rate_decimal PV_over_K days_to_parity first_integer_day_above_parity probability_parity_percentage_points assumption_ids claim_ids source_ids status',rat)
header='scenario order_key person_or_asset_id event_id entity week role hours_A hours_B same_event_overlap_h verified_free_h incremental_cash_CNYm displaced_FCFF_CNYm already_charged_ref signer timestamp'
save(E+'E14.3_roster.csv',header+' assumption_ids claim_ids source_ids status',[[s]+['Unknown']*(len(header.split())-1)+[asm('7'),ids('21 22'),src('21 22'),'Unfilled, proposed internal use only'] for s in ['DN','REF','UP']])
save(E+'E14.3_states.csv','scenario path date case_id entity neither_CNYm A_only_CNYm B_only_CNYm joint_CNYm residual_cash_cost_CNYm residual_displacement_CNYm assumption_ids claim_ids source_ids status',[[s,p,d]+['Unknown']*8+[asm('3 7 8 15'),ids('27 29'),src('27 29'),'Live inputs unavailable. Tail entered as t0 PV'] for s in ['DN','REF','UP'] for p in ['SQ','ALT','INIT'] for d in dates+['tail_PV']])

rev=[]
for i,old,change,impact,n in lines("""
08~E00.4 Rules G02–03 / G05~The full S029 arts 12–18 plus 2026-102 item II establish specific Investment Department duties and a President-chaired Securities Investment Committee for covered securities. S024 identifies the separate fund committee.~Map these distinct bodies before proposing a new origination function. Check scope for each instrument. No power derived for Procurement or Sales.~06 32 33
01~00-CLM-012 / G-ORG-001 / E00.4 Rules G05~Retain insufficient. The 28 Jan vote plus S211 arts 9–12 and 23 show an explicit screen, implementation route and optional team. H82 p213 identifies executive remits.~C2 tests existing named roles first. Policy does not verify operating capacity.~03 04 06 24
02~E00.4 Rules G01 / S211 art 6~Read with arts 23 and 53–55, C1-SRC-01 vote and S082 special notice 3. Exact 10% remains ambiguous and the President precedent is deal-specific.~No inferred delegation or expenditure. Secretariat and counsel must resolve for any transaction.~06 07
03~A7 T08 / E7.2 F5 / A7-CLM-019 / A7-ASM-010 / A7-R05~Adopt W8-01. A6 v002 requires 13 strictly positive weekly lows inclusive of inception, 61 nonnegative monthly lows and coverage through last liability after applicable floors.~A7 owner must correct. Treasury to test zero and ±CNY 1. No live funding clearance for C3 or D1.~29
04~B7-CLM-020 / B7-ASM-006/014 / Pilot~W8-02–03 govern. Require signed B6 v002 bridge, same scenario, whole alternatives, one currency conversion, pretrial vs net cash and trial expense once.~No live pilot indicator, unsupported price, pool, payback or budget for C3, C4 or D1.~17 29
05~W8 REVIEW §3 / B01 / C07 / B4a-SRC-C33~TN-484390 p2 states estimated four years and three initial plus one optional, not four plus one. Neither signature nor estimated duration establishes exercise or last call-off.~Retain B4b-X-01–05, 019 status and W8-04. B owner needs executed release. No pipeline, deadline or staffing credit.~17 18 28
06~A7-D01 R09 / B7-DEC-001 / B7-F06/F10 / W8-05~Three A coordination hours sit inside 40. Four B lines consume 24. No separate Quality or sponsor allocation is identifiable. Existing evidence may suffice.~C3 must reconcile within separate caps or narrow or defer. Preserve sign-offs. No incremental vacancy inferred.~19 20 21
07~W8 REVIEW §5 / INV-014~Earlier inventory verification does not make the restricted original accessible in this checkout. Only the brief characterization was available.~Keep candidate assessment outside C1. Resolve approved access before proposal-specific reliance.~01 02
"""):rev.append(['C1-REV-'+i,old,change,impact,ids(n),src(n),'PROPOSED or retained control, originals unchanged'])
save('CORRECTIONS.csv','correction_id inherited_id evidence_and_treatment downstream_effect claim_ids source_ids disposition',sorted(rev))
save('DECISIONS.csv',hdr('DECISION'),[['C1-D01','C1','14|2','Would more execution ownership materially improve outcomes?','O1|O2|O3|O4|O5|defer checks','Retain existing owners. No added mandate. Consider only separately permitted file checks.','Two proposals, no validated recurring missed decision, incrementality unknown.',ids('01 16 17 21 22 23 24 31'),'C1-M01',asm('3 7 8 11 12 13 14'),'A profitable supply right or buying choice could expire in the gap between owners.','Reconstruct causal delay, compare lighter remedies, verify incremental value vs both and separate unique Chair advantage.','Q01–15. Signed authorities, clocks, effort, matched decisions and cash.','None released. Separate proposed 40 and 24 hours only.','GC1','PROVISIONAL / NOT_STARTED','None','Unknown','v001']])
ex('E14.2_hypotheses','hypothesis_id explanation strongest_support strongest_counterevidence discriminating_test implication',"""
H1~Both cases stop or existing routes suffice~No released A structure or B purchase. Teams already act.~A supplier slot or confidential second source may expire.~Review the actual order and release, plus handling of earlier eligible files.~Neither survives means no project. Ordinary execution if service levels hold.~08 09 11 13 16 17
H2~Specialist capacity or rights constrain delivery~Technical approval, support, counsel and buyer consent are independent constraints.~A complete file may wait unattended after every veto clears.~Reconstruct wait by cause against a timely comparable case. Price a test slot or contractual service separately.~Fix the specific constraint or stop. No role credit for immovable work.~10 18 20 22
H3~A temporary handoff problem is material~Shared functions and early deadlines create a plausible collision.~Families may be different people and A already includes coordination.~Compare a common roster and single return against line escalation and sequencing.~Use O3 only for a documented net-beneficial exception and expire it.~19 20 21 25
H4~Recurring cross-unit decisions need executive arbitration~Entity and resource boundaries may block local reallocation.~Existing EVP, President and investment procedures can provide a route.~Test O4 with equivalent authority and decision access against O2 and O3.~Existing sponsor before any new office. No continuing program without recurring scope.~03 04 06 14 23
H5~Direct Chair access creates incremental opportunities~A reserved decision or unique lawful access could be time critical.~Same CEO and Chair, existing international origination and no causal loss evidence.~Hold team and authority fixed. Compare response and lost cash under scheduled escalation vs direct access.~O5 currently insufficient. Require a separate incremental case even after proving a coordinator useful.~03 11 12 24 25 31
""",'WORKING_HYPOTHESIS / competing tests')
ex('E14.2_branches','branch_id business_condition minimum_response escalation_condition expiry',"""
D0~Neither passes, or no permission~Keep ordinary operations and stop both extra checks.~Only a distinct newly evidenced decision reopens review.~No program
D1~A alone survives~Procurement file within G1. Operations receives any later approved lot.~Only a timely uncovered profitable order and solvable handoff warrant intervention.~G1 first limit, any extension needs separate decision
D2~B alone survives~Account-led S0 within M0. Existing unit retains one profitable order.~A separate open client choice and credible support must precede discovery. Repeated work needs B7 recurrence test.~S0 first limit
D3~Both survive without conflict~Separate owners with one controller. Test common-unit control if same book.~Confirm distinct or sufficient specialist slots and no higher-value displacement.~Each original cap, no transfers
D4~Both compete or a single case spans units~Sequence by earliest irreversible risk and net cash. O3 only for a specific fixable conflict.~Only if normal sponsor escalation cannot do it and time-bounded intervention beats both alternatives.~At return, lost need or first applicable limit
D5~Recurring independently validated failures~Test O4 and specialist contracting. Only then assess fixed-term O5.~Require profitable repeated workload, causal loss, incremental authority or access, positive full-cost value, funding and materiality.~Return to unit on stabilization. Permanent case requires separate evidence
""".replace('No program\n','No program~01 23\n').replace('separate decision\n','separate decision~16 19\n').replace('S0 first limit\n','S0 first limit~17 20 31\n').replace('no transfers\n','no transfers~21 23\n').replace('first applicable limit\n','first applicable limit~21 25 27\n').replace('separate evidence\n','separate evidence~24 27 31\n'))
ex('SLIDE_INPUTS','slide_id insight_no provisional_action_title insight exhibit_records footnote',"""
14~1~Keep accountability with current teams and escalate a documented missed decision~Procurement can own the one-order test and the existing account team can check one terminal purchase, subject to permission.~E14.1 A01–06 and B01–05~H82 pp180–181. A7-D01 and B7-DEC-001 are proposals.~08 11 19 20 23
14~2~Keep accountability with current teams and escalate a documented missed decision~The proposed checks have separate 40 and 24 person-hour limits. Reconcile Quality and sponsor sign-offs before allocating staff.~E14.1_hours and E14.3 Q05~R09 included. F06/F10 time unitemized. W8-05. No company approval.~19 20 21
14~3~Keep accountability with current teams and escalate a documented missed decision~A new owner needs measurable benefit over current teams and the best alternative. Chairman access needs a separate test.~E14.2 O1–O5 and E14.3 V01–06~H45 p42, S211 arts 9–12 and B7-ASM-011. Actual benefit unknown.~03 06 24 27 31
2~1~Existing plans already cover sourcing and international growth~Include existing commitments, supplier diversification and qualification work before attributing protected output.~E14.1 F06–08~H23 p2 and H82 pp177–180, 274. Actual shortfall unknown.~08 09 16
2~2~Existing plans already cover sourcing and international growth~Overseas coherent sales and intended support expansion belong in the baseline. Verify a separate release first.~E14.1 F09–11~2024-003 p1 Q2, H82 p274 and H45 pp15–16. Do not book planned hires.~11 12 17 18
2~3~Existing plans already cover sourcing and international growth~No demonstrated staffing gap enters the portfolio. Add only a measured residual after displacement if later proved.~E14.2 D0–5 and E14.3 states~00-CLM-012, W8-05 and X05. No incremental value assigned.~21 22 24 27
""")

