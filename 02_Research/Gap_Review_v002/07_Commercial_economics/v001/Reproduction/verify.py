import xml.etree.ElementTree as ET,zipfile,csv,datetime
from pathlib import Path
f=str(Path(__file__).resolve().parents[1])+'/'
z=zipfile.ZipFile(f+'Commercial.xlsx')
def xml(p): return ET.fromstring(z.read('xl/'+p+'.xml'))
ns=[s.get('name') for s in xml('workbook').find('{*}sheets')]
x={}
for i,s in enumerate(ns,1):
 a=xml(f'worksheets/sheet{i}');cs={c.get('r'):c.findtext('{*}v') for c in a.iterfind('.//{*}c') if c.findtext('{*}f')}
 x[s]=cs;err=[(c.get('r'),c.findtext('{*}v')) for c in a.iterfind('.//{*}c') if c.get('t')=='e'];print(s,len(cs),len(err),err[:3],sum(not v for v in cs.values()))
 assert not err and all(cs.values())
def read(name):return list(csv.DictReader(open(f+'Tables/'+name+'.csv',encoding='utf-8-sig')))
def close(a,b):assert abs(float(a)-float(b))<1e-6,(a,b)
for i,r in enumerate([a for a in read('Conditional_thresholds')if a['rate']=='0.1'],6):
 for col,key in [('Q','NPV_CNY'),('N','strict_pairs_each'),('P','annual_service_parity_CNY'),('O','net_pair_parity_CNY')]:
  if r[key]!='n/a':close(x['Releases'][col+str(i)],r[key])
 if r['latest_first_only_2027_onward']!='none':close(x['Releases']['S'+str(i)],(datetime.date.fromisoformat(r['latest_first_only_2027_onward'])-datetime.date(1899,12,30)).days)
for i,r in enumerate(read('Timing_tie'),6):close(x['Timing']['F'+str(i)],r['independent_CNY'])
for i,r in enumerate([a for a in read('Whole_paths') if a['rate']=='0.1']):
 vs=[float(r['M'+str(m)+'_PV'])for m in range(4)]
 for m,v in enumerate(vs):
  close(x['Routes']['N'+str(7+5*i+m)],v);close(x['Routes']['O'+str(7+5*i+m)],1+sum(y>v for y in vs))
for a in [26,50]:
 for k in 'DE':close(x['Pilot'][k+str(a)],0)
print('ties ok')
# Independent calendar and conversion checks on supplied CSVs. Do not use Python -O.
from collections import defaultdict
date=datetime.date
d0=date(2026,12,19)
def df(d,r=.10): return (1+r)**(-(d-d0).days/365)
for a in read('Timing_tie'):
 A=sum(df(date(y,12,31),float(a['rate'])) for y in range(int(a['first_YE']),2032))
 for k in ['independent_CNY','B5_CNY','B6_E11_3_CNY','B7_CNY','Wave8_CNY','B6_cache_CNY']:close(a[k],1e6/A)
def comp(name,keys):
 pv=defaultdict(float)
 for a in read(name):
  d=date.fromisoformat(a['date'])
  if name=='Conditional_orders':
   n=min(int(a['requested_pairs']),int(a['available_pairs']))
   close(n,a['capped_accepted']);close(2*n,a['total_billable_ends'])
   net=n*float(a['fraction'])*6702.69-sum(float(a[k])for k in ['entry_out','fixed_out','exit_out'])
   close(net,a['net_FCFF_CNY'])
  else: net=float(a['signed_CNY'])
  pv[tuple(a[k]for k in keys)]+=net*df(d,float(a['rate']))
 return pv
p=comp('Conditional_orders',['stress','rate'])
assert len(p)==60
for a in read('Conditional_thresholds'):close(p[a['stress'],a['rate']],a['NPV_CNY'])
p=comp('Path_cash',['test','rate','path'])
assert len(p)==96
for a in read('Whole_paths'):
 v=[p[a['test'],a['rate'],'M'+str(m)]for m in range(4)]
 for m in range(4):close(v[m],a['M'+str(m)+'_PV'])
 close(v[1]-max(v[0],v[2],v[3]),a['M1_vs_best_other_incl_M0'])
for key in ['positive','tail']:
 r=[a for a in read('Transfer') if a['fixture']==key]
 assert len(r)==8
 vals=[0.0]*4
 for a in r:
  net=float(a['Pilot9'])-float(a['Pilot10']);close(net,a['Pilot11'])
  close(net,1e4*float(a['B6_M1_109_m']));close(a['Pilot10'],1e4*float(a['B6_91_m']))
  for j,k in enumerate(['B6_M0_50_m','B6_M1_109_m','B6_M2_168_m','B6_M3_227_m']):
   vals[j]+=float(a[k])*1e4*df(date.fromisoformat(a['date']))
 row=next(a for a in read('Pilot_tests')if a['fixture']==key)
 close(vals[1]-vals[0],row['Pilot_B19_CNY']);close(vals[1]-max(vals[0],vals[2],vals[3]),row['Pilot_B20_CNY'])
assert not read('08_event_schema') and len(read('Annual_evidence'))==160 and len(read('Population'))==45
print('Timing, annual cap, cash schedules, route values, control transfers and empty intake verified.')
