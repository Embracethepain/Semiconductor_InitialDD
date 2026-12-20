"""Rebuild the dated screen from frozen evidence observations and judgments. Standard library only."""
import csv,hashlib,itertools,math,collections,json,re,os
from pathlib import Path as P
os.chdir(P(__file__).resolve().parents[1])
M=P('MODELS');E=P('EXHIBITS');E.mkdir(exist_ok=True)
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig'),delimiter='~' if str(p).endswith('.psv') else ','))
def write(p,x):
 with open(p,'w',encoding='utf8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=x[0]);w.writeheader();w.writerows(x)
def join(x):return '|'.join(dict.fromkeys(x))
def key(x):return 'A5a-SRC-'+x
def cl(i):return f'A5a-CLM-{i:03}'
def asm(i):return f'A5a-ASM-{i:03}'
def who(n):return 'A5a-CP-'+n
def rid(i):return f'A3-REQ-{int(i):02}'
def pid(i):return f'A5a-PATH-{int(i):02}'
def ids(x):return join(key(i) for i in x.split())
def bulk(name,k):return {x[k]:x for x in read(M/name)}
G=bulk('groups.psv','n');O=bulk('observations.csv','key');PR=bulk('profiles.csv','requirement_id');ME=bulk('mechanisms.csv','mechanism_id')
paths=read(M/'paths.psv');queue=read(M/'queue.psv')
assert len(G)==24 and len(O)==len(read(M/'observations.csv'))
SRC=[];CLA=[];ASM=[]
def claim(i,s,t,cls,status,lim,ent='ENT00',scope='A-REQ-001',loc='See each source, page_or_section',cnt='',unit='Qualitative',val='n/a',per='To 19 Dec 2026',ev=None):
 CLA.append(dict(claim_id=cl(i),assignment_id='A5a',version='v001',slide_ids='5',claim=t,evidence_class=cls,inference_status=status,entity_id=ent,scope=scope,period=per,geography='See E5.1 and original',unit=unit,value=val,source_ids=ids(s),source_locator=loc,supporting_evidence=ev or t,counterevidence_ids=cnt,confidence='Scope limited to cited record' if cls=='VERIFIED_FACT' else 'Conditional on stated test',limitations=lim,dependent_assignments='A4|A5b',review_status='PROVISIONAL',accepted_version=''))
def src(k,r):
 SRC.append(dict(source_id=key(k),issuer=r['issuer'],title=r['title'],source_type=r['source_type'],primary_or_secondary='SECONDARY CHANNEL' if 'secondary' in r['source_type'] else ('INTERNAL' if 'Project' in r['source_type'] else 'PRIMARY'),publication_date=r['publication_date'],event_date=r['event_date'],reporting_period=r['reporting_period'],access_date='2026-12-20',url=r['url'],local_path=r['local_path'],page_or_section=r['page_or_section'],origin_source_ids=r['origin_source_ids'],access_status=r['use'],license_or_use_limit='Internal diligence. Link to original. No redistribution of source.',notes=r['limits'],supporting_record=r['evidence'],retrieved_sha256=r['sha256']))
for k,r in O.items():
 assert r['use']!='BASE' or re.match('^20[0-9]{2}-[0-9]{2}',r['publication_date']) and r['publication_date']<='2026-12-19',k
 src(k,r)
for k,p,loc,ev in [('I01','05_Quality_Control/Release_A5a_B4b_v001/A5a/decisions.csv','A1-D04, A2-D03, A3-D03, A4-D02','Conditional research only'),('I02','05_Quality_Control/Release_A5a_B4b_v001/A5a/controls.csv','W4-01–02','PMO-020–022 and 025–026'),('I03','02_Research/A3/v001/EXHIBITS/E3.9_heatmap.csv','A3_residual, all 22 controls','All Unknown'),('I04','02_Research/A4/v001/EXHIBITS/A5a_criteria.csv','A3-REQ-01–08','Eight held profiles, A4-CLM-002/003/007/018/019'),('I05','02_Research/A4/v001/EXHIBITS/E4.1_rights.csv','R1–R9','Minimum proof'),('I06','02_Research/A4/v001/EXHIBITS/E4.2_mechanisms.csv','M00–14','Mechanism definitions'),('I07','02_Research/A4/v001/EXHIBITS/E4.1_color.csv','All rows, A4-CLM-016, A4-ASM-008','Static color sensitivity'),('I08','02_Research/A2/v001/EXHIBITS/E3.4_substitution.csv','A2-SW-01–04','Separate component and architecture release'),('I09','05_Quality_Control/Inputs_v001/A2_E3.1.csv','A1-R001,009,014,017,039','Rights history and unidentified buyers'),('I10','05_Quality_Control/Release_A5a_B4b_v001/A5a/treatments.csv','W4-R01–10','Use restrictions'),('I11','02_Research/A4/v001/EXHIBITS/E4.1_requirements.csv','priority, contingent_only','Mechanism branches'),('I12','02_Research/A3/v001/EXHIBITS/E3.7_capacity.csv','A3-FAB-001–041','Historical pool cross-check'),('I13','02_Research/A5a/v001/MODELS/paths.psv','All proposal rows','A5a judgments only'),('I14','02_Research/A5a/v001/MODELS/build.py','Counts and static arithmetic','Reperform from source keys'),('I15','02_Research/A5a/v001/MODELS/queue.psv','Records to test','Conditional order of review')]:
 src(k,dict(issuer='InnoLight DD project',title=p.split('/')[-1],source_type='Project analytical / administrative',publication_date='2026-12-20',event_date='2026-12-20',reporting_period='Method only. Public cutoff 2026-12-19',url='',local_path=p,page_or_section=loc,origin_source_ids='v001',use='INTERNAL',limits='No later market fact.',evidence=ev,sha256=next((x['sha256'] for x in read('INPUTS.csv') if x['path']==p),None) or hashlib.sha256(P('MODELS/'+p.split('/')[-1]).read_bytes()).hexdigest()))
vf='VERIFIED_FACT';si='SUPPORTED_INFERENCE';wh='WORKING_HYPOTHESIS';uk='UNKNOWN';sub='SUBSTANTIATED';co='CONDITIONAL';ins='INSUFFICIENT';no='CONTRADICTED'
claim(1,'I01 I02 I03 I04 I10','The A5a release permits research only. All 22 residuals remain unknown across eight held profiles.',vf,sub,'This does not prove a shortage or adequacy.',loc='A4-D02 and A3_residual',unit='unresolved controls',val=22,per='20 Dec 2026 administrative release')
claim(2,'CN01 CN02 CN03 CN04 CN05 CN06 CN07','Keep supplier development, advances, stocking and management-reported 2026–27 arrangements in the forward plan.',si,co,'Tight inputs coexist with mitigation. No assured delivery floor.',cnt=cl(4))
claim(3,'CN08 CN09 CN10 CN02 I09','Tested proposition — the original Yuanjie preference still secures current laser supply.',si,no,'Any replacement is unknown. Historical purchase evidence is distinct.',ent=who('01'),loc='§3.2 pp.71–72 and p.5 plus I-63',ev='The preference was void from inception. The Ningbo fund position and actual sales are separate.')
claim(4,'CN17 CN18','Reported orders imply more than 28.8 million Shijia 100 mW CW DFB chips as of 30 Nov 2026.',si,sub,'Different periods and flexible customer rights. No netting or attribution.',ent=who('02'),unit='million chips',val='>28.8',ev='>40% × 72 million incremental annual design units, printed pp.7-1-7, 7-1-88.')
claim(5,'NA02 EA02 EA03 JP13 I04','A center-wavelength rating cannot underwrite the full dual FR4 set.',si,co,'Exact minimum by color and reference plane remains unknown.',ev='A8 describes >100 mW at 1311 nm and >70 mW across grid. Separate Optoway parts.')
claim(6,'I07 I14','In a four-color example a 100-for-100 exchange restores 100 sets without extra chips.',si,co,'No swap right or realized recovery established.',unit='illustrative sets',val=100,ev='min(10000,10000,10000,10000) minus min(9900,10100,10000,10000).')
claim(7,'NA03 NA23 JP01 JP03 EA01 CN12 CN21 CN22 JP08','Catalog, validation, captive capability and commercial availability imply different 200G EML evidence.',si,co,'An approved driver, package, customer and date are still required.')
claim(8,'NA04 NA05 NA12 NA11 JP08 EA05','Prior purchase and capacity rights make gross expansion unreliable as a measure of available supply.',si,co,'Precedents do not imply exclusivity or a fully booked factory.')
claim(9,'SP01 SP27 JP25 US01 I04','Separate vendors can share upstream exposure. Test Sivers and SemiNex, and trace historical Yuanjie substrate dependence.',si,co,'No claim that any specific two lots overlap.')
claim(10,'SP07 JP10 I05','Some published seller terms could defeat protection precisely under shortage.',si,co,'Illustrative terms only. Check actual contracting entity, governing version and signed overrides.')
claim(11,'JP14 JP15 NA22 SP01 SP10','The cited future ramps do not support first-half 2027 protection on published schedules.',si,co,'Only the named routes fail this diagnostic. Existing routes may work.')
claim(12,'I01 I02 I03 I04 I05 I06 I08 I13 I14 I15','Keep M00. No formal case advances to A5b.',si,co,'Reverse on signed residual, incremental accepted sets, timely feasible rights and value against both comparators.',cnt=cl(8))
claim(13,'I01 I03 I04 CN06 CN07','Accessible approved units, counterparty willingness and incremental economics at a specific order remain unknown.',uk,ins,'Requires internal records. No zero imputation.')
claim(14,'I04 I05 I06 I11 SP09 SP10 SP15 SP16 SP19 SP20','M07/M08 require a proven upstream process failure and enforceable conversion into released output.',si,co,'M02 remains the comparator. IP ownership, a licence or a wafer alone cannot deliver a complete set.')
claim(15,'RG01 RG02 RG03 RG04 JP26 JP27','Screen shipment, technology release and investment rights separately.',si,co,'Historic reference texts only. Refresh all applicable rules, parties and end uses with counsel.')
claim(16,'I04 I07 I14','Complete-set benefit is capped by the scarcest required input and any independent limit.',si,co,'Arithmetic is illustrative. No live coverage, timing, yield or cash model.')
claim(17,'CN08 CN10 JP24 JP25 NA16','Historic buying, an indirect supply chain and a competitor disclosure have different implications for overlap.',si,sub,'Recheck seller legal entity, ultimate source and code. No entitlement.')
claim(18,'I04 I13 I14 I15','Eight paths across five parents retain a conditional case for records checks before the incremental test.',si,co,'Ordinal review order only, not a supplier recommendation.',unit='paths',val=8)
claim(19,'CN11 CN12 CN13 CN14 CN15','Yuanjie is a stronger first check for current CW than for 200G EML.',si,co,'Reorder for released EML lots or if all CW deliveries are in baseline.',ent=who('01'))
claim(20,'NA05 NA06 NA22','Check Lumentum successor obligations and competing rights before relying on any new reservation.',si,co,'Merger agreement is not completed control or a bar to ordinary purchases.',ent=who('09'))
for j,(k,r) in enumerate(O.items(),101):
 if r['use']=='BASE':
  ent=join(who(n) for n,g in G.items() if k in g['evidence'].split()) or 'Context'
  claim(j,k,'Record states or describes — '+r['evidence'],vf,sub,r['limits'],ent,'Public record only',r['page_or_section'],per=r['reporting_period'])
def assumption(i,name,definition,value,unit,why,refs,cc,typ='MODEL_ASSUMPTION'):
 ASM.append(dict(assumption_id=asm(i),assignment_id='A5a',model_id='A5a-M01',input_name=name,definition=definition,scenario_id='Diagnostic only',value=value,low='Unknown' if value=='Unknown' else 'n/a',high='Unknown' if value=='Unknown' else 'n/a',unit=unit,currency='n/a',period='2027–31 planning window unless stated',geography='Route specific',source_ids=ids(refs),claim_ids=cl(cc),input_class=typ,rationale=why,unknown_reason='Buyer schedule, terms and release absent' if value=='Unknown' else 'Static test only',sensitivity='Change matching data and reapply all gates',version='v001',review_status='PROVISIONAL',dependent_outputs='E5.1–3'))
assumption(1,'Urgency test','First two full calendar quarters after cutoff. Actual freeze may be earlier.','H1 2027','calendar','Exclude reliance on later ramps in a near-term test only','I04 I11',11)
assumption(2,'Engineering cases','DR8 CW 8/4/2. Dual FR4 CW 8/4/4 across four colors. EML 8 at 1.6T or 4 at selected 800G.','ENG_DN/REF/UP','active sites per endpoint','Engineering cases independent from market volume','I04',5)
assumption(3,'Signed exposure','D minimum minus maximum credible SQ, floored at zero.','Unknown','accepted units by bin/week','No firm orders supplied','I03 I05',13,uk)
assumption(4,'Allocable floor','Enforceable, released and on-time intersection on the same lot net of earlier claims and duplicate stock.','Unknown','good units per bin/week','No unallocated supply series','I05',13,uk)
assumption(5,'Ordinal gate','P and C continue conditionally. F excludes tested path. U parks. No score.','P/C/F/U','status','Stage integrity and explicit scope','I13 I14',12)
assumption(6,'Set sensitivity','Start 9900/10100/10000/10000 approved emitters. One per color per set, no losses or spares.','10000','hypothetical order sets','A4-ASM-008 teaching case. Independent rows.','I07',6)
assumption(7,'Independent limit','Additional A5a stress restores the mix but constrains final accepted test output.','9950','sets per build','Illustrate a competing bottleneck. Not a forecast.','I14',16)
assumption(8,'Rights and interest','Every new mechanism and commercial incentive is a hypothesis pending agreement.','Unknown','signed terms','No outreach or authority','I01 I05 I06',13,wh)
assumption(9,'Review order','Within profile prioritize grade-specific evidence, credible historical supply, then ability to resolve overlap. Equal bands permit parallel checking.','1/2/3','ordinal check band','No cross-profile aggregation or inferred deal preference','I15',18)
assumption(10,'Incremental value','Both differences versus M00 and best timely alternative must be strictly positive after costs, recovery and downside tests.','Unknown','CNY million, nominal group cash','Cash underwriting withheld','I02 I05 I10',12,uk)
# Mechanism and regulatory constraints are cumulative.
risk={
'01':'Validate domestic end site, foreign inputs and export route if shipped abroad. No nominee attribution.',
'02':'Trace country of final assembly and competing cancellation notices before reallocating a slot.',
'03':'Verify current issuer and site permits, export leg and common wafer or sorter dependencies.',
'04':'Check Chinese seller, relevant overseas fab controls, competing module business and non-use covenants.',
'05':'Map France and EU licensing, tool lease, retained IP scope and new transferor before any data access.',
'06':'Verify Japanese component export, Thai test leg and consent to any site move. Review FEFTA separately for investment.',
'07':'Verify current exporter, origin, destination and end use. FEFTA screening is separate from die purchase.',
'08':'Identify Japan or other affiliate, Vietnam processing and actual sale terms. Treat FEFTA separately.',
'09':'Screen US, Japan and partner manufacturing, technical release and merger consents separately. Check assignment.',
'10':'Identify US or Swedish line, final customer, process release and captive allocation claims.',
'11':'Resolve US or Singapore origin, seller succession and controlled technology content.',
'12':'Test US export and technology access. Limit order data shared with a named competitor.',
'13':'UK process transfer, end use, subcontractor origin and partner background IP require checks.',
'14':'Verify US export path, new-site approval, upstream performance and force majeure override.',
'15':'Check Dutch and EU transfer, foundry eligibility and separate GF background IP.',
'16':'Identify UK, US or Taiwan reactor, recipe access, information barriers and any MACOM consents.',
'17':'Screen US licence, process disclosure and Taiwan group and third-party epi obligations.',
'18':'Confirm Taiwan seller, actual wafer producer, final end use and component site release.',
'19':'Check Taiwan transfer, downstream IDM release, senior performance obligations and export permissions.',
'20':'Check Taiwan production and technical release, client separation, subcontractor IP and qualification.',
'21':'Korean end-use and technology checks. Confirm pledge status and limits on sharing rival build data.',
'22':'Test named PRC export permit, destination and alternate domestic leg separately. Check US parent nexus.',
'23':'Assess Japan classification and any foreign participation on new facts. Substrate mismatch binds first.',
'24':'Verify Canadian federal access, contracting authority, end-use, design-data and process transfer controls.'}
def regs(n):
 a={'05':'RG03 RG01','06':'JP26 JP27','07':'JP26 JP27','08':'JP26 JP27','09':'RG04 RG02','10':'RG04 RG03 RG02','11':'RG04','12':'RG04','14':'RG04','15':'RG03','16':'RG04','17':'RG04','22':'RG01 RG04','23':'JP26 JP27'}
 return a.get(n,'RG01' if int(n)<=4 else '')
rights={'M01':'Amend the existing schedule for a dated per-color exchange. Verify contract, notice period and replacement priority.','M02':'Name alternate site, independent process, final customer release, good-bin quantities and physical backup.','M03':'Capped callable band by week and accepted grade with shock priority, minimum flexibility and costed exit.','M04':'Short expiring reservation with exercise cutoff, named grade and backup before ship date, refund and cover costs.','M07':'Milestone JDA or licence, permitted field, background and improvements, change rights, data and separate output covenant.','M08':'Recipe and mask title, dedicated starts, yield acceptance, data, portability, repeat run and good-output delivery rider.'}
alt={'1':'M00 accepted inventory and calls, then M01 same-code adjustment or an already approved M02 route.','2':'M00 current buffer or existing swap, then M01 rebalance before incremental M02 or M04.','3':'M00 current call or M01 expedite, then M02 alternate. For repeats test M02+M03 vs M09 bridge.','4':'M00 trace shared roots. M02 independent approved IDM before M07 or M08. No second loss.'}
arch={'M01':'Mix amendment','M02':'Merchant qualification','M03':'Callable supply','M04':'Dedicated capacity','M07':'JDA / device or process IP','M08':'Licensed foundry'}
stage=['Technical fit','Time and availability','Potential rights','Regulatory and competitive','Increment over SQ and ALT']
df=['Dated specification fits the device family or shared process. Customer release remains separate.','Approved usable lot by the actual freeze and need date, after prior claims.','Binding priority, technical scope, physical cure, capped price, continuity and exit verified.','Parties, approvals, permitted data, competitive separation and end use cleared.','Signed gap and positive timely benefit vs both comparators with R9 proven.']
dc=['Credible platform but specification or process step unresolved.','Operating supply or service in the relevant family. No proof of a timely free bin.','Merchant offer, contract or technical precedent supports testing this form only.','Traceable ordinary purchase route with identifiable checks. No affirmative clearance.','Bounded positive residual and additional released outcome plausible, final terms open.']
du=['No dated product-family evidence or just a portfolio.','Catalog, preproduction claim, captive status or no timing evidence for family.','No reliable indication of this mechanism or permission.','Unresolved access, seller, first-order conflict or technology-transfer threshold.','No matched positive order and disjoint baseline.']
dfail=['Wrong interface, material or rate for tested use.','Cited ramp starts after explicit illustrative window.','Express terms defeat the protection as tested.','Identified prohibition or unresolved veto that rules out this route by freeze.','No extra profitable outcome or dominated by feasible comparator.']
rev=['Verify actual grade, architecture and test plane. Reopen a mismatch only on a different specification.','Verify accepted unbooked lots and latest safe arrival. Replace late routes only with earlier evidence.','Obtain authorized written priority, uninterrupted supply, cover, technical permissions and successor terms.','Confirm seller, site, item classification, ultimate customer, permits, conflicts and information barriers.','Require signed bounds, additional complete sets through the binding step, timing and net advantage over M00 and best timely alternative.']
definitions=[dict(gate='G'+str(i+1),stage=stage[i],PASS=df[i],CONDITIONAL=dc[i],FAIL=dfail[i],UNKNOWN=du[i],reversal=rev[i],claim_ids=cl(12),source_ids=ids('I04 I05 I13 I14'),assumption_ids=asm(5)) for i in range(5)]
write(E/'E5.2_definitions.csv',definitions)
S={'P':'PASS','C':'CONDITIONAL','F':'FAIL','U':'UNKNOWN'}
def cm(keys):
 return join([cl(101+list(O).index(k)) for k in keys.split() if k in O]+[cl(1),cl(12),cl(13)])
def string(k):return join(asm(i) for i in k)
def addkeys(*s):return ' '.join(dict.fromkeys(' '.join(s).split()))
routes=[];gates=[];reg=[];mx=[];reasons=[]
for j,r in enumerate(paths,1):
 n=r['n'];g=G[n];pr=PR[rid(r['profile'])];m=r['mechanism'];ps=pid(j);sc=r['ratings'];k=addkeys(r['source_keys'],regs(n))
 assert len(sc)==5 and all(v in S for v in sc)
 assert all(O[x]['use']=='BASE' for x in k.split())
 ci=cl(300+j);a=string([1,2,3,4,5,8,10]);cid=ci+'|'+cm(k);sid=ids(k+' I03 I04 I05 I06 I08 I11 I13')
 claim(300+j,k+' I03 I04 I05 I06 I13',g['name']+' • '+r['object_tested']+' — '+m+' screen '+sc+'.',si,no if 'F' in sc else (co if sc[:4].count('U')==0 else ins),g['principal_conflict_and_reversal'],who(n),pr['requirement_id']+' / '+ps,ps+' in E5.2_gates.csv and public locators',cl(13),ev=' / '.join(r[x] for x in ['tech_reason','time_reason','rights_reason','feasibility_reason']))
 st=next(i for i,v in enumerate(sc) if v in 'FU')
 notes=[r['tech_reason'],r['time_reason'],r['rights_reason'],r['feasibility_reason'],'Unknown signed residual and additional accepted sets. '+pr['baseline_to_subtract']+'.']
 state='EXCLUDE TESTED PATH' if 'F' in sc else ('INTERNAL CHECK ONLY' if st==4 else 'PARK')
 ar=arch[m] if r['profile']!='4' or m!='M02' else 'Upstream via approved IDM'
 routes.append(dict(path_id=ps,counterparty_id=who(n),name=g['name'],parent_requirement='A-REQ-001',requirement_id=pr['requirement_id'],control_ids=pr['control_ids'],route_ids=pr['route_ids'],mechanism_id=m,archetype=ar,site_or_pool=r['site_or_pool'],object_tested=r['object_tested'],minimum_technical_test=pr['technology'],time_limit=pr['timing'],rights_required=rights[m],minimum_tests='R1–R9',comparator=alt[r['profile']],cutoff='2026-12-19',actual_approved_lot='Unknown',free_qualified_units='Unknown',earliest_innolight_receipt='Unknown',interest='Unknown',trade_review=risk[n],disposition=state,reason_first_stop=notes[st],rating_string=sc,first_stop='G'+str(st+1),claim_ids=cid,source_ids=sid,assumption_ids=a))
 for h,v in enumerate(sc):
  gates.append(dict(path_id=ps,counterparty_id=who(n),name=g['name'],requirement_id=pr['requirement_id'],gate='G'+str(h+1),stage=stage[h],status=S[v],entered_in_funnel='YES' if h<=st else 'NO',first_stop='YES' if h==st else 'NO',evidence_reason=notes[h],reversal_test=rev[h]+' '+[pr['technical_rights'],pr['timing'],rights[m],risk[n],pr['kill']][h],locator_keys=' '.join(k.split()) if h!=4 else 'I03 I04 I05 I11',claim_ids=cid,source_ids=sid,assumption_ids=a))
for n,g in G.items():
 rr=[x for x in routes if x['counterparty_id']==who(n)]
 k=addkeys(g['evidence'],regs(n));assert all(O[x]['use']=='BASE' for x in k.split())
 assert rr
 v={y:g[y] for y in g if y not in ['n','evidence']}
 claim(400+int(n),k+' I04 I05',g['name']+' may have an incentive to '+g['supplier_incentive_hypothesis'][0].lower()+g['supplier_incentive_hypothesis'][1:],wh,co,g['principal_conflict_and_reversal'],who(n),'Bilateral hypothesis',cnt=cl(13),ev=g['channel_commitments'])
 reg.append(dict(counterparty_id=who(n),**v,parent_requirement='A-REQ-001',requirement_ids=join(x['requirement_id'] for x in rr),path_ids=join(x['path_id'] for x in rr),archetype=join(x['archetype'] for x in rr),mechanism_ids=join(x['mechanism_id'] for x in rr),rights_to_test=join(x['rights_required'] for x in rr),trade_review=risk[n],installed_matched_units='Unknown',operating_matched_units='Unknown',saleable_matched_units='Unknown',uncommitted_matched_units='Unknown',innolight_qualified_units='Unknown',earliest_approved_receipt='Unknown',willingness='Unknown',ultimate_owner_if_not_identified='Unknown',formal_shortlist='NO',claim_ids=join([cl(400+int(n))]+[x['claim_ids'].split('|')[0] for x in rr]+cm(k).split('|')),source_ids=ids(k+' I03 I04 I05 I06 I09 I13'),assumption_ids=string([1,2,3,4,5,8])))
write(E/'E5.1_register.csv',reg);write(E/'E5.1_paths.csv',routes);write(E/'E5.2_gates.csv',gates)
check=[x for x in routes if x['disposition']=='INTERNAL CHECK ONLY']
assert sorted(x['path_id'] for x in check)==sorted(pid(x['path']) for x in queue) and len({x['counterparty_id'] for x in check})==5
for q in queue:
 r=routes[int(q['path'])-1];g=G[r['counterparty_id'][-2:]]
 mx.append(dict(requirement_id=r['requirement_id'],profile=PR[r['requirement_id']]['focus'],check_band=int(q['rank']),name=g['name'],counterparty_id=r['counterparty_id'],path_id=r['path_id'],mechanism=r['mechanism_id'],object=r['object_tested'],comparative_reason=q['comparison'],time=paths[int(q['path'])-1]['time_reason'],right_and_best_alternative=q['right_and_alternative'],incremental_status='Unknown. Test after '+PR[r['requirement_id']]['baseline_to_subtract'].lower(),regulatory_constraint=r['trade_review'],strongest_objection=q['countercase'],future_A5b_test_only=q['evidence_to_reopen'],formal_shortlist='NO',claim_ids=r['claim_ids']+'|'+cl(18),source_ids=r['source_ids']+'|'+key('I15'),assumption_ids=r['assumption_ids']+'|'+asm(9)))
write(E/'E5.3_matrix.csv',mx)
qset={r['path_id'] for r in mx}
write(E/'E5.3_parked.csv',[{k:v for k,v in x.items() if k in 'path_id name counterparty_id requirement_id mechanism_id object_tested site_or_pool disposition reason_first_stop first_stop rating_string claim_ids source_ids assumption_ids'.split()}|dict(strongest_objection=G[x['counterparty_id'][-2:]]['principal_conflict_and_reversal'],reopen=gates[(int(x['path_id'][-2:])-1)*5+int(x['first_stop'][-1])-1]['reversal_test']) for x in routes if x['path_id'] not in qset])
# Same surviving path required throughout. Do not mix strengths across sites.
def grp(x,mode):
 return x['path_id'] if mode=='Path' else x['counterparty_id']+(' / '+x['requirement_id'] if mode=='Parent-profile' else '')
funnel=[];full=[];trace=[]
for mode in ['Parent','Parent-profile','Path']:
 for shadow in (False,True):
  a=routes.copy()
  for i,t in enumerate(stage):
   groups=collections.defaultdict(list)
   for x in a:groups[grp(x,mode)].append(x)
   hist=collections.Counter();carry=[]
   for ent,v in groups.items():
    code=next(c for c in 'PCUF' if any(x['rating_string'][i]==c for x in v))
    hist[code]+=1
    if not shadow:
     trace.append(dict(basis=mode,unit_id=ent,gate='G'+str(i+1),status=S[code],entering_paths=join(x['path_id'] for x in v),continuing_paths=join(x['path_id'] for x in v if x['rating_string'][i] in 'PC') or 'None',claim_ids=cl(18),source_ids=ids('I13 I14'),assumption_ids=asm(5)))
     carry.extend(x for x in v if x['rating_string'][i] in 'PC')
   p,c,u,f=[hist[z] for z in 'PCUF'];e=len(groups);assert p+c+f+u==e
   row=dict(basis=mode,gate='G'+str(i+1),stage=t,entry=e,reviewed=e,passed=p,conditional=c,failed=f,unknown=u,pass_or_conditional=p+c,reconciliation=e-(p+c+f+u),exclusion=dfail[i],park_reason=du[i],claim_ids=cl(18),source_ids=ids('I03 I04 I13 I14'),assumption_ids=asm(5))
   if not shadow:
    if i:assert e==funnel[-1]['pass_or_conditional']
    funnel.append(row);a=carry
   else:full.append(row)
  if not shadow:assert not a
write(E/'E5.2_funnel.csv',funnel);write(E/'E5.2_full_review.csv',full);write(E/'E5.2_members.csv',trace)
for x in funnel:print(x['basis'],x['gate'],*[x[u] for u in 'entry passed conditional failed unknown pass_or_conditional'.split()])
out=[]
for k,r in PR.items():
 v=[x for x in routes if x['requirement_id']==k];j=int(k[-2:]);watch={5:('Yuanjie / SEDI','CN12 JP09'),6:('OE Solutions / SemiNex','EA09 SP06'),7:('Existing internal capability / Sumitomo','CN02 JP06'),8:('Yuanjie / Source Photonics','CN12 CN21')}.get(j,('See matched paths',''))
 out.append(dict(**{a:b for a,b in r.items() if a not in ['claim_ids','assumption_ids']},hold='HOLD',mode='Conditional screen' if j<=4 else 'Observation only. Excluded from funnel.',parents=len(set(x['counterparty_id'] for x in v)),paths=len(v),internal_check_paths=sum(x['path_id'] in qset for x in v),observation=watch[0],inherited_claim_ids=r['claim_ids'],claim_ids=cl(1)+'|'+cl(12),source_ids=ids(('I01 I04 I05 I08 I11 '+watch[1]).strip()),assumption_ids=string([1,2,5])+'|'+r['assumption_ids']))
write(E/'E5.1_profiles.csv',out)
stress=[]
for i,(label,a,b,c,d,cap) in enumerate([('No change',0,0,0,0,10000),('Add surplus B',0,100,0,0,10000),('Add 25 each',25,25,25,25,10000),('Add scarce A',100,0,0,0,10000),('Exchange B for A',100,-100,0,0,10000),('Exchange with binding test cap',100,-100,0,0,9950)]):
 colors=[9900+a,10100+b,10000+c,10000+d];before=min(9900,cap);after=min(*colors,cap)
 stress.append(dict(case_id='A5a-T0'+str(i+1),test=label,delta_A=a,delta_B=b,delta_C=c,delta_D=d,available_A=colors[0],available_B=colors[1],available_C=colors[2],available_D=colors[3],total_emitters=sum(colors),order_sets=10000,test_cap_sets=cap,before=before,after=after,incremental_sets=after-before,uncovered_sets=10000-after,actual_right='Unknown',origin='A4 static replication' if i<5 else 'A5a additional stress',claim_ids=cl(6)+'|'+cl(16),source_ids=ids('I07 I14'),assumption_ids=string([6]+([7] if i==5 else []))))
assert [x['incremental_sets'] for x in stress]==[0,0,25,100,100,50]
write(E/'E5.3_sets.csv',stress)
write('CLAIMS.csv',CLA);write('SOURCES.csv',SRC);write('ASSUMPTIONS.csv',ASM)
print('Rows',len(SRC),len(CLA),len(ASM),len(gates))
