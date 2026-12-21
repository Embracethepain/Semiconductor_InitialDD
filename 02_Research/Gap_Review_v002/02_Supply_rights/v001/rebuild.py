"""Python 3.9+. Recalculate the public-only screens in memory. Default verifies distributed CSVs.
--write regenerates derived CSVs in this directory. No network or project dependency.
No operating allocation is attempted in the absence of an approved case and scenario inputs.
"""
import csv, io, sys, itertools
from decimal import Decimal as D
from pathlib import Path
root=Path(__file__).resolve().parent
E=root/'EXHIBITS'
U='Unknown'
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig')))
def write(name,cols,rows):
 s=io.StringIO(newline='')
 w=csv.writer(s);w.writerow(cols.split())
 for row in rows:
  assert len(row)==len(cols.split()),row
  w.writerow(row)
 f=E/(name+'.csv')
 if '--write' in sys.argv:f.write_bytes(s.getvalue().encode('utf-8-sig'))
 assert list(csv.reader(s.getvalue().splitlines()))==list(csv.reader(f.open(encoding='utf-8-sig'))),name
 print(name,len(rows),'rows checked')
calc=[]
def c(i,desc,expr,v,u,ev,limit):
 calc.append([i,desc,expr,v,u,ev,limit])
 return v
# Direct transcriptions in CNY, consolidated balance sheet. No sequential flow inferred.
dates=['2025-12-31','2026-03-31','2026-06-30','2026-09-30','2026-12-19']
curr=list(map(D,['134110191.04','1487924558.55','953622834.48','1566985499.08']))
other=list(map(D,['73981559.25','143821536.67','1784109721.21','1954026171.49']))
inv=list(map(D,['12680707624.68','15672078021.87','19825909263.51','23877702028.48']))
broad=[x+y for x,y in zip(curr,other)]
ids=['S081|LQ1','LQ1','S081|H45','S034','C06']
# A blank opening long-material line is represented as a calculated residual of exactly zero.
mat=[other[0]-D('73981559.25'),U,D('1605456503.58'),U]
equip=[D('73981559.25'),U,D('178653217.63'),U]
assert mat[2]+equip[2]==other[2]
recon=[]
def rec(i,a,b,pop,op,close,ev,scope,units='CNY',detail='',refund=U):
 delta=close-op if U not in (op,close) else U
 recon.append([i,a,b,pop,units,op,close,delta,U,U,U,U,U,U,U,refund,U,U,U,U,U,scope,detail,ev])
for j in range(1,5):
 for k,arr,name,scope in [('C',curr,'Current advances','Mixed current'),('N',other,'Other noncurrent assets','Mixed. Includes M and E where disclosed'),('M',mat,'Long materials','Component of N, opening Dec inferred by subtraction'),('E',equip,'Equipment','Component of N, not materials'),('B',broad,'Current plus other noncurrent','Diagnostic subtotal C + N, never add again'),('I',inv,'Net inventory','Separate stock, not an advance offset')]:
  rec(k+str(j),dates[j-1],dates[j],name,arr[j-1],arr[j] if j<4 else U,'|'.join(dict.fromkeys((ids[j-1]+'|'+ids[j]).split('|'))),scope)
for k,arr in [('M',mat),('E',equip)]:
 rec(k+'H',dates[0],dates[2],'H1 direct '+('long materials' if k=='M' else 'equipment'),arr[0],arr[2],'S081','Overlapping interval, do not add')
for i,name,op,close,scope in [('P','HK prepayments',208091,2737733,'Same issuer, rounded cross-check'),('G','Deposits and guarantees receivable',79352,92057,'Distinct mixed asset. No collateral mapping'),('V','Impairment provision magnitude',6131,6141,'Across the whole note. No assignment to advances')]:
 rec(i,dates[0],dates[2],name,op*1000,close*1000,'H45',scope)
rec('DEV','2018','2019','Suzhou CWDM4 development',U,U,'YI','Terminated, outside 2026. Samples only, no current recovery.','USD','Paid 500000. No refund due. CNY equivalent 3654000 including tax.','None due under settlement')
recon[-1][8]=500000
rec('LOT',U,dates[-1],'In-scope purchase contract population',U,U,'C01|C06','Unmatched. No voucher, serial or collateral population. No lot ID assigned.')
write('ADVANCES','line from_date to_date consolidated_bucket_or_scope currency opening closing net_change new_payments reclass_in reclass_out FX_and_other applied_invoice_offsets accepted_serials delivery_date refunds guarantee_or_liens impairments possible_loss lot_id protected_units classification note evidence_ids',recon)
c('K1','Q2 current net','Jun current - Mar current',curr[2]-curr[1],'CNY','LQ1|S081','No implied delivery')
c('K2','Q2 noncurrent net','Jun other NC - Mar other NC',other[2]-other[1],'CNY','LQ1|S081','Includes equipment')
c('K3','Q2 broad change','K1 + K2',broad[2]-broad[1],'CNY','LQ1|S081','No cash attribution')
c('K4','June combined','953622834.48 + 1605456503.58 + 178653217.63',broad[2],'CNY','S081','Materials cannot be inferred from total')
for j,v in [(0,208091),(2,2737733)]:c('K5'+str(j),dates[j]+' PRC less HK','broad - HK × 1000',broad[j]-1000*v,'CNY','H45|S081','Compare display precision. Dec variance exceeds nearest-thousand tolerance, no forced plug.')
c('K6','Top five excess even vs broad','3183862401.46 - K4',D('3183862401.46')-broad[2],'CNY','S081','Quarantine concentration')
aged=c('K7','Age over one year per table','4582264.54 + 166083 + 169471.77',D('4582264.54')+166083+D('169471.77'),'CNY','S081','Quarantine ageing')
assert aged+D('948705015.17')==curr[2]
c('K8','Age gap','813565692.24 - K7',D('813565692.24')-aged,'CNY','S081','Narrative minus table, scope unresolved')
c('K9','September broad','1566985499.08 + 1954026171.49',broad[3],'CNY','S034','Other noncurrent split unknown')
c('K10','Historical NRE supplier deductions','3654000 - 3434500',3654000-3434500,'CNY','YI','Tax and sample costs combined, not a buyer loss')
c('K11','Direct related sales','260270 + 200000',260270+200000,'CNY','LY4|LY5','Seller side Q1 2024. Timing boundary March 10')
c('K12','Including analogous Chuhan','460270 + 2105024.31',460270+D('2105024.31'),'CNY','LY4','Do not call total direct related sales')
book=read(E/'BOOK.csv')
amt=sum(D(r['CNY_10000']) for r in book)*10000
assert sum(D(r['reported_percent']) for r in book)==100
b=c('K13','Shijia headline','85274.71 × 10000',D('85274.71')*10000,'CNY','CN18|S5','November 30 2026')
c('K14','Displayed line sum less headline','Σ BOOK.CNY_10000 × 10000 - K13',amt-b,'CNY','CN18|S5','Consistent with display rounding, not an additional claim')
assert amt-b==100
base=c('K15','Strict lower threshold, book exceeds','0.40 × 72000000',D('.40')*72000000,'chips','CN17|CN18','Same product and design denominator. No forecast or entitlement')
caps={2027:7200000,2028:21600000}
assert sum(caps.values())==base
c('K16','First two additions','7200000 + 21600000',sum(caps.values()),'planned chips','CN17|M1','Any same-pool claim above this exceeds these tranches. Existing line and 2026 shipments remain possible.')
c('K17','Yuanjie physical FY25','(3112 + 1926 + 2) × 10000', (3112+1926+2)*10000,'chips approximate','LY5','No grade mix')
c('K18','Yuanjie converted utilization','103934 / 115306 × 100',round(D(103934)/115306*100,4),'%','Y10','Test work only')
c('K19','Yunling named Tongmei codes','45.32 + 34.03',D('45.32')+D('34.03'),'% H1 substrate value','W2','Selected codes only, not count share')
c('K20','Peer equivalent example','70000000 × 1 + 10000000 × 3',70000000+10000000*3,'CW equivalents','PEER','80m physical, zero at 100mW is feasible in this example only')
c('K21','AXT aggregate unreceived difference','179.5 - 92.4',D('179.5')-D('92.4'),'USD m approximate','AXQ','Schedule unknown. Not overdue by inference.')
c('K22','Hebi mixed utilization','2220.31 / 2394.34 × 100',round(D('2220.31')/D('2394.34')*100,2),'%','CN17','No grade yield')
for i,n,d in [('FY25',4221,4538),('H126',3045,3216)]:c('K23'+i,'Yunling starts '+i,f'{n} / {d} × 100',round(D(n)/d*100,2),'%','W2','Lasers across types, not usable dies')
c('K24','June raw inventory net','9072206676.73 - 123825484.53',D('9072206676.73')-D('123825484.53'),'CNY','S081','Accounting reserve is distinct from a physical hold.')
write('CALCULATIONS','id description expression result units evidence_ids limit',calc)
def schedule(r,k,y,q):
 code=r['route']; cw=k=='CW'; annual=U;lo=hi=U;state='Site release and commercial schedule missing'
 if code in ['SJ1','F1','L1'] and not cw:
  state='Outside named project scope. No 200G route implied'
 elif code=='SJ1':
  annual=caps[y]; lo=0;hi=annual;state='Plan-only annual cap M1. Shared across quarters. No quarterly shape'
 elif code=='W1':
  if cw:
   lo=0;hi=annual=18750000;state='M2 outer ceiling × activation × 100mW fraction. Full target 2029'
  else:state='Different EML grade. 56 GBd excluded'
 elif code=='F1':
  if (y,q)<(2028,2):lo=hi=0;state='M3 before new wafer mass production, existing site separate'
  elif q==2:state='April wafer target, downstream finishing delay unknown'
  elif q==3:state='Potential ramp, finishing and qualification open'
  else:state='Full operation target window begins, extends to March 2029'
 elif code=='L1':
  if (y,q)<(2028,2):lo=hi=0;state='M3 before midyear ramp, exact date unknown'
  else:state='Midyear target overlaps Q2/Q3. Actual readiness and bin unknown'
 elif code=='Y2':state='Initial capacity target late 2026 / early 2027, commissioning and split unknown'
 elif code=='YA':state='2028 support intention' if y==2028 else 'Construction plan, no signed acceptance'
 elif code=='W0' and y==2027 and q<=2:state='Possible prior order overlap through H1, no quantified release'
 elif code.startswith('C'):state='Internal InP growth, no merchant split, no attribution across three sites'
 elif code=='DX' and cw and y==2027:state='Weighted peer commitment may use no 100mW'
 exposed=''
 if code.startswith('SJ') and cw:
  exposed=' | '.join(b['buyer_alias'] for b in book if b['first_delivery']<=f'{y}-{q*3:02d}' and b['last_delivery'].replace('Q4','12')>=f'{y}-{3*q-2:02d}') or 'Outside displayed windows, no release inference'
 return [r['supplier'],code,r['site'],r['shared_pool'],f'{y}Q{q}','100 mW CW DFB' if cw else '200G/lane EML',r[k+'_evidence'],r['ramp'],state,annual,lo,hi,exposed,r['claims'],r['cancellations'],r['captive_and_overlap'],U,U,U,U,U,U,U,U,U,'[0, min(released unclaimed good bins, remaining shared resources)] if known','unresolved',r['evidence_ids']+'|C07|M4']
quarter=[schedule(r,k,y,q) for r,k,y,q in itertools.product(read(E/'ROUTES.csv'),['CW','EML'],caps,range(1,5))]
assert len(quarter)==len(set(tuple(t[i] for i in [1,4,5]) for t in quarter))==352
assert all(x[22:25]==[U,U,U] for x in quarter)
write('AVAILABILITY','supplier route site shared_pool calendar_quarter grade product_evidence ramp milestone conditional_annual_project_cap_chips conditional_q_min_project_chips conditional_q_max_project_chips Shijia_window_overlap booked_demand cancellations captive_or_overlap grade_yield customer_site_approval good_saleable_chips captive_chips prior_net_booked_chips merchant_free_low_chips merchant_free_high_chips InnoLight_low_chips InnoLight_high_chips conditional_merchant_interval verdict evidence_ids',quarter)
assert not read(E/'WEEKLY_01.csv'), 'Case-specific allocation requires separate validation. Do not mix into this no-case snapshot.'
print('PASS. No accepted allocation. Unknown is not numeric.')
