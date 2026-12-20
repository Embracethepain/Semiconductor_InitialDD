import os,csv,pathlib
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
E=pathlib.Path(__file__).resolve().parent
for n,name in [('R','Regular'),('B','Bold')]:pm.registerFont(TTFont(n,'/usr/share/fonts/truetype/liberation/LiberationSans-'+name+'.ttf'))
W,H=1200,675;c=canvas.Canvas(str(E/'B2_decision_exhibits.pdf'),pagesize=(W,H))
c.setTitle('B2    /    Who controls the purchase?     •     Provisional decision exhibits')
ink='#102E46'; muted='#405A6C'; teal='#00695F'; soft='#E5F4F0'; pale='#F1F5F7';white='#FFFFFF';grid='#D4E1E5';amber='#935407'
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def txt(x,y,s,size=15,col=ink,b=False,align='l',limit=1250):
 f='B' if b else 'R';c.setFont(f,size);c.setFillColor(HexColor(col))
 if pm.stringWidth(s,f,size)>limit+1:print('overflow',round(pm.stringWidth(s,f,size)-limit),s)
 {'l':c.drawString,'m':c.drawCentredString,'r':c.drawRightString}[align](x,H-y,s)
def head(i,ref,title,sub):
 box(0,0,W,6,teal);txt(40,34,'INNOLIGHT    /    B2     +     INTERNATIONAL AI CONNECTIVITY',12,teal,True)
 txt(1160,34,ref+'     /     PROVISIONAL     /     0'+str(i),12,muted,True,'r')
 txt(40,82,title,34,ink,True,limit=1120);txt(40,113,sub,17,muted,limit=1120)
def end(src):
 box(40,613,1120,1,grid);txt(40,636,src,12,muted,limit=1120);txt(40,656,'CONFIDENTIAL     /     19 DEC 2026     /     B2 v001     /     See CLAIMS.csv and SOURCES.csv for locators. All claim numbers carry the B2-CLM- prefix.',11,muted,True);c.showPage()
def label(x,y,t,col=teal):txt(x,y,t,13,col,True)
def band(y,a,b):
 box(40,y,1120,49,soft);txt(54,y+31,a,16,teal,True);txt(266,y+31,b,16,ink,limit=879)
head(1,'SLIDE 8     /     E8.5','Screen the carrier and its approving OEM as one opportunity','No segment yet shows an uncovered purchase and a buyer-valued reason to switch. Keep all routes out of the base case.')
rows=list(csv.DictReader(open(E/'E8.5_segments.csv')))
notes=['Trace a second-source lot and support owner','Verify the same service on the approved parts list','Confirm fiber control and an unmet service','Obtain substitution rights under the order','Identify who lights the route','Trace an actual backbone expansion','Redirect to the tenant or carrier','Find an eligible transport lot and prime','Require written authority to substitute','Follow the service to its provider','Reopen only for changed rights or scope']
cols=[('Demand','demand'),('Fit','fit'),('Access','access'),('New sale','incremental'),('Edge','edge'),('Overall','rating')]
colors={'A':('#CFEDE1',teal),'C':('#FCECCF','#804704'),'X':('#F9DFDB','#932F28'),'U':('#E9EEF2','#425368')}
box(40,137,1120,34,ink);txt(51,159,'Purchasing segment',14,white,True)
for j,(h,_) in enumerate(cols):txt(345+j*75,159,h,14,white,True,'m')
txt(773,159,'Decision or next check',14,white,True)
for k in range(11):
 i=[0,1,2,3,4,5,8,7,6,9,10][k];r=rows[i];y=171+30*k
 if k%2:box(40,y,1120,30,pale)
 txt(51,y+20,r['segment_id'],13,teal,True);txt(91,y+20,r['segment'],14,ink,k<2,limit=213)
 for j,(h,key) in enumerate(cols):
  code=r[key];bg,fg=colors[code];box(308+75*j,y+0.5,74,29,bg);txt(345+75*j,y+20,code,15,fg,True,'m')
 txt(773,y+20,notes[i],14,ink,k<2,limit=370)
for i,(code,desc) in enumerate([('A','Attractive'),('C','Conditional'),('U','Unknown'),('X','Unattractive')]):
 x=40+i*166;bg,fg=colors[code];box(x,515,24,21,bg);txt(x+12,531,code,13,fg,True,'m');txt(x+34,531,desc,14,ink)
txt(1158,531,'One failed gate closes that route. No weighted score.',14,muted,False,'r')
band(550,'First diligence target','Check a 100 km aggregate refresh with the existing account team. Direct access needs a separate lot.')
end('Claims 006–009, 040–044, 047–048, 055–060   /   S01–S11 are generic routes. Edge means a demonstrable advantage. New sale means additional to planned activity.')
def table(y,w,heads,rows,h,hot,sz=15):
 x=40;box(x,y,sum(w),34,ink)
 for wd,hd in zip(w,heads):txt(x+12,y+22,hd,14,white,True,limit=wd-20);x+=wd
 for i,r in enumerate(rows):
  y0=y+34+i*h;x=40
  if i%2 or i==hot:box(x,y0,sum(w),h,soft if i==hot else pale)
  for j,(wd,v) in enumerate(zip(w,r)):
   lines=v.split('|')
   for k,line in enumerate(lines):txt(x+12,y0+(h-len(lines)*19)/2+15+k*19,line,sz,teal if j==0 else ink,j==0 or i==hot and j==1,limit=wd-20)
   x+=wd
head(2,'SLIDE 8     /     E8.4','Start with two 400GE clients on one metro wavelength','The OIF diagram places TeraHop on two aggregate mappings. Neither example proves a native 800GE service or customer approval.')
table(140,[90,228,275,250,277],['Test','Fixed service','InnoLight evidence','Alternative to beat','What decides'],[
['M01','400GE at 100 km|Amplified, 100 GHz','P01 400ZR developed|Current code unknown','Accepted 400ZR or|existing shelf','Check loaded optical margin|and planned supply.'],
['M02','400GE at 75 km or|430 km in separate trials','P02 ZR+ offered|Trial results from others','Supported ZR+, shelf|or regeneration','Verify filters, gain, coding|and restart behavior.'],
['M03','800G at 100 km|2×400 or 8×100','P03 OSFP offered|Two aggregate examples','Supported 800ZR or two|400ZR lines if equivalent','Test exact host, neighboring|ports and support terms.'],
['M04','Native 800GE|100 km and 120 km','P03 native release|remains unknown','Approved native plug|or transport system','One client must pass. Reject|substitution by bonding.'],
['M05','800G at 10 km passive|One or two clients','P04 LR2 shown|Interface unknown','Two LR4 pairs if accepted|or single-carrier 800LR','Confirm pair count, budget|and required host coding.'],
['M06','800G at 20 km passive|One or two clients','P04 reach advertised|Passive fit unknown','Passive 800ZR or two|ER1 pairs if accepted','Measure receiver overload|and aged loss margin.']],59,2)
band(550,'Sequencing rule','If both mappings have demand, check 2×400 first. An 8×100 setup can constrain the neighboring port.')
end('Claims 001–005, 012–024, 043, 060    /    OIF ECOC 2025 slide 9, Juniper 25.4R1 p179. Distances are test cases. The CSV separates 14 workloads and six designs.')
head(3,'SLIDES 8 + 9     /     E8.6','Trace the component order beyond the service contract','A filed agreement assigns network duties. The party that orders a cross-connect can change even when the end user pays.')
def chain(y,k,nodes,edges,solid=False):
 col=teal if solid else muted;txt(42,y+29,k,14,col,True)
 for j,node in enumerate(nodes):
  x=102+399*j;box(x,y,260,46,soft if solid else pale);txt(x+130,y+29,node,15,ink,True,'m',248)
  if j==2:break
  a=x+265;b=x+394;yy=H-y-28;c.setStrokeColor(HexColor(col));c.setLineWidth(1.7);c.setDash([] if solid else [5,4]);c.line(a,yy,b,yy);c.setDash([]);c.line(b-6,yy+4,b,yy);c.line(b-6,yy-4,b,yy);txt((a+b)/2,y+17,edges[j],12,col,True,'m',130)
label(40,150,'DOCUMENTED RESPONSIBILITIES     /     SOLID LINES     /     DISTINCT SCOPES')
chain(164,'C01',['Microsoft','CoreWeave','Agreed edge locations'],['reserves service','provisions fiber to'],True)
chain(222,'C02',['CoreWeave','Direct customer','Colocation provider'],['authorizes','orders connection'],True)
txt(103,291,'C01 leaves the component supplier unknown. C02 is a separate published process with an alternative ordering route.',15,muted)
label(40,329,'GENERIC TEMPLATES     /     DASHED LINES     /     REQUIRE EVIDENCE FOR EVERY HANDOFF')
chain(343,'C03',['Self-lit operator','Network procurement','Approved module seller'],['agrees parts with','orders parts from'])
chain(399,'C04',['Network operator','OEM or its manufacturer','Approved module seller'],['orders system','orders parts from'])
chain(455,'C05',['Cloud tenant','Managed carrier','Transport desk or OEM'],['orders bandwidth','if capacity short'])
chain(511,'C06',['Public authority','Host or prime','Eligible equipment supplier'],['tenders system','if permitted'])
txt(41,589,'Count the end service once. Verify the legal buyer, approved part, seller, support owner and authority to change suppliers.',16,teal,True)
end('Claims 006–010, 030–035, 047–048, 059    /    SEC Exhibit 10.23 §2(d)–(e) and CoreWeave Direct Connect. No supplier relationship or customer interest inferred.')
head(4,'SLIDE 9     /     E8.6','Require evidence of a purchase before sizing an account','Start with the existing account team. A missing record keeps the case open for review and outside modeled demand.')
table(137,[143,200,415,362],['Gate','Account test','Evidence to advance','Reason to stop or redirect'],[
['B4a  G01–02','Timing and demand','Dated window plus a service shortfall, scheduled|replacement or required second source','No service crosses the route, or spare capacity|covers growth with no other trigger.'],
['B4a  G03–04','Design and buyer','Feasible client mapping and link budget, named|specifier and plausible component buyer','Only a service or building is being bought.|Trace the upstream decision separately.'],
['B4b  G05–06','Approval and delivery','Order rights, eligible seller and site, supported|part code, qualified units and release date','Binding exclusion, locked parts list, failed|acceptance or missed deployment date.'],
['B4b  G07–08','New value and edge','Reconciled invoices and plans, alternate bids,|buyer-valued difference after switch costs','Current coverage already captures the award,|or an approved alternative wins.'],
['GB2  G09','Geographic review','B3 checks access by jurisdiction and B4b verifies|the contracting chain for the same service.','No release until the parties, scope, dates and|remaining rights reconcile.']],68,4,15)
txt(42,541,'Deduplicate by operator, endpoint pair, contractual obligation and overlapping dates. Group configurations under that service.',15,muted,limit=1115)
band(554,'Release condition','Only an independently validated service with all gates passed can enter the subsequent cash-flow analysis.')
end('Claims 006–011, 040–048, 055–066    /    B2-ASM-001 and 002. B3 and B4b evidence is pending. No ranked geography, approved customer or program is implied.')
head(5,'SLIDE 11     /     E8.6','Fewer modules set a price ceiling. Savings still need proof.','Hold two 400GE clients, route, fault tolerance, support and useful life constant. Obtain an accepted service design before comparing bids.')
table(140,[272,140,126,150,155,277],['Design, one live path','Distance','Circuits','Modules','Max W total','Boundary'],[
['Two C09 LR4 links','10 km','2','4','48 W','Two pairs, campus only'],
['Two A03 400ZR lines','100 km','2','4','72 W','Check wavelengths and line'],
['One A04 800ZR line','100 km','1','2','59 W','Peer specification ceiling'],
['One P03 candidate line','100 km','1','2','Unknown','Requires aggregate approval']],41,3,15)
txt(42,368,'Maximum affordable P03 price per module',21,ink,True)
box(40,384,1120,54,pale)
txt(58,417,'(Lowest compliant five-year cost − P03 setup excluding modules − P03 operating costs) ÷ P03 module count',19,teal,True,limit=1080)
txt(42,469,'If all other costs were equal, two candidate plugs could cost twice the price per incumbent plug at parity with four.',16,ink)
txt(42,496,'One continuous IT watt uses 43.824 kWh over 2027–31. Actual draw, cooling and tariff determine energy cost.',16,ink)
txt(42,523,'Full duplication doubles module counts. Shared protection needs its own design. Nameplate limits cannot establish savings.',16,ink)
band(550,'Investment test','Compare incremental supplier cash with planned sales and the best feasible channel. Buyer savings stay separate.')
end('Claims 021–024, 036–037, 049    /    ASM 003–012. Peer limits exclude hosts, line equipment and cooling. Nominal, undiscounted buyer test in one quote currency.')
c.save()
