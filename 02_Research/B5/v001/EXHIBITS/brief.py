from reportlab.pdfgen import canvas
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.lib.colors import HexColor
from pathlib import Path
import csv
E=Path(__file__).parent
for face,file in [('R','Regular'),('B','Bold'),('I','Italic')]:fm.registerFont(TTFont(face,'/usr/share/fonts/truetype/liberation/LiberationSans-'+file+'.ttf'))
C=canvas.Canvas(str(E.parent/'B5_Committee_Brief.pdf'),pagesize=(1000,620))
C.setTitle('Zhongji InnoLight   /   B5   /   Route to market');C.setAuthor('Commercial diligence   /   B5')
navy='#102F47';gray='#455C6C';aqua='#006857';amber='#975020';rule='#C8D6DB';mint='#E6F3EF';pale='#F1F5F7';black='#172E40'
def rect(x,y,w,h,fill):C.setFillColor(HexColor(fill));C.rect(x,620-y-h,w,h,stroke=0,fill=1)
def line(x,y,b,yy,col=rule,w=0.8,dash=False):
 C.setStrokeColor(HexColor(col));C.setLineWidth(w);C.setDash([5,4] if dash else []);C.line(x,620-y,b,620-yy);C.setDash([])
def t(x,y,txt,size=14,font='R',col=black,align='left',maxw=None):
 C.setFillColor(HexColor(col));C.setFont(font,size)
 if maxw and fm.stringWidth(txt,font,size)>maxw: print('long',y,txt)
 {'left':C.drawString,'right':C.drawRightString,'center':C.drawCentredString}[align](x,620-y,txt)
def wrap(txt,w,size=14,font='R'):
 out=[];v=''
 for word in txt.split():
  if fm.stringWidth(v+' '+word,font,size)>w and v:out.append(v);v=''
  v=(v+' '+word).strip()
 return out+[v]
def para(x,y,s,w,size=14,col=black,font='R',dy=None,lines=99):
 a=wrap(s,w,size,font)
 if len(a)>lines:print('overflow',y,len(a),s[:63])
 for n,v in enumerate(a):t(x,y+n*(dy or size*1.23),v,size,font,col)
def start(n,tag,title,sub):
 t(40,30,'ZHONGJI INNOLIGHT     /     COMMERCIAL DILIGENCE                                      B5     /     '+tag,11,'B',aqua)
 t(960,30,'PROVISIONAL     /     19 DEC 2026',11,'B',gray,'right')
 line(40,43,960,43,navy,1.3);t(40,82,title,27,'B',navy,maxw=925);para(40,110,sub,917,15,gray,lines=2)
def end(n,notes):
 line(40,562,960,562);para(40,579,notes,860,10.4,gray,lines=2)
 t(40,609,'CONFIDENTIAL     /     B5 v001     /     GB2 approval pending',9.5,'B',gray);t(960,606,str(n).zfill(2)+'    /    06',11,'B',aqua,'right');C.showPage()
def table(x,y,widths,head,body,rh,fs=13,highlight=-1):
 rect(x,y,sum(widths),31,navy)
 left=x
 for j,cell in enumerate(head):
  t(left+10,y+20,cell,12.4,'B','#FFFFFF',maxw=widths[j]-14);left+=widths[j]
 y+=31
 for i,r in enumerate(body):
  if i%2==0:rect(x,y,sum(widths),rh,pale)
  left=x
  for j,cell in enumerate(r):
   if j==highlight:rect(left,y,widths[j],rh,mint)
   font='B' if j==0 else 'R';co=aqua if j==highlight else navy if j==0 else black
   z=wrap(cell,widths[j]-19,fs,font);dy=fs*1.17
   if len(z)*dy>rh-3:print('crowd',y,cell,len(z)*dy,rh)
   for k,v in enumerate(z):t(left+10,y+rh*.5-(len(z)-1)*dy*.5+fs*.32+k*dy,v,fs,font,co)
   left+=widths[j]
  y+=rh;line(x,y,x+sum(widths),y)
def arrow(x,y,x2,dash=False):
 line(x,y,x2,y,aqua,1.55,dash);line(x2-6,y-4,x2,y,aqua,1.5);line(x2-6,y+4,x2,y,aqua,1.5)
def note(y,txt):
 line(40,y,960,y,aqua,1.6);para(40,y+21,txt,915,14,navy,'B',lines=2)
start(1,'SLIDE 10    /    E10.2','Keep current channels. No new route has earned investment.','The proposed GB2 review leaves 38 of 45 purchase tests conditional and excludes seven. None supports a new order outside current and planned coverage. M0 remains the default while its adequacy is tested.')
table(40,150,[145,185,194,198,198],['Decision test','M0   Current plan','M1   Added direct','M2   Partner-led','M3   Integrated'],[
['Access','Direct, resale, OEM and planned coverage','New buyer able to choose the module','New nomination, support or tender right','Customer pays for a wider service obligation'],
['Margin','Actual net receipts and current costs','Direct price less added field and switching costs','Sell-in price or separate fee, counted once','External premium less service cost and risk'],
['Capital','Existing working capital and plan','Lab, stock, credit and staffing','Qualification, returns and cash tied up in credit','Equipment, spares and service guarantees'],
['First revenue','Earlier only if the part is already released','After supplier, site and product approval','Faster with reuse, later if design window closes','System acceptance plus service delivery'],
['Conflict','Check private labels and downstream overlap','May bypass an existing supplier','Partner may protect its own optics','Competes with existing network customers'],
['Repeatability','Depends on spare capacity in the team','Same buyer and host across sites','Shared design can scale or block several sites','Needs common software and local service density'],
['Decision','Retain as baseline','Hold for a separate lot','Test only where access changes','Defer pending paid scope']
],44,12.9,1)
note(507,'First check the next SURF order through the existing team. Compare a partner only if it can obtain permission or provide support the current plan cannot deliver.')
end(1,'B5-CLM-001–009, 014–016, 037–044. HKEX Global Offering pp158, 181–184, 274. B4b E9.5 and proposed GB2 dispositions. Criteria are conditional judgments. Price, timing and returns remain unknown.')
start(2,'SLIDE 10    /    E10.1','Follow the purchase order to identify who earns the margin','Arrows run from buyer to seller. Solid lines show issuer-reported channel types. Dashed lines show possible contracts. The group’s legal seller and the buyer of the next component lot are unknown in every case.')
for x,txt in [(40,'Configuration'),(193,'Who contracts and pays'),(620,'Qualification and service responsibility')]:t(x,162,txt,13,'B',aqua)
line(40,173,960,173,navy)
for i,(l,k,nodes,rev,right,solid) in enumerate([
('M0','Current plan',['Buyer or reseller','InnoLight'],'Existing net module invoice. Match the end service to private labels and planned coverage.','Current team supports direct buyers. Reconcile resale returns, approval and lifecycle terms.',True),
('M1','Added direct',['New operator buyer','InnoLight'],'The operator pays the net module price. The group carries incremental account and support costs.','Operator selects, host vendor can limit support. Group owns code release, module warranty and swap logistics.',False),
('M2','Resale or OEM',['Operator','Prime / OEM','InnoLight'],'Only the net component invoice accrues to the group. The prime retains its system or resale margin.','Prime controls the bill of materials or tender. Require written fault handling, inventory title and recourse.',False),
('M2','Agency',['Component buyer','InnoLight'],'Buyer pays the group directly. The group pays the agent a separate fee once on the contractual base.','An agent can facilitate entry. Approval, title and module support remain with the contracting parties.',False),
('M3','Integrated prime',['Customer','Group prime','Suppliers'],'Customer pays for the system and service. Eliminate internal module revenue and separate agency scope.','Prime owns integration, acceptance and service commitments. Price subcontractors, security and end-of-life costs.',False)]):
 y=176+i*75;t(40,y+26,l,17,'B',navy);t(40,y+47,k,13,'B',gray)
 xs=[193,433] if len(nodes)==2 else [193,339,491]
 for j,v in enumerate(nodes):
  t(xs[j],y+22,v,13.4,'B',navy)
  if j<len(nodes)-1:arrow(xs[j]+fm.stringWidth(v,'B',13.4)+9,y+18,xs[j+1]-11,not solid)
 para(193,y+44,rev,400,12.6,gray,lines=2);para(620,y+22,right,334,13.1,black,lines=3)
 if i<4:line(40,y+74,960,y+74)
end(2,'B5-CLM-004–008, 012–013 and 037–044. H82 pp181–182, I-30 and I-59. S081 p12. IFRS Interpretations Committee, May 2022, pp1–2. The carrier-led variation is shown on p3. Complete responsibilities are in E10.1_configurations.csv.')
start(3,'SLIDE 10    /    E10.1','SURF shows where a partner could change the buying decision','SURF chose an independent optics supplier. That makes a supported second source worth checking. The first equipment has already been purchased, and a later replacement could fall under an earlier order.')
for x,a0 in [(40,'Documented role'),(495,'What could change the decision')]:t(x,161,a0,13,'B',aqua)
line(40,172,960,172,navy)
for i,(name,aa,bb,caption,p,ask) in enumerate([
('019     SURF, Netherlands','SURF B.V.','Nomios Netherlands','Signed network framework. HPE supplies routing, Salumanus supplies coherent optics and Quanza supports implementation.','M2 only through an authorized order','Find the remaining call-offs and alternate-source rights. Require a supported 400G part on the actual PTX card. The EUR 40m ceiling covers the framework.'),
('008     EXATEL, Poland','EXATEL','Ciena WL5n','Ciena reports that EXATEL selected its 400G ZR+ optics across router brands on an open photonic layer.','M1 only for a separately controlled lot','Identify a new extension, signer and right to select a part. Direct coverage must beat a supported WL5n extension after switching, spares and host tests.'),
('001     Newport, UK','Nebius','Neos Networks','Neos reports multiple 400 Gbps services to Slough and London Docklands. Its group contracts can include off-network supply.','M2 only at the terminal purchase','Trace both legs to owners, protected spare capacity and orders. A carrier may lease the route. One 400G client on each diverse leg cannot form one shared 800G line.')]):
 y=183+i*123;t(40,y+16,name,15.2,'B',navy);t(40,y+42,aa,13.6,'B',aqua);arrow(147,y+38,219,False);t(230,y+42,bb,13.6,'B',aqua)
 para(40,y+65,caption,423,13.2,black,lines=3);t(495,y+16,p,15,'B',navy);para(495,y+43,ask,450,14,black,lines=4)
 if i<2:line(40,y+114,960,y+114)
end(3,'Solid arrows identify an award or reported selection, never an InnoLight sale. B5-CLM-017–025, 038–040. TenderNed TN-484390 §§5–6. SURF 4 Dec 2025 and 15 Jan 2026. Ciena 30 Apr 2025. Neos release body 9 Dec 2026 and FY25 Note 2 p22.')
start(4,'SLIDE 10    /    E10.2','All eight cases still lack a qualified, incremental purchase','SURF, EXATEL and CoreWeave show a previous purchasing or supply role. Even if all eight cleared the legal and contracting checks, each would still lack part approval, incremental access and a demonstrated customer benefit.')
table(40,149,[150,160,169,441],['Case ID','Product test','Next comparison','What would justify reopening the case'],[
['019   SURF','400G ZR+','M2   Intermediary','A fresh call-off, a permitted alternative and written host support. Check existing private-label supply first.'],
['001   Newport','400G per span','M2   Carrier','A new line decision by the actual terminal owner after leases, protection and spare capacity.'],
['008   EXATEL','400G ZR+','M1   Direct','A separately authorized order with a lower supported cost across the installed routers.'],
['009   RETN','400G ZR+','M2   Host vendor','Resolve legal status and affiliate, then confirm the card, optical budget and next route.'],
['031   Telxius','800G aggregate','M2   OEM','A terrestrial path with two co-routed clients and equivalent Nokia monitoring and fault handling.'],
['020   Telin','400ZR or aggregate','M2   OEM','A new Singapore terminal pair and permission to substitute on the actual Nokia platform.'],
['015   CoreWeave','400G self-lit','M1   Direct','An order with hardware discretion, required anchor consent and an independently operated optical span.'],
['007   Arelion','Unproved pair','None yet','An actual Lisbon service obligation. Two network locations alone establish no equipment demand.']
],42,12.7)
note(532,'The order above prioritizes internal records for review. Each named company remains outside the sales forecast.')
end(4,'B5-CLM-014–016, 017–031, 048. B4b-ACC suffixes. First five detailed cases and three reserves. See E10.2_accounts and E10.2_gates for source IDs and disqualifiers. RETN court outcome remains company-attributed.')
start(5,'SLIDE 11 INPUT    /    E10.3','Delay makes the same commercial investment harder to recover','For each CNY 1m paid upfront, delaying first cash from 2027 to 2028 increases the annual incremental free cash flow needed for break-even by 30.2% to 35.0%. The recovery period ends in 2031.')
t(40,161,'Required annual cash flow per CNY 1m upfront',16,'B',navy);t(40,184,'CNY millions per year, by first year of receipts',12.7,'R',gray)
r=list(csv.DictReader(open(E/'E10.3_timing.csv')));select=lambda yr:[float(v['level_CNY_m_per_year']) for v in r if v['first_FCFF_year']==str(yr)]
for j in range(7):
 x=114+j*61;line(x,219,x,404,rule);t(x,423,('%.1f'%(j/10)),11,'R',gray,'center')
for j,yr in enumerate([2027,2028,2029]):
 y=245+j*66;z=select(yr);t(40,y+4,str(yr),14.7,'B',navy)
 for cost,dy,color in [(z[0],-10,aqua),(z[-1],11,navy)]:
  rect(114,y+dy-7,cost*610,14,color);t(122+cost*610,y+dy+4,'%.3f'%cost,11.8,'B',color)
for j,(color,txt) in enumerate([(aqua,'8% sensitivity'),(navy,'15% sensitivity')]):
 x=115+j*147;rect(x,444,14,10,color);t(x+21,454,txt,12,'B',color)
line(554,150,554,465)
for j,(name,body) in enumerate([('Volume must offset margin ceded','If resale halves contribution on each retained module, total volume must double just to break even before added costs. The ratio concerns contribution, not a quoted discount.'),('Credit can absorb cash','At the high end of each disclosed range, 100 versus 75 days ties up about CNY 68,500 more per CNY 1m of annual net billings. The ranges overlap and actual collection is unknown.')]):
 y=164+j*152;t(580,y,name,16,'B',navy);para(580,y+27,body,370,14,black,lines=6)
note(485,'Require the proposed route to beat both the forward plan and the best feasible alternative after qualification, displaced margin, working capital and failure costs. Neither comparison is priced today.')
end(5,'B5-CLM-005, 042, 045–046. MD01 and MD14–18. ACT/365 fixed from 19 Dec 2026 to each year-end. No other flows. H82 pp181–182. Credit test assumes equal net billings, immediate invoice receipt and payment when due. These are sensitivities only.')
start(6,'SLIDE 14 INPUT    /    DECISION CONDITIONS','Use the current team to establish whether a new route is needed','No added headcount, channel appointment or integrated-service pilot is justified. Keep commercial ownership with the current account lead while the order, product and cash evidence is unresolved.')
table(40,145,[210,370,340],['Proposed evidence owner','Record that could change the decision','Stop or hold when'],[
['Sales operations and account controller','Signed release, order balance, alternate rights and end-service match across direct, partner, OEM and planned supply.','The same transaction is already covered. Preserve only a substantiated difference in margin or timing.'],
['Engineering and quality','Both ends, mode, software, thermal limits, optical margin, released site, shipment window, spares and fault escalation.','The qualification path misses the freeze, a required remedy is unavailable or the host rejects the part.'],
['Channel owner and counsel','Document nomination authority, procurement restrictions, governing entity, origin, control, lawful support and return terms.','Rights or legal scope remain unknown. A binding restriction removes the affected route.'],
['Finance and operations','Same-service bid, net receipt, acquisition, warranty tail, failure paths and peak cash. Test redeployment first.','Either incremental value test fails or the business cannot cover downside liquidity and service liabilities.']
],71,13.4)
note(485,'GB2 must release a distinct buyer obligation before underwriting. B6 then tests feasible routes on common assumptions. GB3 revisits the choice before a pilot or staffing decision.')
end(6,'B5-CLM-015–016, 037, 041–044 and 049. Proposed GB2 review, W5-02–05. E10.3_resources and OPEN_QUESTIONS.md assign evidence requests only. No external activity or commitment is authorized.')
C.save()
