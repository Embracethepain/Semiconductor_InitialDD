"""Read and validate the PMO release. Python 3.10+ from the project root."""
from pathlib import Path
import math, csv, io, sys, hashlib, subprocess
from collections import Counter
import zipfile, re
from xml.etree import ElementTree as ET
def sheets(path):
 data={}
 with zipfile.ZipFile(path) as z:
  strings=[''.join(t.text or '' for t in s.iter() if t.tag.endswith('}t')) for s in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml'in z.namelist()else []
  for i,node in enumerate(ET.fromstring(z.read('xl/workbook.xml')).findall('.//{*}sheet'),1):
   cells={}
   for c in ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml')).findall('.//{*}c'):
    v=c.findtext('{*}v')
    f=c.find('{*}f')
    ty=c.get('t','n')
    if ty=='s' and v:v=strings[int(v)]
    if ty=='inlineStr':v=''.join(t.text or '' for t in c.findall('.//{*}t'))
    if ty=='n' and v:v=float(v)
    if f is not None or v!=None:cells[c.attrib['r']]=(v,ty,None if f is None else f.text or 'shared')
   data[node.attrib['name']]=cells
 return data

assert __debug__
p=Path(__file__).resolve().parent
q=p.parent
root=q.parent
assert Path.cwd().resolve()==root
a=root/'03_Registers'
m=root/'04_Financial_Models/Controls_v003'
r=root/'02_Research'
def read(path):
 with path.open(encoding='utf-8-sig',newline='') as stream:
  rows=list(csv.DictReader(stream,strict=True))
 assert rows and all(None not in x and None not in x.values() for x in rows),path
 return rows
def db(path,key):
 table=read(path)
 d={x[key]:x for x in table}
 assert len(d)==len(table) and '' not in d,path
 return d
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def near(x,y):
 return x==y or (isinstance(x,(float,int)) and isinstance(y,(float,int)) and math.isclose(x,y,rel_tol=1e-10,abs_tol=1e-8))
def compare(src,other):
 b=sheets(src);z=sheets(other);assert set(b)==set(z)
 for w in (b,z):
  assert not [(s,k)for s,tab in w.items()for k,v in tab.items()if v[1]=='e']
 errors=[(s,k)for s,tab in b.items() for k,v in tab.items() if v[2] and (k not in z[s] or not z[s][k][2] or not near(v[0],z[s][k][0]))]
 assert not errors,(src.name,errors[:10])
 return sum(bool(v[2]) for tab in b.values()for v in tab.values())
def test_models(modeldir,qa):
 w=sheets(modeldir/'B6_v003_B7_v002.xlsx')
 assert len(w)==14 and w['Pilot']['B25'][0]=='Unknown' and w['Mandate']['B23'][0]=='Hold'
 assert w['Sensitivity']['B31'][0]=='Exceeds pool'
 for i in 'BCDEFGHI':
  for k in (7,8,9,10):assert 'Transfer!' in w['Pilot'][i+str(k)][2]
  for k in (62,121,180,239):assert 'Mandate!' in w['Cash'][i+str(k)][2]
 for k in (6,7,8,9):assert 'Mandate!' in w['Comparison']['B'+str(k)][2]
 books=[('B6/v002/MODELS/B6_underwriting_v002.xlsx',w),('B7/v001/MODELS/B7_decision.xlsx',w),
 ('B1/v001/repository/B1_Baseline_v2.xlsx',sheets(modeldir/'B1_OSNR_v002.xlsx')),
 ('B2/v001/MODELS/B2_buyer_tests.xlsx',sheets(modeldir/'B2_buyer_tests_v002.xlsx'))]
 for path,out in books:
  data=sheets(r/path)
  for s,tab in data.items():
   nxt=out['B7 decision' if path.startswith('B7') and s=='Decision' else s]
   for k,v in tab.items():
    if v[2]:
     assert k in nxt and nxt[k][2] and near(v[0],nxt[k][0]),(path,s,k,v[0],nxt.get(k))
  print('Original formula values preserved',path.split('/')[0],sum(bool(v[2]) for c in data.values()for v in c.values()))
 b1=books[2][1]['E8.1 OSNR'];tab=db(modeldir/'B1_E8.1_OSNR_v002.csv','Receiver ID')
 matrix=read(next((r/'Gap_Review_v002').glob('06*/v001/EXHIBITS/OSNR.csv')))
 assert len({(z['Rx'],z['Tx']) for z in matrix})==49
 for z in matrix:
  x,y=z['Rx'],z['Tx']
  assert b1[chr(ord(y)+1)+str(ord(x)-60)][0]==float(z['required_dB'])==float(tab[x]['Tx '+y+' dB'])
 subprocess.run([sys.executable,'-B',str(modeldir/'B4b_v002.py')],check=True)
 bridge=db(qa/'bridge.csv','case')
 assert len(bridge)==40
 positives='valid approvedMap excludeM2 split bestM0'.split()
 stops='lateLoss lossCap grossCap unfunded S4 weekZero monthNegative tailNegative parity switchM2 switchM3 capacity29'.split()
 for key,row in bridge.items():
  expected='Review' if key in positives else 'Stop' if key in stops else 'Unknown'
  assert row['screen']==expected,(key,row)
  if expected!='Unknown':
   assert row['PVtie']=='Tied' and row['transfer']=='OK'
   for k in ('residualM0','residualAlt'):assert abs(float(row[k]))<0.005
 for key in 'mismatch wrongCase blank alteredMaster unapprovedMap changedLot excludeWithoutReason wrongScenario staleRate'.split():
  assert bridge[key]['identity']=='Hold' and all(bridge[key]['M'+str(i)]=='Unknown' for i in range(4))
 assert bridge['negativeCost']['M1']=='Check cost' and bridge['below29']['M1']=='Unknown'
 for key in 'manualALT doubleFee wrongUnits badDate wrongFactor missingExpense negativeCost missingFee badSplit noG09 noTail'.split():
  assert bridge[key]['transfer']=='Hold' and bridge[key]['netAlt']=='Unknown'
 for k,alt in [('valid','M2'),('excludeM2','M3'),('switchM2','M1'),('switchM3','M1'),('bestM0','M0')]:assert bridge[k]['alt']==alt
 # Independent ACT/365 using calendar dates, without referring to model PV factors.
 from datetime import date
 df=lambda year:1.1**(-((date(year,12,31)-date(2026,12,19)).days/365))
 for k in ['valid','approvedMap','split','lateLoss']:
  row=bridge[k];tail=15000*df(2033) if k=='lateLoss' else 0
  assert near(float(row['netM0']),20000*df(2028)-10000-tail)
  assert near(float(row['netAlt']),4000*df(2028)-tail)
  assert float(row['grossTrial'])==(6000 if k=='split' else 10000)
 assert float(bridge['parity']['netAlt'])==0
 buyers=db(qa/'buyers.csv','case');assert len(buyers)==17
 for k,row in buyers.items():
  if k not in ('buyerValid','noQuote','bothPaths','noRent','wave2'):
   assert all(row[field]=='Unknown' for field in ('ceiling','saving','firstYear','check')),k
  if k in ('currency','eligibility','noRecord'):
   assert all(row[field]=='Unknown' for field in ('campusK','campusRent','campusSaving','campusYear'))
 for key,vals in [('buyerValid',[1934.18272,468.36544,4,2]),('bothPaths',[1934.18272,936.73088,8,4]),('wave2',[20,4,4,2])]:
  assert all(near(float(buyers[key][col]),v) for col,v in zip(['ceiling','saving','incumbent','candidate'],vals))
 assert buyers['noQuote']['saving']=='Unknown' and buyers['noRent']['campusSaving']=='-70'
 assert buyers['buyerValid']['campusRent']=='12' and buyers['buyerValid']['campusSaving']=='5'
 assert buyers['demand']['candidate']=='Unknown'
 print('PASS 40 linked-model scenarios, 17 buyer scenarios and 49 OSNR cells')
def governance():
 t=db(q/'TASK_TRACKER.csv','assignment_id');g=db(q/'GATE_LOG.csv','gate_id');d=db(a/'DECISION_REGISTER.csv','decision_id')
 status='ACCEPTED_CONDITIONAL'
 assert Counter(x['status'] for x in t.values())=={status:17,'READY':2,'BLOCKED':6}
 assert {k for k,x in t.items() if x['status']=='READY'}=={'C1','C5'}
 order=db(p/'APPROVALS.csv','decision_id')
 assert len(order)==17 and set(order)<=set(d)
 for k,y in order.items():
  assert d[k]['preferred_or_conditional_action']==y['approved_scope'] and d[k]['approved_by']=='Franz'
  assert d[k]['decision_status']==status and d[k]['approval_date']==y['recorded']=='2026-12-21'
 for name,action in [('GA2','DEFER'),('GA3','DEFER'),('GB2','NARROW'),('GB3','NARROW')]:
  z=g[name];assert z['status']==status and z['approved_by']=='Franz' and z['decision'].startswith(name+'-D01 '+action)
  assert d[name+'-D01']['gate_id']==name
  for x in z['required_review_ids'].split('|'):assert t[x]['status']==status and t[x]['accepted_version']=='v001'
  assert int(order[z['trigger_assignment']+'-PMO-01']['sequence'])<int(order[name+'-D01']['sequence'])
 assert 'SKIPPED' in g['GA1']['decision']
 assert {k for k,x in g.items() if x['status']=='NOT_STARTED'}=={'GC1','GC2','GD1','GD2'}
 for x in read(p/'DECISION_EVIDENCE.csv'):
  row=db(root/x['original'],'claim_id')[x['claim_id']]
  assert row['claim']==x['claim'] and row['source_ids']==x['source_ids']
  for id in x['decisions'].split('|'):assert x['claim_id'] in d[id]['claim_ids'].split('|')
 pop=db(p/'GB2_POPULATION.csv','opportunity_id')
 prior=db(r/'B7/v001/EXHIBITS/E12.2_population.csv','opportunity_id')
 assert set(pop)==set(prior) and Counter(x['approved_GB2'] for x in pop.values())=={'CONDITIONAL':38,'EXCLUDE':7}
 assert all(x['G09_release']=='NO' and x['approved_GB2']==prior[k]['proposed_GB2'] for k,x in pop.items())
 gaps=read(a/'GAP_REVIEW_STATUS.csv');high=[x for x in gaps if x['priority']=='High']
 assert len(high)==36 and len({x['review'] for x in high})==8 and all(x['decision_evidence']=='UNRESOLVED' and x['grants_release']=='NO' for x in high)
 issues=db(a/'ISSUE_REGISTER.csv','issue_id');assert issues['PMO-031']['status']=='OPEN'
 for n in ('019','030','032'):assert issues['PMO-'+n]['status']=='CLOSED'
 for file in ('E7.1_decision_tests','E7.2_finance'):
  src=read(r/('A7/v001/EXHIBITS/'+file+'.csv'));new=read(m/('A7_'+file+'_v002.csv'))
  changes=[z for x,z in zip(src,new) if x!=z]
  assert len(src)==len(new) and len(changes)==1
  changed=changes[0];assert changed.get('test',changed.get('work')) in ('T08','F5')
  assert 'strictly positive' in str(changed) and '61 months' in str(changed)
 for file in ('C1','C5'):
  for x in read(q/('INPUTS_'+file+'_v001.csv')):
   assert 'Restricted/' not in x['path'] and digest(root/x['path'])==x['sha256'],x['path']
 for x in read(p/'INPUTS.csv'):assert digest(root/x['path'])==x['sha256'],x
 print('PASS four gate decisions, historical waiver, 17 scoped decisions, eight returns, no G09, A7 replacements and input manifests')
if __name__=='__main__':
 if len(sys.argv)>1:
  work=Path(sys.argv[1]).resolve();test_models(work/'models',work)
  for f in [*(work/'models').glob('*.xlsx'),*((work/'cases3'/(key+'.xlsx')) for key in ['valid','mismatch','doubleFee','buyerValid','demand'])]:
   print('Calc match',f.name,compare(f,work/'engine'/f.name))
 else:
  test_models(m,p)
  governance()
