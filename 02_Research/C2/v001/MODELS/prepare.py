"""Run from v001. Pass the temporary build directory as the sole argument."""
import csv,json,sys
from pathlib import Path
E='EXHIBITS/'
tmp=Path(sys.argv[1])
roles='SP PO PR TE QU SA CD FI LE OP BU RA'.split()
def read(path):
 with open(path,encoding='utf-8-sig') as file:return list(csv.DictReader(file))
specs=[
('Activities','E14.4_data','C1_activity phase business_requirement likely_function_proposed deliverable_and_fallback upstream_record_ids capability_ids','Activity|Stage|Business test|Proposed lead|Return or stop|Record IDs|Skills',[14,16,36,28,44,33,23]),
('Rights','E14.5_data','right_id decision '+' '.join(x for x in roles)+' clearance_or_reserved_body deadline_or_stop','ID|Decision|'+'|'.join(x for x in roles)+'|Required authority|Stop rule',[14,31]+[5.6]*12+[49,37]),
('Roles','E14.5_roles','code function boundary','Code|Function or proposed role|Limit of authority',[14,38,90]),
('Options','E14.5_options','model_id structure fit advantage strongest_objection reversal disposition','ID|Model|When useful|Benefit|Challenge|What changes the choice|Position',[11,29,30,33,35,48,23]),
('Fit','E14.6_data','capability_id capability activity_ids direct_evidence adjacent_evidence evidence_required support_and_onboarding','ID|Skill|Activities|Direct|Adjacent|Proof required|Learning and support',[12,28,32,14,14,44,44]),
('Hours','E14.4_hours','file line duty proposed_person_hours available_person_hours limit','File|Line|Required work|Proposed hours|Hours available|Treatment',[10,20,45,19,19,42]),
('Claims','CLAIMS','claim_id claim evidence_class inference_status limitations source_ids','Claim|Statement under test|Evidence|Conclusion|Limit|Source IDs',[18,53,28,24,44,43]),
('Sources','SOURCES','source_id issuer title publication_date page_or_section url local_path','Source|Publisher|Document|Publication|Locator|Public URL|Project path',[20,29,39,22,44,46,46])]
model=[]
for name,filename,fields,h,w in specs:
 rr=read(('' if filename in ['CLAIMS','SOURCES'] else E)+filename+'.csv')
 body=[[r[f] for f in fields.split()] for r in rr]
 if name=='Hours':
  for z in body:
   if z[3].isdigit():z[3]=int(z[3])
 model.append([name,h.split('|'),w,body])
(tmp/'book.json').write_text(json.dumps(model))
