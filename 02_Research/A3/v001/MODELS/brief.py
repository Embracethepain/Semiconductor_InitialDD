"""Render the internal A3 decision brief from the exhibit data. Run after decision_data.py."""
from recalculate import E,P,read
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor as color
from reportlab.lib.utils import simpleSplit
for key,name in [('R','Regular'),('B','Bold')]:
 fm.registerFont(TTFont(key,'/usr/share/fonts/truetype/liberation/LiberationSans-'+name+'.ttf'))
W,H=1080,608
c=canvas.Canvas(str(P/'A3_brief.pdf'),pagesize=(W,H),invariant=True)
c.setTitle('Zhongji InnoLight  /  A3  /  Qualified laser supply and residual exposure')
c.setAuthor('A3   •   Preliminary investment review')
ink='#102F47';gray='#455F70';teal='#006A64';pale='#DCF2EE';gold='#904909';amber='#FFF0D5';slate='#EFF3F6';line='#C7D5DB';white='#FFFFFF'
def box(x,y,w,h,fill):
 c.setFillColor(color(fill));c.rect(x,H-y-h,w,h,fill=1,stroke=0)
def rule(x,y,u,v,col=line,size=1):
 c.setStrokeColor(color(col));c.setLineWidth(size);c.line(x,H-y,u,H-v)
def t(x,y,s,size=14,font='R',col=ink,w=None,align='l'):
 s=str(s)
 if w:
  while fm.stringWidth(s,font,size)>w and size>9:size-=.2
  assert fm.stringWidth(s,font,size)<=w+1,(s,size,w)
 c.setFillColor(color(col));c.setFont(font,size);{'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,H-y,s)
def para(x,y,s,w,size=14,lead=18,col=gray,n=4,font='R'):
 a=simpleSplit(s,font,size,w);assert len(a)<=n,(len(a),s)
 for i,l in enumerate(a):t(x,y+lead*i,l,size,font,col)
def start(n,tag,title,sub):
 box(0,0,W,H,white);box(0,0,9,H,teal)
 t(42,34,'INNOLIGHT    /    A3      +      '+tag,12,'B',teal)
 t(1038,34,'CONFIDENTIAL     /     PROVISIONAL     /     19 DEC 2026',11,'B',gray,align='r')
 t(42,79,title,32,'B',ink,996);t(43,111,sub,16,'R',gray,996)
def finish(n,a,b):
 rule(42,549,1038,549)
 t(42,568,a,10.7,'R',gray,923);t(42,586,b,10.7,'R',gray,923);t(1038,582,'0'+str(n)+'  /  04',12,'B',teal,align='r');c.showPage()
def cols(head,widths,y=137):
 x=42;box(x,y,sum(widths),32,ink)
 for s,w in zip(head,widths):t(x+10,y+21,s,12,'B',white,w-17);x+=w
def note(x,y,k,h,s,w=309):
 t(x,y,k,12,'B',teal);t(x,y+27,h,18,'B',ink,w);para(x,y+51,s,w,14.2,18.3,n=5)
start(1,'SLIDE 3    /    E3.9','Check 1.6T laser coverage before committing capital','Hold GA1. Public evidence shows supply pressure and existing protection. The quantity still at risk for InnoLight is unknown.')
widths=[203,119,164,103,198,209]
cols(['Control point','A2 criticality¹','A1 existing control','A3 residual','If it binds','Decision'],widths,134)
for i,r in enumerate(read(E/'E3.9_slide.csv')):
 y=166+i*36;x=42
 box(x,y,996,36,white if i%2==0 else '#F6F9FB')
 for j,(k,w) in enumerate(zip(['control','A2_criticality','A1_position','A3_residual','conditional_consequence','decision'],widths)):
  if j==0:
   t(x+10,y+23,r['control_id'][-2:],11,'B',gray);t(x+35,y+23,r[k],14,'B',ink,w-39)
  elif j==1:
   for a,z in enumerate(r[k]):
    xx=x+10+a*16.5;box(xx,y+8,15.5,20,pale if z=='H' else slate);t(xx+7.7,y+22,z,11,'B',teal if z=='H' else gray,align='c')
  else:
   if j==3:box(x,y,w,36,slate)
   if j==5 and i<3:box(x,y,w,36,amber)
   t(x+10,y+23,r[k],13.8,'B' if j in [3,5] else 'R',gold if j==5 and i<3 else teal if j==5 else ink,w-17)
  x+=w
 rule(42,y+36,1038,y+36)
t(42,478,'¹  High or medium for necessity, product exposure, substitution difficulty, qualification complexity, future relevance and consequence, in order.',12,'R',gray,996)
box(42,495,996,40,pale)
t(55,520,'Decision test',14,'B',teal)
t(168,520,'A dated gap must survive available alternatives and constrain a profitable customer shipment.',15,'B',ink,855)
finish(1,'Selected 8 of 22 A2 controls. Technical grades are judgments. Unknown means the dated balance cannot be calculated. A1 sourcing evidence supplies no unit count.','E3.9_slide and heatmap  /  A3-CLM-001–006, 008, 021–023, 027, 029, 032  /  H82 pp.161–162, 178–180   •   S036 Q10 and Q13   •   A2 E3.5   /   v001')
start(2,'E3.10    /    COVERAGE THRESHOLD','Four emitters per DR8 would use 56% of Shijia’s first tranche','Illustration only. One million DR8 modules a year, one approved 100 mW chip per emitter and no attrition. No supplier link is assumed.')
t(42,148,'MILLION QUALIFYING CHIPS PER YEAR',12,'B',teal)
xx=[89,215,341,467,593]
yy=lambda z:390-z*5.45
plot=read(E/'E3.10_plot.csv')
box(89,yy(8),504,yy(2)-yy(8),pale)
for k in [0,10,20,30,40]:
 rule(89,yy(k),593,yy(k),line,.8);t(77,yy(k)+4,k,12,'R',gray,align='r')
rule(89,yy(4),593,yy(4),teal,2)
for i,r in enumerate(plot):
 x=xx[i];z=float(r['retained_test_high'])/1e6
 if i:rule(xx[i-1],yy(last),x,yy(z),gold,2.4)
 c.setFillColor(color(gold));c.circle(x,H-yy(z),4,fill=1,stroke=0)
 t(x+7 if i==0 else x,yy(z)-10,f'{z:g}',13,'B',gold,align='c');t(x,411,r['year'],13,'B',ink,align='c');last=z
box(51,434,16,12,pale);rule(51,440,67,440,teal,1.8);t(76,445,'Need of 2–8m with 4m reference',12.6,'B',teal)
rule(299,440,318,440,gold,2.4);t(327,445,'Ceiling if half remains and all qualify',12.6,'B',gold)
rule(638,136,638,452)
for i,(k,h,s) in enumerate([('01    /    2027 TEST','Half retained leaves 0.4m to source','At 3.6m eligible chips, other sources must supply 0.4m. An eight-emitter design needs 0.8m elsewhere even at the full 7.2m plan.'),('02    /    TIMING','Orders exceed 28.8m chips','That exceeds the first two projected years combined. Existing lines can serve orders, and a buyer has deferral rights. Free output is unknown.'),('03    /    QUALIFICATION','Approval can lag production','A year of approval delay removes the project from the 2027 test. Other qualified sources would have to cover the full 4m reference need.')]):
 y=149+i*109;t(665,y,k,11.4,'B',teal);t(665,y+23,h,17.4,'B',ink,370);para(665,y+44,s,369,13.4,16,n=4)
box(42,464,996,71,slate)
for j,(key,label) in enumerate([('year','Implied calendar year'),('project_plan','Full project plan, million chips'),('ref_fraction_of_full_plan','Reference need / plan')]):
 y=482+21*j;t(54,y,label,13,'B' if j!=1 else 'R',ink)
 for i,r in enumerate(plot):
  val=r[key] if j==0 else f"{float(r[key])/1e6:g}" if j==1 else f"{float(r[key]):.1%}"
  t(363+151*i,y,val,13,'B' if j!=1 else 'R',teal if j==2 else ink,align='c')
finish(2,'The scenario spans zero to the brown ceiling only under the 50% retention test. Actual output, power match, customer release and access remain unknown.','Shijia  /  A3-SRC-101 pp.7-1-55, 62, 88 and 105 pp.7-1-6–8   •   Nov 30 order snapshot   •   T+4 mapped to 2030   /   A3-CLM-010–012, 026, 028   /   E3.10_plot')
start(3,'E3.7–8    /    SUPPLY AND DEMAND','Expansion can ease supply while specific grades stay tight','Each supplier reports a different measure. A higher group capacity target cannot establish free output for an approved laser code.')
widths=[211,322,205,258]
cols(['Supplier and unit','Disclosed position or plan','Timing','Constraint on interpretation'],widths)
for i,row in enumerate([
['Yuanjie  /  CW and EML','70 and 100 mW in volume. 200G EML in validation. CW takes priority.','Phase II target around year-end 2026','Product mix and approved quantities remain open.'],
['Furukawa  /  DFB','New Iwate front end, Thai back end. 5× beginning FY26 supply at full rate.','April 2028 start, full rate Oct 2028–Mar 2029','Group DFB target spans power classes. Count the chain once.'],
['Mitsubishi  /  EML','More than 3× EML capacity targeted relative to FY26.','By FY30 on issuer calendar','Four-color development does not establish 200G allocation.'],
['Coherent  /  InP','Internal capacity doubled year on year. Another >2× planned.','Q1 FY27 update, target end of CY27','Captive use and prior rights limit merchant inference.'],
['Source Photonics  /  EML','Group reports >10m 100G used to date and 200G production.','H1 and Nov 2026 reports','Internal demand takes priority. No transferable 200G count.']]):
 y=169+i*47;x=42;box(x,y,996,47,white if i%2==0 else slate)
 for j,(v,w) in enumerate(zip(row,widths)):
  para(x+10,y+18,v,w-18,13.3,15.6,ink if j<2 else gray,2,'B' if j==0 else 'R');x+=w
rule(42,404,1038,404)
note(42,427,'DEMAND    /    2028E','6.96m additional EML sites','One percentage point of a cited 87m global 1.6T units equals 870k modules at eight sites each. The actual share is unknown.')
note(384,427,'SUBSTITUTION    /    SAME COHORT','1.74m to 6.96m CW emitters','Moving that cohort to DR8 silicon photonics removes the EML need and adds CW demand. Dual FR4 needs at least 3.48m.')
note(726,427,'SUPPLY    /    ALLOCATION','Check who holds the rights','Sumitomo describes preference for long-term buyers. Announced NVIDIA rights also make free supply harder to infer.',310)
finish(3,'A3-CLM-014, 016–019, 024, 030, 033   /   A3-SRC-003–005, 009, 101 pp.7-1-38–39 and 51, 114, 123–124, 137, 140, 144–145. Supplier plans are statements.','Global 2028E shipment estimate attributed to Citi by Shijia. Original analyst study unavailable. One percentage point is a sensitivity. E3.8_anchor_bounds and E3.7_capacity.')
start(4,'SLIDE 6 INPUTS    /    DECISION RULE','Separate lost contribution from the cost of securing supply','A 1% shortfall in matched sets for one million 1.6T EML modules puts up to 10,000 shipments at risk in an affected year.')
widths=[184,209,279,324];cols(['Independent test','Affected years','Physical change per affected year','Financial treatment'],widths)
for i,row in enumerate([
['Persistent','2027–31 each year','80,000 missing 200G EML sites','Test repeated loss against a timely alternative.'],
['Normalization','2027 only','80,000 missing 200G EML sites','Compare a short bridge with waiting for supply.'],
['Disruption','2028 only','80,000 unavailable sites on route','Test rerouting, premium and later catch-up.'],
['Substitution','2028–31 each year','Remove 80k EML, add 20–80k CW','Require approved DR8 and reprice the change.']]):
 y=169+i*39;x=42;box(x,y,996,39,white if i%2==0 else slate)
 for j,(v,w) in enumerate(zip(row,widths)):t(x+10,y+24,v,13.6,'B' if j==0 else 'R',ink,w-18);x+=w
rule(42,325,1038,325)
note(42,354,'01    /    PERMANENT LOSS','CNY 0.010m per CNY 1','Multiply by verified net contribution per module if all 10,000 are lost. Deduct displacement and confirm that no other component would block shipment.')
note(384,354,'02    /    FULL RECOVERY','CNY 0.080m per CNY 1','Multiply by the extra price per EML site if all 80,000 are replaced. Book delayed sales when recovered. Use a single outcome for each affected order.')
note(726,354,'03    /    NEXT DECISION','Ten working days to test','Match orders, stock, rights and release dates for the next two quarters. Stop if current cover or the best timely alternative protects the contribution.',310)
box(42,492,996,43,pale)
t(55,519,'A6 handover',14,'B',teal);t(164,519,'No cash benefit is booked. Escalate only if a dated residual survives the second-source and cost tests.',14.7,'B',ink,853)
finish(4,'A3-CLM-027–029, 032   /   A3-ASM-001–007, 011, 017–021   /   E3.8_stresses and E3.10_A6. Nominal CNY million, per affected year, before tax and financing.','Unit sensitivities only. No forecast, probability, investment authority or counterparty interest. Apply identical demand to each path. The ten-day review is an A3 proposal.')
c.save()
