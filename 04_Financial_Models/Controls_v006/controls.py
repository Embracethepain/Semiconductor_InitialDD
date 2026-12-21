"""C3-M02 v002. Pure diagnostics for C4 and subsequent reconciliation, no approval function."""
from decimal import Decimal
from itertools import combinations
from math import isfinite

SEQUENCES={'NONE':'Neither','A_ONLY':'A','B_ONLY':'B','A_THEN_B':'AB','B_THEN_A':'AB','JOINT':'AB'}

def number(x):
    return type(x) in (int,float) and isfinite(x)

def clock(start, finish, review_lead, constraints):
    """Use one normalized timeline per test. Constraints are (binding time, remaining downstream lead)."""
    if (not constraints or any(not number(x) for x in (start,finish,review_lead))
        or finish < start or review_lead < 0 or any(not number(f) or not number(l) or l<0 for f,l in constraints)):
        return None,None,'HOLD_UNKNOWN'
    decision=min(f-l for f,l in constraints)
    opening=decision-review_lead
    if start>opening or finish>decision:
        return decision,opening,'STOP_LATE'
    return decision,opening,'TIME_ONLY'

def evidence_screen(gate, records):
    """Check selected conditions only. Records are synthetic booleans. Missing evidence always holds."""
    needs={'G3':{'G2','laser_rights','recipient_IP_expiry','protocol','quality','budget','legal'},
           'S3':{'S2','packet','planning_permission','capacity'},
           'S4':{'S3','new_bench_authority','customer','protocol','funding','capped_loss','sample'}}
    if gate not in needs or any(records.get(k) is not True for k in needs[gate]):
        return 'HOLD'
    if gate=='S4' and records.get('G09') is not True:
        return 'SEPARATE_LEARNING_REVIEW' if records.get('learning_approval') is True else 'HOLD'
    return 'EVIDENCE_ONLY'

def slot_test(sequence, windows):
    """Each file has (file, shared staff or facility token, start, end). Protect mandatory slots too."""
    if sequence not in SEQUENCES or not windows:return 'HOLD'
    files={f for f,_,_,_ in windows if f!='BASE'}
    if files!=set(SEQUENCES[sequence]) or any(t in ('',None,'Unknown') or not number(s) or not number(e) or s>=e for f,t,s,e in windows):
        return 'HOLD'
    if any(t==v and max(s,a)<min(e,b) for (_,t,s,e),(_,v,a,b) in combinations(windows,2)):
        return 'CONFLICT'
    if sequence in ('A_THEN_B','B_THEN_A'):
        if max(e for f,t,s,e in windows if f==sequence[0])>min(s for f,t,s,e in windows if f==sequence[-1]):
            return 'OUT_OF_ORDER'
    return 'SLOTS_ONLY'

def cash_check(sequence, entries, signed=False):
    """One scenario/path/sequence at a time. One outlay per invoice, one owner, one allocation and one displaced flow.
    A return value is an arithmetic subtotal in CNY. It cannot validate benefit, capacity or ranking.
    """
    if sequence not in SEQUENCES or signed is not True or not entries:return None
    seen={k:set() for k in ('invoice','event','displacement')}
    total=Decimal(0)
    for x in entries:
        fields=('revision','payer','date','owner','invoice','event','currency','path','scenario')
        if any(not isinstance(x.get(k),str) or x[k].strip().lower() in ('','unknown') for k in fields):return None
        if x.get('sequence')!=sequence or (x['scenario'],x['path'])!=(entries[0]['scenario'],entries[0]['path']):return None
        if x['path'] not in ('SQ','ALT','INIT') or x['scenario'] not in ('DN','REF','UP'):return None
        vals=[x.get(k) for k in ('cash_cny','lost_cny')]
        weights=x.get('weights')
        if not weights or not all(number(v) and v>=0 for v in [*vals,*weights]):return None
        if sum(Decimal(str(v)) for v in weights)!=1:return None
        if x.get('already_in_path') is not False:return None
        if x['lost_cny'] and (not x.get('displacement') or x.get('displacement')=='Unknown'):return None
        for key in seen:
            if key=='displacement' and not x['lost_cny']:continue
            val=x[key].strip().casefold()
            if not val or val in seen[key]:return None
            seen[key].add(val)
        total+=sum(Decimal(str(v)) for v in vals)
    return total
