"""Rebuild the committee reading copy from v001. ReportLab and Liberation Sans."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import csv
for name,variant in [('L','Regular'),('B','Bold')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/LiberationSans-'+variant+'.ttf'))
W,H=1080,607.5
c=canvas.Canvas('C2_Chairman_Brief.pdf',pagesize=(W,H))
c.setTitle('Zhongji InnoLight | C2 | Ownership and decision rights')
c.setAuthor('ZJI DD | C2')
navy='#0C2F48';teal='#00695F';ink='#14394D';rust='#954725';muted='#465F6F';light='#C9D7DC';white='#FFFFFF'
def text(x,y,t,size=15,font='L',color=ink,align='left',maxw=None):
 w=fm.stringWidth(t,font,size)
 if maxw and w>maxw+1:raise ValueError((t,w,maxw))
 c.setFillColor(HexColor(color));c.setFont(font,size);getattr(c,{'left':'drawString','right':'drawRightString','center':'drawCentredString'}[align])(x,H-y,t)
def wrap(t,w,s,f):
 rows=[]
 for p in t.split('\n'):
  line=''
  for word in p.split():
   new=(line+' '+word).strip()
   if fm.stringWidth(new,f,s)>w:
    if line:rows.append(line)
    line=word
   else:line=new
  rows.append(line)
 return rows
def para(x,y,t,w,s=15,f='L',col=ink,lh=1.22,n=10):
 lines=wrap(t,w,s,f)
 if len(lines)>n:raise ValueError((t,lines))
 for j,u in enumerate(lines):text(x,y+j*lh*s,u,s,f,col,maxw=w)
 return y+len(lines)*s*lh
def rule(y,x=43,x2=1037,col=light,lw=.75):
 c.setLineWidth(lw);c.setStrokeColor(HexColor(col));c.line(x,H-y,x2,H-y)
def top(label,title,deck):
 text(43,32,'ZHONGJI INNOLIGHT     /     INVESTMENT REVIEW',11,'B',teal)
 text(1037,32,label,11,'B',muted,'right')
 rule(43,col=navy,lw=1.35)
 text(43,82,title,28,'B',navy,maxw=997)
 para(43,112,deck,985,16,'L',muted,1.18,2)
def foot(page,sources):
 rule(553)
 para(43,569,sources,990,10.4,'L',muted,1.15,2)
 text(43,595,'CONFIDENTIAL     /     C2   v001     /     PROVISIONAL     /     Evidence through 19 Dec 2026     /     Prepared 21 Dec 2026',10,'B',muted)
 text(1037,595,str(page)+'    /    5',10,'B',muted,'right');c.showPage()
def table(y,heads,widths,data,dy,size=14):
 assert sum(widths)==994
 x=43
 for i,t in enumerate(heads):
  text(x,y,t,12,'B',teal,maxw=widths[i]-9);x+=widths[i]
 rule(y+9,col=teal,lw=1.2)
 yy=y+9
 for j,row in enumerate(data):
  height=dy if isinstance(dy,int) else dy[j]
  x=43
  for i,t in enumerate(row):
   f='B' if i==0 else 'L'
   bottom=para(x,yy+size+9,t,widths[i]-15,size,f,navy if i==0 else ink,1.18)
   if bottom-size*1.18>yy+height-5:raise ValueError((row[0],i,t,bottom-size*1.18,yy+height))
   x+=widths[i]
  yy+=height;rule(yy)
 return yy
def call(y,heading,t):
 text(43,y,heading,15,'B',rust,maxw=994)
 end=para(43,y+23,t,985,14.4,'L',ink,1.22,3)
 assert end-17<545,(heading,end)
top('SLIDE 14     /     E14.5     /     PROPOSED OPERATING MODEL','Keep laser sourcing with Procurement and account coverage with Sales','Defer a new Chairman-sponsored role. Neither file shows a lost order that a different owner could have saved.')
text(43,155,'Before either check',16,'B',navy)
para(252,155,'An authorized executive, unit manager and records owner must confirm scope, access, available time and expiry. Without that approval, continue current operations.',780,15,'L',ink,1.2,2)
table(214,['ACCOUNTABLE OWNER','1   ORIGINATE','2   UNDERWRITE','3   EXECUTE'],[209,238,270,277],[
['A   /   Procurement\nOne laser order','Find the first profitable order facing an irreversible deadline.','Match released lots to weekly needs. Test changes to delivery terms and qualified alternatives.','Close, hold or request a separate supplier inquiry. Stop at the first limit.'],
['B   /   Account lead\nOne SURF overlap test','Check for an uncommitted 400GE line. Check whether records 019 and 017 overlap.','Confirm buyer authority, support at both ends and cash beyond current sales plans.','Close, hold or request separate discovery. The account stays with Sales.']],89,15)
text(43,430,'Escalation',15,'B',teal)
para(186,430,'If a complete file risks missing a deadline, the delegated executive can resolve priorities within their authority. Technical release, contracts, spending and investments retain separate approvals.',846,15,'L',ink,1.22,2)
call(489,'Decision requested','Endorse this division of responsibility for planning only. No file access, contact, funding or hiring follows. C3 and C4 must reconcile staffing and outcomes before GC2 and D1 review.')
foot(1,'GC1-D01 and C2-SCOPE-01 • C1-CLM-023 • A7-D01 • B7-DEC-001 • C2-CLM-010–013, 020–021, 026. Issuer Global Offering, pp180–181. The proposed file owners and their authority are unverified.')
top('E14.4     /     INTERNAL TESTS','Both proposals use their full time limits before sign-off is confirmed','Treat the limits as ceilings for separate requests. Verify whether the listed hours include each required approval before assigning work.')
table(164,['CONTROL','A   /   ONE ORDER WITHIN TWO QUARTERS','B   /   ONE SURF 400GE PURCHASE'],[177,410,407],[
['Proposed limit','40 person-hours, including 3 for coordination. Stop at the last safe start or working day 10 if earlier.','24 person-hours over 5–10 business days. Stop sooner if the decision freezes or the hours run out.'],
['Unresolved time','Legal and the record owner must verify access and signatures. Confirm the executive’s time inside the cap.','Quality owns the test calendar. The unit and sponsor must approve the return. Neither duty has separate hours.'],
['Evidence to seek','Match each qualified lot to a customer, site, revision and week. Verify that a remedy produces more accepted modules and changes cash.','Match 019 to 017, orders, stock, plans, aliases and prior bids. Check buyer discretion, the exact product at both ends and a lawful route.'],
['Close or hold','Close if covered or another bottleneck binds. Hold if the shortfall range includes zero and has a positive upper bound, or evidence is missing.','Close duplication without benefit. Hold uncertain access or incomplete technical evidence. Neither a rollout nor an award proves an open order.'],
['Next request only','A positive minimum shortfall, additional accepted output, attributable cash and an on-time lawful remedy permit a request for G2.','Only a plausible incremental purchase, supported route and viable timing justify requesting S1. Independent G09 is still required for live underwriting.']], [61,62,70,69,69],14)
para(43,532,'Each proposal caps new spending and liability at CNY 0. Existing time can displace paid work. Narrow or defer a file that cannot fit.',990,14.2,'B',rust,1.15,1)
foot(2,'A7-ORD-01–16, R01–10, corrected T01–03 • B7-F01–10, S0 sequences 1–4 • C1-REV-06 • W9-03 / PMO-035. Current laser plan S0 and sales plan M0 remain in force. B7 S0 names an internal check.')
top('E14.5     /     RESERVED DECISIONS','The instrument determines who must approve a commitment','The Chairman and chief executive roles were combined in the issuer’s interim disclosure. Record which authority is being exercised and count the executive’s time once.')
table(163,['DECISION','WHO PREPARES IT','WHO RETAINS AUTHORITY'],[200,318,476],[
['Technical release','Product and engineering define the exact build. Quality checks evidence and timing.','Quality, design authority and any required customer or host approval remain separate. A passed test cannot bind a customer.'],
['External contact','Procurement leads the supplier route. Sales leads the account route.','Require a named executive mandate, Legal clearance, channel consent where applicable, a script and expiry. Negotiate, disclose or sign only under separate powers.'],
['Purchase or licence','Procurement and Legal classify the terms before offering them.','Article 110 distinguishes routine materials purchases from covered deals, including licences and R&D transfers. Check the actual contract, entity and approval schedule.'],
['Long-term investment','Use the prescribed review group and Strategy Committee. Finance tests economics.','Route the decision to the competent authority. The President implements approved work. Verify higher-level rules and any special delegation before signature.'],
['Covered securities','The Investment Department initiates the file. Check exclusions first.','The President-led Securities Investment Committee has its own process. Apply additional corporate, conflicts and listing approvals where required.']],62,13.8)
call(509,'At the 10% boundary, pause for Legal and the Board Secretary','The external investment policy uses overlapping language. Verify the applicable measure, aggregation, charter and delegation before routing.')
foot(3,'Issuer charter arts 110, 112 and 141–143 • 2026-114 item 3 • 2026-115 p1 • S211 arts 5–15, 23 and 52–55 • S029 arts 3–5, 10–18 • H78 arts 8–11 • H45 p42. Proposed control design only. See C2-DR-01–23.')
top('E14.5     /     OWNERSHIP ALTERNATIVES','A new owner must change the outcome before the deadline','Reconstruct the first date when a complete, eligible file could be decided. Exclude time spent on unavoidable testing, buyer approvals and statutory review.')
table(162,['ALTERNATIVE','WHEN IT COULD BE BETTER','REASON TO STOP OR TRANSFER'],[228,390,376],[
['One operating unit','One unit controls the order, economics, people and support obligations.','Use its existing manager. Keep shared or reserved decisions with their proper owners.'],
['Temporary team','An avoidable handoff threatens material cash after normal escalation and resequencing.','Second one lead for that decision only. End at return, lost need or the earliest binding limit.'],
['Existing executive program','Recurring conflicts need cross-unit authority and a technical specialist alone cannot solve them.','Transfer routine delivery to the units. Retain only unresolved exceptions.'],
['Dedicated mandate','A fixed term has demonstrable value above every lighter solution after all costs and displacement.','Withhold today. Permanent scope and a direct Chairman line each need a separate case.']],56,14)
text(43,425,'How much cash would have to change?',17,'B',navy)
para(43,452,'At a 10% illustrative annual rate, CNY 1m of extra cost today breaks even if a different owner saves CNY 1.103m of otherwise lost cash at the end of 2027. If the only benefit is receiving cash ten days earlier, the receipt must be CNY 422.027m.',989,15,'L',ink,1.25,2)
para(43,510,'Both tests assume nominal group cash after tax. The decision must beat both the forward plan and the best feasible alternative after costs. A faster meeting alone earns no credit.',990,14.6,'B',rust,1.2,2)
foot(4,'C1 O1–O5, D0–D5 and V01–V06 • C2-CLM-024–026 • ACT/365 fixed from 19 Dec 2026. Timing shifts 31 to 21 Dec 2027. Mutually exclusive unit tests. No company salary, hurdle or return estimate.')
top('E14.6     /     CAPABILITY AND HANDOVER','Candidate fit remains unknown across all proposed activities','The original role proposal and individual evidence were unavailable in this review. A role description cannot establish a person’s track record.')
table(162,['WORK','EVIDENCE THAT WOULD MATTER','SUPERVISION AND LIMITS'],[175,418,401],[
['Originate','Attributable international introductions, channel consent and buyer or supplier decisions that existing coverage could not reach.','Sales and Procurement review a redacted overlap case. General international experience does not establish optics access.'],
['Underwrite','A diligence memo, working financial model, tested alternatives and realized cash. Identify the individual’s role in any technology transaction.','Finance, Treasury and corporate development review a prior case. Product and Quality test technical assumptions.'],
['Execute','Operating responsibility, negotiated terms, qualification records and handback through delivery and collection. Check results against a baseline.','Use a supervised stop decision and handover exercise. Legal, technical and commercial authority stays with authorized owners.']],79,14.2)
text(43,445,'What must be settled before the design changes',17,'B',navy)
para(43,474,'C3 must verify available people, competing work and the 100-day and six-month milestones for any approved work. C4 must define decision timing, accepted output and collected cash. Targets remain open.',989,15,'L',ink,1.23,2)
para(43,532,'Revisit C2 at GC2. D1 owns the portfolio choice. The hiring decision remains independent of both business cases.',990,14.5,'B',rust,1.16,1)
foot(5,'C2-K01–11 • C2-CLM-023 • C1-REV-07 • C2-SCOPE-01. No personal example, contact, credential or adverse finding inferred. Full activity, rights and evidence registers accompany this preliminary brief.')
c.save()
