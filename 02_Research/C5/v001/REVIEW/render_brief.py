"""Recreate the C5 PDF from the checked slide copy, using ReportLab and local Open Sans fonts."""
from pathlib import Path
import csv,os
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from xml.sax.saxutils import escape
os.chdir(Path(__file__).resolve().parents[1])
for a,b in [('R','Regular'),('B','Bold'),('S','Semibold')]:
 pdfmetrics.registerFont(TTFont(a,'/usr/share/fonts/truetype/open-sans/OpenSans-'+b+'.ttf'))
urls={r['source_id']:r['url'] for r in csv.DictReader(open('SOURCES.csv'))}
ink='#122F42';teal='#006C66';muted='#496271';gold='#944810';rule='#C7D5D6';body='#223D4A'
W=1152;H=648;X=48;R=W-X
c=Canvas('C5_Chairman_brief.pdf',pagesize=(W,H))
c.setTitle('Zhongji InnoLight  |  NPO and CPO partnership decision  |  C5 v001')
c.setAuthor('C5  •  Preliminary investment review')
def text(x,y,s,sz=15,face='R',col=body,right=False):
 c.setFont(face,sz);c.setFillColor(HexColor(col))
 (c.drawRightString if right else c.drawString)(x,H-y,s)
def p(x,y,w,s,sz=16,face='R',co=body,leading=1.33):
 obj=Paragraph(escape(s),ParagraphStyle('copy',fontName=face,fontSize=sz,leading=sz*leading,textColor=HexColor(co),splitLongWords=0))
 _,h=obj.wrap(w,800);obj.drawOn(c,x,H-y-h);return h
def line(y,col=rule,wt=.7,a=X,b=R,dash=False):
 c.setStrokeColor(HexColor(col));c.setLineWidth(wt);c.setDash([3,3] if dash else []);c.line(a,H-y,b,H-y);c.setDash([])
def head(num,group,title,sub):
 text(X,33,'ZHONGJI INNOLIGHT     /     C5     /     '+group,12,'B',teal)
 text(R,33,'PROVISIONAL     •     19 DEC 2026 CUTOFF',11,'B',gold,True)
 line(46,ink,1)
 sz=32
 while pdfmetrics.stringWidth(title,'B',sz)>R-X:sz-=.5
 text(X,91,title,sz,'B',ink)
 hh=p(X,107,R-X,sub,17,'R',muted)
 assert hh<=47,(num,sub,hh)
 c.bookmarkPage(num);c.addOutlineEntry(num+'    '+title,num,level=0)
def foot(num,refs,tag=''):
 line(582)
 x=X
 for k,s in refs:
  w=pdfmetrics.stringWidth(s,'S',10.4)
  assert x+w<R,(s,x,w)
  text(x,602,s,10.4,'S',teal if urls.get(k) else muted)
  if urls.get(k):c.linkURL(urls[k],(x,H-605,x+w,H-589),relative=0,thickness=0)
  x+=w+20
 text(X,629,'CONFIDENTIAL     /     C5 v001     /     '+tag,10.6,'S',muted)
 text(R,629,num,11.5,'B',ink,True);c.showPage()
def table(yy,starts,headers,rows,heights,sizes,cols=None,divider=None):
 for j,h in enumerate(headers):text(starts[j],yy,h,12,'B',teal if j!=len(headers)-1 else gold)
 y=yy+12;line(y,ink,1.35)
 for i,row in enumerate(rows):
  hh=heights[i]
  for j,copy in enumerate(row):
   w=(starts[j+1] if j+1<len(starts) else R+14)-starts[j]-18
   co=cols[j] if cols else (ink if j==0 else body)
   lines=p(starts[j],y+12,w,copy,sizes[j],'B' if j==0 else ('S' if j==len(row)-1 else 'R'),co,1.29)
   if lines>hh-18: raise RuntimeError((yy,i,j,lines,hh,copy))
  y+=hh
  line(y)
 if divider:
  x=starts[divider]-12
  c.setStrokeColor(HexColor('#98B5AF'));c.setLineWidth(.9);c.setDash(3,3);c.line(x,H-yy-12,x,H-y);c.setDash([])
 return y
def note(y,lead,msg,sz=16):
 text(X,y+16,lead,14,'B',teal)
 h=p(256,y,842,msg,sz,'S',ink)
 assert y+h<579,(lead,h)
head('13','ECOSYSTEM DECISION','Check one NPO customer deadline before adding a partner','Keep the current program in charge. A new partnership would need to protect a specific customer release that the existing team and its suppliers cannot deliver on time.')
table(175,[48,235,590,884],['Control point','What the record shows','What remains open','Proposed action'],[
 ['NPO host test','OIF documents TeraHop’s 6.4T near-package optics test setup. Management reports samples and some orders.','Can the team test the buyer’s own host before supplier selection closes?','Check one file after access approval.'],
 ['Foundry access','Tower reports early production of an NPO device in California and separate 300 mm tape-outs.','Do tested parts and delivery rights cover the actual product and site?','Check Tower’s terms before adding a route.'],
 ['CPO and optical I/O','Management highlights fiber arrays and external light for co-packaged optics. It is helping define future ASIC products.','Has a buyer required a new package or chip interface?','Monitor. Keep laser sourcing with A.']
 ],[102,102,108],[17,16,16,16],[ink,body,muted,teal],2)
note(517,'Escalate to D1','Request a priority review now if waiting would forfeit a right that protects material value beyond both the current plan and the best alternative.',16)
foot('SLIDE 13',[('C5-SRC-004','OIF ECOC • pp. 8–9'),('A2-SRC-006','23 Aug • Q3, 12'),('C5-SRC-001','Tower • 3 Nov, p. 1'),('A2-SRC-005','3 Nov • Q5, 7, 9, 15'),('A2-SRC-026','Open CPX • §10'),('','C5-CLM-036–039')],'E13.1 AND E13.2     /     NO OUTREACH, SPENDING OR NEW MANDATE')
head('A1','MATURITY AND RIGHTS','The device milestone leaves customer approval open','Match the part number, factory, test report and customer release before linking milestones across designs.')
table(166,[48,217,702],['2026 milestone','Reported progress','Evidence still needed'],[
 ['March to July','TeraHop helped found Open CPX. InnoLight showed a 6.4T NPO module and later described work in the certification process.','Confirm the buyer’s selected interface and signed test result. Membership gives no award.'],
 ['14 July','The prospectus reports CNY 2.0 million across XPO, NPO and CPO combined through this date.','Leave the NPO and CPO revenue split, repeat sales and collections unknown.'],
 ['23 August','Management described custom samples, some NPO orders and limited openings for suppliers.','Identify the purchasing entity, release terms, volume and last date to qualify.'],
 ['September','OIF shows TeraHop in a 6.4T optical output test. Its host chip supplier is unnamed in that diagram.','Match the customer board, firmware and cooling. The adjacent demo uses a different setup.'],
 ['3 November','Tower reports early production of an NPO device on PH18M in California and separate designs submitted on 300 mm wafers.','Verify good die, assembly yield, allocation and customer approval by site. The broader four-site relationship does not establish these rights.']
 ],[77,70,72,76,88],[15,14.7,14.7])
foot('APPENDIX 01',[('C5-SRC-002','Open CPX • releases'),('A2-SRC-024','12 Jul • Q15'),('H82','HKEX • pp. 22, 173–174'),('A2-SRC-006','23 Aug • Q3, 12'),('C5-SRC-004','OIF • pp. 8–9'),('C5-SRC-001','Tower • p. 1')],'E13.3     /     TAPE-OUT MEANS A DESIGN WAS SUBMITTED FOR FABRICATION')
head('A2','TECHNICAL ALTERNATIVES','Test the same customer requirement across three designs','Compare energy, service time and cost at the same bandwidth, reach, availability and delivery date.')
table(172,[48,231,540,838],['Possible design','Starting position','Test before changing course','When to stop'],[
 ['Copper or a pluggable','Existing modules and denser XPO designs remain candidates where the buyer permits them.','Compare supported reach, faceplate density, cooling and field replacement time.','Retain the current option if it passes and gives better net cash.'],
 ['NPO with an internal laser','TeraHop lists a 32 × 200 Gb/s silicon photonics engine. Source ownership and attach method remain open.','Measure optical output on the selected host at full thermal load. Isolate laser, electronics and attach losses.','Keep current access if the team can pass before the freeze. Send laser failures to A.'],
 ['External light for NPO or CPO','Open CPX supports external light. Required power depends on the vendor and delivery path.','Check minimum and maximum power, polarization, common failures, replacement and safe recovery.','Keep the existing service plan if it passes. Consider outside help only for a remaining package issue.']
 ],[103,118,123],[16,15,15,15],divider=2)
note(540,'Compute optical I/O','Reopen chip-interface licensing only for a named platform whose requirements rule out engine reuse.',14.3)
foot('APPENDIX 02',[('S081','H1 • pp. 18–19, 22–25'),('A2-SRC-054','TeraHop • pp. 1–2'),('A2-SRC-026','Open CPX • §§4, 9–10'),('A2-SRC-021','OIF ELSFP • §3'),('C5-SRC-011','OCI • p. 5'),('A2-SRC-005','3 Nov • Q9, 15')],'E13.1     /     ALTERNATIVES REQUIRE CUSTOMER ACCEPTANCE')
head('A3','DECISION RULES','A closing window matters only if action can change the outcome','A deadline can justify an evidence check. A new mandate requires material value beyond the current program.')
table(165,[48,269,724],['Decision and owner','Evidence to require','Decision boundary'],[
 ['Monitor\n','Account and product leads track host selection, sample feedback, failed lots and expiring test rights.','Keep watching if no buyer or deadline is documented.'],
 ['Validate one file','After approval, the NPO lead matches a named build to its test limits, access rights and earliest feasible pass.','Close if covered. If access alone binds, compare an amendment with a buyer-run test.'],
 ['Test timing and cash','Program lead works back from the freeze and delivery date. Finance deducts costs, displaced products and any later catch-up.','Reject a late route. Require net value above both alternatives and the committee’s materiality floor.'],
 ['Request D1 review','Legal and Treasury confirm consent, downside and funding. Show why the existing team cannot act within its remit.','Escalate now if waiting loses the right. D2 challenges the evidence before a sponsor decides scope.']
 ],[76,87,94,92],[16,15.2,15.2])
note(532,'Current boundary','C5 awaits formal prerequisite releases, including A7. The proposed internal check carries no authority to open files, solicit terms or commit funds.',15)
foot('APPENDIX 03',[('','C5-D01–03'),('','C5-ASM-001–011'),('','E13.2 G0–G6'),('','E13.3 Q01–10'),('','PMO W8-00/01/05'),('','Current authority remains unchanged')],'E13.2 AND E13.3     /     PROPOSED OWNERS AND THRESHOLDS')
c.save()
