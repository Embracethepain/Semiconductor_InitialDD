"""Check 15 public originals against specific strings using Hyperresearch local fetch-batch output.
No originals are included. Optional --fetch sends only public URLs to the built-in fetch service.
"""
import csv,subprocess,re,sys,json,os
from pathlib import Path
root=Path(__file__).resolve().parents[1]
src={x['key']:x for x in csv.DictReader(open(root/'MODELS/observations.csv')) if x['use']=='BASE'}
check={
'CN08':('8.14.1|2022 年6 月16 日|自始无效','Clause and June termination language. Verify purchase provision in context.'),
'CN11':('100mW|200G PAM4','Product table and development stage must be read separately.'),
'CN17':('2,160.00|5,760.00|7,200.00','Ramp table, units of ten thousand chips.'),
'CN18':('超过40%|在手订单数量','Order quantity threshold. Different from order value percentage.'),
'SP01':('100 mW|H2 2027|Q1 2028','Evaluation, hoped-for conversion and expanded production are separate stages.'),
'SP07':('inadequate yield|reasonable efforts','Seller exceptions present. Check actual override.'),
'SP09':('dedicated|O-band','Standalone process option.'),
'SP10':('second half of 2027|GlobalFoundries','Integrated service target.'),
'SP26':('100 million|fourth quarter of 2027','Site-level plan. Operating milestone distinct from later production target.'),
'SP27':('SemiNex|3.4M','Same program as later Sivers quarter reference.'),
'JP13':('1271/1291/1311/1331|+75','Peak grid and operating range.'),
'JP14':('transceiver manufacturers|delivered','Family-level delivery claim.'),
'NA02':('>100 mW|1311 nm|>70 mW','A8 center versus grid thresholds.'),
'NA03':('115GBd|HL13E1CP00-Ln','Single-ended coded device.'),
'NA22':('mid-2028|Greensboro','Issuer production target only.')}
p=root/'.private/hrfull';p.mkdir(parents=True,exist_ok=True)
os.chdir(p)
if '--fetch' in sys.argv:
 if not Path('.hyperresearch').exists():subprocess.run(['hyperresearch','init','.','--name','Public primary documents'],check=True)
 urls=''.join(src[k]['url']+'\n' for k in check)
 assert all(u.startswith('https://') for u in urls.splitlines())
 r=subprocess.run(['hyperresearch','fetch-batch','--stdin','--tag','original','--json'],input=urls,text=True,capture_output=True,check=True)
 Path('retrieval.json').write_text(r.stdout)
rr=json.load(open('retrieval.json'))['data']
a={r['url']:r for r in rr['notes_created']}
rows=[]
for k,(markers,review) in check.items():
 n=a[src[k]['url']]
 s=Path('research/notes/'+n['note_id']+'.md').read_text()
 normal=lambda x:re.sub(r'\s+','',x).lower()
 assert all(normal(m) in normal(s) for m in markers.split('|')),(k,markers)
 rows.append(dict(source_ids='A5a-SRC-'+k,method='Hyperresearch fetch-batch and case/spacing normalized text test',markers=markers,match='All present',context_checked=review,scope='Cross-check only. Use original sections in SOURCES.csv.'))
with open(root/'RETRIEVAL_CHECK.csv','w',encoding='utf-8',newline='') as h:
 w=csv.DictWriter(h,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print('PASS | 15 Hyperresearch re-fetches, all marker groups present. This tests strings, not truth or date.')
