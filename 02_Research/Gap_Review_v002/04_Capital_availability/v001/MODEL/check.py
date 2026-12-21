"""Integrity checks on exported files, no network or private data required."""
from pathlib import Path
import csv,zipfile,datetime as dt,collections,re,xml.etree.ElementTree as ET
from decimal import Decimal as D
root=Path(__file__).resolve().parents[1]
def rd(p):
 with open(p,encoding='utf-8-sig',newline='') as h:
  data=list(csv.reader(h))
 assert data and len(set(data[0]))==len(data[0]) and all(len(r)==len(data[0]) for r in data),p
 return [dict(zip(data[0],x)) for x in data[1:]]
F={p.stem:rd(p) for p in root.rglob('*.csv')}
def num(f,c): return sum(D(r[c]) for r in F[f])
def refs(f):return {r['source_id'] for r in F[f]}
for f in ['CLAIMS','CAP_actions','CAP_funds','CAP_trades','CAP_capital','LAW_routes','RED_findings','RED_calendar','RED_holder_lots','RED_waterfall','RED_stress']:
 group=f.split('_')[0];source='SOURCES' if f=='CLAIMS' else group+'_sources'
 for r in F[f]:
  ids=r.get('source_ids',r.get('source_id',r.get('source_ids_join_SOURCES',r.get('source_ids_in_locator_order'))))
  if ids!='ADMIN':assert not (set(re.split(r'[+| ]+',ids.strip()))-refs(source)),(f,ids)
t=dt.date(2026,12,19)
for f in ['SOURCES','CAP_sources']:
 for r in F[f]:
  assert dt.date.fromisoformat(r['publication_date'][:10])<=t,r
for f,n in [('WEEK_13',13),('MONTH_61',61),('TAIL',25)]:
 g=collections.defaultdict(list)
 for r in F[f]:
  g[r['lane']].append(r)
  assert r['post_floor_min']=='UNKNOWN' and r['verdict']=='unresolved'
 assert len(g)==100
 for lane,v in g.items():
  assert len(v)==n and len(set(x['period'] for x in v))==n
  a=t if n!=25 else dt.date(2032,1,1)
  for r in v:
   assert r['start_inclusive']==a.isoformat()
   if r['period']!='OPEN':a=dt.date.fromisoformat(r['end_inclusive'])+dt.timedelta(days=1)
  assert a=={13:dt.date(2027,3,21),61:dt.date(2032,1,1),25:dt.date(2034,1,1)}[n]
v=F['HEADROOM'];assert len({(x['lane'],x['purpose']) for x in v})==300 and all(x['unspent_authorized']=='UNKNOWN' for x in v)
assert len(F['ENTITIES'])==43 and len(F['POST_SEP'])==80
assert all(x['case_id']=='' for x in F['FUNDING_08'])
assert not any(F[f] for f in ['DRAW_INPUT','PORTFOLIO_JOIN','CONSTRAINT_INPUT'])
assert len(F['VERDICTS'])==25 and all(x['verdict']=='unresolved' for x in F['VERDICTS'][-5:])
assert num('CAP_funds','announced_m')==D('594.45')
for p,amt,q in [('1','4997246849.68',5653063),('2','401944718.94',882662)]:
 trades=[x for x in F['CAP_trades'] if x['plan']==p]
 assert sum(D(x['price_paid_CNY']) for x in trades)==D(amt)
 assert sum(int(x['shares_bought']) for x in trades)==q
assert sum(int(x['shares']) for x in F['RED_holder_lots'] if x['sensitivity_tier']=='R2')==14769229
assert len(F['RED_holder_lots'])==25
assert sum(D(x['full_model_HKDm']) for x in F['H_USES'][:5])==D('60829.7')
assert sum(D(x['full_model_HKDm']) for x in F['H_USES'][5:])==D('6082.97')
assert F['SOURCES_USES'][19]['running_balance_or_subtotal']==F['SOURCES_USES'][24]['running_balance_or_subtotal']=='53489.46712097'
assert len(F['COMBINED_PERIODS'])==98 and len(F['WEEK_STRESS'])==52
assert abs(num('COMBINED_EVENTS','signed_CNYm')+D('14200.521566'))<D('.00002')
with zipfile.ZipFile(root/'Funding_checks.xlsx') as z:
 assert not z.testzip()
 ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
 sheets=[x for x in z.namelist() if re.search('worksheets/sheet[0-9]+.xml$',x)]
 assert len(sheets)==4
 count=0
 for s in sheets:
  sheet=ET.fromstring(z.read(s))
  cells=sheet.iter(ns+'c')
  for cell in cells:
   assert cell.attrib.get('t')!='e',(s,cell.attrib)
   if cell.find(ns+'f') is not None:count+=1
 assert count>60
print('Passed. CSVs',len(F),'workbook formulas',count,'source references, calendar, cash and separation checks OK.')
assert len(F['PAYER_STRESS'])==6*98
for phase in ('W','M'):
 x=[r for r in F['PAYER_STRESS'] if r['period'].startswith(phase)]
 for owner,cc,amt in [('ENT00','CNY','3598.055281'),('ENT04','CNY','27.45'),('ENT07','CNY','50'),('ENT08','USD','294.520716'),('ENT03','USD','294.520716'),('ENT00','USD','294.520716')]:
  assert sum(D(r['period_charge_m']) for r in x if r['payer']==owner and r['assumed_ccy']==cc)==(0 if cc=='USD' and phase=='W' and owner!='ENT08' else D(amt))
print('Passed. Isolated payer deltas and dated branches.')
with zipfile.ZipFile(root/'Funding_checks.xlsx') as z:
 cells={c.attrib['r']:c.findtext(ns+'v') for c in ET.fromstring(z.read('xl/worksheets/sheet1.xml')).iter(ns+'c')}
 for cell,x in [('B9','6363.67308079'),('B10','53489.46712097'),('B11','60829.7'),('B12','-4440.86075709'),('B13','1850.05499335'),('B14','0.07212409099841635'),('B15','2033.969618363846')]:
  assert abs(D(cells[cell])-D(x))<D('0.00000001')
print('Passed. Workbook cached amounts agree with historical and stress checks.')
