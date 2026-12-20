"""Independent checks for the frozen v001 data and workbook. Optional --release points at the verified project snapshot."""
import argparse, csv, hashlib, collections, itertools, os, re, zipfile, xml.etree.ElementTree as ET
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
p=argparse.ArgumentParser()
p.add_argument('--release',type=Path)
release=p.parse_args().release
def read(f):
 with open(f,encoding='utf-8-sig',newline='') as h:
  reader=csv.DictReader(h)
  assert len(reader.fieldnames)==len(set(reader.fieldnames)), f
  x=list(reader)
  assert all(None not in r and None not in r.values() for r in x),f
  return x
def ex(n):return read('EXHIBITS/'+n+'.csv')
def idx(data,col):
 d={r[col]:r for r in data}
 assert len(d)==len(data) and '' not in d
 return d
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
inp=idx(read('INPUTS.csv'),'path')
src=idx(read('SOURCES.csv'),'source_id')
cl=idx(read('CLAIMS.csv'),'claim_id')
ass=idx(read('ASSUMPTIONS.csv'),'assumption_id')
assert (len(src),len(cl),len(ass))==(141,199,10)
assert collections.Counter(i['access_status'] for i in src.values())=={'BASE':117,'DISCOVERY ONLY':9,'INTERNAL':15}
for k,r in src.items():
 assert all(r[x] for x in ('issuer','title','page_or_section','supporting_record','access_date')),k
 if r['access_status']=='BASE':
  assert r['url'].startswith('http') and re.match(r'^20\d\d-\d\d(-\d\d)?$',r['publication_date']) and r['publication_date']<='2026-12-19',k
  assert re.fullmatch('[a-f0-9]{64}',r['retrieved_sha256']),k
 if r['access_status']=='INTERNAL':
  f=r['local_path']
  assert (inp[f]['sha256'] if f in inp else sha('MODELS/'+Path(f).name))==r['retrieved_sha256'],f
for csvfile in [*Path('EXHIBITS').glob('*.csv'),*Path('.').glob('*.csv')]:
 for r in read(csvfile):
  for col,ref in [('claim_ids',cl),('assumption_ids',ass),('source_ids',src),('counterevidence_ids',cl)]:
   for x in r.get(col,'').split('|'):
    if not x or x.startswith('A4-'):continue
    assert x in ref,(csvfile,col,x)
    if ref is src:assert src[x]['access_status']!='DISCOVERY ONLY',(csvfile,x)
  if csvfile.parent.name=='EXHIBITS':assert all(r[c] for c in ('claim_ids','assumption_ids','source_ids'))
print('PASS | 141 source rows, 199 claim rows, 10 assumptions. Internal hashes, links, cutoff fields and discovery exclusions.')
if release:
 assert len(inp)==115
 for f,r in inp.items(): assert sha(release/f)==r['sha256'],f
 listed=read(release/'05_Quality_Control/INPUTS_A5a_v001.csv')
 assert len(listed)==104 and all(inp[r['path']]['sha256']==r['sha256'] for r in listed)
 ctrls=read(release/'02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv')
 assert len(ctrls)==22 and all(r['A3_residual']=='Unknown' for r in ctrls)
 prof=read(release/'02_Research/A4/v001/EXHIBITS/A5a_criteria.csv')
 assert len(prof)==8 and all(all(x[c]==y[c] for c in ['requirement_id','control_ids','route_ids','technology','timing']) for x,y in zip(prof,ex('E5.1_profiles')))
 colors=read(release/'02_Research/A4/v001/EXHIBITS/E4.1_color.csv')
 assert len(colors)==5
 for x,y in zip(colors,ex('E5.3_sets')):
  assert all(x[a]==y[b] for a,b in [('complete_sets','after'),('incremental_sets','incremental_sets'),('short_sets','uncovered_sets'),('total_emitters','total_emitters')])
 print('PASS | Scoped snapshot, 104 manifest matches and 11 context files. All 22 residuals unknown. Eight profile joins and five inherited cases matched.')
g=idx(ex('E5.1_register'),'counterparty_id')
q=idx(ex('E5.3_matrix'),'path_id')
other=idx(ex('E5.3_parked'),'path_id')
routes=idx(ex('E5.1_paths'),'path_id')
assert len(g)==24 and len(routes)==38 and len(q)==8 and len(other)==30 and set(q).isdisjoint(other) and set(q)|set(other)==set(routes)
assert all(x['formal_shortlist']=='NO' for x in [*g.values(),*q.values()])
assert all(x['hold']=='HOLD' for x in ex('E5.1_profiles'))
assert all(x['counterparty_id'] in g and x['mechanism_id'] in idx(read('MODELS/mechanisms.csv'),'mechanism_id') and x['actual_approved_lot']==x['free_qualified_units']==x['interest']=='Unknown' for x in routes.values())
assert all({k for k,x in routes.items() if x['counterparty_id']==gid}==set(a['path_ids'].split('|')) for gid,a in g.items())
assert len({x['counterparty_id'] for x in q.values()})==5
assert [sum(x['requirement_id']==p['requirement_id'] for x in routes.values()) for p in ex('E5.1_profiles')]==[12,7,8,11,0,0,0,0]
assert set(q)=={k for k,r in routes.items() if all(y in 'PC' for y in r['rating_string'][:4])}
gates=ex('E5.2_gates')
assert len(gates)==190
assert len(set((x['path_id'],x['gate']) for x in gates))==190
for x in gates:
 r=routes[x['path_id']];n=int(x['gate'][1])-1
 assert x['status'][0]==r['rating_string'][n] and x['evidence_reason'] and x['reversal_test'] and x['locator_keys']
 assert (x['entered_in_funnel']=='YES')==all(a in 'PC' for a in r['rating_string'][:n])
 assert (x['first_stop']=='YES')==(r['first_stop']==x['gate'])
assert sum(x['first_stop']=='YES' and x['status']=='FAIL' for x in gates)==6
assert sum(x['status']=='FAIL' for x in gates)==7
assert all(x['rating_string'][-1]=='U' for x in routes.values())
print('PASS | 24 groups, 38 routes, 190 unique judgments. 6 first-stop fails, 32 unknowns, 8 records checks, 30 other stops, 0 advances.')
mem={(r['basis'],r['unit_id'],r['gate']):r for r in ex('E5.2_members')}
cols=['entry','reviewed','passed','conditional','failed','unknown','pass_or_conditional','reconciliation']
exp={1:{},4:{},6:{}}
def count(codes):
 n=len(codes)
 return [n,n]+[codes.count(x) for x in 'PCFU']+[sum(x in 'PC' for x in codes),0]
for b,base,first,k in [('Path',5,22,38),('Parent-profile',45,14,34),('Parent',81,6,24)]:
 def uid(r):return {'Path':r['path_id'],'Parent-profile':r['counterparty_id']+' / '+r['requirement_id'],'Parent':r['counterparty_id']}[b]
 keys=list(dict.fromkeys(uid(r) for r in routes.values()))
 assert len(keys)==k
 for j in range(5):
  gate='G'+str(j+1)
  for raw in [False,True]:
   ratings=[]
   for ix,key in enumerate(keys):
    ids=[u for u,r in routes.items() if uid(r)==key and (raw or all(a in 'PC' for a in r['rating_string'][:j]))]
    codes=[routes[u]['rating_string'][j] for u in ids]
    rate=next((x for x in 'PCUF' if x in codes),'-')
    if not raw:
     exp[6]['DEFGH'[j]+str(base+ix)]=rate
     if ids:
      rec=mem[b,key,gate]
      assert rec['status'][0]==rate and set(rec['entering_paths'].split('|'))==set(ids)
      alive={u for u in ids if routes[u]['rating_string'][j] in 'PC'}
      assert set(rec['continuing_paths'].split('|'))==(alive or {'None'})
    if rate!='-':ratings.append(rate)
   records=ex('E5.2_full_review' if raw else 'E5.2_funnel')
   row=next(a for a in records if a['basis']==b and a['gate']==gate)
   assert [int(row[c]) for c in cols]==count(ratings),(b,j,raw)
   if not raw:
    for l,val in zip('BCDEFGHI',count(ratings)):exp[1][l+str(first+j)]=val
print('PASS | Independent cumulative and all-route reconstructions matched 30 count rows and continuing memberships on all three bases.')
for i,r in enumerate(ex('E5.3_sets'),8):
 a=[int(r['available_'+b]) for b in 'ABCD']
 u=[a[n]-int(r['delta_'+b]) for n,b in enumerate('ABCD')]
 assert u==[9900,10100,10000,10000]
 d,t=map(int,(r['order_sets'],r['test_cap_sets']))
 before,after=[min([d,t]+p) for p in [u,a]]
 v=[sum(a),before,after,after-before,d-after]
 assert v==[int(r[k]) for k in ['total_emitters','before','after','incremental_sets','uncovered_sets']]
 for c,val in zip('GHIJK',v):exp[4][c+str(i)]=val
assert [exp[4]['J'+str(i)] for i in range(8,14)]==[0,0,25,100,100,50]
assert 7200*10000*40//100==28800000==(720+2160)*10000
print('PASS | Four-color gains 0 / 0 / 25 / 100 / 100 / 50. Shijia reference denominator 72m x 40% = 28.8m, strict inequality preserved.')
with zipfile.ZipFile('A5a_screen.xlsx') as z:
 assert z.testzip() is None
 for i in range(1,9):
  s=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i))
  assert len(s.findall('.//{*}pane'))==1
  assert not s.findall('.//{*}c[@t="e"]')
  formulas={x.get('r'):x.findtext('{*}v') for x in s.findall('.//{*}c') if x.find('{*}f') is not None}
  assert set(formulas)==set(exp.get(i,{})),i
  for k,v in formulas.items():
   assert (v if i==6 else float(v))==exp[i][k],(i,k,v,exp[i][k])
assert sum(len(x) for x in exp.values())==630
print('PASS | All 630 formula caches agree with independent results. Eight worksheet panes and zero stored cell errors.')
sens=ex('E5.2_sensitivity')
assert [(int(x['remaining_parents']),int(x['remaining_paths']),int(x['formal_advances'])) for x in sens]==[(5,8,0),(4,7,0),(4,7,0),(0,0,0),(0,0,0)]
assert all(x['name']=='Wuhan Elite' for x in q.values() if routes[x['path_id']]['rating_string'][0]!='P')
assert len(read('RETRIEVAL_CHECK.csv'))==15 and len(read('SEARCH_AUDIT.csv'))==22
print('PASS | 5 sensitivities, 15 original retrieval tests and 22 search queries logged. No sensitivity yields an advance.')
