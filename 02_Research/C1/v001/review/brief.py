from pathlib import Path
import os,csv
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
os.chdir(Path(__file__).resolve().parents[1])
for k,v in [('r','Regular'),('b','Bold'),('s','Semibold'),('x','ExtraBold')]:
 pm.registerFont(TTFont(k,'/usr/share/fonts/truetype/open-sans/OpenSans-'+v+'.ttf'))
W,H=790,590
pdf=canvas.Canvas('C1_Committee_Brief.pdf',pagesize=(W,H))
pdf.setTitle('Zhongji InnoLight    /    C1   Execution ownership')
ink='#102E44'; body='#213D50'; sea='#006F64'; muted='#506776';gold='#A0441A';light='#EAF4F0';wire='#CBD9DD';white='#FFFFFF'
def txt(x,y,t,z=11,k='r',col=body,right=False):
 pdf.setFillColor(HexColor(col));pdf.setFont(k,z)
 (pdf.drawRightString if right else pdf.drawString)(x,H-y,t)
def box(x,y,w,h,c):
 pdf.setFillColor(HexColor(c));pdf.rect(x,H-y-h,w,h,fill=1,stroke=0)
def line(y):box(36,y,718,.75,wire)
def para(x,y,t,w,z=11,k='r',col=body,lead=15,limit=20):
 buf='';n=0
 for word in t.split():
  if pm.stringWidth((buf+' '+word).strip(),k,z)>w:
   txt(x,y,buf,z,k,col);y+=lead;buf='';n+=1
  buf=(buf+' '+word).strip()
 txt(x,y,buf,z,k,col);assert n+1<=limit,(t,n+1,limit)
 return y
def start(i,section,title,sub):
 box(0,0,W,5,sea)
 txt(36,30,'ZHONGJI INNOLIGHT     /     C1                                  '+section,9,'b',sea)
 txt(754,30,'CONFIDENTIAL     /     PROVISIONAL     /     v001',8.5,'b',gold,True)
 line(41)
 assert pm.stringWidth(title,'b',23)<722,title
 txt(35,76,title,23,'b',ink)
 para(36,100,sub,710,11.8,'r',body,16,2)
def foot(i,s):
 line(526);para(36,541,s,715,8.4,'r',muted,11,2)
 txt(36,574,'Research cutoff  19 Dec 2026      /      Prepared  21 Dec 2026      /      ZJI DD C1     •     Assignment 2.0',8.5,'s',muted)
 txt(754,574,f'{i}    /    4',9,'b',sea,True);pdf.showPage()
def table(y,widths,titles,rows,heights,z=10.4):
 assert sum(widths)==718
 box(36,y,718,25,ink);x=36
 for w,t in zip(widths,titles):txt(x+9,y+16,t,9,'b',white);x+=w
 y+=25
 for j,(r,h) in enumerate(zip(rows,heights)):
  x=36
  if j%2==0:box(36,y,718,h,'#F2F6F7')
  for l,(w,t) in enumerate(zip(widths,r)):
   para(x+9,y+17,t,w-18,z,'s' if not l else 'r',sea if not l else body,13.6,int((h-10)/13.6)+1)
   x+=w
  y+=h;line(y)
 return y
def stripe(y,tag,copy,ht=64):
 box(36,y,718,ht,light);box(36,y,3,ht,sea);txt(49,y+19,tag,10,'b',sea);para(49,y+37,copy,687,10.6,'s',ink,14,2)
start(1,'GC1 DECISION     /     SLIDE 14','Keep execution with the existing teams','Defer a Special Assistant mandate. Neither business case has established a recurring decision failure that another owner could repair. Existing teams still need to confirm who can act and when.')
txt(36,149,'WHAT WOULD REMAIN IF BOTH INTERNAL CHECKS WERE AUTHORIZED?',9.5,'b',sea)
table(161,[148,272,298],['Proposed lead','One question worth answering','Limit and decision'],[
['A   Procurement','Will a specific qualified laser shortfall prevent profitable deliveries after available substitutions and existing supply rights?','One order. Stop at 40 person-hours, ten working days or the earlier irreversible deadline. Seek separate permission only for a timely, cash-positive remedy.'],
['B   International account director','Does one Dutch 400GE terminal purchase remain open beyond current contracts, nominations and planned sales coverage?','One file. At most 24 person-hours in 5–10 business days. Close duplicates. Only a distinct, supportable purchase can justify a discovery request.']
],[76,76],10.7)
stripe(360,'BEFORE EITHER CHECK     /     CONFIRM WHO CAN DO THE WORK','Keep the two ceilings separate. A already includes three coordination hours. B uses all 24 proposed hours without identifying separate time for Quality and sponsor sign-off. Resolve the allocation or narrow the work.')
txt(36,451,'Decision status',10.7,'b',gold)
para(36,471,'No hours, spending, contact, pilot or investment are authorized. Limited use of the corporate baseline and unreleased A7 and B7 submissions keep this recommendation provisional. The original role proposal was unavailable. Candidate fit was outside scope.',710,10.8,'r',body,15,3)
foot(1,'Evidence    C1-CLM-001–002, 016–024. A7-D01 and E7.2 R01–10. B7-DEC-001 and E12.1 F06/F10. PMO W8-00 and W8-05. The CNY 0 new spending limits are proposals. Existing time has an unknown economic cost.')
start(2,'ORGANIZATIONAL COVERAGE     /     SLIDE 2','Start with the capabilities already in place','Company disclosures identify credible owners for sourcing, product release and overseas selling. The relevant unknown is whether those people can resolve a particular decision before its deadline.')
table(140,[140,305,273],['Existing coverage','What the company discloses','What would change the decision'],[
['Supplier coverage','Sales informs Product Management, which sets demand. Procurement negotiates. Management reports multiple sources, advance buying and longer agreements.','Identify the released grade, plant and week. Test net rights and competing builds. None of the 22 control points has a measured residual.'],
['Product and factory','The company reports a dedicated coherent team, multidisciplinary product introduction, order-led planning and separate quality controls.','Check actual test slots and customer approval. A technical or factory constraint may remain even if an executive intervenes.'],
['International sales','The company reported overseas coherent sales in 2024. Sales and local support expansion were already planned. SURF named an incumbent optics supplier.','Identify the actual payer, part and remaining choice. None of 45 purchase records has cleared independent review.'],
['Investment decisions','The President can form an investment team. For covered securities, the Investment Department leads diligence and the President chairs a separate committee.','Verify the current delegation, conflicts, cost of time and signing path. This policy applies to investments. It does not assign a sales account.']
],[74,74,74,74],10.1)
stripe(447,'EXECUTIVE ACCESS','Liu Sheng holds both the Chairman and chief executive roles. Test an escalation through the existing executive team. A proposed direct report must show which decision would change and how much time it would save.',65)
foot(2,'H82 Global Offering pp171, 177–181, 187, 213, 274. H45 Interim Report pp2, 11, 15–16, 42. S081 pp11–12, 22–25. 2024-003 Q2. S211 arts 9–12. S029 arts 13–18. SURF 4 Dec 2025. C1-CLM-003–018, 032. Company statements establish disclosed processes, not effectiveness.')
start(3,'ORGANIZATIONAL ALTERNATIVES     /     E14.2','Escalate only the decision that is stuck','First separate an ownership delay from unavailable rights, constrained testing, an existing award or a customer decision. Each has a different remedy.')
table(142,[154,274,290],['Model','Where it could work','Cost, risk and stopping point'],[
['1    Existing functions','Default for two independent files. Current owners retain the supplier and account relationships.','Confirm availability and authority. If neither business case survives, close both extra files.'],
['2    Business unit','Prefer one unit head when the same unit controls the order, resources and economics.','Local incentives can displace a better group order. Verify decision rights across entities.'],
['3    Temporary task force','Use one existing lead for a specific interdependent decision that normal escalation cannot resolve in time.','Count specialist preparation and backfill. Return the file to its owner at disposition or expiry.'],
['4    Executive sponsor','For recurring cross-unit choices, test whether an existing executive can arbitrate priorities within delegated limits.','Charge executive time once. Transfer stable work to the operating unit when the conflict ends.'],
['5    Chairman-sponsored mandate','Reconsider a fixed term only after repeated avoidable losses and failure of lower-cost remedies. Test direct reporting separately.','Include onboarding, oversight, disruption and handover. No automatic authority or renewal. Permanent scope requires a separate case.']
],[53,53,56,56,65],10.2)
stripe(462,'WHAT COULD REVERSE THE DEFAULT','Reconstruct a profitable decision missed after all prerequisites were ready. Show that reassignment, a short team and a sponsor would recover less value than the proposed owner after all costs.',59)
foot(3,'C1-CLM-021–027, 031. E14.2 alternatives, branches and hypotheses. A7 §7. B7 §5 and B7-ASM-011 propose two independent recurring buying chains or a binding multi-release equivalent before testing separate commercial ownership. No such qualifying workload is established.')
start(4,'ORGANIZATIONAL VALUE     /     E14.3','A ten-day gain needs substantial cash at stake','A coordinator creates timing value only if cash moves. For each CNY 1 million of additional present cost, compare the following independent break-even amounts. Actual benefits and costs remain unknown.')
data=list(csv.DictReader(open('EXHIBITS/E14.3_thresholds.csv')))
m=list(data[0])[2:7]
metrics=['Recover lost cash at end 2027','Move end 2028 cash to end 2027','Advance end 2027 cash by 10 days','Earn equal cash each year, 2027–31']
box(36,143,718,26,ink)
txt(45,160,'Nominal free cash flow, CNY m',9.7,'b',white)
for i,r in enumerate(data):txt(442+99*i,160,f"{float(r['rate_decimal']):.0%}",10,'b',white,True)
for j,t in enumerate(metrics):
 y=169+j*36
 if j%2==0:box(36,y,718,36,'#F2F6F7')
 box(453,y,99,36,light);txt(45,y+22,t,10.7,'s',body)
 for i,r in enumerate(data):txt(442+99*i,y+22,f"{float(r[m[j]]):,.3f}",11.5,'b' if i==1 else 'r',sea if i==1 else body,True)
 line(y+36)
para(36,334,'Annual nominal discount sensitivities. ACT/365 fixed from 19 Dec 2026. Ten calendar days is an independent example. The last row is per year. Exceed unrounded parity. No terminal value or company hurdle is assumed.',710,9.3,'r',muted,13,2)
txt(36,379,'TWO OTHER WAYS TO TEST THE CLAIM',9.5,'b',sea)
para(36,398,'At 10%, if the delayed cash is worth 100 times the cost today, bringing it forward must save at least 39 whole days. Separately, if success is worth 100 times the cost more than failure, the chance of success must rise by more than one percentage point.',715,10.6,'r',body,14,3)
stripe(451,'COMPARE THE SAME CASH ONCE','Require higher net value than both current teams and the best feasible alternative. Include lost core work and specialist time. Never add a second benefit for the same order, buyer or protected shipment.',62)
foot(4,'C1-M01 Thresholds rows 13–25. C1-ASM-001–006, 009 and 014. E14.3_annual.csv preserves dated receipts and reversals. These are isolated arithmetic tests. All company-specific cash inputs remain unknown. No project outcome is credited to a role.')
pdf.save()

