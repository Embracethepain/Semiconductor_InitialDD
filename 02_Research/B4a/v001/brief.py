"""Committee exhibit, generated from the v001 screening exports."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from pathlib import Path
import csv,os
os.chdir(Path(__file__).parent)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8')))
screen=read('EXHIBITS/E9.2_data.csv');watch=read('EXHIBITS/E9.3_watch.csv')
urls={x['key']:x['url']for x in read('INPUTS/sources.csv')}
for n,f in [('R','DejaVuSans'),('B','DejaVuSans-Bold')]:fm.registerFont(TTFont(n,'/usr/share/fonts/truetype/dejavu/'+f+'.ttf'))
W,H=920,645;pdf=Canvas('B4a_Committee_Brief.pdf',pagesize=(W,H))
pdf.setTitle('Zhongji InnoLight | B4a | Account and project screening')
navy='#102C45';teal='#00786E';rust='#A34128';grey='#486176';thin='#CAD8DF';light='#F1F6F8';mint='#E3F3EF';white='#FFFFFF'
def c(cl):return colors.HexColor(cl)
def rect(x,y,w,h,cl):
 pdf.setFillColor(c(cl));pdf.rect(x,H-y-h,w,h,stroke=0,fill=1)
def line(y,x=36,w=848):rect(x,y,w,0.65,thin)
def text(x,y,t,z=11,b=False,cl=navy,right=False):
 pdf.setFillColor(c(cl));pdf.setFont('B' if b else 'R',z)
 if right:pdf.drawRightString(x,H-y,t)
 else:
  assert x+fm.stringWidth(t,'B' if b else 'R',z)<W-12,(x,t)
  pdf.drawString(x,H-y,t)
def par(x,y,w,t,z=11,b=False,cl=navy,leading=1.36):
 a=''
 for word in t.split():
  cand=(a+' '+word).strip()
  if fm.stringWidth(cand,'B' if b else 'R',z)>w:
   text(x,y,a,z,b,cl);a=word;y+=z*leading
  else:a=cand
 if a:text(x,y,a,z,b,cl)
 return y
def start(n,tag,head,dek):
 rect(0,0,W,6,teal);text(36,31,'ZHONGJI INNOLIGHT     /     INVESTMENT COMMITTEE                                      B4a    •    '+tag.upper(),9,True,teal)
 text(884,31,'PRELIMINARY     /     19 DEC 2026',9,True,grey,True)
 text(36,73,head,23,True)
 assert par(36,99,844,dek,12,False,grey)<122
 line(137)
def end(i,note,links):
 line(578);assert par(36,595,840,note,8.4,False,grey)<610
 x=36
 for k in links.split():
  text(x,627,k,8.5,True,teal);pdf.linkURL(urls[k],(x,H-630,x+23,H-616),relative=0);x+=29
 text(x+2,627,'Source links    /    See ORIGINS.csv for canonical IDs',8,False,grey)
 text(884,627,'CONFIDENTIAL     /     v001        '+str(i)+'   /   4',8.5,True,grey,True)
 pdf.showPage()
def head(y,cols):
 rect(36,y,848,27,navy)
 for x,label in cols:text(x,y+18,label,9,True,white)
def block(x,y,title,body,w=398):
 text(x,y,title,13,True,teal);return par(x,y+23,w,body,11,False,navy,1.42)
start(1,'Decision  /  E9.2','Check SURF and Neos first. Keep the sales case on hold.',
'SURF shows how an independent optics supplier was chosen. Neos identifies the AI service and its routes. Neither reveals a new, accessible optical order with a compatible part and a purchase deadline.')
for x,a,b in [(36,'46','project and programme records'),(273,'45','provisional purchase tests'),(505,'7','scoped exclusions'),(702,'0','four-gate passes')]:
 text(x,184,a,29,True,teal if a!='7' else rust);text(x,205,b,10,True)
text(36,241,'Independent tests on 46 records',13,True);text(884,241,'Count of records   /   Each row totals 46',9,False,grey,True)
head(254,[(49,'Gate'),(389,'Pass'),(462,'Partial'),(541,'Fail'),(595,'Unknown'),(691,'Evidence mix')])
for j,t in enumerate(['Project milestone and purchase date','Unmet need or dated replacement','Matching architecture and release path','Plausible buying discretion']):
 a=screen[j];y=282+36*j
 if j%2==0:rect(36,y,848,36,light)
 text(49,y+23,'0'+str(j+1),10,True,teal);text(79,y+23,t,10)
 x=691
 for k,z,col in zip(['passed','conditional_hold','fail','unknown_hold'],[412,492,557,638],[teal,'#C3993B','#B24C37','#B2C4D0']):
  v=int(a[k]);text(z,y+23,str(v),11,True,navy,True);width=v*179/46;rect(x,y+13,width,12,col);x+=width
line(426)
assert block(36,455,'39 holds, seven exclusions','The three buying-role passes are SURF, EXATEL and CoreWeave’s Microsoft framework. None identifies a fresh optics order. A partial result or an unknown keeps the case outside the shortlist.')<561
assert block(477,455,'One possible shared connection','Two Mäntsälä sites share one test for a possible common connection. This leaves 38 held keys and seven exclusions. The number of distinct purchases in the market remains unknown.')<561
end(1,'E9.1–E9.3  /  B4a-CLM-006–010. Segments in each bar follow the four status columns. Partial and unknown both mean hold. The screen is purposive and does not estimate prevalence. Access, funding for optics and incremental coverage remain unverified.','C33 C24 L01 E05 C05 L17')
start(2,'Slide 9 input  /  E9.3','Eight records could change the decision',
'Read in order of information value. All eight are research leads on hold. The formal shortlist is empty. A dated, supported purchase elsewhere takes precedence.')
head(150,[(48,'File check'),(256,'Evidence and boundary'),(587,'Record that could change the decision')])
brief=[
('SURF chose Salumanus optics. Nomios coordinates hardware purchases.','Next eligible call-off or successor with a supported alternative plug.'),
('Multiple 400 Gbps services on two routes. Neos already serves the site.','Next change order, protected spare capacity and terminal owner.'),
('The operator selected Ciena 400G ZR+ for a multivendor stack.','An unallocated extension with permission to substitute and host support.'),
('The operator reports live 400G coherent use. New routes default to pluggables.','One dated route, installed Juniper card and supported 400G mode.'),
('Nokia supplies the coherent platform. Its open line system leaves parts rights unclear.','Signed approval rights and any common Singapore and Batam terminal.'),
('Nokia ICE-X 800G terrestrial programme. The BRUSA subsea trial is separate.','A ZR span with two 400GE clients and a host that accepts another supplier.'),
('The agreement places hardware management with CoreWeave. Microsoft can require updates.','Agreed edge design, order-specific vendor list and actual optics issuer.'),
('Two facilities are visible. A protected link between them remains hypothetical.','A service schedule tying both endpoints to demand beyond spare capacity.')]
for i,(d,(ev,act)) in enumerate(zip(watch,brief)):
 y=177+i*47
 if i%2==0:rect(36,y,848,47,light)
 text(48,y+19,str(i+1).zfill(2),9,True,teal)
 assert par(73,y+19,185,d['account'],9.6,True)<y+35
 text(73,y+36,d['project_id']+'   /   '+d['gate_vector'],8.5,False,grey)
 assert par(256,y+17,305,ev,9.7)<y+43
 assert par(587,y+17,286,act,9.7)<y+43
line(553)
end(2,'Gate order is timing, unmet need, fit, discretion. C = partial, U = unknown, P = plausible role at gate four. Each role refers to the same underlying service test. Claim IDs B4a-CLM-401–408. No qualified opportunity, budget or authority to make contact.','C33 L01 E05 E09 S01 N05 C05 E01')
start(3,'Procurement  /  First four checks','Who can change the optical supplier?',
'Check whether an existing account team can trace a new part decision. A prior award reduces uncertainty about the process and increases the risk that the incumbent already covers the work.')
cases=[
('01   SURF   /   Netherlands','On 20 August 2024 SURF signed a network framework with Nomios. The EUR 40m ceiling covers equipment and support. Nomios coordinates buying. Salumanus was selected for coherent optics.','Optical replacement after 2027 may fall outside the initial three years and optional year. Verify the successor and 400G support. The separate EUR 75m Groningen award covers hosting.'),
('02   Neos   /   Newport, UK','Neos reports multiple 400 Gbps wavelengths plus internet access to Slough and London Docklands. Existing site access makes reuse plausible. Nebius buys a service.','Find the next order and who lights each segment. Check a 400G ZR+ plug on a measured route first. Two diverse legs cannot simply be combined onto one carrier.'),
('03   EXATEL   /   Poland','The CTO describes choosing Ciena WaveLogic 5 Nano 400G ZR+ across router brands. This is direct evidence of a past optical part choice.','Look for a separate phase or an alternate-source mandate. Test warranties and link budgets on every host. Tenders for test sets or containers do not reopen this award.'),
('04   RETN   /   Europe and Asia','In July 2026 RETN said 50% of IP/MPLS traffic used coherent 400G plugs. Reported links span 300–950 km. The installed unit share is unknown.','Confirm an exact route, line card and supported mode. Juniper limits support for unqualified optics. A common design could simply scale the existing supplier.')]
for j,(h,a,b) in enumerate(cases):
 x=36+438*(j%2);y=163+(j//2)*208
 text(x,y,h,13,True,teal);top=par(x,y+24,402,a,10.6)
 by=par(x,top+22,402,b,10.6,False,grey)
 assert by<y+185,(j,by)
line(345);rect(457,151,1,405,thin)
end(3,'B4a-CLM-101, 126, 129–130, 141–142, 165–166, 169, 174–175. SURF’s cited PTX10002-36QDD takes QSFP-DD800. An OSFP cannot be assumed to fit. Neos evidence is an attributed release reproduced by TelecomTV. The original host was inaccessible.','C33 C23 C24 C32 C27 L01 E05 E09 E21')
start(4,'Validation  /  E9.1','Do not count construction milestones as equipment orders',
'Company statements establish different stages of readiness. A service may use existing capacity, a supplier already specified by a partner, or an architecture outside the proposed product family.')
head(150,[(48,'Scope'),(235,'What the evidence changes'),(611,'Decision consequence')])
for j,(name,a,b) in enumerate([
('Sines, Portugal','Nscale reports 30 contracted IT MW at the active Portuguese colocation site and 200 IT MW at owned SIN02. Its “operating” category includes development.','More than 66,000 Rubin GPUs are planned from late 2027. Obtain an actual egress schedule before assigning demand.'),
('Mäntsälä I and II','Nebius says the first expansion to 75 MW is complete. A second site targets 2027. Its reported 70 MW size relies on secondary coverage.','Neither a direct link between the two nor a new optical lot follows from a shared town.'),
('Lappeenranta','The city scheduled earthworks for May 2026. Nebius targets first capacity in 2027, with up to 310 MW at full build. The city owns the leased plot.','Nebius says its planned 2027 power and components are secured. Confirm whether carrier equipment is outside that statement.'),
('Loughton, UK','Nscale disclosed termination of a USD 3.22bn Microsoft statement of work after withdrawal of the power allocation.','Close this scope only. Other Microsoft statements of work remain separate.')]):
 y=178+j*68
 if j%2==0:rect(36,y,848,68,light)
 text(48,y+22,name,10.7,True)
 assert par(235,y+19,355,a,10)<y+61
 assert par(611,y+19,261,b,10)<y+61
line(451)
text(36,480,'Decision rule for any later release',13,True,teal)
assert par(36,505,830,'Require an unmet protected service, a dated replacement or a mandatory second source, a feasible supported design, a dated open purchase and a plausible decision maker. Then test actual approval, eligibility, existing channel overlap and economic benefit against current plans and the best feasible alternative. Until then, retain current coverage and assign no incremental cash-flow credit.',11.4)<567
end(4,'B4a-CLM-106–121 and 301–306. Sines operator and tenant power measures have different dates and definitions. The host cited 26 MW at opening. No sums across announcements, stages, power, compute or spend. B4b owns Slide 9 and all detailed commercial cases.','L07 L06 L08 L14 L16 L17 L18 L19 L20')
pdf.save()
