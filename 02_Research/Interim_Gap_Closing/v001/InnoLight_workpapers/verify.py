"""Offline cross-checks for the supplied workpapers. Python 3.10+ standard library."""
from pathlib import Path
import csv, re, hashlib, collections
root=Path(__file__).resolve().parent
def read(name):
 with (root/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def index(rows,key):
 t={r[key]:r for r in rows}
 assert len(t)==len(rows)
 return t
def check_files():
 manifest=root/'sha256.txt'
 for r in manifest.read_text(encoding='utf-8').splitlines():
  digest,name=r.split('  ',1)
  assert digest==hashlib.sha256((root/name).read_bytes()).hexdigest(),name
 print('File hashes checked.')
def report():
 q=index(read('gap_register.csv'),'id')
 s=index(read('sources.csv'),'id')
 x=read('gap_to_sources.csv')
 e=read('first_eight.csv')
 expected='00-01 00-09 A3-01 A4-03 B4a-03 B4a-04 X-02 B2-08'.split()
 assert list(q)[:8]==expected==[r['id'] for r in e]
 assert all((root/f).is_file()for r in e for f in r['exhibits'].split(' | '))
 assert len(q)==112 and len(s)==312 and len(x)==513
 assert len(set(r['url'] for r in s.values() if 'github.com/Embracethepain' not in r['url']))==284
 for i,(k,r) in enumerate(q.items()):
  assert int(r['sequence'])==i+1 and int(r['review_page'])==i//4+2
  assert r['priority']==('High' if i<40 else 'Medium' if i<102 else 'Low')
  assert all(r[j]for j in ['question','finding','calculation_or_test','confidence','confidence_and_limit','status'])
  rows=[t for t in x if t['gap']==k]
  assert [t['key'] for t in rows]==r['source_keys'].split(' | ')
  for t in rows:
   assert int(t['report_page'])==7+i//2 and int(t['directory_page'])==63+list(s).index(t['key'])//8
   assert all(t[f]==s[t['key']][f] and t[f] for f in ('date','url','issuer','title','locator'))
 assert collections.Counter(r['status'] for r in q.values())=={'Closed':4,'Open':10,'Partially closed':98}
 print('112 findings, first eight, 312 reference keys and 513 matches checked.')
def claims():
 allrows=read('external_retrieval.csv')
 d=index([r for r in allrows if r['origin_file']=='review'],'source_id')
 assert len(d)==355 and len(set(t['url']for t in allrows))==461
 assert sum(t['screen']=='text candidate only'for t in d.values())==342
 counts=[];repeated=0
 for row in read('X-06_claim_check.csv'):
  ids=[k for k in row['prior_ids'].split('|')if k in d]
  def date(k):return d[k]['publication_as_registered']
  dated=[k for k in ids if d[k]['screen']=='text candidate only' and re.fullmatch(r'\d{4}-\d\d-\d\d',date(k)) and date(k)<='2026-12-19']
  members={}; dropped=[]
  for k in sorted(dated,key=date):
   origin=d[k]['provisional_family']
   if origin in members:dropped.append(k)
   else:members[origin]=k
  assert '|'.join(members.values())==row['retained_candidates_in_date_order']
  assert '|'.join(dropped)==row['repeated_family']
  repeated+=bool(dropped)
  counts.append(min(2,len(members)))
 assert collections.Counter(counts)=={0:67,1:334,2:195} and repeated==27
 print('596 availability screens checked. Source-family and text-screen judgments use the recorded classifications.')
def cases():
 for f,n in [('Engineering/technical_checks',320),('Engineering/architecture_trace',78),('Suppliers/01_Fab_review',41),('Suppliers/02_Exposure_tests',58),('Market_access/access',52),('Buyer_economics/buyer_regression',13),('Buyer_economics/buyer_benchmarks',131),('Procurement/tender_extract',186),('Procurement/buyer_audit',45),('A3-11_transfer_join',630),('A3-01_shortfall_bounds',36),('B2-08_bid_sensitivity',81),('B4a-04_terminal_positions',32),('hyperresearch_manifest',449)]:
  assert len(read(f+'.csv'))==n,f
 held=read('X-02_held_services.csv')
 assert len(held)==38 and len(set(k for row in held for k in row['search_ids'].split('|') if k))==135
 assert sum(r['switch_cost_CNY']=='Unknown' for r in read('A3-11_transfer_join.csv'))==72
 assert sum(r['strict_both']=='True' for r in read('X-05_sensitivity.csv'))==75
 assert all(r['check']=='PASS' for r in read('control_tests.csv')) and len(read('control_tests.csv'))==33
 assert len(read('A4-03_option_grid.csv'))>0
 assert round(25*(1000*(1.1**(-377/365)-.75*1.1**(-743/365))-40),2)==6212.81
 assert (6400-400)*.85==5100 and round(2*(5200/.85-6000),2)==235.29
 print('Supporting counts and selected sensitivities checked. These checks do not certify underlying transactions.')
if __name__=='__main__':
 check_files();report();claims();cases()
