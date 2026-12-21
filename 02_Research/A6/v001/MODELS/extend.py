"""Run from package root. Produce decision surfaces, independent regressions and missing cash dictionary."""
from diagnostics import *
from decimal import Decimal
import zipfile,xml.etree.ElementTree as ET,sys
def scan(fn):
 z=zipfile.ZipFile(fn)
 def get(i):
  x=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
  assert not any(n.get('t')=='e' for n in x.findall('.//{*}c'))
  return {e.get('r'):e.findtext('{*}v') for e in x.findall('.//{*}c')}
 dd,ss,gg,bb,aa,qq,ll,cc=[get(i) for i in range(1,9)]
 for i,row in enumerate(x for x in summary if x[2]==.10):
  for col,k in zip('CDEFGHIJ',[3,4,5,6,7,8,12,10]):
   assert abs(float(dd[col+str(i+6)])-row[k])<1e-8
  assert [float(cc[z+str(i+6)]) for z in 'BCDEFG']==[0,0,0,0,0,1]
 for i,row in enumerate(annual):
  for col,k in zip('KLMNOPQRSTUVWXY',list(range(13,16))+list(range(17,29))):
   assert abs(float(aa[col+str(i+6)])-row[k])<1e-8,(col,i,row)
 assert qq['B6']=='Hold' and qq['F8']=='Unknown' and qq['G8']=='Withheld' and ll['B19']=='Hold'
 assert float(gg['F10'])==51 and float(bb['H20'])==-1
 assert all(abs(float(gg[chr(66+t)+str(13+i)])-(k/100*sum(df(.1,n) for n in range(1,t+2))-df(.1,1)-1))<1e-8 for t in range(5) for i,k in enumerate([0,25,50,51,75,100]))
 print('PASS',fn,'all cases, dated flows, blank transaction gate, gross grid, bridge and error scan')
scan('A6_Economics.xlsx')
if len(sys.argv)>1:scan(sys.argv[1])
ax=[];mat=[];const=[];whole=[]
for r in rates:
 t1=df(r,1);all5=sum(df(r,i) for i in range(1,6))
 for d in range(1,6):
  factor=sum(df(r,i) for i in range(1,d+1));h=(1+t1)/factor
  for n in [0,25,50,51,75,100]:
   val=n/100*factor-1-t1
   ax.append([r,d,n,factor,t1,1,val,h,math.floor(h*100)+1,'Impossible' if h>=1 else 'Conditional'])
  whole.append([r,d,(1+t1)/factor,1/factor,(factor-t1),math.floor(100*(1+t1)/factor)+1,math.floor(100/factor)+1])
 for name,lo,hi in [('S2 gross delivered share 0 to 100%',-1-t1,all5-1-t1),('Exposed years 1 to 5 at full S2',-1,all5-1-t1),('S1 renewable 5 years to 1',-1,all5-1-t1),('K 2 to 1',all5-2-t1,all5-1-t1),('Delay two to zero years',all5-2*t1-df(r,2)-1,all5-1-t1)]:
  mat.append([r,name,lo,hi,hi-lo])
 for name,dur1,dur2 in [('Persistent matched',5,5),('Persistent swap expires',1,5),('Normalizes immediately',0,0),('Switch after one',1,1),('S2 blocked',1,0)]:
  for floor in [0,2]:
   one=sum(df(r,i) for i in range(1,dur1+1));two=sum(df(r,i) for i in range(1,dur2+1))
   unused=sum(df(r,i) for i in range(dur2+1,floor+1))
   const.append([r,name,floor,1,one,two-1-unused,two-1-unused-one,unused,1+max(0,floor-dur2)])
mat.append(['8–15%','Rate 15 to 8, UP-X',*(sum(df(r,i) for i in range(2,6))-1 for r in (.15,.08)),sum(df(.08,i)-df(.15,i) for i in range(2,6))])
save('E6.3_gross_grid','rate years gross_S2_sets annuity S1_PV K S2_minus_S1 tie_fraction minimum_whole_S2_sets capacity',ax,'009|010','001|002|003|007|008')
save('E6.3_materiality','rate driver low_edge high_edge span',mat,'009|010')
save('E6.3_matched_terms','rate stress minimum_years K S1_PV S2_PV edge unused_cost_PV gross_exposure_max',const,'009|010')
save('E6.3_duration','rate years gross_tie net_tie K_tie_full_delivery gross_set_min net_set_min',whole,'010')
# Serial checks use set intersections only. No path inherits live eligibility.
def match(stock,approvals,legal,timely,reserved,cap=10000,parts=4):
 new=len((set(approvals)&set(legal)&set(timely))-set(reserved))
 return min(cap,(stock+new)//parts)-min(cap,stock//parts)
test=[]
def check(key,actual,expected):
 assert actual==expected,(key,actual,expected)
 test.append([key,actual,expected,'Pass'])
for i,(stock,add,exp) in enumerate([(399,1,1),(396,3,0),(400,4,1),(400,0,0)]):
 v=list(range(add));check('Partial stock %s plus %s'%(stock,add),match(stock,v,v,v,[]),exp)
check('Only same 20 of two groups of 60',match(0,range(60),range(40,100),range(100),[],parts=1),20)
check('Reserved overlap',match(0,range(60),range(40,100),range(100),range(40,60),parts=1),0)
check('Duplicate serial',match(0,[1,1],[1,1],[1,1],[],parts=1),1)
check('Missed date',match(0,[1],[1],[],[],parts=1),0)
for cap in (10000,9950,9940,9900):
 for a,b,units in [(100,0,100),(100,-100,100),(0,100,0),(25,25,25)]:
  check('FR4 cap %s change A %s B %s'%(cap,a,b),min(9900+a,10100+b,10000,cap)-9900,min(cap-9900,units))
def fee(f,passes,weekly,monthly,circular=False):
 if len(passes)!=12 or not all(passes) or len(weekly)!=13 or len(monthly)!=61 or min(weekly+monthly)<0 or circular:return 'Hold'
 return 'Pass' if f<min(Decimal('1'),Decimal('.2')) else 'Reject'
gate=[True]*12;wk=[0]*13;mo=[0]*61
for i in range(12):check('Missing gate '+str(i+1),fee(0,gate[:i]+[False]+gate[i+1:],wk,mo),'Hold')
for num in ['0.19','0.20','0.25']:check('Fixed fee '+num,fee(Decimal(num),gate,wk,mo),'Pass' if num=='0.19' else 'Reject')
check('Week missing',fee(0,gate,wk[:12],mo),'Hold');check('Intra-month deficit',fee(0,gate,[-1]+wk[1:],mo),'Hold');check('Deferred deficit',fee(0,gate,wk,mo[:-1]+[-1]),'Hold');check('Circular',fee(0,gate,wk,mo,True),'Hold')
save('E6.1_regression','test actual expected result',test,'006|013','003|009','03|04')
print('Boundary tests',len(test))
