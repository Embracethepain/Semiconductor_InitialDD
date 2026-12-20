"""Rebuild v001 screening exports from reviewed inputs in the matched repository."""
import csv, re, json, hashlib, datetime as dt, collections as co
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
base=Path('../../..'); qc=base/'05_Quality_Control'; release=qc/'Release_A4_B4a_v001/B4a'; ex=Path('EXHIBITS')
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(path,a,h=None):
 with open(path,'w',encoding='utf-8',newline='')as f:
  w=csv.DictWriter(f,fieldnames=h or list(a[0]),lineterminator='\n');w.writeheader();w.writerows(a)
def headers(k):return list(csv.reader(open(base/('03_Registers/'+k+'_REGISTER.csv'),encoding='utf-8-sig')))[0]
def reg(k,d,extra=[]):write(k+'S.csv' if k!='OPPORTUNITY' else 'OPPORTUNITY_PROPOSALS.csv',d,headers(k)+extra)
def uid(c,n):return f'B4a-{c}-{n:03}'
def join(a):return '|'.join(dict.fromkeys(x for x in a if x))
def split(a):return a.split('|')
def extract(a,k):return [x[k] for x in a]
cut='2026-12-19';now='2026-12-20';u='Unknown';status='SUBMITTED'
rows=read('INPUTS/rows.csv');public=read('INPUTS/sources.csv');old={x['source_id']:x for x in read(release/'sources.csv')}; rev={x['url'].rstrip('/'):k for k,x in old.items() if x['url']}
pre={x['display']:x for x in read(base/'02_Research/B3/v001/EXHIBITS/E8.7_data.csv')}
manifest=read(qc/'INPUTS_B4a_v001.csv')
for a in manifest:
 p=a['path'];assert hashlib.sha256((base/p).read_bytes()).hexdigest()==a['sha256']
 a['review_scope']='Control or method' if p.endswith(('.md','.txt','.py')) else 'Matched snapshot, consulted relevant rows or fields'
 if any(t in p for t in ['timing.csv','static_cases','sensitivity','E8.7_economics','benchmarks','E8.6_edges','E8.7_segments','E8.7_chains','E8.7_rules','prior_source_lookup','B2_requests','B2_reconciliation','E8.2 Timeline','E8.3 Fit','E8.1 Tests','E8.1 Stages','assumptions.csv','CORRECTIONS.csv','E8.4_applications','B2/v001/OPEN','E8.4_spec','E8.8_spec']):a['review_scope']='Hash and scope inventory only. No underlying parameter imported.'
 if p.endswith(('E8.4_applications.csv','E8.6_edges.csv')):a['review_scope']='Application and purchase-chain definitions only'
 if p.endswith('.pdf'):a['review_scope']='Selected pages and text search only. '+('pp11,24–25' if 'HY1' in p else 'pp18,22,32' if 'FY' in p else 'Account-name and product keyword scan')
 if p in ['RESEARCH_PLAN.md','SLIDE_BLUEPRINT.md']:a['review_scope']='B4a, adjacent gates, deliverables and slide requirements'
 if p.endswith('.py'):a['review_scope']='Executed for preflight'
write('INPUTS.csv',manifest)
sources=[]; claims=[]; alias={}; claimmap={}; seen=set()
def cs(n,claim,refs,scope='Screening',ev='SUPPORTED_INFERENCE',st='CONDITIONAL',support='',limit='',entity='',place='Global',period=cut,loc='',counter='',unit='',value=''):
 i=uid('CLM',n);assert i not in seen;seen.add(i)
 claims.append(dict(claim_id=i,assignment_id='B4a',version='v001',slide_ids='9',claim=claim,evidence_class=ev,inference_status=st,entity_id=entity,scope=scope,period=period,geography=place,unit=unit,value=value,source_ids=refs,source_locator=loc or 'SOURCES.csv, page_or_section by listed IDs',supporting_evidence=support or claim,counterevidence_ids=counter,confidence='Scope limited to cited record' if ev=='VERIFIED_FACT' else 'No statistical estimate',limitations=limit or 'No evidence of account approval, economic allocation or incremental volume.',dependent_assignments='B4b|B3|GB2',review_status=status,accepted_version=''))
 return i
for k in ['H82','S081','S034','A2-SRC-001','B1-S66','B1-S19','B3-CTL-2','B3-CTL-3','B3-CTL-4','B3-CTL-5','B3-CTL-7','B3-CTL-8']:
 x=old[k].copy()
 if k=='S081':x.update(page_or_section='pp11,24–25',publication_date='Unknown exact date. Aug 2026 index and dated document',access_status='LOCAL_PDF. Direct CNINFO HTTP 403')
 if k=='S034':x.update(access_status='LOCAL_PDF. Direct CNINFO HTTP 403',page_or_section='Full-text keyword scan, no revenue allocation')
 if k=='A2-SRC-001':x.update(page_or_section='pp18,22,32, coherent development and demonstrations',access_status='LOCAL_PDF')
 if k=='H82':x.update(page_or_section='pp158,169–172,181–184,234,274–275 and I-29. Group and product scope.',access_status='B4a selected sections and product or account name search')
 if k=='B1-S19':x.update(publication_date='Unknown, event anchored Sep 2025',access_status='Original accessed. Event evidence only')
 if k=='B1-S66':x.update(access_status='Issuer PDF via public mirror')
 if k.startswith('B3-CTL'):x.update(access_status='Internal method only, excluded from market evidence')
 sources.append(x)
sources.append(dict(source_id='B4a-SRC-CN',issuer='中際旭創股份有限公司',title='全球發售',source_type='HKEX Chinese prospectus',primary_or_secondary='PRIMARY',publication_date='2026-07-22',event_date='2026-07-14 latest practicable date',reporting_period='Jul 2026 offer',access_date=now,url='https://www1.hkexnews.hk/listedco/listconews/sehk/2026/0722/2026072200014_c.pdf',page_or_section='業務 p169, 相干400G ZR+ and 相干800G ZR',origin_source_ids='H82',access_status='Original read',license_or_use_limit='Cite only',notes='Parallel language, same disclosure'))
for sid,stem,scope in [('B4a-CTL-01','E8.4_applications','A01–14 workload tests'),('B4a-CTL-02','E8.6_edges','C01–06 buyer paths')]:
 sources.append(dict(next(s for s in sources if s["source_id"]=="B3-CTL-7"),source_id=sid,title=stem+'.csv',local_path='02_Research/B2/v001/EXHIBITS/'+stem+'.csv',page_or_section=scope))
for j,x in enumerate(public,101):
 k=x['key'];assert dt.date.fromisoformat(x['pub'])<=dt.date.fromisoformat(cut)
 i=rev.get(x['url'].rstrip('/'),'B4a-SRC-'+k);alias[k]=i
 orig={'E11':'E09','L02':'L01','M02':'M01'}.get(k)
 sources.append(dict(source_id=i,issuer=x['publisher'],title=x['title'],source_type='Official statement or disclosure' if k not in ['L02','L18','M23','L01'] else 'Trade coverage' if k!='L01' else 'Attributed issuer extract',primary_or_secondary='SECONDARY' if k in ['L02','L18','M23'] else 'PRIMARY',publication_date=x['pub'],event_date=x['event'],reporting_period=x['period'],access_date=now,url=x['url'],page_or_section=x['locator'],origin_source_ids=alias.get(orig,''),access_status='Reviewed cited edition',license_or_use_limit='Internal citation only',notes=x['support']))
 claimmap[k]=cs(j,x['publisher']+' reports the following. '+x['support'],i,'Published statement '+k,'VERIFIED_FACT','SUBSTANTIATED',x['support'],'Verification concerns publication only. Secondary or parallel accounts do not validate completion or third-party access.',period=x['period'],loc=x['locator'])
reg('SOURCE',sources)
write('ORIGINS.csv',[dict(local_key=k,source_id=i,claim_id=claimmap[k],reuse='Same URL as prior release' if i in old else 'B4a record',origin_check='See origin_source_ids. Group common milestones and releases once per scope.') for k,i in alias.items()])
cs(1,'Existing coherent sales and current or planned service channels belong in the forward baseline.','B1-S66|H82','B3-CLM-001/004 and B1 R01–13','SUPPORTED_INFERENCE','SUBSTANTIATED','Issuer says overseas DCI sales achieved by Apr 2024. US and Singapore offices and planned support are reported.','Names, customer approval and 2027–31 incremental volume unavailable.',entity='ENT00',loc='B1-S66 Q3 pp1–2. H82 pp158,181–184,274–275')
cs(2,'P02 is a 400G ZR+ QSFP-DD offer and P03 an 800G ZR OSFP offer.','H82|B4a-SRC-CN|S081','B1-P02/P03','VERIFIED_FACT','SUBSTANTIATED',loc='H82 and Chinese p169, S081 p11',entity='ENT00',period='H1 and Jul 2026')
cs(3,'Separate 8×100GE and 2×400GE aggregate diagrams cannot release a native 800GE service.','B1-S19|B3-CTL-7','PMO-017 and B3-CLM-005/026','SUPPORTED_INFERENCE','SUBSTANTIATED','100 km topology. Upper position 6 and lower 11, physical ports unknown. P03 M03 only.','No site, plug version, instrument reading, native release or like-for-like system result.',loc='OIF ECOC 2025 slide 9 and E8.4_modes M03–04')
cs(4,'P04 LR2 demonstration leaves route-specific campus qualification open.','S081|A2-SRC-001|B3-CTL-7','B-LIT-001','SUPPORTED_INFERENCE','CONDITIONAL','OFC demonstration history, no matched fiber, reach or host here.',loc='FY25 p22, H1 pp24–25 and M05–06')
cs(5,'Whether a screened service falls outside existing account, OEM, distributor and plan coverage remains unknown.','H82|B1-S66|S034','PMO-013/014 and B3-CLM-002/003','UNKNOWN','INSUFFICIENT','Direct classification, reseller role and delivery location are different. Account identities masked.','No inference from search silence, corporate margins or aggregate delivery shares.',loc='H82 pp181–184 and I-29, issuer PDF searches')
ctl='B3-CTL-2|B3-CTL-3|B3-CTL-4|B3-CTL-5|B3-CTL-7|B3-CTL-8'
asm=[
('Screen perimeter','Project or network programme, one defined purchase test. A current service is no new order.','Count screens once. Change only with distinct service proof.'),
('Gate decision','P pass, C partial hold, U unknown hold, F exclude. Any F excludes scoped route. Four P required.','Re-evaluate against dated primary evidence. No weights.'),
('Demand','For each direction and failure state test max(0, required simultaneous Gbit/s minus usable reserved and reusable Gbit/s). Unknown input gives unknown.','Use maximum binding state, never add mutually exclusive states. Dated replacement or required second source can qualify separately.'),
('Service identity','Operator legal person × sorted physical endpoints × service obligation × overlapping delivery. Collapse routes and variants unless separately contracted and concurrent.','Withhold unresolved duplicates. Common terminal investment counted once.'),
('Mode boundary','P02 M02 400G ZR+ first on matching routes. P03 M03 two 400GE on one supported path, no combining diversity legs. P01 M01, M04 and P04 M05/M06 separately.','Require documented mapping, reach, loss, recovery, release and delivered alternative.'),
('Incrementality','Compare current and planned account coverage (SQ), best feasible supported source (ALT) and added action (INIT) on identical service.','Any equally captured order loses incremental credit. Unknown coverage blocks credit.'),
('Calendar','19 Dec 2026 inclusive. Test 2027–31. Latest start = required in-service date less validated critical path through delivery and acceptance.','No dated lot means no pass. Late date excludes affected scope.'),
('Legal and support','Apply B3-EL-01–06 and B2-F07 per legal lot. No cleared jurisdiction assumed.','Hold for counsel. Binding block without relief excludes affected route only.'),
('Research priority','Select eight high-information internal file checks by ability to resolve a different uncertainty. No country or investment score.','A time-bound compatible independent order supersedes the queue.'),
('Shared Finland screen','Two Mäntsälä projects point to one possible shared egress test, no confirmed common circuit.','Separate on two independent obligations. Neither receives credit.')]
reg('ASSUMPTION',[dict(assumption_id=uid('ASM',i),assignment_id='B4a',model_id='B4a-SCREEN',input_name=n,definition=d,scenario_id='All',value='Rule',low='N/A',high='N/A',unit='Rule' if i!=3 else 'Gbit/s per direction',currency='N/A',period='Through 2026-12-19 and 2027–31 tests',geography='Global',source_ids=ctl,claim_ids='B4a-CLM-001|B4a-CLM-002|B4a-CLM-003|B4a-CLM-004|B4a-CLM-005',input_class='MODEL_ASSUMPTION',rationale='B4a operationalization of conditional release',unknown_reason='No order ledger',sensitivity=t,version='v001',review_status=status,dependent_outputs='E9.1|E9.2|E9.3') for i,(n,d,t) in enumerate(asm,1)])
A=join(uid('ASM',i) for i in range(1,9))
watch={
'L1':('Neos / Nebius UK','A named AI customer and two named carrier routes give the most specific service to trace.','Obtain a change order showing a new protected wavelength and its terminal owner.','No extra line if existing carrier capacity covers the order.'),
'C6':('SURF / Nomios','A named independent coherent supplier and intermediary make sourcing responsibility testable.','Find the post-2027 replacement schedule and any right to nominate another 400G part.','Current Salumanus choice may extend. Groningen hosting grants no component rights.'),
'E2':('EXATEL / Ciena','Operator selected coherent plugs for its own multivendor stack.','Check an unallocated 400G extension and host support matrix.','Prior choice may lock in WL5n. Test-set and container calls are unrelated.'),
'E3':('RETN / Juniper','Repeated 400G adoption makes installed part and support records useful.','Match one dated route to installed card, link budget and vendor support.','Default architecture can repeat the incumbent and leave no outside slot.'),
'S1':('Telin Singapore / Nokia','Specific coherent platform with a credible incumbent channel to check.','Trace Singapore approval and any shared Batam terminal.','Open line system need not open the Nokia bill of materials.'),
'N2':('Telxius / Nokia','A terrestrial 800G pluggable deployment tests the P03 case directly.','Identify an unfrozen terrestrial ZR span, two clients and supported non-captive host.','ICE-X ZR+ or a native service can defeat the M03 test.'),
'C2':('CoreWeave / Microsoft US','Signed terms identify equipment responsibilities before edge handover.','Match one Microsoft order to permitted hardware, approved transport and actual buyer.','The cloud service purchase order could leave every component nominated.'),
'E1':('Arelion / Lisbon','The inherited lead now has two facilities to match against existing coverage.','Verify the pair, obligation and unused protection before applying open-metro precedent.','No connection between the two or spare shortage has been shown.')}
fail={'L6':'Terminated Microsoft statement of work after power withdrawal. No surviving requirement under that obligation.','E5':'One 800G carrier cannot replace the unchanged dedicated 1.6 Tb/s wavelength.','E6':'Original 17 nodes deployed with Nokia exclusive system responsibility. Direct replacement of that award closed.','E7':'Nokia sole transport supplier. Direct bypass of that system award excluded.','S10':'Selected backend GPU fabric is intra-cluster. No inter-site terminal within this scope.','N3':'One 800G part cannot substitute for the unchanged 1.2 Tb/s line.','M3':'800 Gbit/s falls 200 Gbit/s short of the trial’s single 1,000 Gbit/s payload.'}
# Clean input aliases without assigning people or consents to an unnamed lot.
for x in rows:
 if x['customer']=='Microsoft':x['customer']='Microsoft Corporation'
 if x['key']=='L1':x['refs']+='|L16'
 if x['key'] in ('L3','L4'):x['service']='Possible common Mäntsälä egress, I and II relationship unverified. Pair and interval unknown. '+x['service']
 if x['key'] in ['S7','S8','N4','N6','N7','M3','M6','S4']:x['gate']='U'+x['gate'][1:]
 if x['key']=='C2':x['gate']='UCUP'
 if x['key']=='E7':x['gate']='CCUF'
 if x['key']=='L6':x['fit']='Unknown. Prior service closed. No product transfer.'
entities={}; entitylinks=[]; data=[]; opp=[]; dims=[]; cross=[]; reasons=[]
def material(s):
 return s.replace('; ','. ').replace(' ;','.').strip()
def ids(field):return join(entities[q] for q in split(field) if q!=u) or u
def grade(g):return 'EXCLUDE' if 'F'in g else 'PASS' if g=='PPPP' else 'HOLD'
for n,x in enumerate(rows,1):
 k=x['key'];g=x['gate']; proj=uid('PROJ',n);oid=uid('OPP',3 if k=='L4' else n);program=uid('NET',3 if k=='L4' else n)
 tags=split(x['refs']);ref=join(alias[t] for t in tags); srclist=join([ref,'B3-CTL-3','B3-CTL-7','H82','B1-S19','B3-CTL-8'])
 ev=join(claimmap[t] for t in tags);verdict=grade(g);b=pre.get(x['b3'],{})
 for role in ['operator','customer','owner','partners']:
  for name in split(x[role]):
   if name==u:continue
   ent=entities.setdefault(name,uid('ENT',len(entities)+1))
   entitylinks.append(dict(entity_id=ent,party=name,role=role,project_id=proj,opportunity_id=oid,source_ids=ref,claim_ids=ev,limit='Name or group match only. Confirm legal person, contracted scope and rights. Owner can denote a sponsor or parent, see site details.'))
 assert (k in fail)==('F'in g)
 why=fail.get(k,'Missing optical window, residual or replacement evidence and matched supported design. '+('Purchasing role unresolved.' if g[3]!='P' else 'Prior discretion only. Current lot unverified.'))
 verdictclaim=cs(300+n,f"{x['name']} • {verdict}. {why}",srclist,proj,'SUPPORTED_INFERENCE','SUBSTANTIATED' if k in fail else 'CONDITIONAL',x['network']+' '+x['authority'],x['alternative']+' '+x['question'],ids(x['operator']),x['place'],loc='E9.1 '+proj+' and supporting statements '+ev)
 cl=join([verdictclaim,ev]);args=A+('|B4a-ASM-010' if k in ['L3','L4'] else '')
 demand='SERVICE' if k in 'L1 C2 C4 N5'.split() else 'DEMO' if k in 'M3 M8 S6 S7'.split() else 'LINE' if k in 'E2 E3 E5 E7 C6 S1 S4 S8 S9 N1 N2 N3 N4 N6 N7 M2 M6 M7'.split() else 'OUT' if g[1]=='F' else 'CONTEXT' if g[1]=='U' else 'NETWORK'
 maturity='CLOSED' if k=='L6' else 'TRIAL' if k in 'M3 M8 S7'.split() else 'LIVE + PLAN' if k in 'L2 C1 C6 C5 S2 S6 N1 N5 N6 N8 M4 M5'.split() else 'LIVE' if k in 'L3 E3 E4 E6 S8 S9 S10 N4 N7 M6 M7'.split() else 'PLANNED' if k in 'L4 L5 C3 S5 M1'.split() else 'AGREED / DEPLOYING'
 competition='CLOSED SCOPE' if k in ['E6','E7','L6','S10'] else 'SEPARATE CHOICE' if k in ['C6','E2'] else 'INCUMBENT' if k in 'E3 E4 E5 C1 C2 C3 S1 S4 S5 S6 S8 S9 N1 N2 N3 N4 N6 N7 N8 N9 M2 M3 M4 M5 M6 M7 M8'.split() else 'UNKNOWN'
 details=dict(project_id=proj,opportunity_id=oid,network_program_id=program,case_key=k,project=x['name'],project_geography=x['place'],operator_ids=ids(x['operator']),operator_or_provider=x['operator'],owner_or_sponsor_ids=ids(x['owner']),owner_or_sponsor=x['owner'],customer_ids=ids(x['customer']),end_customer=x['customer'],operator_context_not_PO=x['hq'],partner_ids=ids(x['partners']),suppliers_or_related_actors=x['partners'],events=x['dates'],publication_dates=join(t+' '+next(y['pub'] for y in public if y['key']==t) for t in tags),funding_or_contract=x['finance'],sites_and_title=x['sites'],compute=x['compute'],power=x['power'],deployment=x['stage'],connectivity=x['network'],distance=x['span'],rate=x['speed'],optical_evidence=x['tech'],authority_evidence=x['authority'],module_PO_issuer=u,module_PO_country=u,purchase_test=x['service'],segment_ids=x['segment'],product_test=x['fit'],alternative=x['alternative'],access_check=x['barrier'],purchase_window=x['window'],existing_coverage=u,baseline_match=x['overlap'],critical_question=x['question'],maturity=maturity,demand=demand,buyer_grade=g[3],fit_grade=g[2],incremental_access='F' if k in fail else 'U',competition=competition,legal_eligibility='U',timing=g[0],G01=g[0],G02=g[1],G03=g[2],G04=g[3],decision=verdict,decision_basis=why,qualified='No proof',b3_screen=b.get('screen_id','New'),prior_claims=b.get('claim_ids','N/A'),claim_ids=cl,source_ids=srclist,assumption_ids=args,as_of=cut)
 data.append({a:material(z) for a,z in details.items()})
 dimensions={a:details[a] for a in ('project_id','opportunity_id','project','maturity','demand','buyer_grade','fit_grade','incremental_access','competition','legal_eligibility','timing','G01','G02','G03','G04','decision','claim_ids','source_ids','assumption_ids')}
 dims.append(dimensions)
 if b:cross.append(dict(prior_screen=b['screen_id'],prior_id=b['claim_ids'].split('|')[0],prior_decision=b['decision'],prior_context=b['infrastructure'],current_project=proj,change='Scope update or corroboration. '+x['network'],new_status=verdict,claim_ids=cl,source_ids=ref,impact=x['question']))
 reasons.append(dict(project_id=proj,opportunity_id=oid,name=x['name'],decision=verdict,primary_reason=why,G01=g[0]+' • '+x['window'],G02=g[1]+' • '+x['network'],G03=g[2]+' • '+x['fit'],G04=g[3]+' • '+x['authority'],reverse=x['question'],source_ids=ref,claim_ids=cl,assumption_ids=args))
write(ex/'E9.1_data.csv',data);write(ex/'E9.1_roles.csv',entitylinks)
write('ENTITIES.csv',[dict(entity_id=i,party=q,resolution='Unidentified counterparty' if q.startswith('Unnamed') else 'Disclosed label only. Verify legal and beneficial identity before matching an order.',projects=join(x['project_id'] for x in entitylinks if x['entity_id']==i),source_ids=join(t for x in entitylinks if x['entity_id']==i for t in split(x['source_ids']))) for q,i in entities.items()])
write('B3_CROSSWALK.csv',cross);write(ex/'E9.2_ratings.csv',dims);write(ex/'E9.2_reasons.csv',reasons)
watch={k:watch[k] for k in ['C6','L1','E2','E3','S1','N2','C2','E1']}
D={r['case_key']:r for r in data}
groups=co.defaultdict(list)
for r in data:groups[r['opportunity_id']].append(r)
gates=['G01','G02','G03','G04']; joined=[]
# Screen definitions describe what to test. They do not assign workload, carrier or purchase.
hypotheses = {
'L1':'08/09 05/04 02/03','L2':'08/11/12 02/05 04/02','L3':'08 03/05 02','L4':'08 03/05 -','L5':'11/12 03/04 04','L6':'14 05 -',
'E1':'09 03/04 03','E2':'08/09 03/04 02/03','E3':'08/13 03/04 02','E4':'09/10 05/04 03','E5':'08 04 03','E6':'14 04 -','E7':'08 04 -',
'C1':'08/14 02/03 02','C2':'14/08 01 02','C3':'08/09 02/03 02/03','C4':'08 06/05 02','C5':'11/12 04 -','C6':'08 06/04 02',
'S1':'07/09 04 03/01','S2':'12 05/04 04','S3':'09 05/04 03','S4':'08 04 02','S5':'14 04 -','S6':'02/08 04 -','S7':'03/08 04 02','S8':'08 05/04 -','S9':'07/09 05/04 01/03','S10':'01 04 -',
'N1':'10/08 04 03/02','N2':'09 04 03','N3':'13 04 03','N4':'07 03/04 01','N5':'07 05/04 01','N6':'08/13 03/04 02','N7':'09 04 03','N8':'07/08 03/04 01/02','N9':'08 06/04 -',
'M1':'08 04 -','M2':'09 04 03','M3':'13 04 03','M4':'08 04 -','M5':'09/14 05/04 03','M6':'07/14 05/04 01','M7':'09/10 04 03','M8':'09 04 03'}
def codes(k,i):
 raw=hypotheses[k].split()[i]
 return join(['ACP'[i]+n for n in raw.split('/') if n!='-'])
assert set(hypotheses)==set(D)
req=[]
for x in data:
 k=x['case_key']
 req.append(dict(project_id=x['project_id'],opportunity_id=x['opportunity_id'],F01_next_optical_trigger=x['purchase_window'],required_in_service_date=u,latest_start=u,F02_service_boundary=x['purchase_test'],route_km_context=x['distance'],mapped_working_protection_and_regen=u,F03_rate_context=x['rate'],simultaneous_forward_Gbps=u,simultaneous_reverse_Gbps=u,restoration_load_Gbps=u,usable_capacity_by_state_Gbps=u,residual_Gbps=u,mandated_replacement_date=u,F04_application_tests=codes(k,0),candidate_or_failed_test=codes(k,2) or u,measured_path_loss_dB=u,OSNR_dB_and_reference_BW=u,available_pairs=u,approved_mapping_and_host=u,F05_chain_tests=codes(k,1),documented_and_missing_roles=x['authority_evidence'],actual_optics_buyer=u,gate_status=x['decision'],claim_ids=x['claim_ids'],source_ids=x['source_ids']+'|B4a-CTL-01|B4a-CTL-02',assumption_ids=x['assumption_ids']))
write(ex/'E9.1_requirements.csv',req)
for oid,a in groups.items():
 d=a[0]
 def pull(k):return join(m for v in a for m in split(v[k]))
 g=''.join(next(t for t in 'FUCP' if t in pull(gate)) for gate in gates)
 choice=grade(g)
 typ=join('B1-'+p for r in a for p in split(codes(r['case_key'],2)) if p) or u
 rq=join(['B-REQ-001' if 'P03' in typ and 'M03' in pull('product_test') else '','B-REQ-002' if 'P04'in typ and 'M06' in pull('product_test') else '']) or u
 opp.append(dict(opportunity_id=oid,workstream='B',requirement_id=u,prior_tests_only=rq,project_id=pull('project_id'),entity_ids=join(v for q in ['operator_ids','owner_or_sponsor_ids','customer_ids','partner_ids'] for v in split(pull(q)) if v!=u),product_or_technology_ids=typ,geography=pull('project_geography'),entity_roles=join([pull('segment_ids')]+[codes(r['case_key'],1) for r in a]),actual_buyer_id=u,baseline_overlap='Unknown. '+pull('baseline_match'),technical_fit=pull('product_test'),maturity=pull('deployment'),access_or_rights_status='Unverified, no buyer clearance',timing=pull('purchase_window'),gate_status=choice,decision='EXCLUDE' if choice=='EXCLUDE' else 'CONDITIONAL' if choice=='HOLD' else 'B4b review required',claim_ids=pull('claim_ids'),assumption_ids=pull('assumption_ids'),unknown_reason=pull('decision_basis'),version='v001',source_ids=pull('source_ids')+'|B4a-CTL-02',provisional_service=pull('purchase_test'),identity='Provisional only. No verified unique open purchase.',**dict(zip(gates,g))))
 joined.append(dict(opportunity_id=oid,projects=pull('project_id'),name=pull('project'),**dict(zip(gates,g)),decision=choice,claim_ids=pull('claim_ids'),source_ids=pull('source_ids'),assumption_ids=pull('assumption_ids')))
reg('OPPORTUNITY',opp,['source_ids','provisional_service','identity','prior_tests_only']+gates)
write(ex/'E9.2_keys.csv',joined)
counts=[]
for pop,table in [('Project / programme',data),('Provisional purchase key',joined)]:
 for col,crit in zip(gates+['decision'],['Milestone and purchase window','Residual, dated replacement or required alternate','Exact architecture and release path','Plausible purchase discretion','All gates together']):
  nums=co.Counter(r[col] for r in table);codes=['PASS','HOLD','EXCLUDE','UNKNOWN'] if col=='decision' else list('PCFU')
  counts.append(dict(population=pop,test=col,criterion=crit,denominator=len(table),passed=nums[codes[0]],conditional_hold=nums[codes[1]],fail=nums[codes[2]],unknown_hold=nums[codes[3]],check=sum(nums[c] for c in codes)-len(table),claim_ids=uid('CLM',6),source_ids='B3-CTL-3',assumption_ids=A,trace='E9.2_ratings.csv' if table==data else 'E9.2_keys.csv'))
write(ex/'E9.2_data.csv',counts)
cs(6,'No project clears all four gates. No unique incremental optical purchase is established.',ctl,'E9.2 both populations','SUPPORTED_INFERENCE','SUBSTANTIATED','46 project or network records and 45 provisional tests. 39 and 38 held respectively. Seven scoped exclusions.','Outside-in screen only. Actual purchases, unmet throughput, switchability and pipeline are unknown.',loc='E9.2_data.csv, E9.2_ratings.csv, E9.2_keys.csv and their row source IDs',value='0 evidenced',unit='four-gate passes')
cs(7,'Review SURF and Neos first. The former exposes buying mechanics and the latter a named AI service.',join(alias[k] for k in ['C33','C23','C24','C32','L01','L03']),'E9.3 research order','WORKING_HYPOTHESIS','CONDITIONAL','SURF names a purchasing intermediary. Neos reports multiple wavelengths over diverse routes.','Both could be completely covered. A dated alternate part release elsewhere supersedes them.')
cs(8,'The like-for-like replacement of a 1.0, 1.2 or 1.6 Tb/s single wavelength by one P03 is feasible.',join([alias[q]for q in ['M06','N07','E14']]+['H82']),'Unchanged one-carrier payload','WORKING_HYPOTHESIS','CONTRADICTED','800 Gbit/s is below 1,000, 1,200 and 1,600 Gbit/s.','Do not reject separate clients, new routes or redesigns.')
cs(9,'The five user-seed project records establish at most one explicit named external AI transport service family in the reviewed disclosures.',join([alias[q] for q in ['L01','L07','L09','L10','L14','L16','L17','L20']]),'E9.1 projects 001–005','SUPPORTED_INFERENCE','SUBSTANTIATED','Newport is explicit. No Nscale traffic on the DE-CIX extension or dedicated Finnish pair identified.','No claim that other networks do not exist.')
cs(10,'A direct sales initiative is unsupported against existing coverage and an approved partner route.','H82|B1-S66|B3-CTL-5|B3-CTL-3','Incremental decision','SUPPORTED_INFERENCE','CONDITIONAL','All G01–03 pass counts are zero and existing coverage is unknown at each account.','A genuine new procurement window and an economic advantage could change this.')
cs(11,'The 2027 Finnish expansion is evidence of an unallocated optics package.',alias['L17']+'|'+alias['L16'],'Finland procurement','WORKING_HYPOTHESIS','INSUFFICIENT','Issuer describes secured components across planned 2027 deployments.','Scope may exclude carrier optics. Only allocation records resolve this.')
cs(12,'A facility supplier or managed-service customer automatically controls an open line module purchase.',join([alias[k]for k in ['C32','C33','L01','C05','C06']]),'Buyer inference','WORKING_HYPOTHESIS','CONTRADICTED','Facility, service and vendor-management rights differ in the cited records.','Specific customer nomination rights remain possible.')
wat=[]
for rank,(k,(nm,what,trigger,against)) in enumerate(watch.items(),1):
 d=D[k];i=cs(400+rank,what,d['source_ids'],d['project_id']+' file review','WORKING_HYPOTHESIS','CONDITIONAL',trigger,against,entity=d['operator_ids'],place=d['project_geography'])
 wat.append(dict(priority=rank,account=nm,project_id=d['project_id'],opportunity_id=d['opportunity_id'],evidence_stage='RESEARCH ONLY • HOLD',demand_record=d['connectivity'],buyer_record=d['authority_evidence'],fit=d['product_test'],incremental_relevance='Unknown. '+d['baseline_match'],timing=d['purchase_window'],why_now=what,strongest_objection=against,critical_question=d['critical_question'],reversal_test=trigger,gate_vector=''.join(d[q] for q in gates),claim_ids=i+'|'+d['claim_ids'],source_ids=d['source_ids'],assumption_ids=d['assumption_ids']+'|B4a-ASM-009'))
write(ex/'E9.3_watch.csv',wat)
write(ex/'E9.3_shortlist.csv',[],list(wat[0]))
# Link the most decision-relevant competing records. Ambiguous effect is explained in limitations.
challenge={7:[166,175,101],8:[2,311,332,341],9:[109,117],10:[164,175,126],11:[117],12:[101,174,175],401:[166,175],402:[101],403:[126],404:[130,142]}
for i in claims:
 n=int(i['claim_id'].split('-')[-1])
 if n in challenge:i['counterevidence_ids']=join(uid('CLM',j)for j in challenge[n])
reg('CLAIM',claims)
dec=[]
for n,(q,opt,act,rationale,against,reverse,cslist) in enumerate([
('Which records warrant review?','Carrier first|Independent framework|Cloud only','SURF and Neos first, then EXATEL and RETN. Conditional desk priority.', 'Different records test buyer and physical demand.','Awarded supply may cover both.','Prioritize any time-bound supported new alternate elsewhere.',[7,9,401,402,403,404]),
('Which cases advance?','Advance|Hold|Exclude','No formal shortlist. Exclude seven specified routes.','Zero four-gate passes.','A future file may establish missing facts.','G01–04 all pass, identity reconciled, then separate authorization.',[6,8,11,12]),
('Should incremental coverage change?','SQ|ALT|INIT','Retain current channels and credible plans. No incremental credit.','No documented uplift.','A separate source route may protect resilience.','Require G05–09 and positive economics against both paths.',[1,5,10])],1):
 dec.append(dict(decision_id=uid('DEC',n),assignment_id='B4a',slide_ids='9',decision_question=q,alternatives=opt,preferred_or_conditional_action=act,rationale=rationale,claim_ids=join(uid('CLM',i) for i in cslist),model_ids='B4a-SCREEN',assumption_ids=A,strongest_counterargument=against,reversal_condition=reverse,required_internal_evidence='OPEN_QUESTIONS.md',resource_or_capital_bound='No commitment',gate_id='GB1-D01 desk scope only',decision_status='SUBMITTED',approved_by='',approval_date='',version='v001'))
reg('DECISION',dec)
checks=[
('L1','Group reported wavelengths, DIA, both PoPs and prospective dark fibre as one family.','Split concurrent independent service orders only. Exclude direct tenant purchase on service evidence alone.'),
('L2','Host, GPU agreement, surface right, exchange and Lisbon references cannot create separate sales.','Check whether any route is common with Arelion. DE-CIX presence is not tenant use.'),
('L3 L4 L5','Pool possible shared local egress on 003, retain both projects. Separate Pajarila context.','No verified Finnish intersite circuit. Split only on independent obligations.'),
('C1 C2 C3','One corporate backbone appears in three inherited screens. Keep distinct legs unresolved.','Tie global platform framework, US edge order and Indonesian rollout before any count. Do not assign OpenAI terms to Microsoft.'),
('C4 C6','GÉANT service, Nordic delivery and national upgrade may share assets.','Ask for network boundary. Groningen hosting and TNC demo are not additional lots.'),
('S1 S2 S3 S4','Telin Singapore and Batam access may share equipment. Facility JVs and Malaysian corridor are distinct scopes.','Reconcile landing, domestic span, provider and physical terminal ID before splitting.'),
('N1 N5 N6','Internet2, Horizon and CENIC could reuse common equipment or framework.','Do not add shared path, campus handoff or unrelated school RFQ.'),
('M1 M2 M3 M4','No attribution of e& to Stargate UAE or stc trial to HUMAIN.','Trace actual executed service before linking companies by country.'),
('N2 S1','Same equipment maker, distinct service networks.','Check consolidated component sourcing, never count a manufacturer twice against the same physical supply.'),
('L2 L6 C2','Common Microsoft label across distinct services.','Separate signed obligations and match central buying. Loughton termination does not propagate.'),
('N4 N7','Regional announcements and active platforms coexist.','Do not transfer inference hubs to legacy channels or regional upgrades to Bogotá.')]
links=[]
for j,(keys,rule,test) in enumerate(checks,1):
 a=[D[k]for k in keys.split()];links.append(dict(check_id=uid('DED',j),projects=join(x['project_id']for x in a),provisional_keys=join(x['opportunity_id']for x in a),rule=rule,release_check=test,claim_ids=join(x['claim_ids'].split('|')[0] for x in a),source_ids=join(i for x in a for i in split(x['source_ids'])),assumption_ids='B4a-ASM-004',purchase_credit='None established'))
write(ex/'E9.1_dedup.csv',links)
extra=[]
for x in data:
 extra.append(dict(project_id=x['project_id'],opportunity_id=x['opportunity_id'],site=x['project_geography'],known_role_location=x['operator_context_not_PO'],specifier_jurisdiction='NL framework buyer only' if x['case_key']=='C6' else u,qualifier_jurisdiction=u,buyer_country=u,seller_country=u,payer_and_bank=u,origin_site=u,contract_jurisdiction=u,support_jurisdiction=u,authority_and_control=x['authority_evidence'],access_question=x['access_check'],rule_checks='B3-EL-01–06 and B2-F07 pending',regulatory_status='HOLD',source_ids=x['source_ids'],claim_ids=x['claim_ids'],assumption_ids='B4a-ASM-008'))
write(ex/'E9.1_jurisdictions.csv',extra)
print(len(rows),len(groups),len(public),len(entities),len(claims),len(sources),len(manifest))
for x in counts:print(x['test'],*[x[k] for k in ['passed','conditional_hold','fail','unknown_hold']])
chain=[]
for key,edges in {
'C6':[('SURF B.V.','Nomios Netherlands B.V.','Framework signed. Network equipment, software and support.','C33','Documented'),('SURF','Salumanus','Independent coherent choice under national upgrade.','C22 C24','Documented'),('Nomios','Hardware suppliers','Coordinates buying and competition for SURF. Ordering detail unverified.','C23','Documented'),('SURF','HPE Juniper','PTX platforms. PTX10002-36QDD is a QSFP-DD800 host.','C23 C27','Documented'),('SURF B.V.','Eurofiber Cloud Infra B.V.','Groningen facility award only.','C32','Documented'),('Post-2027 replacement','Existing or successor framework','Check effective term, option and pluggables scope.','C24 C33','Hypothesis')],
'L1':[('Nebius','Neos Networks','Managed 400 Gbps wavelengths plus DIA. Legal contracting entities unconfirmed.','L01 L02','Documented'),('Vantage Newport','Neos Slough and London Docklands','Separate routes disclosed. Individual load, protection and regeneration unknown.','L01','Documented'),('Neos engineering','Terminal vendor','Check a future line-side change request before a tenant order search.','L01','Hypothesis')],
'E2':[('EXATEL','Ciena','CTO selected WL5n 400G ZR+ over open line, multiple router brands.','E05','Documented'),('EXATEL','Platform support owners','New 400G extension could require fresh part release.','E05','Hypothesis')],
'E3':[('RETN','Juniper Networks','Earlier MX10008 core and ACX metro choices.','E20','Documented'),('RETN','400G backbone','Reported rollout, design default. No identified vendor for a particular plug.','E08 E09','Documented'),('RETN','Support authority','Require exact card and software plus contract, thermal and return terms.','E20 E21','Hypothesis')]
}.items():
 d=D[key]
 for src,dst,action,refs,typ in edges+[('Optical PO issuer',u,'Issuer, rights, part approval, incidence of channel overlap and timing remain unresolved.',d['publication_dates'].split(' ')[0],'Unknown')]:
  chain.append(dict(edge_id=uid('EDGE',len(chain)+1),project_id=d['project_id'],opportunity_id=d['opportunity_id'],from_role=src,to_role=dst,scope=action,evidence=typ,line={'Documented':'Solid','Hypothesis':'Dashed','Unknown':'No line'}[typ],source_ids=join(alias[q]for q in refs.split()),claim_ids=join(claimmap[q]for q in refs.split())+'|'+d['claim_ids'].split('|')[0],assumption_ids='B4a-ASM-004|B4a-ASM-008'))
write(ex/'E9.3_roles.csv',chain)
events=[
('B3-CLM-401','E1','A second Lisbon location establishes a possible pair only. Do not combine 2023, 2025 and 2026 geographies.','Trace actual Lisbon obligation before any 800G credit.'),
('B3-CLM-402','E2','A prior plug selection supports plausible discretion. 2026 test set and container notices cannot reopen optics.','Preserve hold, separate G04 precedent from next PO.'),
('B3-CLM-404','C4','Replace generic host-only read for Kajaani with the awarded GÉANT framework and Nordic service plan.','Investigate NORDUnet and CSC handoff. No new Kajaani terminal assumed.'),
('B3-CLM-405','N1','Selected-vendor packet RFP timetable identified. October target is past and no new optics window follows.','Do not count community or regional networks again.'),
('B3-CLM-409','S1','Distinguish Telin Singapore transport from facility business transferred to NeutraDC Singapore in 2024.','Match distinct legal entities and shared terminals first.'),
('B3-CLM-410|W3-R12','S3','Separate Batam from Tuas and Johor. Carrier framework and conditional tenant delivery exist. Conflicting completion terminology.','Require accepted service order. Retain March 2027 regional outlook only as guidance.'),
('B3-CLM-414','M2','Upgrade from IP routing context to disclosed Ciena optical platform at network level.','Trace separate DCI service, no Stargate link assumed.'),
('B3-CLM-416','M4','Revisit PIF-only shorthand. Aramco participation disclosed. AMD scope assigns HUMAIN fibre oversight.','Verify post-close control and Cisco rights per lot, no stc transfer.'),
('B3-CLM-421','C3','Identify a planned Indonesia link to a named global programme.','Compare with US and EU backbone schedules. No distinct purchase credit.'),
('B3-CLM-407','N3','Unchanged single-carrier exclusion retained.','Check only a distinct supported span.'),
('B3-CLM-415','M3','Unchanged single-carrier exclusion retained.','No automatic substitution on reduced rate.'),
('B1-CLM-008|W3-R08','C6','Aggregate demo does not qualify a national network or its QSFP-DD800 interface.','No physical port inference. Separate M03 from M04.'),
('B3-CLM-020','C6','Prioritize the documented framework as an additional European file check alongside carriers.','Information priority only, no B3 country change.')]
write('CORRECTIONS.csv',[dict(change_id=uid('REV',i),old_id=a,old_version='v001',new_project=D[k]['project_id'],new_evidence=b,downstream_effect=t,owner='B3 and B4b on release',claim_ids=D[k]['claim_ids'],source_ids=D[k]['source_ids'],status='Proposed clarification or extension',date=now) for i,(a,k,b,t) in enumerate(events,1)])
