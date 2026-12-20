"""B3-M01. Static decision thresholds, not a financial forecast. Python 3 standard library."""
from datetime import date
from decimal import Decimal as D, getcontext
from pathlib import Path
import csv
getcontext().prec=34
out=Path(__file__).parent
def write(name,rows):
    with open(out/name,'w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
def schedule():
    years=range(2027,2032)
    rows=[]
    for pct in [8,10,12,15]:
        r=D(pct)/100
        days={y:(date(y,12,31)-date(2026,12,19)).days for y in years}
        df={y:(1+r)**(-D(days[y])/365) for y in years}
        for start in years:
            # Positive unit of upfront incremental cost at t0. No commercial values.
            k=1/sum(df[y] for y in years if y>=start)
            annual={y:k if y>=start else D(0) for y in years}
            assert abs(sum(df[y]*annual[y] for y in years)-1)<D('1e-28')
            rows.append(dict(test_id=f'B3-T{pct:02}-{start}',rate_pct=pct,first_year=start,
                **{f'days_{y}':days[y] for y in years},**{f'DF_{y}':f'{df[y]:.10f}' for y in years},
                upfront_cost_normalization='1.000000',**{f'FCFF_{y}_per_cost':f'{annual[y]:.8f}' for y in years},
                annual_break_even_per_cost=f'{k:.8f}',uplift_vs_2027_pct=f'{(k*sum(df.values())-1)*100:.3f}',
                unit='CNY m annual differential FCFF per CNY m incremental t0 cost',scenario='DN|REF|UP independent sensitivity',
                assumption_ids='B3-ASM-005|B3-ASM-006',claim_ids='B3-CLM-024|B3-CLM-029',source_ids='B3-CTL-5',
                status='Threshold only. Fixed five year boundary. Pre-start zero only in timing experiment.'))
    write('timing.csv',rows)
def static():
    rows=[]
    for hot in (1,2):
        for case,part,n,power in [('K2','A03 peer',2,18),('K3','A04 peer',1,29.5),('K4','P03 candidate',1,None)]:
            count=2*n*hot
            rows.append(dict(test_id=f'{case}-{hot}',mode='M03',client='2×400GE',Gbps_per_direction=800,km=100,endpoints=2,hot_paths=hot,
                module_positions=count,part=part,ceiling_W_per_unit=power if power else 'Unknown',module_only_ceiling_W=count*power if power else 'Unknown',
                new_units='Unknown',buyer_savings='Unknown',inherited_ids='B2-ASM-003|B2-ASM-005|B2-ASM-011',assumption_ids='B3-ASM-004',claim_ids='B3-CLM-026',
                source_ids='B3-CTL-4|B1-S43|B1-S19',status='Static reference. No service equivalence or buyer acceptance established.'))
    write('static_cases.csv',rows)
def gates(states):
    """G01–09 in order. Even independent reconciliation does not authorize spending."""
    if len(states)!=9 or not set(states)<=set('PUF'):
        raise ValueError('Nine entries required. P pass, U unresolved, F failure.')
    if 'F' in states:
        return 'EXCLUDE'
    if 'U' in states:
        return 'HOLD'
    return 'ELIGIBLE FOR REVIEW'
def run_tests():
    assert gates('U'*9)=='HOLD'
    for i in range(9):
        assert gates('P'*i+'F'+'U'*(8-i))=='EXCLUDE'
        assert gates('P'*i+'U'+'P'*(8-i))=='HOLD'
    assert gates('P'*9)=='ELIGIBLE FOR REVIEW'
    assert (date(2027,12,31)-date(2026,12,19)).days==377
    assert (date(2032,1,1)-date(2027,1,1)).days*24==43824
if __name__=='__main__':
    run_tests()
    schedule()
    static()
    print('PASS • 20 timing thresholds, 6 fixed engineering cases and hard-gate logic')
