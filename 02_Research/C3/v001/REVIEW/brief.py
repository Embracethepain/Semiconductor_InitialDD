"""Render the internal decision brief from v001. All dimensions in points."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import csv
for name,face in [('R','LiberationSans-Regular'),('B','LiberationSans-Bold'),('T','LiberationSerif-Regular')]:
 fm.registerFont(TTFont(name,str(next(Path('/usr/share/fonts/truetype').glob('liberation*/'+face+'.ttf')))))
W,H=960,585
c=canvas.Canvas('C3_Committee_Brief.pdf',pagesize=(W,H),pageCompression=1)
c.setTitle('Zhongji InnoLight  /  C3  /  Resource decision and conditional roadmap');c.setAuthor('Strategy and commercial diligence')
ink='#102C42';muted='#446075';teal='#006A65';light='#E5F3EF';grey='#EFF4F6';rust='#9D491C';tan='#FCF1E5';white='#FFFFFF'
def rect(x,y,w,h,fill):c.setFillColor(HexColor(fill));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def tx(x,y,t,size=13,color=ink,font='R',right=False):
 c.setFont(font,size);c.setFillColor(HexColor(color));(c.drawRightString if right else c.drawString)(x,H-y,t)
def par(x,y,w,t,s=13,co=ink,font='R',ld=1.27):
 lines=[];line=''
 for word in t.split():
  val=(line+' '+word).strip()
  if fm.stringWidth(val,font,s)>w:
   lines.append(line);line=word
  else:line=val
 lines.append(line)
 for j,line in enumerate(lines):tx(x,y+j*s*ld,line,s,co,font)
 return y+(len(lines)-1)*s*ld
def start(n,tag,title,sub):
 rect(0,0,W,7,teal);tx(38,33,'ZHONGJI INNOLIGHT     /     INVESTMENT COMMITTEE                                      C3    '+tag.upper(),10,teal,'B');tx(922,33,'CONFIDENTIAL     /     PRELIMINARY',10,muted,'B',1)
 assert fm.stringWidth(title,'T',32)<890
 tx(37,76,title,32,ink,'T');y=par(39,103,878,sub,14,muted);assert y<127,y
def end(n,s):
 rect(38,532,884,1,'#C9D7D9');tx(38,548,s,9.3,muted);assert fm.stringWidth(s,'R',9.3)<888
 tx(38,568,'C3   /   v001      •      Evidence through 19 December 2026      •      Prepared 21 December 2026      •      Research only',9.5,teal,'B')
 tx(922,568,str(n).zfill(2)+'    /    05',10,ink,'B',1);c.showPage()
def table(y,widths,labels,records,heights,s=12.4,em=()):
 assert sum(widths)==884
 rect(38,y,884,27,ink);x=38
 for w,lab in zip(widths,labels):tx(x+10,y+18,lab,10.5,white,'B');x+=w
 y+=27
 for j,(vals,h) in enumerate(zip(records,heights)):
  rect(38,y,884,h,light if j in em else grey if j%2==0 else white);x=38
  for k,(w,t) in enumerate(zip(widths,vals)):
   b=par(x+10,y+18,w-19,t,s,teal if k==0 else ink,'B' if k==0 else 'R',1.17)
   assert b<=y+h-4,(t,b,y+h)
   x+=w
  y+=h
 return y
def band(y,label,note,ht=55):
 rect(38,y,884,ht,light);rect(38,y,4,ht,teal);tx(53,y+22,label,12.5,teal,'B');last=par(236,y+21,673,note,12.7,ink);assert last<=y+ht-5,(note,last)
start(1,'Decision','Keep both reviews on hold until one decision is at risk','Continue the existing supply plan and commercial routes. Keep Procurement and Sales accountable. No new role, work allocation or spending is warranted today.')
rect(38,143,884,79,ink)
for x,t,u in [(56,'0 new hours','No additional team commitment'),(354,'CNY 0','New spend or liability at either first gate'),(669,'1 decision','Per separately cleared review')]:
 tx(x,180,t,25,white,'B');tx(x,204,u,12,'#CBE6E0')
tx(38,252,'WHAT WOULD REOPEN THE DECISION?',11,teal,'B')
table(266,[156,290,237,201],['Proposed lead','One question worth answering','What the evidence says today','First stop after permission'],[
['A   /   Procurement','Would one profitable order lose whole, accepted modules after all qualified alternatives?','22 overlapping uncertainties. None of 12 structures qualifies for valuation.','40 person-hours or 10 working days. Stop earlier at the last safe decision.'],
['B   /   Account director','Does one unplaced SURF 400GE client purchase remain after prior and planned coverage?','38 conditional purchase records and 7 exclusions. None has cleared financial entry.','24 person-hours in 5–10 business days, subject to the earlier freeze.']],[81,81],13)
band(475,'Choice for the Chairman','Keep the current owners. Reconsider one narrowly defined review once its deadline, lawful access, signed staffing and displaced work are known.',46)
end(1,'Sources    C3-CLM-001, 007–012, 021   /   GA2–3, GB2–3 and GC1   /   Partner Release v005. Caps are proposals. Team opportunity cost remains unknown.')
start(2,'E14.7     /     Sequencing','Choose the review that could prevent the larger loss','The order of work depends on the next irreversible decision and the value lost by waiting. A shared job title does not establish a shared calendar.')
table(137,[143,244,238,259],['Choice','What could justify it','What could overturn it','Resource consequence'],[
['Defer both now','Protect delivery commitments while case evidence and signed capacity are missing.','A time-sensitive, profitable order or uncovered purchase could lapse.','No added hours. Reopen on dated evidence through the existing line.'],
['Existing owners','Procurement controls the supply return. Sales owns the customer record.','One operating unit may control all relevant capacity, margin and service.','No extra coordinator. Escalate an unresolved priority to a delegated executive before expiry.'],
['A first','A supplier reports bookings into October 2028. An eligible lot could disappear.','An approved exchange or the test line may remove the advantage of extra supply.','Check one order. Obtain the expiry, exact bin, customer approval and net cash before asking for a supplier inquiry.'],
['B first','A separately contestable release could expire before the next refresh.','SURF names Salumanus and Nomios. Existing supply or a closed specification may cover the purchase.','Check 019 against 017 and the existing channel. A positive result could justify one discovery request.'],
['Check both, then select one','A second review is valuable if it changes a decision enough to pay for its delay and effort.','The same controller or approver may be needed at the same time.','Separate approvals, hours and returns. Parallel work needs disjoint slots. Otherwise sequence or hold.']],[61,64,69,69,69],12.2,(0,))
tx(38,519,'D1 must resolve competing uses of scarce time. Neither company-specific return nor forgone cash is established.',12.1,teal,'B')
end(2,'Sources    C3-CLM-002–008, 015, 021–023   /   HKEX Global Offering pp180–181, 274   /   Shijia Q1 pp7-1-7 to 8   /   SURF 4 Dec 2025 and 23 Nov 2026.')
start(3,'E14.8     /     Slide 14 roadmap','Close each file at its first limit and release the team','The first 100 days and six months are reporting horizons from a future authorization. The current decision starts neither clock.')
table(133,[145,268,266,205],['Conditional window','Slide 7    /    Laser supply','Slide 12    /    International sales','Decision authority'],[
['Before access','Procurement needs a profitable order, expiry and lawful record scope.','The existing account owner needs a distinct decision, access and channel consent.','Manager, officer and custodian confirm scope. Protect core delivery.'],
['First 10 working days at most','G1   Check the deadline first. Reconcile calls, stock, yield, released lots and whole modules by week. Test cash after recovery.','S0   Check aliases by day 2, match 019 and 017 by day 5 and return by day 10. Verify both ends and the last qualification start.','Stop at earlier cap, expiry, freeze or revocation. Return a close, hold or fresh request.'],
['By day 100 if separately cleared','G2   Ask one controlled question only if the lower shortage bound, extra accepted output and cash at risk are positive and a timely cure exists.','S1–S3   One permitted conversation, separate specification exchange, then feasibility. These stages alone span 4–9 weeks after S0 before waits.','New permission for each act. No reply by expiry ends the request. No sample or payment.'],
['By month six if separately cleared','G3–G7   Test feasibility, price rights, obtain approvals and release each lot separately. Time and cost are unknown.','S4–S6   Trial, order and replication require new decisions. Time to an order decision could reach 29 weeks after S0, before collection.','Quality retains release rights. Finance and Legal check limits. Hand back all claims and dates.']],[63,80,87,83],12.3)
band(479,'When slots collide','Protect existing commitments. Test a backup and both sequences. If the conflict cannot be resolved within authority and time, hold the affected case.',46)
end(3,'Sources    E14.8 P00–P07, A7-D01–04, B7-DEC-001, C2-H01 v002, W10-02/03. B timing excludes approval waits, delivery and collection. No automatic progression.')
start(4,'E14.9     /     Capacity','Both proposed ceilings are full before sign-off is verified','The proposed split leaves no room for extra work. Managers would need to show where each missing duty already fits or submit a narrower plan.')
tx(38,148,'ITEMIZED PERSON-HOURS PER REVIEW',11,teal,'B')
for i,(label,n,pieces) in enumerate([('A    Procurement review',40,[(12,'12'),(10,'10'),(8,'8'),(10,'10')]),('B    Account review',24,[(8,'8'),(6,'6'),(10,'10')])]):
 y=178+i*85;tx(38,y,label,13,ink,'B');tx(503,y,str(n)+' / '+str(n)+' h',13,teal,'B',1);x=38
 for (count,t),color in zip(pieces,[ink,teal,'#416891']+['#766143'] if i==0 else [ink,teal,'#416891']):
  w=count*11.6;rect(x,y+11,w-1,28,color);tx(x+w/2-6,y+30,t,12,white,'B');x+=w
 tx(38,y+56,['Procurement + account    /    Engineering + Quality    /    Finance + Legal    /    Other','Account    /    Product    /    Controller + counsel'][i],10.6,muted)
rect(535,139,387,185,tan);tx(551,162,'THREE DUTIES WITH UNKNOWN TIME',11,rust,'B')
for y,u,t in [(192,'A','Executive and records permission'),(219,'B','Quality review of the qualification calendar'),(246,'B','Business unit and sponsor disposition')]:
 tx(551,y,u,12,rust,'B');tx(581,y,t,12.4,ink)
par(551,276,345,'One extra hour for each duty would take A to 41 hours and B to 26. Both would exceed their limits.',13,rust,'B')
table(343,[190,342,352],['Pressure point','What to verify','What to do if it fails'],[
['Same person or facility','Account functions face 12 hours across both designs, Finance 11 and Legal 7 if the same teams are involved.','Preserve mandatory slots. Count executive minutes once. A changed schedule needs a fresh entry check.'],
['Opportunity cost','Identify changed payroll or backfill and any remaining cash lost on displaced work.','Use each event once. Unknown displacement prevents a reliable economic ranking.']],[65,62],12.4)
tx(38,516,'A’s other 10 hours cover planning 5, Treasury 2 and coordination 3. No specialist capacity or savings are assumed.',11.8,teal,'B')
end(4,'Sources    E14.9 resources and scenarios   /   C2-CLM-012–013   /   C3-CLM-011–012, 015   /   PMO-035. Common scale for both bars. Stress only, no overtime.')
start(5,'Economic tests     /     Transfer','A faster decision matters only if it changes the cash','Separate loss prevention from timing. Use the same obligation and product across the forward plan, the proposed action and the best feasible alternative.')
tx(38,151,'A    /    PRESENT VALUE OF CNY 1',11,teal,'B');tx(494,151,'B    /    ANNUAL CASH NEEDED AT PARITY',11,teal,'B')
for x,y,t,val,ratio,color in [(38,184,'Lost 2027 cash protected','0.906 CNY',.906,teal),(38,239,'2028 cash moved to 2027','0.083 CNY',.083,ink),(494,184,'First cash in 2028','CNY 348,198',.348198/.5,teal),(494,239,'First cash in 2029','CNY 488,213',.488213/.5,ink)]:
 tx(x,y,t,13,ink);tx(x+410,y,val,13,color,'B',1);rect(x,y+10,410,12,grey);rect(x,y+10,410*ratio,12,color)
par(38,290,410,'A delay that reverses in 2028 preserves only the timing difference. A renewable exchange can erase the premium.',12.5,muted)
par(494,290,413,'CNY 1m paid at entry and level receipts through 2031. A one-year delay raises annual break-even by 40.2%.',12.5,muted)
table(343,[161,723],['Later decision','Minimum proof before progression'],[
['Commit resources','Beat both alternatives and the applicable materiality floor. Fund the downside by legal payer and currency. Keep gross exposure and no-recovery loss limits separate.'],
['Transfer or scale','Hand routine obligations to the existing unit. Require accepted output, collection, repeat demand, support capacity and a funded plan before scale.'],
['Reconsider a role','Show recurring preventable loss after ordinary remedies. A fixed technical wait earns no staffing credit. A new role and direct reporting each need independent evidence.']],[49,49,49],12.4)
end(5,'Sources    E14.9 annual and parity   /   A6 E6.3, B6 E11.3, C1-M01 v002. Separate 10% ACT/365 illustrations from 19 Dec 2026. No company forecast or hurdle.')
c.save()
