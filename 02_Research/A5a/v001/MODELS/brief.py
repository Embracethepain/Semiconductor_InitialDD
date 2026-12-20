from pathlib import Path
import os,csv
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.colors import HexColor
os.chdir(Path(__file__).resolve().parents[1])
for k,f in [('R','Regular'),('B','Bold'),('I','Italic')]:fm.registerFont(TTFont(k,'/usr/share/fonts/truetype/liberation/LiberationSans-'+f+'.ttf'))
C=Canvas('A5a_Chairman_brief.pdf',pagesize=(960,600))
C.setTitle('Zhongji InnoLight  /  A5a  /  Laser supply and InP screening');C.setAuthor('Investment diligence • A5a')
N='#102C44';T='#006D69';D='#203D51';G='#526A79';L='#D2E0E5';W='#FFFFFF';P='#EFF5F7';M='#DEF2EC';O='#A34A1D';A='#FDF1E6'
src={x['source_id'][8:]:x for x in csv.DictReader(open('SOURCES.csv'))}
def box(x,y,w,h,co): C.setFillColor(HexColor(co));C.rect(x,600-y-h,w,h,stroke=0,fill=1)
def line(x,y,xx,yy,co=L,width=.65):
 C.setStrokeColor(HexColor(co));C.setLineWidth(width);C.line(x,600-y,xx,600-yy)
def txt(x,y,t,z=12,b='R',c=D,align='L',mx=0):
 t=str(t);C.setFillColor(HexColor(c));C.setFont(b,z);w=fm.stringWidth(t,b,z)
 if mx and w>mx+1:print('over',t,w,mx)
 {'L':C.drawString,'R':C.drawRightString,'C':C.drawCentredString}[align](x,600-y,t)
def par(x,y,t,w,z=12,b='R',c=D,lead=None,maxlines=0):
 lead=lead or z*1.28;words=t.split();l='';q=[]
 for a in words:
  if fm.stringWidth(l+' '+a,b,z)>w and l:q.append(l);l=a
  else:l=(l+' '+a).strip()
 if l:q.append(l)
 if maxlines and len(q)>maxlines:print('wrap',maxlines,len(q),t)
 for j,u in enumerate(q):txt(x,y+j*lead,u,z,b,c)
 return y+len(q)*lead
def start(n,section,title,dek):
 box(0,0,960,6,T);txt(34,30,'ZHONGJI INNOLIGHT     /     INVESTMENT COMMITTEE                                      '+section,10,'B',T)
 txt(926,30,'A5a   •   v001      /      19 DEC 2026      /      '+str(n).zfill(2),10,'B',G,'R')
 txt(34,68,title,26,'B',N,mx=892);par(34,95,dek,889,13,'R',D,17,2);line(34,125,926,125)
def end(note,keys):
 line(34,530,926,530);par(34,545,note,890,9.5,'R',G,11,2);x=34
 txt(x,573,'Sources',9.5,'B',G);x+=45
 for k in keys.split():
  txt(x,573,k,9.5,'B',T);w=fm.stringWidth(k,'B',9.5)
  if src[k]['url']:C.linkURL(src[k]['url'],(x,24,x+w,38),relative=0,thickness=0)
  x+=w+12
 txt(926,573,'CONFIDENTIAL     /     PROVISIONAL     /     NO OUTREACH',9,'B',G,'R')
 C.showPage()
def head(x,y,w,t):txt(x,y,t,11,'B',T,mx=w)
def colrow(x,y,w,cols,labels):
 box(x,y,w,29,N)
 for i,a in enumerate(labels):txt(x+cols[i]+9,y+19,a,10.5,'B',W,mx=(cols+[w])[i+1]-cols[i]-12)
def note(x,y,k,t,w,z=12):txt(x,y,k,z+1,'B',N,mx=w);return par(x,y+18,t,w,z,'R',D,15,4)
start(1,'SLIDE 5    /    SCREENING INPUT','Hold new laser commitments until a profitable order is at risk','Five groups warrant an internal records check. None has demonstrated a right that would deliver more customer-approved modules on time than the current plan and the best feasible alternative.')
head(34,151,519,'E5.2     PARENT GROUPS REMAINING AFTER EACH TEST')
f=[x for x in csv.DictReader(open('EXHIBITS/E5.2_funnel.csv')) if x['basis']=='Parent']
for i,(label,n) in enumerate(zip(['Groups reviewed','Technical fit','Timing and supply','Potential rights','Preliminary feasibility','Incremental value'],[24]+[int(x['pass_or_conditional']) for x in f])):
 y=170+i*39;txt(34,y+15,label,12,'B' if i in (0,5) else 'R',N);box(180,y,310,19,P)
 if n:box(180,y,310*n/24,19,N if i==0 else T)
 else:box(180,y,2,19,O)
 txt(521,y+15,n,14,'B',T if n else O,'R')
line(547,148,547,406)
head(571,151,348,'WHAT TO VERIFY FIRST')
note(571,178,'1   Match each approved build','Start with Yuanjie for DR8 continuous-wave (CW) power, Furukawa for four wavelengths and Lumentum for 200G electroabsorption-modulated lasers (EMLs).',350,11.7)
note(571,266,'2   Trace competing claims','Check unfilled releases, customer priority and shared processing. A second vendor can depend on the same wafer or test line.',350,11.7)
note(571,343,'3   Stop without an additional shipment','All 22 supply gaps remain unverified. Require approval before design freeze and an extra profitable shipment by the promised date.',350,11.7)
box(34,425,892,81,M);txt(48,449,'What the five groups represent',14,'B',T)
par(48,470,'Eight product and contract combinations across Yuanjie, Furukawa Electric, Lumentum, Shijia and Wuhan Elite reach the final test. All eight lack an order-level comparison. The formal shortlist is empty. Continue existing sourcing and supplier development.',858,12.5,'R',N,16,2)
end('Counts are cumulative. A group continues with at least one surviving path rated pass or conditional. Unknowns stop that path. The screen is selective. Zero refers to advancement. Supply adequacy remains unknown. E5.2, A5a-CLM-001, 012–013, 018.','CN04 CN06 CN07 CN11 JP13 NA03 NA23 I01 I03')
start(2,'E5.3    /    CONDITIONAL COMPARISON','Check existing lines before paying for future capacity','Rank the records to inspect within each need. Change the order immediately if another source already holds the required customer and site approval. No current supplier qualification is assumed.')
cols=[0,147,371,640];colrow(34,144,892,cols,['Build and test','First records to inspect','Right to verify','What could rule it out'])
content=[
('01   DR8 CW','Yuanjie • 70/100 mW CW in volume. Historic InnoLight trade makes overlap the first check.','Trace actual receipts and signed calls. If uncovered, verify an independent line and weekly minimum at the required hot, aged power.','The old purchase preference was void. The group’s fund holding and anonymous orders provide no protected units.'),
('01   Other CW lines','Furukawa and Lumentum have specific power data. Check Wuhan Elite and Shijia next.','Compare accepted bins on existing lines. Test a short Shijia reservation only after a mix change or approved substitute fails.','The strongest buyers may already have priority. Iwate and Greensboro are scheduled too late for a first-half 2027 bridge.'),
('02   Dual FR4 CW','Furukawa • four peaks at nominal 100 mW. Lumentum A8 • above 70 mW across its grid.','Call the scarce color or exchange surplus stock under existing terms. Require per-color floors and replacement before the build.','A8 specifies above 100 mW at 1311 nm. The other wavelengths may miss the build’s hot minimum.'),
('03   200G EML','Lumentum • 115 GBd PAM4 part and a family availability statement.','Test the approved package first. For repeat gaps compare a callable volume band with a bridge to another approved source.','NVIDIA has capacity rights. Verify remaining output, customer release and continuity under the pending Marvell transaction.')]
for i,row in enumerate(content):
 y=173+i*73;box(34,y,892,73,P if i%2==0 else W)
 for j,t in enumerate(row):par(43+cols[j],y+17,t,(cols+[892])[j+1]-cols[j]-17,11.4,'B' if j==0 else 'R',N if j==0 else D,14,4)
line(34,466,926,466)
par(34,486,'Keep Mitsubishi Electric and Optoway in reserve. Both publish 200G EML specifications. Neither record establishes a deliverable approved lot. For Sumitomo Electric, confirm the exact grade and priority held by long-term buyers.',890,12,'B',N,16,2)
end('Power refers to the published device specification. Actual output after attach, aging and splitting is unknown. A-REQ-001 and A3-REQ-01–03 remain on hold. M00 precedes M01 or M02. M04 is temporary and M03 requires repeated demand.','CN08 CN11 CN18 CN20 JP01 JP08 JP13 JP14 NA02 NA03 NA04 NA06 EA01')
start(3,'E5.3    /    PHYSICAL TEST','The right wavelength can recover more sets than extra volume','In a hypothetical 10,000-module build, the four colors have 9,900, 10,100, 10,000 and 10,000 accepted emitters. One of each is needed. The first color limits output to 9,900 sets.')
head(34,152,505,'EXTRA COMPLETE SETS IN ONE BUILD')
for j,(l,v,e) in enumerate([('Add 100 surplus B',0,100),('Add 25 of each color',25,100),('Add 100 scarce A',100,100),('Swap 100 B for 100 A',100,0),('Same swap with test cap',50,0)]):
 y=184+47*j;txt(34,y+14,l,11.8,'B' if j>=3 else 'R',N);box(195,y,234,18,P);box(195,y,max(1.8,2.34*v),18,T if j==3 else (O if j==4 else N));txt(456,y+14,v,12,'B',N,'R');txt(536,y+14,'+'+str(e) if e else '0',12,'B',G,'R')
txt(536,170,'Net extra die',9.7,'B',G,'R')
line(560,147,560,412)
note(585,163,'What the exchange buys','Moving 100 units from B to A balances all four colors. The same 40,000 emitters then support 10,000 sets. An equal increase across the colors helps only 25 sets.',335,11.8)
note(585,267,'What can still prevent delivery','If final test can release only 9,950 sets, the exchange restores 50. If the limit is 9,900, it restores none. A larger purchase cannot fix that bottleneck.',335,11.8)
box(34,428,892,79,M);txt(49,450,'Contract implication',13,'B',T)
par(49,472,'Specify each wavelength, accepted output at the agreed test plane, the exchange window and replacement before the shipping deadline. Reconcile inventory, existing orders and the same production line before paying for extra capacity.',856,12.4,'R',N,16,2)
end('A4-CLM-016, A4-ASM-008 and A5a-ASM-006–007. The last row adds an A5a test limit. All cases reset to the same initial stock. No spares, yield loss, cost or observed swap right. One complete set per hypothetical dual FR4 module.','I07 I14 JP13 NA02 EA03')
start(4,'E5.1    /    RIGHTS AND EXECUTION','Verify who bears a shortage and which line can recover it','A seller may offer the right product while retaining discretion to ration it. Establish who must deliver replacement parts, from which approved line, and by what date.')
cols=[0,172,522];colrow(34,145,892,cols,['Evidence check','What the original record establishes','Decision consequence'])
rows=[
('Sivers and SemiNex','Sivers reports a USD 3.4m SemiNex order and expects expanded Glasgow production in Q1 2028. The program includes external light sources.','Keep the companies separate. Trace wafer, epitaxy, screening and backup sites before counting independent supply. A shared program alone cannot prove overlap.'),
('Seller remedies','SemiNex’s posted terms excuse certain shortages and yield failures. A US Sumitomo affiliate’s terms allow shipment proration in specified circumstances.','Obtain the actual seller’s signed terms. Require a priority floor net of senior claims, a tested backup inside the time left and a refund or cover remedy.'),
('Foundries and epitaxy','SMART offers dedicated O-band runs. Its joint GlobalFoundries service targets H2 2027. LandMark discloses a 2027–30 supply obligation to an unnamed buyer.','Only reopen a foundry route after tracing the failed step. Require process rights and accepted die yield, plus a customer-approved path to final test.'),
('Prior rights and control','IQE reports MACOM influence and a Tower agreement. Accelink shareholders approved an Almae proposal covering a licence and a ten-year lease of three tools.','Check consents, competing uses, transfer restrictions and dates. A proposal does not demonstrate signing. An equity stake gives no automatic allocation.')]
for j,row in enumerate(rows):
 y=174+70*j;box(34,y,892,70,P if j%2==0 else W)
 for i,t in enumerate(row):par(43+cols[i],y+17,t,(cols+[892])[i+1]-cols[i]-19,11.35,'B' if not i else 'R',N if not i else D,14,4)
line(34,455,926,455)
par(34,477,'Reopen only for a profitable, dated requirement after existing coverage. Compare the smallest enforceable remedy with the best timely alternative. Keep A5b and A6 closed until the required reviews and approvals.',885,12.5,'B',T,16,3)
end('These examples concern different issuers, countries and contracts. None proves InnoLight terms. Item, end-use, destination and technical-data permissions require separate review. E5.1 paths and A4 tests R1–R9.','SP01 SP07 SP09 SP10 SP15 SP16 SP19 SP20 SP27 JP10 EA05 I05')
C.save()
