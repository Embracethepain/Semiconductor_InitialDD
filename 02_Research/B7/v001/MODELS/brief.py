from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import csv
root=Path(__file__).resolve().parents[1]
def data(n):return list(csv.DictReader(open(root/'EXHIBITS'/(n+'.csv'),encoding='utf-8-sig')))
for s,t in [('R','Regular'),('B','Bold'),('S','Semibold')]:fm.registerFont(TTFont(s,'/usr/share/fonts/truetype/open-sans/OpenSans-'+t+'.ttf'))
W=1120;H=660;M=48;right=W-M;sw=right-M
c=canvas.Canvas(str(root/'B7_Committee_Brief.pdf'),pagesize=(W,H))
c.setTitle('Zhongji InnoLight   /   International AI connectivity   /   B7 v001')
c.setAuthor('ZJI DD   /   Commercial diligence')
ink='#122F44';body='#223D4D';tint='#EFF5F5';teal='#006C61';rust='#9C4725';muted='#465F70';rule='#C7D5DB'
def label(x,y,t,z=14,b='R',color=ink,align='l'):
 c.setFillColor(HexColor(color));c.setFont(b,z)
 if align=='l': c.drawString(x,H-y,t)
 else:c.drawRightString(x,H-y,t)
def line(y,x=M,x2=right,color=rule,width=.8):
 c.setLineWidth(width);c.setStrokeColor(HexColor(color));c.line(x,H-y,x2,H-y)
def wrap(t,w,z=14,b='R'):
 out=[]
 for p in t.split('\n'):
  a=''
  for word in p.split():
   if a and fm.stringWidth(a+' '+word,b,z)>w:out.append(a);a=''
   a=(a+' '+word).strip()
  out.append(a)
 return out
def para(x,y,t,w=sw,z=15,b='R',color=body,lead=None):
 l=lead or z*1.35
 for v in wrap(t,w,z,b):label(x,y,v,z,b,color);y+=l
 return y
def start(n,topic,title,sub):
 global pg;pg=n
 label(M,35,'ZHONGJI INNOLIGHT     /     INVESTMENT COMMITTEE                                      '+topic.upper(),11,'B',teal)
 label(right,35,'B7   /   v001      '+str(n).zfill(2)+' of 05',11,'S',muted,'r')
 line(48,color=teal,width=1.5)
 assert fm.stringWidth(title,'B',29)<sw,title
 label(M,88,title,29,'B')
 assert para(M,119,sub,sw,16,'R',body,21)<=163
def end(t):
 line(598)
 assert para(M,615,t,sw,10.6,'R',muted,13)<642
 label(M,644,'Confidential     /     Preliminary assessment     /     Evidence through 19 December 2026',10,'S',muted)
 label(right,644,'Prepared 21 December 2026     /     Subject to GB2 and GB3 review',10,'S',rust,'r')
 c.showPage()
def table(y,widths,hd,rows,heights,z=13,highlight=None,align=(),head=29):
 assert sum(widths)==sw,(widths,sum(widths))
 x=M;line(y,color=ink,width=1.1)
 for i,(w,h) in enumerate(zip(widths,hd)):
  assert fm.stringWidth(h,'B',11.7)<=w-12,h
  al='r' if i in align else 'l';label(x+(w-8 if al=='r' else 7),y+19,h,11.7,'B',muted,al);x+=w
 y+=head;line(y)
 for j,row in enumerate(rows):
  hh=heights[j] if type(heights)==list else heights
  sel=j==highlight
  if sel:c.setFillColor(HexColor('#E6F3EF'));c.rect(M,H-y-hh,sw,hh,stroke=0,fill=1)
  x=M
  for i,(w,t) in enumerate(zip(widths,row)):
   b='B' if i==0 else ('S' if sel else 'R');ll=wrap(t,w-16,z,b);lead=z*1.25
   if len(ll)*lead>hh-3:print('OVER',pg,j,i,hh,len(ll),t)
   for k,v in enumerate(ll):
    al='r' if i in align else 'l';label(x+(w-8 if al=='r' else 7),y+(hh-(len(ll)-1)*lead)/2+z*.35+k*lead,v,z,b,teal if sel or i==0 else body,al)
   x+=w
  y+=hh;line(y)
 return y
def note(y,ttl,msg):
 label(M,y,ttl,16,'B',teal)
 fin=para(M,y+23,msg,sw,14,'R',body,18)
 if fin>605:print('foot',pg,fin)
start(1,'Slide 12     /     E12.1','A SURF order check comes before any pilot','Keep existing sales channels. Ask the account director to identify one new 400GE terminal purchase that permits an alternative supplier. None of the 45 purchase records has cleared review.')
st=data('E12.1_data')
rs=[
['S0   Internal review','Account director','5–10 workdays','Find a distinct order, an owner and a decision date. Close duplicates.'],
['S1   Discovery','Account director','1–2 weeks','With separate permission, ask Nomios who can accept a new part.'],
['S2   Buying terms','Product manager','1–3 weeks','Obtain written interest, both endpoints and the buyer’s decision criteria.'],
['S3   Feasibility','Engineering lead','2–4 weeks','Confirm support, timing, a test plan and value over both alternatives.'],
['S4   Bench pilot','Qualification lead','4–12 weeks','Test one pair. Obtain separate technical acceptance and design approval.'],
['S5   First order','Unit sales head','2–8 weeks¹','Require a binding release. Track acceptance, revenue and cash separately.'],
['S6   Transfer review','Unit head','4–8 weeks²','Prove an independent repeat and positive cash after service costs.']]
for row,stage in zip(rs,st):row.append(stage['cumulative_person_hours']+' h  /  '+format(int(stage['proposed_cumulative_gross_cap_CNY']),','))
table(159,[158,153,124,437,152],['Decision','Proposed owner','Duration','Evidence before advancing','Total hours / CNY'],rs,44,12.7,0,(4,))
note(524,'The request ends at S0. Only 24 person-hours and no new cash are proposed.','Return by day 10 with a recommendation to close, defer or request one authorized conversation. No contact, samples, first order or staffing commitment follows. All later caps are proposed maximums subject to lower financial limits.')
end('B7-CLM-001–002, 013, 016–017. E12.1 and B7-ASM-003–004. ¹ Time to order decision. Collections follow contract terms. ² After collection. The final row funds no expansion.')
start(2,'Account selection     /     E12.2','SURF has already put its new core into service','The strongest reason to check SURF is its documented choice of an independent optics supplier. The strongest reason to stop is that the same choice may already cover the next installation.')
table(160,[185,409,430],['Evidence date','What the record shows','Implication for the next order'],[
['20 Aug 2024','SURF signed the Nomios framework. The initial three years carry a one-year option.','Verify the live term, any extension and call-off rules. The EUR 40m ceiling covers the entire framework.'],
['4 Dec 2025 to\n15 Jan 2026','SURF chose HPE routing and Salumanus OpenZR+ optics. It reported buying core and border equipment.','Exclude the first purchase. Confirm whether any later optical work actually requires new terminal modules.'],
['5–7 Aug 2026','SURF reported core acceptance and first production traffic, with 400G links in operation.','Do not count operating links as incremental sales. Seek a separate expansion or required second source.'],
['30 Sep 2026','A site-specific update identifies PTX10002-36QDD at Equinix AMS7 and Nikhef.','The August description also names PTX10008. Verify both actual cards and software against the order.'],
['23 Nov 2026','SURF reported PTX chassis and migrated access rings at 17 of 46 metro sites. Customer ports follow separately.','The earlier plan referred to 55 locations. Neither count establishes outstanding orders or an AI-specific purchase.']],62,13.8)
note(529,'The alternative depends on who controls the purchase.','EXATEL could test direct selling if it opens a separate extension beyond Ciena. Newport has clearer AI demand, but Neos can deliver a service without buying new modules. Both remain research leads.')
end('TenderNed TN-484390 §§5–6. SURF updates B7-SRC-001–006 and B4a-SRC-C24. Ciena 30 Apr 2025, Neos 9 Dec 2026. B7-CLM-006–014 and 026. Dates distinguish events from reports.')
start(3,'Qualification     /     E12.2','A buyer must explain what a successful test would change','Start with the 400G ZR+ QSFP-DD family. InnoLight reports the offer and describes separate supplier and product-code approvals. A named part, supported revision and available lot remain unknown.')
table(160,[191,434,399],['Decision point','Evidence required','Reason to stop or narrow'],[
['Purchasing access','Confirm the call-off issuer, end user, consent, non-exclusive scope and permitted source through Nomios.','No independent choice, origin clearance or account permission. Do not bypass an incumbent.'],
['Buyer advantage','Compare the same service with the supported Salumanus option, spare capacity or lease. Include switching and support.','No award criterion that the proposed product can change, or unresolved service liability.'],
['Physical fit','Identify both cards, peer, software, line mode, error correction, loss and thermal limits. Check factory release by freeze.','The 800ZR OSFP cannot plug directly into the cited QSFP-DD800 port. A 400G label cannot prove fit.'],
['One controlled trial','Run a matched incumbent control and one candidate pair. Log errors, margin, heat, alarms, restart and failover.','Stop on safety failure or a missed decision date. Permit one agreed retest within the original cap.'],
['Design and conversion','Require signed test results, separate approval of the part and site, a nominated design and then a binding release.','A lab pass alone cannot count as a sale. Record control transfer and the bank receipt separately.']],62,13.55)
note(529,'Proposed limit for a future trial is CNY 25,000, subject to a lower economic ceiling.','An approved quote must fit both the loss limit and available liquidity. The trial payment must leave positive present value over the existing plan and the best feasible alternative. All three inputs remain unknown.')
end('Zhongji InnoLight H1 2026 pp11–12, 24. Juniper PTX10002-36QDD guide pp13, 45–46. E12.2 checklist and pilot economics. B7-CLM-005, 009–010 and 020. Terms are proposals only.')
start(4,'Economics     /     E12.3','A one-year delay raises required annual cash by 40%','Each CNY 1 million paid on 19 December 2026 needs CNY 348,198 of additional annual free cash from 2028 through 2031 at a 10% sensitivity. Starting in 2029 raises that amount to CNY 488,213.')
rows=[]
for y in range(2027,2032):
 a=[v for v in data('E12.3_timing') if int(v['first_year'])==y]
 rows.append([str(y),str(len(range(y,2032)))]+[format(float(v['parity_net_annual_CNY']),',.0f') for v in a])
table(156,[194,130,175,175,175,175],['First receipt','Years paid','8%','10%','12%','15%'],rows,36,14,1,(1,2,3,4,5))
label(M,388,'What that means for one purchase',17,'B',teal)
para(M,414,'With only one payment at the end of 2028, the same investment needs CNY 1.214 million of net cash for parity. Verify subsequent releases before spreading entry cost across four years.',sw,15,'R',body,20)
line(462)
label(M,491,'Separate price illustration excluded from the recommendation',16,'B',rust)
para(M,516,'If each new pair retained half of an undated vendor example, 104 fresh pairs per year starting in 2028 would clear parity by only CNY 982 in present value. A 2029 start would leave a CNY 286,091 shortfall. No buyer volume or InnoLight margin supports this scenario.',sw,14.4,'R',body,20)
end('CNY per year, after tax and all other costs, ACT/365 fixed through 2031. B6-CLM-011–014, B7-CLM-018–019. Example only at USD 1,000 per pair and CNY 6.70269/USD. No board rate assumed.')
start(5,'Ownership     /     E12.3','A second order must cover the cost of serving it','Keep ordinary fulfillment with the existing unit. A repeat is credible only when another purchasing decision produces incremental cash and the buyer confirms which qualifications carry forward.')
table(157,[188,412,424],['Outcome','Required record','Management response'],[
['No independent lot','A locked design, duplicate supply, unclear terminal purchase or missed freeze.','Close confirmed failures. Defer missing evidence until a dated change. End the review at its cap.'],
['One profitable order','Accepted units, cash collected, service burden, returns and displaced contribution reconciled.','Serve the order through the existing unit. A single release cannot justify permanent support capacity.'],
['Independent repeat','New terminals or a required replacement under a distinct release. Document which approvals and tests can be reused.','Reprice the full cadence and the next decision separately. Include support steps, spares, tax, capital and closure.'],
['Local support gap','Measured response or coverage failures after using planned staff. Compare a local service contract with internal delivery.','Require a cost below the remaining cash advantage, a funded downside and an enforceable remedy.'],
['Recurring gap','Two recurring buying chains or a binding equivalent, plus measurable lost contribution after redeployment.','Consider separate ownership only if it improves cash over the best existing arrangement after all costs.']],62,13.55)
note(524,'The next decision belongs to the existing account team and its business sponsor.','Name one accountable director. Sales operations, product, finance and counsel should reconcile one record. If the work displaces a more valuable commitment, defer it.')
end('E12.3 outcome rules and KPI register. H82 p274, MD04, MD14–18 and B7-CLM-015–022. Proposed organizational tests only. No management delegation, funding or appointment inferred.')
c.save()

