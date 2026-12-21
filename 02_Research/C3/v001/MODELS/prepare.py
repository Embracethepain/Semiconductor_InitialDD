"""Rebuild C3 exhibits from frozen v005 and the scoped public retrieval index. Run from v001."""
import xml.etree.ElementTree as ET
import csv, hashlib, json, re, sys, math, zipfile, datetime as dt, itertools as it
from pathlib import Path
root=Path('../../..')
q='05_Quality_Control/'
v=q+'Partner_Release_v005/'
m='04_Financial_Models/'
E='EXHIBITS/'
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
 assert rows,p
 with open(p,'w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rows[0],lineterminator='\n');w.writeheader();w.writerows(rows)
def up(t,p):return '02_Research/'+t+'/v001/'+p
def U(t,p):return read(root/up(t,p))
def ex(t,p):return U(t,'EXHIBITS/'+p+'.csv')
def cl(*ns):return '|'.join('C3-CLM-%03d'%n for n in ns)
def ass(*ns):return '|'.join('C3-ASM-%03d'%n for n in ns)
def meta(c,s,a,status='PROVISIONAL'):
 return dict(claim_ids=cl(*c),source_ids=s,assumption_ids=ass(*a),status=status)
def rows(data):return list(csv.DictReader(data.strip().splitlines(),delimiter='~'))
src=[]
def S(i,title,p,loc,summary,date='2026-12-21',unit='Project PMO',period='Research administration',origin=''):
 src.append(dict(source_id=i,issuer=unit,title=title,source_type='Controlled project record',primary_or_secondary='INTERNAL',publication_date=date,event_date=date,reporting_period=period,access_date='2026-12-21',url='',local_path=p,page_or_section=loc,origin_source_ids=origin,access_status='Read for indicated scope',license_or_use_limit='Confidential project only',notes=summary))
S('C3-P1','Partner release v005 and C3 launch conditions',v+'README.md','Decision table, mandatory replacements, routing convention. See C3_SCOPE.csv and ../LAUNCH_C3_v001.md','Seven scopes. GC1 retained. Research only. No activities or follow-on release.')
S('C3-P2','Partner decision and financial controls',q+'Partner_Release_v003/README.md','§1 GA2, GB2, GA3, GB3, §2 portfolio and DECISION_EVIDENCE.csv','Retain S0 and M0. Screen and fixed sensitivities only. No released transaction.')
S('C3-P3','Existing owners and C2 research',q+'Partner_Release_v004/README.md','GC1-D01 and W9-03','Existing functions, ordinary escalation. PMO-035 stays open.')
S('C3-P4','GB2 purchase dispositions',q+'Partner_Release_v003/GB2_POPULATION.csv','All 45 rows incl. B4a-OPP-017 and 019','No G09. One duplication design only.')
S('C3-P5','Issue register', '03_Registers/ISSUE_REGISTER.csv','PMO-031, 035, 038–041','June reconciliation and staffing unknown. Corrected C2 controls.')
S('C3-P6','Corrected approval routes',v+'E14.5_routes_v002.csv','R01–23 and ROUTE_TESTS.csv T01–10','Conditional transitions. No escalation by default.')
S('C3-P7','Withheld actions and separate clearances',v+'RIGHTS_v002.csv','A01–17, DR-01–23','Current company approvals unknown. No act conferred.')
S('C3-P8','Revised evidence requests',v+'OPEN_QUESTIONS_v002.csv','Q01–15','Permissions before access and Q11 before applicable act.')
S('C3-P9','Inherited corrections',v+'CORRECTIONS.csv','C2-REV-01–09 and REMEDIATION.csv W10-01–04','Releases govern older language. X05 administrative only.')
S('C3-M0','Shared financial and operating definitions',m+'MODEL_DICTIONARY.md','MD01–18. 00 Handover_Guide, forward baseline and currency','ACT/365 fixed, one case and common scenarios, CNY million, residual and payer controls. G0-D06.','2026-12-20')
for n,reason in [('3','A7 T08/F5 v002 and B6 v003 to B7 Pilot v002. Opening, weekly, monthly and tail controls.'),('4','C1-M01 v002. Compare signed SQ, ALT and INIT. Withhold unsigned cash.'),('5','C2-H01 v002. Itemized plus gross less embedded. Disjoint sign-offs.')]:
 S('C3-M'+n,['Model corrections and decision rules','C1-M01 v002 ownership comparison','C2-H01 v002 separate review ceilings'][int(n)-3],m+'Controls_v00'+n+'/HANDOVER.md','Whole control, linked workbook diagnostic only',reason)
S('C3-M2','A6-M01 v002 laser investment economics','02_Research/A6/v002/HANDOVER.md','Items 1–4, Access and Quote','Cash signs, weekly and monthly floors. Tail evidence separately.')
for t,loc,why,date in [
 ('A6','E6.1_structures, E6.3_gross_grid and HANDOVER','12 comparisons. Physical and cash sensitivities only.','21'),
 ('A7','E7.1_order_file and roadmap, E7.2_resources, controls, qualification, E7.3_decisions','One order, first stop and later boundaries. Apply revised funding tests.','21'),
 ('B6','E11.1_gates, E11.3_timing, HANDOVER','Same purchase, frozen access and cash timing only.','20'),
 ('B7','E12.1_data, internal, record, REPORT §§2–5, B7-ASM-003/004/011','019 vs 017. Later designs illustrate dependencies, no release.','21'),
 ('C1','E14.1_hours, E14.2_branches, E14.3_states, HANDOVER','21 activities. Vary ownership separately.','21'),
 ('C2','E14.4_data and hours, E14.5_case_test, options, E14.6_charter, HANDOVER','Use v005 replacements and conditions. No fit or powers inferred.','21')]:
 S('C3-'+t,t+' v001 • '+next(x['assignment_name'] for x in read(root/(q+'TASK_TRACKER.csv')) if x['assignment_id']==t),up(t,'HANDOVER.md'),loc,why,'2026-12-'+date,'Project '+t+' team','Operating evidence through 2026-12-19')
S('C3-D','C3 v001 resource and sequencing analysis','MODELS/prepare.py','E14.7–9 and MODELS/test.py','C3 calculations and proposed review horizons. No observed staffing or cash.','2026-12-21','C3','Conditional diagnostic on cutoff inputs')
pub={
'H82':('Printed pp180–181, 274, PDF pp189–190, 283','Procurement works from demand plan. Multiple suppliers asserted. Direct-led sales. Proposed supplier partnerships and international sales and technical support expansion.'),
'H45':('Printed p42 C.2.1, PDF p43','Issuer describes combined Chairman and chief executive duties. Count one individual once.'),
'S081':('pp11, 22–25, 184','400G ZR+ QSFP-DD and 800G ZR offer. Coherent team, supplier controls and demonstration of 800G LR2 lite. Archive date Aug 22 and signed Aug 24 differ.'),
'S034':('pp3 and 7, 预付款项','Group prepayments CNY 1,566,985,499.08 at 30 Sep. Material advances do not identify laser allocation.'),
'A7-SRC-08':('Q1 printed 7-1-7 to 7-1-8, PDF pp7–8','Customer K delivery window Jan 2027–Oct 2028 for 100 mW CW DFB. Other contracts allow changes. Anonymized customers, no InnoLight attribution. Issuer response via mirror.'),
'B7-SRC-001':('Opening and The core is in place','Core accepted Aug 5 and first production traffic Aug 7. Interconnections at 400G.'),
'B7-SRC-003':('Status','17 of 46 metro locations with new chassis and migrated access rings. No terminal order count.'),
'B7-SRC-005':('Opening','Award to Nomios for purchases from multiple suppliers. No specific purchasing right inferred.'),
'B7-SRC-006':('Opening and Salumanus technology','SURF names HPE, Salumanus for coherent transceivers and Nomios for implementation.'),
'B4a-SRC-C33':('TN-484390 §§5.1.4 and 6, pp2–3','Nomios Netherlands B.V. Framework three years plus one optional year. Exercise and residual scope unknown. Regenerated PDF used for clauses only.'),
'B6-SRC-001':('Q2 p1','Management reported overseas data centre coherent DCI sales. No specific SKU or account attribution.'),
'S211':('Arts 5–10, 52–55 pp1–2 and 8','External equity approval provisions overlap at exactly 10%. Refer for interpretation.'),
'S029':('Arts 13 and 17–18','Separate investment department initiation and President-chaired committee for covered securities.'),
'C2-SRC-001':('Arts 110,112,141–143 pp34–36,43–44','Ordinary inputs and product sales distinguished from investments or licences. Confirm exact delegation and signing scope.'),
'C2-SRC-002':('Item 3.00 p3','25 Nov vote includes amendment to articles.'),
'C2-SRC-003':('p1 opening','Issuer confirms approval of registration and charter changes.'),
'C2-SRC-004':('§IX items 9.19–21','Board resolution includes President working rules. No individual mandate established.')}
lookup={x['source_id']:x for t in ['A7','B7','C2'] for x in U(t,'SOURCES.csv')}
for k,(loc,note) in pub.items():
 x={i:lookup[k][i] for i in src[0]};x.update(access_status='Direct C3 check. See REVIEW/PUBLIC_RETRIEVAL.csv',access_date='2026-12-21',page_or_section=loc,notes=note,origin_source_ids='',license_or_use_limit='Short findings and locator only')
 if k=='S081':x['publication_date']='2026-08-22'
 src.append(x)
write('SOURCES.csv',src)
# Work depth is deliberately narrower than byte verification.
inp=[]
for r in read(root/(q+'INPUTS_C3_v001.csv'))+[dict(path=q+x,sha256='') for x in ['TASK_TRACKER.csv','GATE_LOG.csv','INPUTS_C3_v001.csv','Partner_Release_v005/LAUNCH.md']]:
 p=r['path'];f=root/p;b=f.read_bytes();sha=hashlib.sha256(b).hexdigest();assert not r['sha256'] or sha==r['sha256']
 depth='Checksum only. No independent substantive reliance'
 if any(x['local_path']==p for x in src) or f.name in ['AGENTS.md','PROJECT_BRIEF.md','RESEARCH_PLAN.md','SLIDE_BLUEPRINT.md','LAUNCH_C3_v001.md','C3_SCOPE.csv','APPROVALS.csv','TASK_TRACKER.csv','GATE_LOG.csv','LAUNCH.md','THREAD_WORKFLOW.md','Handover_Guide.csv','INPUTS_C3_v001.csv','HOURS_TESTS.csv','ROUTE_TESTS.csv'] or 'ZJI_DD_C3_' in p:depth='Scoped review. See relevant locator or controlling instructions'
 if f.suffix=='.pdf' and '00_Sources' in p:depth='Selected primary pages per SOURCES' if any(x['local_path']==p for x in src) else 'PDF text screening only. No reliance'
 if f.suffix=='.xlsx':
  with zipfile.ZipFile(f) as z:
   depth='Structural inspection of controlled diagnostic. '+str(sum(len(ET.fromstring(z.read(n)).findall('.//{*}f')) for n in z.namelist() if re.match(r'xl/worksheets/sheet[0-9]+.xml$',n)))+' formula elements. Method from control guide. No live run.'
 if f.name in ['CLAIMS.csv','SOURCES.csv','ASSUMPTIONS.csv'] or f.stem in ('E6.1_structures','E6.3_gross_grid','E7.1_order_file','E7.1_roadmap','E7.2_resources','E7.2_qualification','E7.2_controls','E7.3_decisions','E7.3_boundaries','E11.1_gates','E11.3_timing','E12.1_data','E12.1_internal','E12.1_record','E14.1_hours','E14.3_states','E14.4_hours','E14.4_fields','E14.4_data','E14.6_charter','E14.5_options','E14.5_case_test','E14.5_branches','E14.5_mechanisms','A7_E7.1_decision_tests_v002','A7_E7.2_finance_v002','REMEDIATION','CONTEXT','RELIANCE','DECISION_EVIDENCE','Handover_Guide','annual','parity') or (f.name=='REPORT.md' and p.split('/')[1] in ('A7','B7','C2')):depth='Selected rows, method, or sections. Preserve corrections and register IDs'
 if 'C2_Hours_v002' in p:depth+=' Formula text also inspected.'
 inp.append(dict(path=p,sha256=sha,check='v005 match' if r['sha256'] else 'Supplemental process record',use=depth))
write('INPUTS.csv',inp)
