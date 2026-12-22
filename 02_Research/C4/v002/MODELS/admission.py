"""C4 v002. Reject incomplete evidence sets. This program never grants authority."""
import re, csv, sys
from pathlib import Path
from datetime import date
from decimal import Decimal
ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('parent','revision','scenario','path','sequence','product','site','payer','comparator','funding','admission','mapping','protocol','index')
def valid(key):
    return isinstance(key,str) and bool(re.fullmatch(r'[A-Z0-9][A-Z0-9._-]{1,63}',key)) and not any(w in key for w in ('MISSING','NO-G09','NONE','UNKNOWN','N/A','PLACEHOLDER','PENDING')) and key not in ('NO','NA','NULL','FALSE','TBD')
def assess(proposal,approved,as_of):
    # The independent index must come from the custodian. A workbook flag is insufficient.
    matching=[r for r in approved if r.get('parent')==proposal.get('parent') and r.get('revision')==proposal.get('revision')]
    if len(matching)!=1:return 'HOLD'
    row=matching[0]
    if any(not valid(proposal.get(k)) or proposal.get(k)!=row.get(k) for k in FIELDS):return 'HOLD'
    if any(row.get(k) is not True for k in ['custodian_checked','current_revision','signed','G01_to_G08','independent_G09','mapping_verified','technical_release','funding_checked']):return 'HOLD'
    if row.get('revoked') is not False:return 'HOLD'
    if not (row['admission'].startswith('G09-') and row['mapping'].startswith('MAP-') and valid(row['mapping'][4:]) and valid(row['admission'][4:])):return 'HOLD'
    if row['scenario'] not in ('DN','REF','UP') or row['sequence'] not in ('B_ONLY','JOINT','A_THEN_B','B_THEN_A'):return 'HOLD'
    if row['path'] in ('M0','M00','SQ',row['comparator']) or row['comparator'] in ('M0','M00','SQ'):return 'HOLD'
    try:
        if not date.fromisoformat(row['valid_from'])<=date.fromisoformat(as_of)<date.fromisoformat(row['first_stop']):return 'HOLD'
    except (ValueError,TypeError,KeyError):
        return 'HOLD'
    return 'CHECKED FOR REVIEW ONLY'
def owner_check(stream,recurring_keys,binding_equivalent,loss,remedies_failed,edges,floor):
    if stream not in ('A','B') or not all(valid(k) for k in recurring_keys):return 'HOLD'
    repeated=len(set(recurring_keys))>=2 or (stream=='B' and binding_equivalent is True)
    if not repeated or loss is not True or remedies_failed is not True:return 'HOLD'
    if len(edges)!=2 or not all(isinstance(z,Decimal) and z.is_finite() for z in [*edges,floor]):return 'HOLD'
    return 'RECONSIDER ONLY' if min(edges)>max(floor,0) else 'HOLD'
def cases():
    register=[]
    def record(label,observed,expected,kind='Synthetic'):
        if observed!=expected:raise AssertionError((label,observed,expected))
        register.append(dict(test=label,evidence=kind,observed=observed,expected=expected,result='PASS',authority='WITHHELD'))
    with (ROOT/'EXHIBITS/E14.12_B_population.csv').open(encoding='utf-8-sig') as file:
        pop=list(csv.DictReader(file))
    assert len(pop)==45 and all(r['G09_release']=='NO' for r in pop)
    for r in pop:
        record(r['opportunity_id'],assess({'parent':r['opportunity_id']},[],'2026-12-19'),'HOLD','Frozen screen, no G09')
    candidate=dict(zip(FIELDS,['OP-01','R1','REF','M1','B_ONLY','SKU-01','SITE-01','PAY-CNY','M2','LADDER-01','G09-OK','MAP-OK','T1','FILE-01'],strict=True))
    locked=dict(candidate,custodian_checked=True,current_revision=True,signed=True,G01_to_G08=True,independent_G09=True,mapping_verified=True,technical_release=True,funding_checked=True,revoked=False,valid_from='2026-12-01',first_stop='2026-12-20')
    def evaluate(p=candidate,rows=None,cut='2026-12-19'):
        return assess(p,[locked] if rows is None else rows,cut)
    record('Synthetic complete package',evaluate(),'CHECKED FOR REVIEW ONLY')
    for key in FIELDS:record('Mismatch '+key,evaluate(dict(candidate,**{key:'ALTERED'})),'HOLD')
    for label,key,value in [('missingLiteral','admission','MISSING'),('negativeAdmissionLiteral','admission','NO-G09'),('missingEquivalenceLiteral','mapping','MISSING'),('prefixedUnknown','mapping','MAP-UNKNOWN'),('missingKey','admission','G09-'),('badSequence','sequence','A_ONLY'),('matchedPlan','comparator','M0')]:
        changes={key:value}
        record(label,evaluate(dict(candidate,**changes),[dict(locked,**changes)]),'HOLD')
    for key in ['custodian_checked','current_revision','signed','G01_to_G08','independent_G09','mapping_verified','technical_release','funding_checked','revoked']:
        record('Broken '+key,evaluate(rows=[dict(locked,**{key:not locked[key]})]),'HOLD')
    record('Duplicate active record',evaluate(rows=[locked,locked]),'HOLD')
    record('Expired',evaluate(cut='2026-12-20'),'HOLD')
    for title,keys,equiv,loss,failed,edge,target in [
        ('Single repeat',['CH1'],False,True,True,2,'HOLD'),('Alias counted twice',['CH1','CH1'],False,True,True,2,'HOLD'),
        ('No measured loss',['CH1','CH2'],False,False,True,2,'HOLD'),('Alternative works',['CH1','CH2'],False,True,False,2,'HOLD'),
        ('Parity',['CH1','CH2'],False,True,True,1,'HOLD'),('Two recurring chains',['CH1','CH2'],False,True,True,2,'RECONSIDER ONLY'),
        ('Binding equivalent',[],True,True,True,2,'RECONSIDER ONLY')]:
        record(title,owner_check('B',keys,equiv,loss,failed,[Decimal(edge),Decimal(3)],Decimal(1)),target)
    return register
if __name__=='__main__':
    tests=cases()
    out=ROOT/'REVIEW/admission_tests.csv'
    if '--write' in sys.argv:
        with out.open('w',encoding='utf-8-sig',newline='') as fp:
            wr=csv.DictWriter(fp,fieldnames=tests[0].keys(),lineterminator='\n')
            wr.writeheader()
            wr.writerows(tests)
    with out.open(encoding='utf-8-sig') as fp:
        assert tests==list(csv.DictReader(fp))
    print(len(tests),'admission and ownership checks. No authorized cases.')
