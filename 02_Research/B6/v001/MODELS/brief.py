from calculate import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as H
for name,f in zip(['R','B','S'],['DejaVuSans','DejaVuSans-Bold','DejaVuSerif']):
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/dejavu/'+f+'.ttf'))
W=1000;Z=600;c=Canvas(str(P/'B6_Committee_Brief.pdf'),pagesize=(W,Z))
c.setTitle('Zhongji InnoLight | B6 • Incremental commercial economics');c.setAuthor('B6 | Commercial diligence')
ink='#102E42';dark='#15394C';teal='#006B61';sage='#E4F3EF';grey='#496479';rule='#CDDCDF';light='#F1F5F6';rust='#9D4327';peach='#FAEEE7';white='#FFFFFF'
def rect(x,y,w,h,clr):
 c.setFillColor(H(clr));c.rect(x,Z-y-h,w,h,stroke=0,fill=1)
def line(x,y,w,clr=rule,h=.8):rect(x,y,w,h,clr)
def txt(x,y,t,z=12,b='R',col=ink,align='l',w=None):
 t=str(t);tw=fm.stringWidth(t,b,z)
 if w and tw>w:print('OVER',t,tw,w)
 c.setFont(b,z);c.setFillColor(H(col));{'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,Z-y,t)
def par(x,y,t,w,z=12,lead=17,col=ink,b='R'):
 l=''
 for word in t.split():
  n=(l+' '+word).strip()
  if fm.stringWidth(n,b,z)>w and l:txt(x,y,l,z,b,col);y+=lead;l=word
  else:l=n
 txt(x,y,l,z,b,col);return y
def head(n,tag,title,sub):
 rect(0,0,W,5,teal);txt(40,31,'ZHONGJI INNOLIGHT     /     COMMERCIAL DILIGENCE                                      B6     •     '+tag,10,'B',teal)
 txt(960,31,'CONFIDENTIAL     /     PROVISIONAL     /     v001',9,'B',grey,'r')
 line(40,44,920)
 size=min(27,915*27/fm.stringWidth(title,'S',27));txt(40,83,title,size,'S')
 par(40,110,sub,920,12.4,16,grey)
def foot(n,t):
 line(40,543,920)
 par(40,559,t,910,9,12,grey)
 txt(40,589,'Evidence through 19 December 2026     /     Analysis prepared 20 December 2026     /     No approval for expenditure or outreach',8.4,'B',teal)
 txt(960,589,f'{n:02d}   /   06',9,'B',grey,'r');c.showPage()
def title(x,y,t):txt(x,y,t,12,'B',teal)
def note(x,y,w,h,cap,body,color=sage):
 rect(x,y,w,h,color);txt(x+14,y+21,cap,11.8,'B',teal if color==sage else rust,w=w-25)
 last=par(x+14,y+42,body,w-28,11.35,15)
 if last>y+h-5:print('note overflow',cap,last-y,h)
def table(x,y,ws,heads,rs,height=38,sz=11.2,nums=(),hi=()):
 rect(x,y,sum(ws),28,ink);cur=x
 for j,(s,w) in enumerate(zip(heads,ws)):
  txt(cur+w-10 if j in nums else cur+10,y+18,s,10,'B',white,'r' if j in nums else 'l',w-16);cur+=w
 y+=28
 for i,r in enumerate(rs):
  cur=x
  if i in hi or i%2:rect(x,y,sum(ws),height,sage if i in hi else light)
  for j,(s,w) in enumerate(zip(r,ws)):
   b='B' if j==0 or i in hi else 'R';co=teal if i in hi else ink
   if j in nums:txt(cur+w-10,y+height/2+4,s,sz,b,co,'r',w-15)
   else:
    yy=y+height/2+4 if fm.stringWidth(s,b,sz)<=w-18 else y+16
    last=par(cur+10,yy,s,w-18,sz,sz+3,co,b)
    if last>y+height-3:print('table overflow',s,last-y,height)
   cur+=w
  y+=height;line(x,y,sum(ws))
 return y
def metric(x,y,v,t,w):
 txt(x,y,v,27,'B',teal,w=w);par(x,y+21,t,w,11.3,15,grey)
head(1,'SLIDE 11    /    DECISION','Defer a separate sales effort until repeat orders can cover its cost','Retain existing and planned channels. The first useful check is whether SURF has a distinct 400G purchase open to another supported supplier.')
title(40,151,'No purchase qualifies for a revenue estimate')
for j,(v,cap) in enumerate([('45','purchase tests'),('38','conditional'),('7','excluded'),('0','cleared')]):
 x=40+j*114;txt(x,193,v,26,'B',teal if j!=3 else rust);txt(x,212,cap,10.4,'B',grey)
line(40,230,432)
for j,(a,b) in enumerate([('Demand','New terminal positions after usable spare'),('Eligibility','Released part, approved host and plant'),('Access','Named issuer with a buying right'),('Increment','Remove current and planned coverage'),('Units won','Accepted good modules by product'),('Net sales','Reprice both paths, then subtract M0')]):
 y=254+j*30;txt(40,y,a,11.1,'B',ink);txt(133,y,b,10.35,'R',grey);txt(472,y,'?',12,'B',rust,'r');line(40,y+8,432)
par(40,447,'? = unknown. The screen counts possible purchases. Volumes, prices and recognized revenue remain unverified.',427,11.2,15,grey)
title(508,151,'A one-off purchase falls short even before costs')
par(508,174,'CNY m of present value for successive 100-link orders at the full illustrated buyer price, starting in 2028.',447,11.6,16,grey)
x0=604
for i in range(4):
 y=225+i*43;v=sum(df(.1,t)*pair/1e4 for t in range(2028,2029+i));txt(508,y+16,['One lot','Two lots','Three lots','Four lots'][i],11.2,'B');rect(x0,y,147*v,23,teal if i>0 else '#BF653C');txt(x0+147*v+7,y+16,f'{v:.3f}',11.1,'B')
rect(x0+147,209,1.3,180,ink);txt(x0+151,216,'CNY 1m upfront',9.4,'B')
par(508,416,'The second lot takes gross present value to CNY 1.054m. That leaves only CNY 54k for all costs beyond entry, including manufacturing, channel support and tax.',448,11.9,17,ink)
rect(40,485,920,45,sage);txt(53,513,'At 10%, each CNY 1m upfront needs CNY 348k of incremental cash every year from 2028 through 2031.',13,'B',teal)
foot(1,'E11.1–3  •  B6-CLM-001, 011–014. USD 1,000 per GBC OpenZR+ pair in a Salumanus example, translated at 6.70269 CNY/USD. Each lot represents new links. No InnoLight ASP, order, approved spending level or hurdle is implied. Rate and timing are sensitivities.')
head(2,'E11.1    /    PURCHASING EVIDENCE','Start with the buyer’s right to choose the optical module','Three of eight reviewed cases show prior discretion or a supply obligation. None establishes a timely release, extra reach and a reason for the buyer to switch.')
table(40,143,[158,117,322,323],['Opportunity','Route to test','What the record shows','Evidence needed before a sale can count'],[
['019   SURF','M2 resale','SURF names HPE routing and independent Salumanus optics. Core equipment was purchased.','Obtain a new 400GE call-off, actual issuer, permitted code and supported PTX peer.'],
['001   Newport','M2 carrier','Neos reports multiple 400G services to Slough and London Docklands.','Identify the wholesale or self-lit owner and residual load on each distinct leg.'],
['008   EXATEL','M1 direct','The operator previously chose Ciena WL5n for an open system.','Verify a separate extension, award authority and an advantage after retesting.'],
['009   RETN','M2 OEM','The portfolio upgrade gives no specific line-card mandate on this corridor.','Verify purchasing affiliate, legal status, regeneration and support rights.'],
['031   Telxius','M2 OEM','Nokia equipment is an incumbent. The subsea trial is a separate event.','Identify co-routed clients, supported host, monitoring and alternative consent.']],50,11)
note(40,438,448,91,'Keep three reserves outside the denominator of wins','020 Telin needs a platform release. 015 CoreWeave needs a specific order and consent. 007 Arelion needs a real link between the two sites.',sage)
note(506,438,454,91,'Do not add projects, legs or intermediaries','46 project records map to 45 purchase tests. Combine 003/004, reconcile 017/019 and keep two Newport legs under one review. Fourteen narrower exclusions stay attached.',peach)
foot(2,'B6-CLM-001–002, 006–010, 018. B4a and B4b identifiers retain the three-digit suffix. B5 v001 is provisional. SURF 4 Dec 2025 and 15 Jan 2026, Neos 9 Dec 2026, Ciena 30 Apr 2025, RETN 7 Jul and Telxius 15 Sep 2026. Reserve limits from B4b and B5.')
head(3,'E11.1–2    /    VOLUME AND ROUTE','A faster line can halve the number of sellable positions','Engineering example only. Two 400GE clients share a single transparent 100 km span, with 800 Gbit/s in each direction and no reusable capacity.')
table(40,139,[310,140,126,150,194],['Mutually exclusive design','Lines per path','Plugs per line','One path','Two equipped paths'],[
['Two separate 400ZR lines','2','2','4','8'],['One aggregate 800ZR line','1','2','2','4']],35,11.7,(1,2,3,4),[1])
par(40,261,'Use the larger directional residual after spare in each failure state. Size for the maximum concurrent need. Each end transmits and receives. Add a second path only if equipped separately. Never combine legs to different destinations.',914,11.4,16,grey)
title(40,314,'What each route must add to the same underlying service')
table(40,327,[170,367,383],['Route','Coverage or benefit to verify','Financial treatment'],[
['M0   Current plan','Direct, OEM, private label and planned field teams.','Rebuild forward invoices, margin and timing first.'],
['M1   More direct','Independent PO outside current coverage.','Deduct bid, custom work, support and displaced sales.'],
['M2   Partner','Permission, service or repeat call-offs beyond M0.','Use net sell-in or charge a separate commission once.'],
['M3   Integrated','A paying customer and credible service obligations.','Consolidate external cash. Eliminate internal optics sales.']],40,10.8)
foot(3,'B6-CLM-003–005, 009–010 and 016. OIF ECOC 2025 slide 9 and OIF-800ZR-01.0 pp9,12. P03 demonstration does not release native 800GE or a QSFP-DD800 host. H82 pp158,181–184,274 and S081 pp11–12,24. B5 E10.3. All installations, orders and qualification remain unverified.')
head(4,'E11.3    /    CASH TIMING','A year of delay raises the annual cash requirement by 40%','At a 10% sensitivity, starting in 2029 instead of 2028 leaves three receipts before the 2031 horizon. Entry cost remains at 19 December 2026.')
title(40,150,'Annual incremental cash needed per CNY 1m at entry     /     CNY thousands')
tab=[]
for year in years:tab.append([str(year),str(2032-year)]+[f'{1000/ann(r,year):,.1f}' for r in rates]+[str(strict(K/ann(.1,year)/pair))])
table(40,165,[147,101,108,108,108,108,140],['First receipt','Years','8%','10%','12%','15%','Pairs at 10%¹'],tab,35,12,(1,2,3,4,5,6),[1])
note(40,389,451,136,'Payback can obscure a loss of value','At 50 new pairs annually and the full buyer reference, cash totals CNY 1.341m over 2028–31. The test repays CNY 1m in 2030 on an undiscounted basis and still loses CNY 37,500 of present value at 10%.',sage)
note(510,389,450,136,'Do not spend through a failed qualification','A 2030 start requires 115 pairs per year even at full retention. Cancellation after the full normalized outlay loses CNY 1m if nothing is recovered. Stop before commitment when no buying window remains.',peach)
foot(4,'¹ Minimum new whole 400G pairs per year at the full illustrative price, before any cost after entry. E11.3_timing, payback, stress. B6-CLM-011–015. ACT/365 fixed, end-year cash, no terminal value. 8–15% are sensitivities. The upfront normalization is not a spending recommendation.')
head(5,'E11.3    /    REVERSAL TEST','At 100 new links a year, capturing half cannot cover entry','Each cell shows incremental NPV in CNY m at 10%, after CNY 1m upfront and four annual batches from 2028. The axes test feasibility without assuming a win rate.')
title(40,150,'Share of available pairs won beyond M0  →')
txt(40,173,'Rows show the fraction of buyer spend left as net cash after all non-entry costs.',10.6,'R',grey)
a=[0,.1,.25,.5,.75,1];rows=read(E/'E11.3_heatmap.csv')
for j,p in enumerate(a):txt(164+76*j,207,f'{p:.0%}',11,'B',ink,'c')
for i,h in enumerate(a):
 y=218+42*i;txt(107,y+24,f'{h:.0%}',11,'B',teal,'r')
 for j,p in enumerate(a):
  x=126+j*76;v=float(next(o['delta_NPV_CNY_m'] for o in rows if o['scenario']=='REF' and float(o['rate'])==.1 and float(o['incremental_pair_capture'])==p and float(o['all_in_cash_fraction'])==h))
  rect(x,y,74,40,('#F8E7DE' if v<-.2 else '#F1D1BF') if v<=0 else ('#80C8B2' if v<.4 else '#197561'))
  txt(x+37,y+25,f'{v:+.3f}'.replace('-','−'),11,'B' if v>0 else 'R',white if v>.4 else ink,'c')
metric(626,207,'51.95%','Approximate break-even product of capture and cash retention.',324)
par(626,278,'At 75% capture, net cash must exceed about 69.3% of the buyer reference. A higher price or lower entry cost changes the test.',320,12,18)
metric(626,389,'104 pairs','At 50% retention, a single 100-pair annual order falls short even if fully won. A second source of demand would be necessary.',325)
par(40,506,'Green indicates positive NPV against the stated comparator only. Repeat against the strongest feasible alternative.',920,12,16,teal,'B')
foot(5,'E11.3_heatmap and E11.3_scale. B6-CLM-012–014. All-in cash is net of manufacturing, warranty, channel, support, operating, tax and capital cash flows other than entry. Assumes price parity with a third-party illustration. No additional overlap charge on already excluded positions.')
head(6,'E11.4    /    DECISION CONDITIONS','Use the current team to verify one order before funding a pilot','The commercial case must clear both the existing plan and the best feasible alternative. A documented bid may justify another review.')
title(40,148,'Financial scale   /   group actuals')
metric(40,190,'CNY 69.55bn','Revenue in the first nine months of 2026. One basis point equals CNY 6.95m of sales.',340)
metric(40,291,'1,038 pairs','At the full buyer reference, that many incremental pairs within the same nine months would just exceed one basis point of revenue.',344)
metric(40,411,'−CNY 1.15bn','Operating cash less cash purchases of long-term assets in that period. This historical measure does not establish available funding.',345)
line(418,143,542,teal,2)
for i,(c1,c2) in enumerate([('01    Sales operations and account owner','Match obligation, order issuer and supported part to current contracts, planned bids and private-label shipments.'),('02    Product, quality and counsel','Confirm protected shortfall, peer and host release, approved lot, freeze date and lawful route.'),('03    Finance and treasury','Reprice both paths and reconcile warranty, tax, capital, displaced margin and monthly liquidity.'),('04    Investment committee','Require positive NPV versus both comparisons, a second source of orders and an explicit materiality judgment.')]):
 y=171+i*87;txt(418,y,c1,12.3,'B',teal);par(418,y+22,c2,529,11.8,16);line(418,y+62,542)
txt(40,524,'No new staffing, service launch, pilot expenditure or customer contact follows from this analysis.',12.4,'B',rust)
foot(6,'E11.3_company, E11.4_data. S034 pp2–4,10,13. B6-CLM-016–020. One basis point is a scale comparison, not a management hurdle. The A6 shipment reconciliation, parent liquidity, G09 approval and formal B5 release remain open. See HANDOVER.md for ownership and conditions.')
c.save()
