"""Reproduce the 04 calculations and date grids. Python 3.10+, standard library only."""
import csv, calendar
from pathlib import Path
from datetime import date,timedelta
from decimal import Decimal as D,getcontext
getcontext().prec=34
B=Path(__file__).resolve().parents[1]
P=B/'EXHIBITS'
U='UNKNOWN'
t0=date(2026,12,19)
def out(name,cols,rows,folder=P):
 with open(folder/(name+'.csv'),'w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);h=cols.split('|');w.writerow(h)
  for r in rows:
   assert len(r)==len(h),(name,r,len(h))
   w.writerow([format(v,'f') if isinstance(v,D) else v for v in r])
def nums(s):return [D(x) for x in s.split()]
def mil(s):return [x/1000000 for x in nums(s)]
def m(x):return D(x).quantize(D('0.000001'))
def read(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
F='VERIFIED_FACT';I='SUPPORTED_INFERENCE';A='MODEL_ASSUMPTION'
# PRC statements in original CNY. Uses have negative signs. Parenthetical sublines excluded.
key='Customer_cash Tax_refund Other_operating_in Suppliers Staff Taxes Other_operating_out OCF Long_asset_cash Equity_in NCI_subset Investment_cash Investing_net Financing_net FX_on_CCE CCE_close Revenue Consolidated_profit'.split()
q1=mil('16210444183.83 1373069089.25 123104998.95 -13105275996.41 -653578548.10 -308269938.17 -271920112.73 3367573676.62 -1929199282.88 34300000 34300000 -65798255.50 -1947791652.29 7587642.85 -194923064.64 12176254035.58 19496398083.95 6316792027.02')
h=mil('32852143471.50 2676794364.55 295304256.04 -30053432777.55 -1400040971.85 -2078226547.75 -492866962.92 1799674832.02 -4802161195.37 1831916878.46 1662519734.76 -2174696000 -6816325924.25 839092117.70 -402575377.72 6363673080.79 41777861795.03 14733426763.13')
n=mil('58503142572.35 5217635090.68 395124461.14 -49589546297.96 -2275140315.93 -3271650967.71 -971120348.08 8008444194.49 -9160875564.49 54543878820.86 1647715274.49 -3566447508.64 -12417298134.89 47946227763.23 -991714134.90 53489467120.97 69547057722.09 24095409138.58')
c0=D('10943.80743304')
def diff(x,y):return [a-b if j!=15 else a for j,(a,b) in enumerate(zip(x,y))]
q2=diff(h,q1);q3=diff(n,h)
data=[q1,h,n,q2,q3]
for v,op in zip(data,[c0,c0,c0,q1[15],h[15]]):
 assert sum(v[:7])==v[7]
 assert op+v[7]+sum(v[12:15])==v[15]
src='S140 pp10–13 | S081 pp55–57,59–61 | S034 pp10–14'
co=[]
for j,k in enumerate(key):
 co.append([f'OC{j+1:02}',k,*[x[j] for x in data],'CNY m','stock at end' if j==15 else 'YTD. Q2 = H1 − Q1, Q3 = 9M − H1','C01 C10',src])
for k,fn,u,basis in [('OCF_less_long_asset_cash',lambda v:v[7]+v[8],'CNY m','OCF + signed purchases. Historical only'),('OCF_profit',lambda v:m(100*v[7]/v[17]),'%','OCF / consolidated profit'),('Customer_cash_sales',lambda v:m(100*v[0]/v[16]),'%','Receipts / revenue. Includes different cohorts and indirect taxes'),('Receipts_less_suppliers',lambda v:v[0]+v[3],'CNY m','cash timing spread')]:
 co.append(['OC'+str(len(co)+1),k,*[fn(x) for x in data],u,basis,'C10',src])
out('OPERATING','row|metric|Q1_2026|H1_2026|9M_2026|Q2_2026|Q3_2026|unit|basis|claims|source',co)
br=[]
def bridge(entity,period,values,labels,evidence,typ,limit):
 total=D(0)
 for k,x in zip(labels,values):
  total=total+x if x!=U and total!=U else U
  br.append(['B%02d'%(len(br)+1),entity,period,k,x,total,'CNY m',typ if x!=U else U,evidence,limit])
 return total
labels=['Opening CCE','Operating','Investing','Financing','FX effect']
assert bridge('ENT00','2026 H1',nums('63.95975155 -38.39444162 1197.72223885 -1052.96256457'),labels[:-1],'C02 S081 pp61–62',F,'Parent cash flows alone. FX line blank, no residual.')==D('170.32498421')
bridge('ENT00','2026 Jul 1–Dec 19',[D('170.32498421'),U,U,U,U,U],['Jun CCE','Q3 parent net','Sep parent to current cut incl treasury and settlements','Restrictions overlap-adjusted','Local floor','Incremental purpose and transfer constraints'],'C02 C22',I,'Aggregate receipts and uses cannot be assigned to accounts.')
for v,op,period,sc in [(h,c0,'H1','S081 pp59–61'),(q3,h[15],'Q3','S034 pp12–14 less S081 pp59–61'),(n,c0,'9M','S034 pp12–14')]:
 assert bridge('GROUP',period+' 2026',[op,v[7],*v[12:15]],labels,'C01 '+sc,I if v==q3 else F,'Choose H1 + Q3 OR 9M only. FX line separate from P&L.')==v[15]
assert bridge('GROUP','Q3 2026 financing detail',[q3[9],*mil('87723764.42 -236276603.33 -376307794.73 -5079965663.23')],['Equity in','Borrowings','Principal paid','Dividends/profit/interest','Other financing payments'],'C01 C07 S034 p13 less S081 p60',I,'Within Q3. Includes mixed equity origins and repurchase effects.')==q3[13]
# Dated events below are NOT a bank reconciliation. Do not book the same uses twice.
bridge('GROUP','Oct 1–Dec 19 2026',[n[15],U,U,U,U,U,U,U,U],['Sep CCE','Operations incl tax and working capital','Capex clearing','Investments incl Jones and LPs','Debt, leases and external finance','Interim distributions after prior clearing','Buyback II value dated incl fees','FX, margin, other reconciling','Restricted / availability reclass to usable cash'],'C01 C08 C09 C22 CAP_actions',F,'See POST_SEP and trade detail. No verified Q4 cash-flow total or Dec bank bridge.')
out('SOURCES_USES','row|scope|period|item|signed|running_balance_or_subtotal|unit|type|evidence|limit',br)
# Same issuer, separate accounting presentations. H45 in thousands.
l=['Pretax','PPE depreciation','ROU depreciation','Amortization','Stock impairment','Financial impairment','Share awards','Other income','Associates','FV gains','Disposals','Other gains','Finance income net','FX losses','Inventory','Trade and notes amortized','Trade and notes FVOCI','Prepayments and other assets','Trade and notes payable','Other payables','Contract liabilities','Deferred income','Provisions','Restricted cash','Interest received','Income tax paid']
v=[x/1000 for x in nums('17230602 540130 24391 37883 13063 6256 419981 -45905 -34175 -537120 1422 -109438 -148112 125976 -7239286 -8748455 -33522 -2894524 4875590 -2722 -5618 -18359 83338 9626 155140 -1919138')]
assert [sum(v[:j]) for j in (14,24,26)]==nums('17524.954 3551.022 1787.024')
r=[['IF%02d'%(j+1),'IFRS',k,x,sum(v[:j+1]),'H45 p77 n27(a)' if j<24 else 'H45 p51','C11','H1 2026','CNY m'] for j,(k,x) in enumerate(zip(l,v))]
z=[h[17],*nums('-7239.28640336 -9241.84218465 2555.94120083')]
z.append(h[7]-sum(z))
r += [['CN%02d'%(j+1),'PRC',k,x,sum(z[:j+1]),'S081 pp57,147–48','C11','H1 2026','CNY m'] for j,(k,x) in enumerate(zip(['Consolidated net income','Inventory','Operating receivables','Operating payables','Other adjustments, residual incl noncash items'],z))]
out('EARNINGS_CASH','row|basis|line|signed|running|evidence|claim|period|unit',r)
st=[]
for i,(k,a,b) in enumerate(zip(['Trade AR','Inventory','Trade AP','Current advances','Notes AR','AR financing','Notes AP','Contract liabilities','Other noncurrent assets','Other payable incl dividends','Dividend payable','Other payable interest','Current liabilities','Long-term payable','Monetary funds','Cash equivalents'],mil('15000893993.58 19825909263.51 12032721726.12 953622834.48 90826504.94 93287578.81 534156395.88 20708561.80 1784109721.21 2564393529.92 0 1221558.04 18258943118.63 5057109442.30 6397133233.34 6363673080.79'),mil('17308992235 23877702028.48 13977853547.28 1566985499.08 54036426.48 125122706.91 685202789.90 11288126.51 1954026171.49 5651263189.27 1033049341.60 1854799.89 23751287411.60 5063000635.38 53532493243.56 53489467120.97'))):
 st.append([k,a,b,b-a,'S081 pp51–53,61,131 | S034 pp7–9,14','C01 C08 C12','balance. June dividend component no separate figure, residual of reconciled components is nil' if i==10 else 'stock, overlaps other rows'])
def subtotal(lbl,pairs,limit):
 a,b=[sum(st[j][k]*w for j,w in pairs) for k in (1,2)]
 st.append([lbl,a,b,b-a,'derived from above','C01 C08 C12',limit])
subtotal('Funds less equivalents',[(14,1),(15,-1)],'June guarantee deposits. September attribution unknown.')
subtotal('Trade proxy',[(0,1),(1,1),(2,-1)],'AR + stock − AP. No notes or advances.')
subtotal('Expanded operating screen',[(17,1),(3,1),(4,1),(5,1),(6,-1),(7,-1)],'Trade proxy + current advances + notes AR + AR financing − notes AP − contract liabilities. Excludes capex AP, income tax, cash, financing. No causal inference.')
subtotal('Other payables ex dividend and interest',[(9,1),(10,-1),(11,-1)],'June includes equipment. Sep composition unknown.')
out('BALANCE_MOVEMENTS','metric|Jun30_CNYm|Sep30_CNYm|Q3_change_CNYm|evidence|claim|boundary',st)
fx=[]
for k,a,b,c in zip('USD EUR JPY MYR SGD THB TWD'.split(),nums('675444763.06 475814.48 20224907.36 3307232.50 6564586.28 632808481.49 114121059.62'),nums('6.8109 7.7671 .0421 1.6734 5.2605 .2042 .2133'),mil('4600386736.70 3695698.65 851468.60 5534322.86 34533006.14 129219491.92 24342022.02')):
 fx.append([k,a,b,c,m(a*b/1000000-c),'GROUP',U,U,'C03 S081 p149 n81'])
out('FX_STOCK','currency|native_units_Jun30|reported_CNY_per_unit|printed_CNYm|rate_product_minus_print_CNYm|scope|holder|Dec19_balance|evidence',fx)
# H shares
issue=[]
for j,(shares,net,day,source) in enumerate([(D('54.5'),D('52891'),'2026-07-30','H73 p2 H45 pp29–30,81'),(D('8.175'),D('7938.7'),'2026-08-31','H63 pp1–3 AM p8')]):
 g=shares*980
 issue.append(['H'+str(j+1),day,shares,980,g,g-net,net,'Approximate receipt reported' if not j else 'Estimated incremental','ENT00',U,U,U,U,U,U,U,source,'C05 C06 C07'])
issue.append(['TOTAL','by 2026-08-31',D('62.675'),980,*[sum(r[k] for r in issue) for k in (4,5,6)],'Nonfinal envelope','ENT00',U,U,U,U,U,U,U,'H11 pp1,3 H30 p9','C05 C06 C07'])
tot=issue[-1][6];assert tot==D('60829.7')
out('H_ISSUE','tranche|issue_date|shares_m|HKD_each|gross_HKDm|implied_cost_HKDm|net_est_HKDm|status|issuer|final_expense|verified_bank_credit|remittance_date|converted_CNY|draws_Dec19|unspent_committed|free_permitted|evidence|claims',issue)
uses=[]
for code,desc,pct,reported,year,scope in [('RD','Optical R&D',35,18512,2031,'15/10/5/5 points transceivers, emerging, process, talent'),('MF','Capacity',30,15867,2029,'15/10/5 points 1.6T, 3.2T+, mainstream. Plan 30/30/40 over three years'),('SC','Supply + commercialization',10,5289,2031,'Children below replace this line'),('SI','Strategic investments',15,7934,'unspecified','Separate strategic fit, security restrictions, approvals and ODI'),('WC','Working capital/general',10,5289,'unspecified','Includes materials prepayments. Match a single invoice to one bucket'),('SC.1','Supplier frameworks','2.8',None,2031,'7 points × 40%'),('SC.2','Supplier equipment','2.1',None,2031,'7 points × 30%'),('SC.3','Supplier partnerships','2.1',None,2031,'7 points × 30%'),('SC.4','Marketing / technical support',3,None,2031,'3 points. No authority for a particular pilot')]:
 p=D(pct)/100
 uses.append([code,desc,pct,reported if reported else 'not separately reported',p*52891,p*D('7938.7'),p*tot,year,scope,0 if reported else 'within unused SC',U,U,U,U,U,'C05 C06 A01 • H45 pp29–30,87 H82 pp271–275 H63 p3'])
assert sum(x[6] for x in uses[:5])==tot and sum(x[6] for x in uses[5:])==uses[2][6]
out('H_USES','code|mandate|pct_of_net|reported_initial_HKDm|exact_pct_initial_model|extra_model|full_model_HKDm|planned_by|scope|initial_used_Aug21_HKDm|drawn_Dec19|unpaid_committed|remaining_unencumbered|authorized_incremental|first_lawful_date|evidence',uses)
# No actual cash projection below. All examples are conditional and non-additive.
trades=read(P/'CAP_trades.csv')
bb=[sum(D(r['price_paid_CNY']) for r in trades if r['plan']==str(j))/1000000 for j in (1,2)]
assert bb==nums('4997.24684968 401.94471894')
bblo,bbhi=[x-bb[1] for x in (2000,4000)]
div=D('1331.49789360')+D('75.21')
div_due=D('1033.04934160')
j2=D('873.724237')
cap=D('8582.332')+D('221.771')+D('2449.106')
dcap=cap+q3[8]
late=D('3140.26467153')
raw=D('9072.20667673')+D('4304.36480469')
def checkrow(label,val,unit,period,op,source,note):
 calc.append(['K%02d'%(len(calc)+1),label,val,unit,period,op,source,note])
calc=[]
for lbl,v,u,per,formula,ref,lim in [
 ('Parent CCE share',m(D('170.32498421')*100/h[15]),'%','Jun30','170.32498421 / group CCE × 100','C02','Historical ratio only'),
 ('Group USD cash over all offshore funds',D('4600.38673670')-D('2961.64146962'),'CNY m','Jun30','USD monetary funds CNY eq − offshore monetary funds','C03','At least this much USD equivalent outside offshore subset if common scope. Location by holder unknown.'),
 ('H financing translation scale',m(q3[9]/tot),'CNY/HKD','Q3','Equity receipts / H estimated net','C07','Diagnostic only, no executable quote'),
 ('NCI receipts delta',q3[10],'CNY m','Q3','9M − H1 NCI subline','C07','Negative cumulative difference requires GL reclass/FX bridge'),
 ('Equity ex NCI delta',q3[9]-q3[10],'CNY m','Q3','Equity receipts less NCI subline','C07','Residual, not H credit'),
 ('Paid-in equity and reserve change',D('1177.909641')-D('1115.234641')+D('58061.43301088')-D('5674.57735237'),'CNY m','Q3','Change in group share capital + capital reserve','C07','Other capital effects incl awards, fees, minority movements unresolved'),
 ('H reported approximate vs modeled',60900-tot,'HKD m','Q3','60,900 − net model','C07','Approximation or expenses unverified'),
 ('Q3 financing uses after trade prices',D('5079.96566323')-bb[0],'CNY m','Q3','Other financing cash − BB1 price','C09','No isolated fee inference'),
 ('Q3 investment outlay residual after one Jones payment',-q3[11]-D('873.724236'),'CNY m','Q3','Investment purchases less instalment 1 if paid in Q3 on this line','C09','Both exceed total. Check alternative booking and clearing dates'),
 ('June PO + recognized long asset AP',cap,'CNY m','Jun30','8,582.332 + 221.771 + 2,449.106','C08','H45 rounded basis. New orders, credits and deposits unknown'),
 ('All Q3 long asset payments applied',dcap,'CNY m','Sep30','June total − 4,358.71436912','C08 A02','Flat book, no additions, no other changes. Not a lower bound'),
 ('Prepayments cross-foot',D('953.62283448')+D('1605.45650358')+D('178.65321763'),'CNY m','Jun30','current + long materials + fixed assets','C08','Agrees to H45 n13 within rounding. No automatic recoveries.'),
 ('Prepayments aged >1y current table',D('953.62283448')-D('948.70501517'),'CNY m','Jun30','current − within year','C08','Compare narrative 813.56569224'),
 ('Prepayment cohort inconsistency',D('3183.86240146')-D('2737.73255569'),'CNY m','Jun30','Top five less cross-foot','C08','Scope, gross/net and supplier ledger unresolved'),
 ('Q3 commercial spread increase',(q3[0]+q3[3])-(q2[0]+q2[3]),'CNY m','Q2 to Q3','Change in customer cash less supplier payments','C10','Cohorts differ'),
 ('Q3 collections delay to erase proxy',m(100*(q3[7]+q3[8])/q3[0]),'%','Q3','OCF less purchases divided by receipts ×100','C10','All else fixed, delay outside period'),
 ('Unmatched Q3 net profit to OCF after expanded trade movement',q3[7]-q3[17]+st[18][3],'CNY m','Q3','OCF − net income + expanded proxy increase','C10','Other adjustments, tax, noncash items and noncash balance movements, not normalized earnings'),
 ('H1 PRC less IFRS operating',h[7]-sum(vv for vv in nums('1787.024')),'CNY m','H1','PRC OCF − IFRS OCF','C11','IFRS investing includes 12.650 other investing receipts, attribution requires GL'),
 ('H1 PRC less IFRS investing',h[12]+D('6803.676'),'CNY m','H1','PRC investing − IFRS investing','C11','Offset within FX, classification and rounding'),
 ('H1 PRC less IFRS FX',h[14]+D('402.574'),'CNY m','H1','PRC FX − IFRS FX','C11','Small presentation difference retained'),
 ('Gross less dividend payable',div-div_due,'CNY m','Sep30','A + H gross − dividend payable','C09','Different stocks, clearing and tax remaining unknown'),
 ('Financing mixed line residual',D('376.30779473')-(div-div_due),'CNY m','Q3','mixed cash line − gross to payable gap','C09','Possible prefunding, not proof'),
 ('BBII plan residual low',bblo,'CNY m','Dec19','2,000 − executions','C09','Conditional'),
 ('BBII plan residual high',bbhi,'CNY m','Dec19','4,000 − executions','C09','Mutually exclusive with low'),
 ('June raw and work in process',raw,'CNY m','Jun30','9,072.20667673 + 4,304.36480469','C12','Gross inventory. Not a cash inflow')]:
 checkrow(lbl,v,u,'2026 '+per,formula,ref,lim)
out('RECONCILIATION','row|metric|value|unit|period|calculation|claim|limit',calc)
# Date-level post-September evidence map. A row is not a booked movement.
markers={'2026-10-01':'Jones registration publication, see CAP actions','2026-10-09':'H dividend scheduled','2026-10-12':'A dividend clearing schedule','2026-10-20':'Jones II deadline sensitivity CAP-J04','2026-10-21':'Jones II bank weekday alternative CAP-J04','2026-10-23':'Distribution update','2026-10-29':'Q3 release (HK)','2026-10-30':'Q3 and charter (CN)','2026-11-13':'Guanghe III subscription disclosed','2026-11-23':'BBII plan board','2026-11-25':'Shareholder vote, buyback report','2026-11-30':'Capital registration','2026-12-03':'Creditor notice CAP-B06c','2026-12-04':'BBI share cancellation','2026-12-07':'Cancellation notice','2026-12-19':'Decision and opening test'}
daily=[]
for j in range(80):
 day=(date(2026,10,1)+timedelta(days=j)).isoformat()
 match=[a for a in trades if a['trade_date']==day]
 daily.append([day,markers.get(day,'No selected marker'),'; '.join(x['claim_id'] for x in match) or 'none mapped',sum(D(x['price_paid_CNY']) for x in match) if match else 'n/a',U,U,U,U,'C01 C09 C22 CAP_actions CAP_trades'])
out('POST_SEP','date|selected_event_only|ENT00_trade|execution_CNY_ex_fees|ENT00_bank_delta|group_other_net|confirmed_close|restrictions|evidence',daily)
assert daily[-1][0]==str(t0)
# Parent and group contested Q4 attribution. No synthetic cash balance or guaranteed bounds.
post=[]
for divbasis,divx in [('Sep payable cleared',div_due),('Full implementation gross after Sep',div)]:
 for jname,jamt in [('2 already funded before Oct',0),('2 funded in Q4',j2)]:
  post.append([divbasis,jname,divx,jamt,bb[1],divx+jamt+bb[1],U,'C09 A03','CNY m price equivalents. Alternative gross debits, exclude fees, payers differ. All other movements unknown.'])
out('POST_ATTRIBUTION','dividend_case|Jones_case|distribution_proxy|Jones_proxy|BBII_executed|partial_Q4_use|Dec_CCE|claim|limits',post)
# Perimeter and contingent local review lanes. No currency is claimed as a bank position.
per=read(B/'MODEL/perimeter.csv');assert len(per)==43
ents=[];lanes=[];head=[]
usd={8,9,10,11,12,13,27,28,29,31,32,35,36,38,39}
extra={0:'HKD USD',1:'USD',3:'USD',8:'SGD',9:'THB',11:'SGD',13:'HKD',29:'SGD',30:'USD',35:'SGD',36:'AED',38:'MYR',40:'USD'}
links={0:'Listed issuer',1:'ENT00',2:'ENT00',3:'ENT00',4:'ENT00',5:'ENT00',6:'ENT00',7:'ENT00',8:'ENT03 60.40% + ENT35 5.91%',9:'ENT08 99.99% plus qualifying share interests to confirm',14:'ENT01',21:'ENT00',22:'verify direct and ENT02 split',23:'ENT00',33:'ENT00 / GP rights',35:'ENT03',37:'ENT14',38:'ENT08',39:'ENT31',40:'ENT00',41:'ENT21',42:'ENT01'}
for j,e in enumerate(per):
 en=e['entity'];pct=e['reported_group_interest']
 fn='USD' if j in usd else 'THB' if j==30 else 'CNY' if j==0 else U
 screen=('HKD' if j==40 else 'CNY') if fn==U else fn
 loc='S034 p1, S081 pp53–55,73' if not j else 'S081 pp73,156–158,180–181 | H82 pp152–154'
 ents.append([en,e['issuer_label'],e['location'],pct,links.get(j,U),fn,'issuer' if j==0 else 'NCI/consent review' if D(pct)<1 else 'separate legal owner','C13',loc,'2026-06-30','Confirm Dec register, contractual control and signers. Place of business is not bank situs.'])
 for cc in dict.fromkeys([screen]+extra.get(j,'').split()+['UNMAPPED']):
  tag=en+'-'+cc
  reason='other currencies / accounts incl EUR JPY TWD CHF as applicable' if cc=='UNMAPPED' else 'functional currency' if cc==fn else 'route or geography screen only'
  lanes.append([tag,en,cc,reason,*([U]*13),'C13 C22 A04'])
  for use in ['01 supplier rights','07 commercial','01+07 shared']:
   head.append([tag,en,cc,use,t0,U,U,U,U,U,U,U,U,U,U,'no positive amount certified','C22 C23 T17–20'])
out('ENTITIES','entity|issuer_label|reported_location|group_interest_fraction|known_owner_link_or_screen|functional_ccy_if_explicit|control_review|claim|locator|event|limit',ents)
out('CASH_MAP','lane|legal_owner_to_check|currency_to_check|selection|bank_country|bank_ID|account_ID|confirmed_open_native|lien|restricted_mandate|pool_title_sweep|minority_block|offshore_overlap|operating_reserve|floor|free_ex_floor|drawable_credit_separate|claim',lanes)
out('HEADROOM','lane|entity|ccy|purpose|first_missing_evidence|first_actual_breach|first_lawful_draw|single_native|staged_native|gross_at_risk|peak_deficit|maximum_loss|cash_authority|loss_authority|unspent_authorized|result|evidence',head)
def monthly(i):
 y=2026+(11+i)//12;mo=(11+i)%12+1
 return max(t0,date(y,mo,1)),date(y,mo,calendar.monthrange(y,mo)[1])
weeks=[(t0+timedelta(days=7*j+(1 if j else 0)),t0+timedelta(days=7*(j+1))) for j in range(13)]
assert weeks[-1][1]==date(2027,3,20)
def window(a,b):
 z=['all calls, floor changes, intraday lows and noncancelable decisions']
 if a==t0:z+=['inception before and after each debit']
 if a<=date(2027,1,18):z+=['BBI creditor demands security or repayment. Test service and deadlines CAP-B06c']
 if a<=date(2027,2,23):z+=['BBII conditional remaining window, use actual deadline and suspensions']
 if a<=date(2027,9,30):z+=['trace Sep current maturities and taxes to bank values']
 if a.year>=2030:z+=['QIPO timing, exercise, deferral, 60/90/120 working days or carry forward']
 if isinstance(b,date) and b.month==12:z+=['A6/B6 year-end reconciliation']
 if a.year<=2028:z+=['distribution policy and exceptions']
 return ' | '.join(z)
def schedule(entries):
 for tag,en,cc,*_ in lanes:
  for i,(id,a,b) in enumerate(entries):
   yield [id,tag,en,cc,a,b,'strict >0' if isinstance(b,date) and b<=weeks[-1][1] else 'strict through Mar20, then >=0' if a<=weeks[-1][1] else '>=0',*([U]*11),'unresolved',window(a,b),'C22 C23 A04']
cols='period|lane|entity|native_ccy|start_inclusive|end_inclusive|low_rule|opening_unencumbered|net_operating|investing|financing|fx_tax_fees|existing_special|net_transfer|incremental_calls|floor|post_floor_min|time_of_min|verdict|checks|evidence'
out('WEEK_13',cols,schedule([('W%02d'%(j+1),a,b) for j,(a,b) in enumerate(weeks)]))
out('MONTH_61',cols,schedule([('M%02d'%(j+1),*monthly(j)) for j in range(61)]))
out('TAIL',cols,schedule([('T%02d'%(j-60),*monthly(j)) for j in range(61,85)]+[('OPEN',date(2034,1,1),'through final discharge')]))
# Conditional group diagnostics. First-week debits after t0, no attribution to a payer.
stress=[];lows=[]
for id,vec,lag,replacement in [('Q2',q2,0,0),('Q3',q3,0,0),('LATE',q3,late,0),('LATE_STOCK',q3,late,raw*D('.01'))]:
 prior=D(0);minv=D(0);first=t0
 for j,(a,b) in enumerate(weeks):
  gross=(-sum(vec[3:7])-vec[8])/13+(replacement if j==0 else 0)
  inc=(sum(vec[:3])-lag)/13
  low=prior-gross;end=low+inc
  if low<minv:minv=low;first=a
  stress.append([id,'W%02d'%(j+1),a,b,m(prior),m(-gross),m(low),m(inc),m(end),m(-minv),first,'A05 C10 C12'])
  prior=end
 lows.append([id,first,m(minv),m(prior),m(-minv),'CNY m','strictly greater than magnitude, before other obligations',U,'A05 C10 C12'])
out('WEEK_STRESS','case|week|debit_at|receipt_at|opening_delta|signed_out|intra_low_delta|inflow|close_delta|strict_open_buffer_boundary_to_date|worst_date_to_date|evidence',stress)
out('LOW_STRESS','case|conditional_low_date|low_delta|total_change|opening_boundary|unit|condition|actual_payer_low|evidence',lows)
# Gross calls are screens only. Use separate currencies / lanes. Don't stack proxy outlays onto reconstructed AP.
calls=[]
for label,caprem in [('all mapped',dcap),('none mapped',cap)]:
 for plan,price in [('plan minimum',bblo),('plan maximum',bbhi)]:
  calls.append([label,plan,caprem,price,D('27.45'),50,caprem+price+D('77.45'),U,U,'A02 A06 C08 C09','CNY m. Combined competing uses if distinct, simultaneous and wholly unpaid. Dates and December residual unknown. No Jones, legacy funds, base operating outflows or puts embedded.'])
out('CALL_STRESS','Q3_application|alternative|capex_group|BBII_ENT00|LP_ENT04|LP_ENT07|gross_external_screen|first_actual_date|true_maximum|claim|limit',calls)
# Normalizations for isolated adverse changes and staged frontier. These are shocks, not transactions.
fxcases=[]
for shock in nums('0 .05 .10'):
 for item,idx,amt,rate,adverse,evid in [('HKD receipt losing CNY value','ENT00',tot,q3[9]/tot,-1,'C05 C07'),('USD redemption reference (partial)','ENT08 > ENT03 > ENT00',D('197.56412847')*D('1.08')**4+D(3384617)*D('6.5')/1000000*D('1.04')**4,D('6.8109'),1,'RED-06 RED-09 RED-13'),('USD conditional second subscription','ENT35',D('98.45339431'),D('6.8109'),1,'RED-07')]:
  fxcases.append([item,idx,m(amt),m(rate),shock,m(amt*rate*(1+adverse*shock)),m(amt*rate*shock),U,'A07 '+evid])
out('FX_STRESS','shock_on_whole_reference|entity|native_m|CNY_rate_scale|adverse_fraction|scenario_CNYm|adverse_CNYm|actual_cost|claim',fxcases)
print(len(lanes),'lanes',len(head),'headroom screens',lows)
# Matched event stress, one deliberately severe path, no new alleged dates.
# No receipt from blocked H/share transfers. Substitute capex, don't repeat Q3 cash purchases.
# Group-only index. Keep legal payer cash, currency and authority independent.
from collections import defaultdict
rpart=D('197.56412847')*D('1.08')**4+D(3384617)*D('6.5')/1000000*D('1.04')**4
rcoef=D('14.769229')*D('1.04')**4
rate=D('7.49199')
idx=defaultdict(list)
def shock(day,owner,label,amount,coef=0):
 idx[day].append([owner,label,amount,coef])
for e,k,amt in [('ENT00','plan II residual high',bbhi),('ENT04','LP 085',D('27.45')),('ENT07','LP 024',D('50')),('unallocated','June capital book none mapped',cap),('unallocated','replacement, 1% raw/WIP',raw/100)]:
 shock(t0,e,k,-amt)
for a,b in weeks:
 shock(a,'unallocated','Q3 operating uses only',sum(q3[3:7])/13)
 shock(b,'unallocated','Q3 inflows less delayed cohort',(sum(q3[:3])-late)/13)
# ENT08 and ENT03 fail to settle, full residual at illustrative D1 backstop.
shock(date(2027,6,4),'ENT00','RED-D1 unpaid residual at USD +10%',-rpart*rate,-rcoef*rate)
def moves():
 x=y=D(0)
 for day in sorted(idx):
  for ent,label,dx,dy in idx[day]:
   x+=dx;y+=dy
   yield [day,ent,label,m(dx),m(dy),m(x),m(y),'A08 RED-D1 RED-MCLOSED-4']
out('COMBINED_EVENTS','day|economic_debit_or_credit|conditional_event|signed_CNYm|signed_coeff_per_p|cumulative_CNYm|cumulative_coeff_per_p|evidence',moves())
# Envelope of all event lows for p >=0. Zero incremental movements outside pulse assumed only for isolated stresses.
def pulse(a,b):
 x=y=D(0);candidates={}
 for day in sorted(idx):
  if day>b:break
  if day>=a:candidates.setdefault(y,(x,a))
  for _,_,dx,dy in idx[day]:
   x+=dx;y+=dy
   if day>=a and (y not in candidates or x<candidates[y][0]):candidates[y]=(x,day)
 if not candidates or b<min(idx):candidates[y]=(x,a)
 # Low is the smallest of alternative lines for p>=0.
 return ' | '.join(f'{m(v)} + ({m(k)})p on {d}' for k,(v,d) in candidates.items()),m(x),m(y)
z=[]
for label,a,b in [('W%02d'%(j+1),*w) for j,w in enumerate(weeks)]+[('M%02d'%(j+1) if j<61 else 'T%02d'%(j-60),*monthly(j)) for j in range(85)]:
 z.append([label,a,b,*pulse(a,b),'CNY m','strict through Mar20, then >=0' if a<=weeks[-1][1]<b else '>0' if a<=weeks[-1][1] else '>=0',U,'A08 C22 RED-D1 RED-MCLOSED-4'])
out('COMBINED_PERIODS','period|start|end|minimum_of_listed_delta_lines|close_delta_constant|close_delta_coeff_p|unit|actual_test_strict_to_2027_03_20|actual_payer_low|claim',z)
front=[]
caploan=D('10401.69388135')*D('.6')
for util in nums('0 .5 1'):
 avail=caploan*(1-util)
 for xshare in nums('0 .25 .5 .75 1'):
  x=avail*xshare;y=(avail-x)/D('1.5')
  front.append(['ENT00',util,m(avail),m(x),m(y),'CNY m equivalent',U,U,'LAW-17 LAW-18 A09','Each row is one allocation. No replenishment or pool allocation, before cash/fees and approvals.'])
out('ROUTE_FRONTIER','lender|prior_utilization_fraction|weighted_room|stage_1_RMB|stage_2_FX_eq_boundary|unit|registered_room|cash_affordable|claim|limit',front)
# Other debts/provisions are not incremental until opening status and coverage established.
liab=[]
for i,(k,x,why) in enumerate(zip(['Short borrowing','Notes AP','Trade AP','Contract liabilities','Payroll','Taxes payable','Other payable incl dividend','Current portion noncurrent','Other current','Long borrowing','Noncurrent leases','Long payable','Noncurrent provisions','Deferred income','Deferred tax','Other noncurrent'],mil('336178555.21 685202789.90 13977853547.28 11288126.51 314483565.49 1887141872.34 5651263189.27 870492558.75 17383206.85 485933690.04 163561268.35 5063000635.38 244964884.96 196606490.39 534745548.45 332120.73'),['principal and interest ladder','match bills, margin and underlying PO','supplier register incl early pay, credits','delivery or refund','pay dates','tax calendar and offsets','split dividend, interest, capex and retentions','split leases, provisions and debt. June 710.573 / 58.506 / 82.657 debt, lease, provision','endorsements and other','maturity, covenants and refinancing separate','native rentals incl extensions','see RED, replace with actual calls','warranty and other expected cash','performance or repayment','actual tax bridge','identify nature'])):
 liab.append(['L%02d'%(i+1),k,x,why,U,U,U,'C14 S034 pp8–9 S081 pp133–134'])
assert sum(q[2] for q in liab[:9])==D('23751.28741160') and sum(q[2] for q in liab)==D('30440.43204990')
out('LIABILITY_CONTROL','row|group_stock_2026_09_30|CNYm|trace|owner|unpaid_Dec19|value_date|claim',liab)
# Compact 08 exchange. Blank case and event IDs are intentional. No synthetic joins.
out('FUNDING_08','case_id|decision_date|row_kind|shared_ids|population|metric|value|units|evidence_ids|verdict|limitation|receiver',[
 ['',t0,'perimeter','ENT00–ENT42 F01–05','01, 07, combined','legal entities screened',len(per),'historical keys','C13 C22 PJ19 LC00','supported','Historical perimeter only. No live case ID.','08 / PMO'],
 ['',t0,'coverage','ENT00–ENT42 V0 VA VB VAB','100 currency screens incl residuals x 3 purposes','qualifying cases advanced',0,'cases','C22 C23 T18–20','unresolved','No signed same-case inputs. Count of handoffs only. No amount inferred.','08 / PMO'],
 ['',t0,'constraint','F01 C04','all payer and currency screens','first unsupported low',t0,'local date','C22 C23 T18','unresolved','Actual binding date unknown. Strict through 20 Mar 2027, then nonnegative through final obligation.','08 / PMO'],
 ['',t0,'capacity','ENT00–ENT42 VA VB VAB','see HEADROOM.csv','single or staged, gross exposed, peak deficit, max loss and authorized cash',U,'native by payer','C21–23 T18–20','unresolved','Missing bank, authority, floor and costs. Do not feed any amount into joint valuation.','08 / PMO']
],B)
out('PORTFOLIO_JOIN','case_id|decision_date|state|service|order_line|product_revision|lot|serial|release|site|invoice|entity|week|person|test_platform|cash_event|transfer_id|purpose|currency|obligation_time|value_time|settled_native|floor_low_native|authorized_native|gross_native|loss_native|deficit_native|net_parent_CNY|external_cash_CNY|source_id|verdict|limitations|receiver',[],B/'MODEL')
# Secondary price increment is a coefficient, not a balance. Severe pulse threshold is piecewise.
aa=list(moves())
lo0=min(row[5] for row in aa if row[6]==0)
lastx,lasty=aa[-1][5:7]
switch=(lo0-lastx)/lasty
out('BINDING_STRESS','stress|first_possible_binding_low|opening_surplus_threshold_CNYm|comparison|parameter_condition|threshold_status|actual_shortfall|claim',[
 ['A08 time zero',t0,-lo0,'strictly greater',f'0 <= p <= {m(switch)} approx','conditional group delta only',U,'A08 C22'],
 ['A08 backstop',aa[-1][0],f'{-lastx} + {-lasty}p','at least',f'p > {m(switch)} approx','conditional group delta only',U,'A08 C22'],
 *[[c,d,thr,'strictly greater','isolated operating and capex timing','conditional group delta only',U,refs] for c,d,low,net,thr,unit,cond,act,refs in lows]])
# Cross-index source records without multiplying corroboration.
def first(r,*keys):
 return next((r[k] for k in keys if k in r),'')
orig=[];seen={}
for tag,path in [('CORE',B/'SOURCES.csv')]+[(a,P/(a+'_sources.csv')) for a in ('CAP','LAW','RED')]:
 for r in read(path):
  sha=first(r,'SHA256','sha256','sha256_public_copy','sha256_retrieved')
  url=first(r,'url','URL')
  grouping=sha if len(sha)==64 else url
  key=seen.setdefault(grouping,'FILE-%03d'%(len(seen)+1))
  orig.append([key,tag,r['source_id'],r['issuer'],r['title'],first(r,'publication_date','publication','publication_or_version'),first(r,'accessed','access_date'),url,sha,'Check related filings as one reporting origin. File ID groups identical SHA256 else exact URL.'])
out('ORIGINAL_INDEX','file_group|register|source_id|issuer|title|publication_or_version|access|URL|sha256_if_available|scope',orig,B)
# Split out attributable stress deltas. Only one of the USD payment branches can settle the same lots.
# These are existing exposure sensitivities, with no synthetic project cash or case.
def specific():
 for owner,cc,when,fixed,beta,branch,why in [
 ('ENT00','CNY',t0,bbhi,D(0),'A08 purchase reserve','Assumed reserve at opening, no Saturday trade. CAP-B08–10'),
 ('ENT04','CNY',t0,D('27.45'),D(0),'A08 LP reserve','Conditional unpaid. CAP-LP085'),
 ('ENT07','CNY',t0,D('50'),D(0),'A08 LP reserve','All default installments held at opening. CAP-LP024'),
 ('ENT08','USD',date(2027,3,12),rpart,rcoef,'D1 full settlement at 60','Alternative only. May be earlier. RED-W08'),
 ('ENT03','USD',date(2027,4,23),rpart,rcoef,'D1 full settlement at 90','Alternative after ENT08 does not pay. RED-W09'),
 ('ENT00','USD',date(2027,6,4),rpart,rcoef,'A08 D1 full settlement at 120','Neither subsidiary pays. Already translated once in COMBINED_EVENTS. RED-W10')]:
  for label,a,b,*rest in z:
   charged=int(a<=when<=b);active=int(b>=when)
   seq='strict through Mar20, then >=0' if a<=weeks[-1][1]<b else '>0' if b<=weeks[-1][1] else '>=0'
   yield [branch,owner,cc,label,a,b,when,m(charged*fixed),m(charged*beta),m(-active*fixed),m(-active*beta),seq,U,U,U,'MODEL_ASSUMPTION','A08 RED-D1 RED-MCLOSED-4 C22',why]
out('PAYER_STRESS','component_or_alternative|payer|assumed_ccy|period|start|end|conditional_reserve_or_value_date|period_charge_m|period_charge_m_per_p|cumulative_low_delta_m|cumulative_low_delta_m_per_p|floor_test|actual_local_low|authorized_headroom|shortfall|type|claim|limitations',specific())
