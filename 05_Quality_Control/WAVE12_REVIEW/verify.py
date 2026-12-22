"""Read-only Wave 12 checks. Use the reviewed main checkout with the PR and original analysis commit available.
Needs Python 3, PyMuPDF and LibreOffice. See CHECKS.txt. No changes to the checkout or PR.
"""
import csv, io, os, re, math, collections, hashlib, subprocess, zipfile, json, shutil, tempfile
from pathlib import Path
assert __debug__, "Run without -O"
g=Path(__file__).resolve().parent
os.chdir(g.parents[1])
r=Path('02_Research')
q=Path('05_Quality_Control')
e,u,a,b=[r/k/'v001' for k in ('C2','C3','A7','B7')]
ex=u/'EXHIBITS'
w=q/'WAVE11_REVIEW'
v=q/'Partner_Release_v006'
j=Path('04_Financial_Models/Controls_v006')
pr='fe6c582c88d95167bce31fe897d3e47f3954f2c1'
base='46fd87a9111b884e4ff215f4cbcd99ab5a3dd69f'
old='beb2ff9db43dfd2c0f3bc25ae607a232838c8558'
def read(p):
    return list(csv.DictReader(io.StringIO(Path(p).read_text(encoding="utf-8-sig"))))
def idx(p,k):
    return {entry[k]:entry for entry in read(p)}
def sha(raw):
    return hashlib.sha256(raw).hexdigest()
def git(*args):
    return subprocess.check_output(['git',*args])
def save(filename,entries):
    expected=read(g/filename)
    assert [{k:str(v) for k,v in row.items()} for row in entries]==expected,filename

assert git('rev-parse','HEAD').decode().strip()==base, "Use a clean checkout of the reviewed base"
for path in [q/'Partner_Release_v003/verify.py',j/'controls.py',q/'INPUTS_C4_v001.csv']:
    assert path.read_bytes()==git('show',base+':'+str(path))
temp=tempfile.TemporaryDirectory()
s=Path(temp.name)
f=s/'repo'/r/'C4/v001'
x=f/'EXHIBITS'
book=f/'MODELS/C4_measurement.xlsx'
for path in git('ls-tree','-r','--name-only',pr,str(r/'C4/v001')).decode().splitlines():
    p=s/'repo'/path
    assert p.resolve().is_relative_to(f)
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_bytes(git('show',pr+':'+path))
root=r/'C4/v001'; first='9d1b35d0c582b93b526d0617f75075775a24dda0'
names=git('diff','--name-status',base,pr).decode().splitlines(); assert len(names)==48 and all(i.startswith('A\t'+str(root)+'/') for i in names)
paths={str(Path(i.split('\t')[1]).relative_to(root)) for i in names}
assert git('diff','--name-only',first,pr).decode().strip()==str(root/'repository/SUBMISSION.md')
arch='ZJI_C4_v001.zip'; mf=idx(f/'MANIFEST.csv','relative_path')
assert len(mf)==45 and paths-set(mf)=={'MANIFEST.csv',arch,'repository/SUBMISSION.md'}
inv=[]
with zipfile.ZipFile(f/arch) as arc:
 assert arc.testzip()==None and len(arc.namelist())==46
 pref='ZJI_C4_v001/'
 assert {pref+p for p in set(mf)|{'MANIFEST.csv'}}==set(arc.namelist())
 for p in sorted(paths):
  data=(f/p).read_bytes(); assert data==git('show',pr+':'+str(root/p))
  if p in mf:assert sha(data)==mf[p]['sha256'] and len(data)==int(mf[p]['bytes'])
  if pref+p in arc.namelist(): assert arc.read(pref+p)==data
  if p.endswith(('.xlsx','.pptx')):
   with zipfile.ZipFile(f/p) as o:
    assert o.testzip()==None and all(b'TargetMode="External"' not in o.read(n) for n in o.namelist() if n.endswith('.rels'))
  if p.endswith('csv'):
   rr=list(csv.reader(io.StringIO(data.decode('utf-8-sig'))));assert all(len(z)==len(rr[0]) for z in rr),p
  if p.endswith('.json'):json.loads(data)
  inv.append(dict(path=str(root/p),bytes=len(data),sha256=sha(data),head=pr,verified='MATCH',manifest='MATCH' if p in mf else 'outside',archive='MATCH' if pref+p in arc.namelist() else 'outside'))
print('zip',sha((f/arch).read_bytes()),'members',len(inv))
for folder,review in [(e,q/'WAVE10_REVIEW'),(u,w)]:
 rs=read(review/'FILE_INVENTORY.csv')
 for row in rs:
  p=folder/row['relative_path'] if folder==e else Path(row['path']); assert sha(p.read_bytes())==row['sha256']==sha(git('show',base+':'+str(p))),p
 print(folder,len(rs))
save('FILE_INVENTORY.csv',inv)
released=idx(q/'INPUTS_C4_v001.csv','path');assert len(released)==271
for p,ref in released.items():assert sha(Path(p).read_bytes())==ref['sha256'],p
delta=[]
for row in read(f/'INPUTS.csv'):
 p=row['project_relative_path'];now=sha(Path(p).read_bytes());before=sha(git('show',old+':'+p));assert before==row['sha256'],p
 delta.append(dict(path=p,original=before,v006=now,change='UNCHANGED' if now==before else 'CHANGED',in_release_manifest='YES' if p in released else 'NO'))
print('changed',[row['path'] for row in delta if row['change']=='CHANGED'],collections.Counter(row['in_release_manifest'] for row in delta))
save('INPUT_DELTA.csv',delta)

engine=s/'build/engine'
engine.mkdir(parents=True)
os.environ['HOME']=str(s)
os.environ['XDG_CACHE_HOME']=str(s/'cache')
(s/'cache').mkdir()
for path,fmt in [(book,'xlsx'),(f/'C4_decision.pptx','pdf')]:
    subprocess.run(['soffice','-env:UserInstallation='+(s/'profile').as_uri(),'--headless','--convert-to',fmt,'--outdir',str(engine),str(path)],check=True,timeout=90)
from datetime import date
import runpy,fitz
loadsheet=runpy.run_path(str(q/'Partner_Release_v003/verify.py'))['sheets']
before,after=[loadsheet(p) for p in (book,s/'build/engine/C4_measurement.xlsx')]
def same(v,w):
 if v in (None,'') and w in (None,''):return True
 if type(v) in (float,int) and type(w) in (float,int):return math.isclose(v,w,rel_tol=1e-10,abs_tol=1e-11)
 return v==w
caches=[(i,k,r0[0],after[i][k][0]) for i,tab in before.items() for k,r0 in tab.items() if r0[2]]
assert len(caches)==202 and all(same(vv,ww) for i,k,vv,ww in caches)
print(len(caches),'recalculated',sum(vv==None and ww=='' for i,k,vv,ww in caches),'blank')
print('review',[(key,before['Review'][key][0]) for key in ['B8','B9','B10']])
pdf,rerender=[fitz.open(d1) for d1 in [f/'C4_decision.pdf',s/'build/engine/C4_decision.pdf']]
assert len(pdf)==len(rerender)==5 and all(p.get_text()==q1.get_text() for p,q1 in zip(pdf,rerender))
print('deck identical text',sum(p.get_pixmap().samples==q2.get_pixmap().samples for p,q2 in zip(pdf,rerender)))
dd=lambda rr,yy:(1+rr)**(-((date(yy,12,31)-date(2026,12,19)).days/365)) if yy!=2026 else 1
thres=read(x/'E14.10_thresholds.csv');assert len(thres)==40
for row in thres:
 rr=float(row['rate']);yr=int(row['start']);end=int(row['finish']);isA=row['driver'].startswith('A')
 m1=sum(dd(rr,yy) for yy in range(yr,end+1));crit=(100*(1+dd(rr,2027)) if isA else 1e6)/m1
 assert same(crit,float(row['threshold_at_equality'])) and int(row['strict_whole_units'])==int(crit)+1
 if isA:
  hit=next(k for k in read(r/'A6/v001/EXHIBITS/E6.3_duration.csv') if float(k['rate'])==rr and int(k['years'])==end-2026)
  assert int(hit['gross_set_min'])==int(crit)+1
 else:
  hit=next(k for k in read(r/'B6/v001/EXHIBITS/E11.3_timing.csv') if float(k['rate'])==rr and int(k['first_FCFF'])==yr)
  assert same(1e6*float(hit['annual_net_FCFF_CNY_m']),crit)
 if rr==.10 and (end==2031):print('parity',yr,end,isA,crit)
flows=read(x/'E14.12_annual_sensitivities.csv'); assert len(set((k['rate'],k['date'],k['test']) for k in flows))==168
for row in flows:
 rr=float(row['rate']);yy=int(row['date'][:4]);disc=dd(rr,yy)
 unit={'A permanent loss avoided':int(yy==2027),'A one-year timing gain':int(yy==2027)-int(yy==2028),'A first-year exchange':int(yy==2027),'A renewable exchange':int(yy>=2027),'A differentiated 100 sets':(1 if yy>2026 else -1)}
 for start in [2028,2029]:unit['B first cash '+str(start)]=-1e6 if yy==2026 else float(yy>=start)*1e6/sum(dd(rr,n) for n in range(start,2032))
 assert same(float(row['pv']),unit[row['test']]*disc) and same(disc,float(row['df'])) and same(float(row['incremental_FCFF']),unit[row['test']])
pool=read(x/'E14.10_pool_limit.csv')[0]
assert pool['strict_pairs_annual']=='104' and same(float(pool['NPV_full_capture_100_CNY']),100*6702.69*.5*sum(dd(.10,n) for n in range(2028,2032))-1e6)
pop=idx(x/'E14.12_B_population.csv','opportunity_id');basepop=idx(q/'Partner_Release_v003/GB2_POPULATION.csv','opportunity_id')
assert len(pop)==45 and pop.keys()==basepop.keys() and all(row.items()<=pop[k].items() for k,row in basepop.items())
assert collections.Counter(i['approved_GB2'] for i in pop.values())=={'CONDITIONAL':38,'EXCLUDE':7} and all(i['G09_release']=='NO' for i in pop.values())
assert len(set(jj for i in pop.values() for jj in i['project_ids'].split('|')))==46
def lookup(p):return {(i['opportunity_id'],i['gate_id']):i for i in read(p)}
gate=lookup(x/'E14.12_B_evidence.csv');b6=lookup(r/'B6/v001/EXHIBITS/E11.1_gates.csv')
assert gate.keys()==b6.keys() and len(gate)==64 and all(b6[k].items()>=dict(list(yy.items())[:-3]).items() for k,yy in gate.items())
assert sum(z['rating']=='U' and k[1] in ('G06','G07','G08') for k,z in gate.items())==24
areas=idx(x/'E14.10_A_baseline.csv','requirement_id');st=read(r/'A6/v001/EXHIBITS/E6.1_structures.csv')
assert len(areas)==8 and len(st)==12 and all(y['A6_import']=='NO' and y['structure_id'] in areas[y['requirement_id']]['mapped_structures'].split('|') for y in st)
print('structures',collections.Counter(y['requirement_id'] for y in st))
activities=idx(e/'EXHIBITS/E14.4_data.csv','activity_id');cross=idx(ex/'E14.8_crosswalk.csv','activity_id')
assert len(activities)==21 and cross.keys()==activities.keys()
assert not ([(i,k) for i,entry in activities.items() for k in set(entry).intersection(cross[i])-{'claim_ids','assumption_ids','source_ids','status'} if entry[k]!=cross[i][k]])
assert set(cross)-set(k for l in read(v/'E14.8_gates_v002.csv') for k in l['activity_ids'].split('|'))=={'C2-ACT-21'}
cl=idx(f/'CLAIMS.csv','claim_id');so=idx(f/'SOURCES.csv','source_id');asm=idx(f/'ASSUMPTIONS.csv','assumption_id')
for p in [*x.glob('*.csv'),*f.glob('*.csv')]:
 if p.name in ['MANIFEST.csv','INPUTS.csv']:continue
 for row in read(p):
  for key,val0 in row.items():
   for code in re.findall(r'C4-(?:CLM-\d+|SRC-\d+|ASM-\d+)',val0):assert code in (cl|so|asm),(p,code)
for path in f.rglob('*.md'):
    for pathref in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        if pathref.startswith('https://'):continue
        remote=(path.parent/pathref).resolve()
        target=remote if remote.is_relative_to(f) else Path(remote.relative_to(s/'repo'))
        assert target.is_file(),pathref
kpis=idx(x/'E14.10_dictionary.csv','metric_id')
for path in x.glob('*.csv'):
    for row in read(path):
        for key in ['c4_metrics','metric_ids','metrics','metric_id','leading_metrics','lagging_metrics']:
            for name in row.get(key,'').split():
                assert name in kpis or 'C4-'+name in kpis,(path,name)
assert len(kpis)==41 and len(cl)==18 and len(so)==21 and len(asm)==8
assert all(row['publication_date']<='2026-12-19' for row in so.values() if row['url'])
assert json.loads((f/'REVIEW/presentation_checks.json').read_text())['finalSha256']==sha((f/'C4_decision.pptx').read_bytes())
print('joins pass')
from datetime import date
import runpy
stabs=runpy.run_path(str(q/'Partner_Release_v003/verify.py'))['sheets'](book)
for sheetname,filename,keys in [('Metrics','E14.10_dictionary','metric_id metric stage dimension timing formula unit_period baseline_reference measurement_record proposed_accountable_owner frequency aggregation threshold_method controllability upstream_rule observed_status claim_ids source_ids assumption_ids'),('Screens','E14.12_B_population','opportunity_id project_ids scope approved_GB2 B4b_G01_G08 G09_release project_count')]:
 for nn,rr in enumerate(read(x/(filename+'.csv')),5):
  for col,key in zip('ABCDEFGHIJKLMNOPQRS',keys.split()):
   val=stabs[sheetname][col+str(nn)][0]; assert (str(val)==rr[key].replace('•','·') or key=='project_count' and int(rr[key])==val),(sheetname,nn,key,val)
print('Metrics and screens match')
print('Days',1/((1.1)**(-367/365)-1.1**(-377/365)))
ctrl=runpy.run_path(str(j/'controls.py'));slot=ctrl['slot_test']; cash=ctrl['cash_check']
i1=dict(sequence='JOINT',scenario='REF',path='INIT',revision='R1',invoice='I1',event='E1',payer='P',date='2027-01-01',owner='A',currency='CNY',weights=[.4,.6],already_in_path=False,displacement='D1',cash_cny=8,lost_cny=2)
i2=dict(i1,invoice='I2',event='E2',displacement='D2')
tests=[]
def record(case,expect,result,note='Synthetic diagnostic only'):
 assert str(expect)==str(result),(case,result)
 tests.append(dict(test=case,observed=str(result),interpretation=note))
g3=dict.fromkeys(('G2','laser_rights','recipient_IP_expiry','protocol','quality','budget','legal'),True)
s4=dict.fromkeys(('S3','new_bench_authority','customer','protocol','funding','capped_loss','sample','G09'),True)
for gate,rec,ks in [('G3',g3,['G2','laser_rights','quality']),('S4',s4,['S3','new_bench_authority','G09'])]:
 for k in ks:record(gate+' missing '+k,'HOLD',ctrl['evidence_screen'](gate,dict(rec,**{k:False,'A07':True})))
 record(gate+' all selected conditions','EVIDENCE_ONLY',ctrl['evidence_screen'](gate,rec))
record('S4 learning without G09','SEPARATE_LEARNING_REVIEW',ctrl['evidence_screen']('S4',dict(s4,G09=False,learning_approval=True)))
for ends in [(108,111),(108,90),(90,111),(90,90),(90,None)]:
 results=[ctrl['clock'](9,end,0 if end==None else end-9,[(96,0)])[2] for end in ends]
 record('A/B finish hours '+str(ends)+' vs 96','|'.join('HOLD_UNKNOWN' if x1 is None else 'STOP_LATE' if x1>96 else 'TIME_ONLY' for x1 in ends),'|'.join(results),'Separate clocks. Unknown holds. No averaging.')
for token,expected in [('CTRL','CONFLICT'),('CTRL ','SLOTS_ONLY')]:
 record('Staff key '+repr(token)+' vs CTRL',expected,slot('JOINT',[('A','CTRL',0,4),('B',token,2,3)]),'Require canonical IDs before checking calendars.' if token!='CTRL' else 'Same person in two overlapping slots.')
for label,rec,expected in [('clean',i2,20),('duplicate invoice',dict(i2,invoice='I1'),None),('duplicate event',dict(i2,event='E1'),None),('duplicate displaced cash',dict(i2,displacement='D1'),None),('weights 90 percent',dict(i2,weights=[.3,.6]),None),('different revision',dict(i2,revision='R2'),20)]:
 record('JOINT '+label,expected,cash('JOINT',[i1,rec],True),'Requires an external version manifest. A mixed revision subtotal cannot certify common scope.' if label=='different revision' else 'Two hypothetical entries of CNY 8 each plus CNY 2 displacement each. None means withheld.')
for gate,extra,baseh in [('G1',1,40),('S0',2,24)]:
 hrs=sum(int(zz['itemized_h']) for zz in read(ex/'E14.9_resources.csv') if zz['gate']==gate and zz['itemized_h'].isdigit())
 assert hrs==baseh
 record(gate+' with 1 extra hour on each unresolved duty',str(baseh+extra),str(hrs+extra),'Exceeds separate design ceiling of '+str(baseh)+' hours. No authorized staff time.')
save('INTEGRATION_TESTS.csv',tests)
print('Integration tests',len(tests))

pdf.close()
rerender.close()
temp.cleanup()
print("PASS • historical inventory, numerical checks, slides, workbook and integration diagnostics")
