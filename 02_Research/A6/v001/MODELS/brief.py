"""Three landscape exhibit pages. Run from package root. ReportLab and Liberation Sans."""
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
import csv
from pathlib import Path
for name,style in [('R','Regular'),('B','Bold')]:
 fm.registerFont(TTFont(name,'/usr/share/fonts/truetype/liberation/LiberationSans-'+style+'.ttf'))
C=canvas.Canvas('A6_Chairman.pdf',pagesize=(1152,648));C.setTitle('Zhongji InnoLight  /  A6  •  Laser supply economics');C.setAuthor('Investment review • A6')
navy='#102F49';teal='#00695F';ink='#183950';muted='#465F71';red='#A63F2B';line='#C7D6DC';mint='#E3F3EF';pale='#F0F5F7';white='#FFFFFF'
def rect(x,y,w,h,fill):C.setFillColor(HexColor(fill));C.rect(x,648-y-h,w,h,fill=1,stroke=0)
def txt(x,y,t,z=14,b=False,color=ink,align='left',maxw=None):
 t=str(t);font='B' if b else 'R';w=fm.stringWidth(t,font,z)
 if maxw and w>maxw+.2:print('wide',round(w),maxw,t)
 C.setFillColor(HexColor(color));C.setFont(font,z);{'left':C.drawString,'right':C.drawRightString,'center':C.drawCentredString}[align](x,648-y,t)
def par(x,y,s,w,z=14,step=19,color=ink):
 row=''
 for word in s.split():
  if fm.stringWidth(row+' '+word,'R',z)>w:
   txt(x,y,row,z,False,color);y+=step;row=''
  row=(row+' '+word).strip()
 if row:txt(x,y,row,z,False,color)
 return y
def page(section,title,sub):
 txt(42,33,'ZHONGJI INNOLIGHT     /     INVESTMENT COMMITTEE                                      '+section,12,True,teal)
 txt(1110,33,'A6    /    v001     •     PROVISIONAL',12,True,muted,'right')
 rect(42,46,1068,1.3,teal)
 txt(42,85,title,29,True,navy,maxw=1068)
 par(42,115,sub,1067,16,20,muted)
def end(src,i):
 rect(42,587,1068,1,line);txt(42,604,src,10.6,False,muted,maxw=1068)
 txt(42,628,'CONFIDENTIAL     /     Public evidence through 19 Dec 2026     /     Prepared 20 Dec 2026     /     No capital authorization',10.7,True,muted)
 txt(1110,628,i,11,True,teal,'right');C.showPage()
def table(x,y,widths,heads,rows,h=26,z=13,highlight=(),heat=False):
 rect(x,y,sum(widths),h,navy)
 for n,row in enumerate([heads]+rows):
  xp=x
  if n and n in highlight:rect(x,y+n*h,sum(widths),h,mint)
  elif n and n%2==0:rect(x,y+n*h,sum(widths),h,pale)
  for j,(a,w) in enumerate(zip(row,widths)):
   fg=white if not n else ink
   if heat and n and j:
    if float(a)>0:rect(xp,y+n*h,w,h,mint);fg=teal
    if float(a)<0:fg=red
   txt(xp+8 if not j else xp+w-8,y+n*h+h*.68,a,z if n else z-.5,(not n or n in highlight),fg,'right' if j else 'left',w-14)
   xp+=w
 rect(x,y+(len(rows)+1)*h,sum(widths),.7,line)
def data(key):return list(csv.DictReader(open('EXHIBITS/'+key+'.csv',encoding='utf-8-sig')))
ss={r['case_id']:r for r in data('E6.3_summary') if float(r['rate'])==.10}
grid={(int(r['gross_S2_sets']),int(r['years'])):float(r['S2_minus_S1']) for r in data('E6.3_gross_grid') if float(r['rate'])==.10}
def irow(k,name):return [name]+[f"{float(ss[k][v]):.3f}" for v in ['S1_index','S2_index','S2_minus_S1','peak_S2']]
page('SLIDE 6     /     LASER SUPPLY','Defer new capital until control protects more deliveries than a contract','Keep existing sourcing. Check which supply right expires first. None of the 12 structures has an approved volume or price, so actual incremental NPVs remain unknown.')
txt(42,169,'What an earlier delivery buys',19,True,navy);txt(42,191,'PV per CNY 1 of after-tax cash moved forward one year',13,False,muted)
wf=[r for r in data('E6.2_waterfall') if r['case_id']=='REF' and r['comparison']=='S1' and float(r['rate'])==.1]
p1,p2=[float(r['signed_PV']) for r in wf];t=p1+p2
base=365;sc=148;xs=[52,168,284,400];ww=78
for j,v in enumerate([0,p1,t,t]):
 if j<3:rect(xs[j]+ww,base-sc*v,116-ww,1,muted)
for j,(lo,hi,lab,colr) in enumerate([(0,0,'0',navy),(0,p1,'+0.9062',teal),(t,p1,'–0.8236',red),(0,t,'+0.0826',navy)]):
 x=xs[j];rect(x,base-sc*hi,ww,max(2,(hi-lo)*sc),colr)
 txt(x+ww/2,base-sc*hi-8,lab,14,True,colr,'center')
 for q,s in enumerate([['S0','forward plan'],['2027','receipt'],['2028','reversal'],['S1','before fees']][j]):txt(x+ww/2,387+q*16,s,13,not q,ink,'center')
txt(42,436,'The same delivery leaves no extra supply premium',16,True,teal)
par(42,459,'If both paths advance the same cash, S2 also earns 0.0826 before cost. Paying one extra unit now takes S2 to –0.9174 versus S0 and –1.0000 versus S1.',455,14.4,19)
par(42,531,'Check whether the sale would actually be lost. Saving the 2027 receipt permanently is worth 0.9062 before costs.',456,14.4,19)
txt(536,169,'How the contract changes the result',19,True,navy)
txt(536,190,'Illustrative PV units vs S0 = 0. Peak is nominal S2 funding.',13,False,muted)
table(536,201,[210,84,86,102,92],['Common conditions','S1','S2','S2 less S1','Peak'],[irow(k,n) for k,n in [('REF','Timing only'),('UP-M','Five years, equal access'),('UP-X','Swap ends after 2027'),('DN-R','S2 delivers half'),('DN-N','Two unused minimums')]],24,12.7,(3,))
txt(536,377,'When does S2 beat a one-year exchange?',17,True,navy)
txt(536,398,'S2 less S1 by approved sets per year and years of need',13,False,muted)
table(536,409,[154]+[84]*5,['S2 sets / 100','1 yr','2 yrs','3 yrs','4 yrs','5 yrs'],[[str(n)]+[f'{grid[n,j]:.3f}' for j in range(1,6)] for n in [50,51,75,100]],22,12.6,heat=True)
par(536,542,'One unit equals the cash from 100 sets. S2 pays one unit upfront. S1 covers 100 sets in 2027. All other differences are excluded.',570,13.3,17)
end('E6.1–3   /   A6-CLM-003, 006–010, 022   /   A4-ASM-008, A5b-T04–05   /   10% sensitivity, ACT/365 at 19 Dec 2026. Normalized tests only. No corporate hurdle.','06')
page('E6.1     /     DELIVERY AND CASH','A valid exchange can close the gap without buying more lasers','In the four-color example, 40,000 emitters support only 9,900 complete modules. Trading 100 surplus B emitters for 100 scarce A emitters works as well as a new purchase if both arrive on time.')
txt(42,170,'The binding constraint is the last required color or the final test slot',18,True,navy)
table(42,187,[272,98,98,98,98,136,135,133],['Action','A','B','C','D','10,000 slots','9,950 slots','9,900 slots'],[
['S0 existing stock','9,900','10,100','10,000','10,000','9,900','9,900','9,900'],
['S1 swap B for A','10,000','10,000','10,000','10,000','10,000','9,950','9,900'],
['S2 add scarce A','10,000','10,100','10,000','10,000','10,000','9,950','9,900'],
['S2 extra sets over S1','—','—','—','—','0','0','0']],27,14,(4,))
txt(42,351,'Annual cash in the strongest case for control',18,True,navy)
txt(42,372,'Five otherwise lost cohorts. The exchange expires after one year. S2 pays one unit upfront. Units are undiscounted except in the PV column.',13.1,False,muted)
table(42,386,[241,95,108,108,108,108,108,192],['Increment vs S0','Today','2027','2028','2029','2030','2031','PV at 10%'],[['S0 forward plan','0','0','0','0','0','0','0.0000'],['S1 exchange','0','1','0','0','0','0','0.9062'],['S2 new right','–1','1','1','1','1','1','2.7782'],['S2 less S1','–1','0','1','1','1','1','1.8719']],25,13.5,(4,))
par(42,532,'This advantage depends on four later years that the cheaper path cannot cover. If the exchange renews, both paths deliver the same 500 additional modules across five years and S2 loses its full upfront cost.',1053,15.2,20)
end('E6.1_annual and E6.3_summary, UP-X vs UP-M   /   One accepted emitter per color, no extra yield loss, independent cohorts. No supplier offer or InnoLight order is assumed.','06a')
page('E6.3     /     DECISION LIMITS','Reopen the decision before the first supply option expires','Ask purchasing and operations to reconcile the earliest profitable order with approved lots and existing rights. Stop if current coverage protects the order. Reprice the remaining gap against the best timely alternative.')
txt(42,172,'Cash required to recover CNY 100m',18,True,navy)
txt(42,194,'Level annual net FCFF over 2027–31 in CNY m',14,False,muted)
table(42,210,[102,131,129,130],['Sensitivity','Annual cash','Min. sets¹','Delay²'],[[r,v,n,delay] for r,v,n,delay in [('8%','25.11','49','2 years'),('10%','26.47','51','2 years'),('12%','27.85','53','2 years'),('15%','29.98','56','1 year')]],30,14,(2,))
par(42,386,'¹ Separate 100-set test with one year of S1 cover and one unit of upfront S2 cost. Values show the first whole number of S2 sets above break-even for five years.',487,14,19)
par(42,457,'² Maximum missed years for full annual S2 delivery against the same exchange. A missed customer deadline still disqualifies that order.',487,14,19)
par(42,531,'If a 2028 refund is fully collectible, each CNY 1 advanced still costs CNY 0.1764 in present value at 10%.',487,14,19,teal)
for y,t,b in [(172,'1    Confirm a loss that current purchasing cannot avoid','InnoLight reports contracts, advances and new sources. Check the precise laser grade, customer release, test capacity and alternative dates. Separate an order cancellation from a delayed receipt.'),(302,'2    Require an enforceable difference','Shijia reports orders into 2028. Check the actual free lot and a binding priority clause. An earlier swap or second source can beat a reservation. Ask what rights equity alone would add.'),(432,'3    Protect cash under failure','The second repurchase plan could absorb another CNY 1.60–3.60bn if completed on current terms. Require 13 weeks of payer cash and monthly downside through the last obligation. No new spend is proposed.')]:
 txt(570,y,t,16.3,True,navy,maxw=540);par(570,y+26,b,532,14.5,20)
end('E6.3_rates, delay and recovery   /   InnoLight HKEX 6 Nov §II, buyback report 25 Nov and 11 HKEX returns to 18 Dec   /   Shijia 17 Dec pp.7-1-6–8   /   A6-SRC-10,15,17,30–40.','06b')
C.save()
