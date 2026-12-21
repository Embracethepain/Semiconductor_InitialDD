"""Provenance and scope only. Inputs local to authorized checkout or B5 branch at recorded blob IDs."""
from pathlib import Path
import csv,hashlib,sys,json
P=Path(__file__).resolve().parents[1]
R=P.parents[2]
F=Path(sys.argv[1] if len(sys.argv)>1 else '/tmp/b6dd/b5')
B=R/'02_Research/B4b/v001'
W=R/'05_Quality_Control/WAVE5_REVIEW'
E=P/'EXHIBITS'
I=P/'MODELS/inputs'
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def save(p,rows,h=None):
 with p.open('w',encoding='utf-8',newline='') as f:
  c=csv.DictWriter(f,fieldnames=h or list(rows[0]),extrasaction='ignore');c.writeheader();c.writerows(rows)
def tags(cl,s,a):
 return dict(b6_claim_ids='|'.join('B6-CLM-%03d'%j for j in cl),b6_source_ids=s,b6_assumption_ids='|'.join('B6-ASM-%03d'%j for j in a))
paths={}
def index(path,use,blob=''):
 b=path.read_bytes()
 if blob:assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==blob
 n='02_Research/B5/v001/'+str(path.relative_to(F)) if blob else str(path.relative_to(R))
 paths[n]=dict(path=n,version='assignment/B5-v001' if blob else '7080f7c86941264a8ab175a406e486f46c153fe6',git_blob_if_remote=blob,sha256=hashlib.sha256(b).hexdigest(),review_scope=use,status='Read only • no B6 release')
for pattern in ['AGENTS.md','PROJECT_BRIEF.md','RESEARCH_PLAN.md','SLIDE_BLUEPRINT.md','01_Prompts/*B[56]_*','04_Financial_Models/MODEL_DICTIONARY.md','05_Quality_Control/{x}'.replace('{x}','TASK_TRACKER.csv'),'05_Quality_Control/PMO_STATUS.md','05_Quality_Control/GATE_LOG.csv','05_Quality_Control/WAVE5_REVIEW/*.md','05_Quality_Control/WAVE5_REVIEW/GB2_DISPOSITIONS.csv','05_Quality_Control/WAVE5_REVIEW/FINDINGS.csv','03_Registers/*.csv','02_Research/00/v001/repository/data/Handover_Guide.csv','02_Research/00/v001/repository/data/E00.2_Channels.csv','02_Research/00/v001/repository/data/E00.3_*.csv','02_Research/00/v001/repository/data/E00.1_Proceeds.csv','02_Research/B1/v001/repository/B1_Handover_v2.md','02_Research/B*/v001/HANDOVER.md','02_Research/B2/v001/EXHIBITS/E8.4_modes.csv','02_Research/B4a/v001/EXHIBITS/E9.2_keys.csv','02_Research/B4b/v001/EXHIBITS/E9.5_{x}.csv'.replace('{x}','*'),'02_Research/B4b/v001/EXHIBITS/E9.6_*.csv','02_Research/B4b/v001/SOURCES.csv','02_Research/B4b/v001/MODELS/structural.csv','02_Research/B4b/v001/RESEARCH_LOG.md','00_Sources/*Report.pdf']:
 for p in R.glob(pattern):
  if 'B6' in str(p) and 'Prompts' not in str(p) or p.name=='2026_Q1_Report.pdf':continue
  if p.suffix=='.csv':d=read(p)
  index(p,'Selected pages, see source register' if p.suffix=='.pdf' else 'Control, assignment or scoped handover passages' if p.suffix!='.csv' else f'{len(d)} rows parsed. B6 fields, relevant policies and record joins only')
for line in (F.parent/'gitfiles').read_text().splitlines():
 sha,f=line.split();p=F/f
 index(p,('Provisional branch • '+str(len(read(p)))+' records, scope and fields checked') if f.endswith('.csv') else 'Provisional branch • selected methodology or findings',sha)
save(P/'INPUTS.csv',list(paths.values()))
def e5(name):return read(F/'EXHIBITS'/name)
def e4(name):return read(B/'EXHIBITS'/name)
pop=read(W/'GB2_DISPOSITIONS.csv')
a4={r['opportunity_id']:r for r in read(R/'02_Research/B4a/v001/EXHIBITS/E9.2_keys.csv')}
p4={r['opportunity_id']:r for r in e4('E9.5_population.csv')}
p5={r['opportunity_id']:r for r in e5('E10.2_population.csv')}
acc=e5('E10.2_accounts.csv'); links=e4('E9.6_links.csv');routes=e5('E10.3_inputs.csv')
checks=[]
def check(k,ok,ev):
 checks.append(dict(check=k,observed=ev,result='PASS' if ok else 'FAIL',**tags([1,2],'B6-CTL-02|B6-CTL-03|B6-CTL-04',[1])))
 assert ok,k
check('Population keys and versions',len(pop)==len(set(r['opportunity_id'] for r in pop))==len(a4)==len(p4)==len(p5)==45,'45 unique keys across B4a B4b Wave 5 and B5')
for r in pop:
 k=r['opportunity_id']
 assert a4[k]['projects']==r['project_ids'] and r['proposed_flag']==p4[k]['model_entry']==p5[k]['proposed_flag'] and r['B6_import']==r['G09_release']=='NO'
 r.update(inherited_claims=a4[k]['claim_ids'],inherited_source_ids=a4[k]['source_ids'],**tags([1,2],'B6-CTL-02|B6-CTL-03|B6-CTL-04',[1]))
check('Distinct projects',len(set(j for r in pop for j in r['project_ids'].split('|')))==46,'46. 003 and 004 share one key')
check('Classifications',[sum(x['proposed_flag']==v for x in pop) for v in ['CONDITIONAL','EXCLUDE','INCLUDE']]==[38,7,0],'38 conditional, 7 exclusions, 0 admissions')
check('Release',not e4('E9.6_include.csv') and not e5('E10.3_eligible.csv'),'Both import files contain headers only')
check('Account keys',len(set(r['account_id'] for r in acc))==len(acc)==8,'8 watch aliases. Legal buyers unknown')
check('Link identity',len(links)==len(set(r['link_id'] for r in links))==9 and set(r['opportunity_id'] for r in links)==set(r['opportunity_id'] for r in acc),'9 non-additive tests under 8 parents')
check('B5 mapping',len(routes)==len(set((r['account_id'],r['model_id']) for r in routes))==32 and all(set(r['link_ids'].split('|'))==set(q['link_id'] for q in links if q['account_id']==r['account_id']) for r in routes),'8 x 4, never 9 x 4 additive lots')
check('B5 unknowns',len(list(routes[0])[33:])==32 and all(all(r[k]=='Unknown' for k in list(r)[33:]) for r in routes),'32 rows x 32 economic fields unresolved')
check('Child exclusion count',len(e4('E9.6_exclusions.csv'))==14,'14, separate from parent exclusions')
g=e4('E9.5_gates.csv')
check('Eight gate tests',len(g)==64 and all(''.join(j['rating'] for j in sorted(g,key=lambda x:x['gate_id']) if j['account_id']==z['account_id'])==z['gate_vector'] for z in acc) and all(z['gate_vector'].endswith('UUU') for z in acc),'3 G04 precedents. All G06-G08 unknown')
for f,rows in [('population',pop),('excluded',[r for r in pop if r['proposed_flag']=='EXCLUDE']),('children',e4('E9.6_exclusions.csv')),('gates',g),('links',links)]:
 save(E/('E11.1_'+f+'.csv'),[dict(r,**tags([1,2],'B6-CTL-02|B6-CTL-03',[1])) if 'b6_claim_ids' not in r else r for r in rows])
for f,rows in [('accounts',acc),('routes',routes),('segments',e5('E10.2_segments.csv')),('partners',e5('E10.3_partners.csv')),('resources',e5('E10.3_resources.csv'))]:
 save(E/('E11.2_'+f+'.csv'),[dict(r,**tags([2,5,6,7,8,19],'B6-CTL-04',[1,6])) for r in rows])
save(E/'E11.1_admitted.csv',[],next(csv.reader((F/'EXHIBITS/E10.3_eligible.csv').open()))+['B6_model_version','approval_date'])
save(I/'entry_checks.csv',checks)
save(I/'static.csv',read(B/'MODELS/structural.csv'))
save(I/'timing.csv',e5('E10.3_timing.csv'))
meta=[r for r in csv.DictReader(open(R/'03_Registers/SOURCE_REGISTER.csv',encoding='utf-8-sig'))]+read(B/'SOURCES.csv')+read(F/'SOURCES.csv')
sel={r['source_id']:r for r in meta if r['source_id'] in 'S081 S034 H82 H45 B1-S66 B1-S19 B4a-SRC-C22 B4a-SRC-C24 B4a-SRC-C27 B4a-SRC-C33 B4b-SRC-NW B2-SRC-023 B3-SRC-EN02 A2-SRC-001 A2-SRC-013 B4a-SRC-E09'.split()}
assert len(sel)==16,sel.keys()
save(I/'originals.csv',list(sel.values()),list(meta[0])[:16])
print(len(paths),len(checks))

used=set()
for table in E.glob('*.csv'):
 for row in read(table):
  for key in ('source_ids','inherited_source_ids'):
   used.update(x for x in row.get(key,'').split('|') if x and not x.startswith('B6-'))
idx={r['source_id']:r for r in read(R/'02_Research/B4a/v001/SOURCES.csv')+meta}
print('unresolved upstream sources',used-set(idx))
save(P/'UPSTREAM_SOURCES.csv',[dict(idx[i],B6_scope='Inherited locator only. Review status and dates belong to the originator. See SOURCES.csv for passages separately checked in B6.') for i in sorted(used&set(idx))],list(meta[0])[:16]+['B6_scope'])
index(R/'02_Research/B4a/v001/SOURCES.csv','Inherited source ID lookup. No fresh full-population claim verification.')
save(P/'INPUTS.csv',list(paths.values()))
