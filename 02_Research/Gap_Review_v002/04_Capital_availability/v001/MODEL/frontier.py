"""Exact rational capacity along a specified payment mix. No connection to banks.
Run python MODEL/frontier.py for the supplied evidence status. Input constraints
are precomputed by payer and event per METHOD.md. No authentication or release."""
from fractions import Fraction as R
from datetime import date
from pathlib import Path
import csv,sys
D0=date(2026,12,19)
D13=date(2027,3,20)
cols='state lane time_local sequence kind proof_id slack a b'.split()
kinds={'floor','gross','loss','authority','route','purpose','bank','consent','tail','completeness'}
def solve(rows,w,quantum):
    # Amounts A=w*z, B=(1-w)*z in one common quote unit at locked settlement rates.
    if not rows:return {'result':'unresolved','first_missing':str(D0),'reason':'No signed low and cap records supplied'}
    w,quantum=R(w),R(quantum)
    if not 0<=w<=1 or quantum<=0:raise ValueError('invalid allocation or total payment increment')
    coverage={}; bounds=[];bad=[];ids=set();short=[]
    for r in rows:
        key=(r.get('state'),r.get('lane'));stamp=r.get('time_local','')
        if any(str(r.get(k,'')).strip().lower() in {'','none','unknown','n/a'} for k in cols):
            bad.append(stamp or str(D0));continue
        d=date.fromisoformat(stamp[:10]);kind=r['kind'];uniq=(*key,stamp,int(r['sequence']),kind)
        if uniq in ids or kind not in kinds or d<D0:raise ValueError('Check duplicate, date or kind '+str(uniq))
        ids.add(uniq)
        s,ca,cb=(R(r[k]) for k in ['slack','a','b'])
        # Nonnegative adverse coefficients only. Do not rely on new revenues to cure baseline.
        if min(ca,cb)<0:raise ValueError('Rebuild non-monotone path separately')
        c=w*ca+(1-w)*cb
        strict=kind=='floor' and d<=D13
        seen=coverage.setdefault(key,set());seen.add(kind)
        if kind=='tail' and d>=date(2034,1,1):seen.add('final_tail')
        if kind=='floor':
            if d==D0:seen.add('inception')
            if d<=D13:seen.add('W'+str(max(1,((d-D0).days+6)//7)))
            seen.add('M'+str((d.year-2026)*12+d.month-12))
        if s<0 or (strict and s==0):short.append((stamp,str(uniq),str(s)))
        if c>0:bounds.append((s/c,strict,stamp,str(uniq)))
    all_required=kinds|{'inception','final_tail'}|{'W'+str(i) for i in range(1,14)}|{'M'+str(i) for i in range(61)}
    missing={str(k):sorted(all_required-v) for k,v in coverage.items() if all_required-v}
    states={k[0] for k in coverage}
    lanes={k[1] for k in coverage}
    for state in states:
        for lane in lanes:
            if (state,lane) not in coverage:missing[str((state,lane))]=['entire lane missing in state']
    if short:return {'result':'baseline fails on supplied rows','first_observed_failure':min(short),'gaps':bool(missing or bad)}
    if missing or bad or not bounds:return {'result':'unresolved','coverage_gaps':missing,'missing_values':bad,'reason':'Incomplete support or no finite constraint'}
    edge=min(x[0] for x in bounds);tied=[x for x in bounds if x[0]==edge]
    open_edge=any(x[1] for x in tied)
    count=edge//quantum
    if open_edge and count*quantum==edge:count-=1
    z=count*quantum
    return {'result':'conditional arithmetic only','supremum':str(edge),'exclusive':open_edge,'first_binding_constraint':min(x[2:] for x in tied if x[1]==open_edge),'quantized_total':str(z),'first':str(z*w),'second':str(z*(1-w))}
def load(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
if __name__=='__main__':
    data=load(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('CONSTRAINT_INPUT.csv'))
    print(solve(data,sys.argv[2] if len(sys.argv)>2 else '1',sys.argv[3] if len(sys.argv)>3 else '1'))
