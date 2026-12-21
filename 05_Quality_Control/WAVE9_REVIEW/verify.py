"""Read-only PMO verification against pinned Git objects. Run from the repository root."""
from pathlib import Path
from datetime import date
import csv, io, json, zipfile, subprocess, hashlib, collections, math, sys, os, re
from xml.etree import ElementTree as ET
from functools import lru_cache

assert __debug__
QC=Path(__file__).resolve().parent
BASE='c5c7bd63fd9f8c83ab8f1944f5026576bb0f748c'
OLD='7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d'
HEAD={'C1':'d48a1679a1f8a383640d7180949c378f506d47de','C5':'95cec51b56767d44d0c252c644a926acfdd27fc7'}
def git(*args):
 return subprocess.check_output(['git',*args])
@lru_cache(maxsize=600)
def blob(rev,path):
 return git('show',rev+':'+path)
def sha(raw):
 return hashlib.sha256(raw).hexdigest()
def rows(raw):
 out=list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig')),strict=True))
 assert all(None not in x and None not in x.values() for x in out)
 return out
def local(name):
 return rows((QC/name).read_bytes())
def pkg(k,path):
 return blob(HEAD[k],'02_Research/'+k+'/v001/'+path)
def tab(k,path):
 return rows(pkg(k,path+'.csv'))
def eq(x,y):
 assert math.isclose(x,y,abs_tol=1e-8,rel_tol=1e-10),(x,y)
def release(p):
 return rows(blob(BASE,p))
def check_intake():
 inventory=local('FILE_INVENTORY.csv')
 checks=local('INPUT_RECONCILIATION.csv')
 for k,rev in HEAD.items():
  assert git('merge-base',BASE,rev).decode().strip()==BASE
  prefix='02_Research/'+k+'/v001/'
  delta=git('diff','--name-status',BASE,rev).decode().splitlines()
  assert all(x.startswith('A\t'+prefix) for x in delta)
  names={line.split('\t')[1][len(prefix):] for line in delta}
  manifest=tab(k,'MANIFEST')
  for x in manifest:
   raw=pkg(k,next(iter(x.values())))
   assert sha(raw)==x['sha256'] and len(raw)==int(x['bytes'])
  archive=next(n for n in names if n.endswith('.zip'))
  with zipfile.ZipFile(io.BytesIO(pkg(k,archive))) as z:
   assert z.testzip() is None
   files={n.removeprefix('v001/') for n in z.namelist()}
   assert len(z.namelist())==len(files)==len(manifest)+1
   assert files=={next(iter(x.values())) for x in manifest}|{'MANIFEST.csv'}
   for n in z.namelist():assert pkg(k,n.removeprefix('v001/'))==z.read(n)
  idx={x['relative_path']:x for x in inventory if x['assignment']==k}
  assert set(idx)==names
  for n in names:
   raw=pkg(k,n)
   assert sha(raw)==idx[n]['sha256'] and len(raw)==int(idx[n]['bytes'])
   assert idx[n]['archive_member']==('YES' if n in files else 'NO')
   if n.endswith('.csv'):rows(raw)
  inputs={x.get('path',x.get('project_relative_path')):x['sha256'] for x in tab(k,'INPUTS')}
  current={x['path']:x['sha256']for x in release('05_Quality_Control/INPUTS_'+k+'_v001.csv')}
  assert all(sha(blob(OLD,n))==h for n,h in inputs.items())
  assert all(sha(blob(BASE,n))==h for n,h in current.items())
  changed={n for n,h in inputs.items() if sha(blob(BASE,n))!=h}
  assert changed=={'05_Quality_Control/'+v for v in ['TASK_TRACKER.csv','PMO_STATUS.md','WAVE8_REVIEW/REVIEW.md']+(['GATE_LOG.csv'] if k=='C1' else [])}
  reviewed={x['path']:x for x in checks if x['assignment']==k}
  assert set(reviewed)==set(current)|set(inputs)
  for n,x in reviewed.items():
   assert x['research_sha256']==inputs.get(n,'') and x['release_sha256']==sha(blob(BASE,n))
  print(k,len(names),'files',len(files),'ZIP entries',len(manifest),'manifest items',len(inputs),'recorded inputs',len(changed),'changed',len(current),'released',len(inputs.keys()&current.keys()),'common paths')
  src={x['source_id']:x for x in tab(k,'SOURCES')};claims={x['claim_id']:x for x in tab(k,'CLAIMS')};ass={x['assumption_id']for x in tab(k,'ASSUMPTIONS')}
  assert len(src)==(60 if k=='C1' else 54)
  assert len(claims)==(33 if k=='C1' else 44)
  assert len(ass)==(15 if k=='C1' else 11)
  assert {x['assumption_id']for x in local('ASSUMPTION_SCOPE.csv') if x['assignment']==k}==ass
  exhibits=[n for n in names if n.startswith('EXHIBITS/') and n.endswith('.csv')]
  assert (len(exhibits),sum(len(rows(pkg(k,n))) for n in exhibits))==((14,306) if k=='C1' else (8,63))
  assert {x['claim_id']for x in local('CLAIM_SCOPE.csv') if x['assignment']==k}==set(claims)
  assert {x['correction_id']for x in local('CORRECTION_SCOPE.csv') if x['assignment']==k}=={x['correction_id']for x in tab(k,'CORRECTIONS')}
  assert {x['source_id']:x['url']for x in local('SOURCE_CHECKS.csv') if x['assignment']==k}=={i:x['url']for i,x in src.items()}
  for owner in ('A7','B7'):
   ass.update(x['assumption_id'] for x in release('02_Research/'+owner+'/v001/ASSUMPTIONS.csv'))
  for n in names:
   if not n.endswith('.csv'):continue
   for x in rows(pkg(k,n)):
    for field,universe in [('claim_ids',claims),('counterevidence_ids',claims),('assumption_ids',ass),('source_ids',src)]:
     if x.get(field):assert set(x[field].split('|'))<=set(universe),(k,n,field,x[field])
  print(k,len(src),'source records',len(claims),'claims. ID links checked.')
 assert len(inventory)==78 and len(checks)==242
 for name,size in [('CLAIM_SCOPE.csv',77),('ASSUMPTION_SCOPE.csv',26)]:
  items=local(name)
  assert len(items)==size and all(i['formal_release']=='NO' for i in items)
 assert len(local('CORRECTION_SCOPE.csv'))==16
 assert all(i['upstream_change']=='NONE' for i in local('CORRECTION_SCOPE.csv'))
 sources=local('SOURCE_CHECKS.csv')
 public=[i for i in sources if i['url']]
 assert (len(sources),len(public),len({i['url'] for i in public}))==(114,69,61)
 assert collections.Counter(i['method'] for i in public)=={'MATCH':60,'CHANGED BYTES':7,'TEXT METHOD DIFFERS':2}
 assert {i['finding_id'] for i in local('FINDINGS.csv')}=={'W9-%02d'%j for j in range(1,6)}
 assert len(local('PARTNER_DECISIONS.csv'))==4 and all(i['decision_status']=='PENDING' for i in local('PARTNER_DECISIONS.csv'))
 print('Review crosswalks passed. 78 originals, 242 input rows, 77 claims, 26 assumptions, 16 proposals, 114 source records, 5 findings, 4 pending decisions.')
def model():
 data=tab('C1','EXHIBITS/E14.1_hours')
 for col,key,total in [('track','A',40),('track','B',24),('family_comparison','Legal',7),('family_comparison','Finance',11),('family_comparison','Accounts',12),('upstream_id','R09',3)]:
  assert sum(int(x['proposed_person_hours']) for x in data if x[col]==key and x['proposed_person_hours'].isdigit())==total
 assert sum(x['proposed_person_hours']=='Unknown' for x in data)==3
 assert all(x['available_hours']=='Unknown' for x in data)
 states=tab('C1','EXHIBITS/E14.3_states')
 assert len({(x['scenario'],x['path'],x['date']) for x in states})==63 and all(x['joint_CNYm']=='Unknown' for x in states)
 with zipfile.ZipFile(io.BytesIO(pkg('C1','MODELS/C1_Thresholds.xlsx'))) as z:
  assert not any('/externalLinks/' in f or f.endswith('vbaProject.bin') for f in z.namelist())
  cells=[]
  for i in [1,2]:
   nodes=ET.fromstring(z.read('xl/worksheets/sheet%d.xml'%i)).findall('.//{*}c')
   assert all(c.get('t')!='e' for c in nodes)
   cells.append({c.get('r'):(c.findtext('{*}v'),c.findtext('{*}f')) for c in nodes})
  unit,path=cells
  assert [sum(bool(v[1]) for v in s.values())for s in cells]==[65,69]
  assert path['G41'][0]=='Unknown' and path['H41'][0]=='Hold'
  assert 'LEN(TRIM(C4))=0' in path['H41'][1] and 'G41>MAX(0,B6)' in path['H41'][1]
  assert 'MIN(E41:F41)' in path['G41'][1] and path['H8'][1]=='1'
  for i in (17,27,37):
   for j in 'BCDEFGH':
    assert 'MIN(' in path[j+str(i)][1]
    for k in range(i-7,i-1):assert path.get(j+str(k),(None,))[0] in ('',None)
   assert 'ISNUMBER(H'+str(i)+')' in path['C'+str(39+(i-17)//10)][1]
 anchor=date(2026,12,19)
 def df(day,rate):return math.exp(-math.log1p(rate)*(day-anchor).days/365)
 net=collections.defaultdict(list)
 for x in tab('C1','EXHIBITS/E14.3_annual'):
  rt=float(x['rate_decimal']);d=date.fromisoformat(x['date'])
  pv=df(d,rt)*float(x['delta_FCFF_CNYm']);eq(pv,float(x['PV_CNYm']))
  net[x['isolated_test'],rt].append(pv)
 assert len(net)==20
 for v in net.values():eq(math.fsum(v),0)
 for x in tab('C1','EXHIBITS/E14.3_ratios'):
  rate=float(x['rate_decimal']);m=float(x['PV_over_K'])
  days=365*math.log1p(1/m)/math.log1p(rate)
  eq(days,float(x['days_to_parity']));eq(100/m,float(x['probability_parity_percentage_points']))
  assert math.floor(days+1e-10)+1==int(x['first_integer_day_above_parity'])
 for n,x in enumerate(tab('C1','EXHIBITS/E14.3_thresholds'),15):
  rate=float(x['rate_decimal'])
  f=[df(date(y,12,31),rate)for y in range(2027,2032)]
  exp=[1/f[0],1/(f[0]-f[1]),1/(df(date(2027,12,21),rate)-f[0]),1/sum(f),1/sum(f[1:])]
  for k,y in zip(list(x)[2:7],exp):eq(float(x[k]),y)
  for i in ([14,n] if rate==.1 else [n]):
   for k,v in zip('BCDEFGH',[rate]+exp[:4]+[365*math.log1p(.01)/math.log1p(rate),1]):eq(float(unit[k+str(i)][0]),v)
 for k in ['H23','H24','H25']:eq(float(unit[k][0]),0)
 # Read-only independent evaluation of the H41 condition. No input cells are edited.
 def screen(ref,state,edge,threshold):
  if not ref.strip(' ') or state not in ['DN','REF','UP'] or threshold is None or threshold<0 or edge is None:return 'Hold'
  return 'PV only' if edge>max(0,threshold) else 'No'
 assert screen('', 'REF',1,0)=='Hold' and screen('test','REF',1,1)=='No'
 assert screen('Unknown','REF',1,0)==screen('Unknown','UP',1,0)=='PV only'
 print('C1: 134 formulas inspected, 20 dated tests, 16 ratios, 4 rate cases. H41 blank Hold. Identity limitation reproduced independently.')
def technology():
 html=pkg('C5','C5_review.html').decode()
 data=json.JSONDecoder().raw_decode(html.split('const data=')[1])[0]
 for key,file in {'map':'EXHIBITS/E13.1_data','opt':'EXHIBITS/E13.2_data','questions':'EXHIBITS/E13.3_data','gates':'EXHIBITS/E13.2_gates','claims':'CLAIMS','sources':'SOURCES','timeline':'EXHIBITS/E13.3_timeline','overlap':'EXHIBITS/E13.1_overlap','ass':'ASSUMPTIONS'}.items():assert data[key]==tab('C5',file)
 assert [x['current_record'] for x in data['gates']]==['BLOCKED']+['UNKNOWN']*6
 # Run only the reviewed pure function, pinned by SHA. No DOM, external access or file writes.
 fn=html[html.index('function result(y){'):html.index('function decision(){')].strip()
 assert sha(fn.encode())=='3e9816c596b4c20420dd7cd6ef0d42380e261f9b4148d5d398a51b8730b0e11e'
 js=fn+"""
 const xs=[];
 for (let i=0;i<6561;i++) {
   let a=i.toString(3).padStart(8,'0').split('').map(k=>'uyn'[k]);
   xs.push([a.join(''),result(a)[0]]);
 }
 console.log(JSON.stringify(xs));
 """
 cases=dict(json.loads(subprocess.check_output([os.environ.get('CODEX_PRIMARY_RUNTIME_NODE','node'),'-e',js])))
 assert len(cases)==6561
 assert set(k for k,v in cases.items() if 'D1 review' in v)=={'yyyyyyyy','yyyyyyyn'}
 assert cases['yyyyyyny']=='Use the current program' and cases['yyyuuunu']=='Use the current program'
 print('C5: 9 embedded tables, 6561 decisions.',dict(collections.Counter(cases.values())))
 print('C5: urgent alert missing for yyyyyyny. Unresolved economics under current ownership for yyyuuunu.')
def governance():
 prior='05_Quality_Control/Partner_Release_v003/'
 pop=release(prior+'GB2_POPULATION.csv')
 assert collections.Counter(x['approved_GB2'] for x in pop)=={'CONDITIONAL':38,'EXCLUDE':7}
 assert all(x['G09_release']=='NO' for x in pop)
 assert len({k for x in pop for k in x['project_ids'].split('|')})==46
 assert [x['B4b_G01_G08'] for x in pop if x['opportunity_id']=='B4a-OPP-019']==['CCCPCUUU']
 assert collections.Counter(x['A3_residual'] for x in release('02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv'))=={'Unknown':22}
 assert collections.Counter(x['A6_import'] for x in release('02_Research/A6/v001/EXHIBITS/E6.1_structures.csv'))=={'NO':12}
 g={x['gate_id']:x for x in release('05_Quality_Control/GATE_LOG.csv')}
 assert all(g[i]['status']=='ACCEPTED_CONDITIONAL' for i in ['GA2','GA3','GB2','GB3'])
 assert g['GC1']['status']=='NOT_STARTED'
 print('Historical base verified. No approvals granted by the review.')
if __name__=='__main__':
 model()
 technology()
 governance()
 check_intake()
