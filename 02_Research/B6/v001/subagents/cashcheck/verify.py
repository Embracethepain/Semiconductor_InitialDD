"""Reproduce the B6 independent reverse underwriting checks. Standard library only."""
import csv
from datetime import date
from decimal import Decimal as D, localcontext
from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
def table(filename, columns, rows):
    with (folder/filename).open('w',newline='',encoding='utf-8') as f:
        out=csv.writer(f)
        out.writerow(columns.split())
        out.writerows(rows)
def run():
    path=Path(sys.argv[1]) if len(sys.argv)>1 else folder/'B5_reference.csv'
    with path.open(encoding='utf-8-sig',newline='') as f:
        compare=list(csv.DictReader(f))
    lookup={(D(x['rate']),int(x['first_FCFF_year'])):x for x in compare}
    assert len(compare)==len(lookup)==20
    clock=date(2026,12,19)
    years=range(2027,2032)
    days={y:(date(y,12,31)-clock).days for y in years}
    assert list(days.values())==[377,743,1108,1473,1838]
    scale=D(1000000)
    results, links, refs=[],[],[]
    last={}
    for rate in map(D,('0.08','0.10','0.12','0.15')):
        # Discount each dated receipt directly, solving the PV equation by bisection.
        df={y:(1+rate)**(-D(days[y])/365) for y in years}
        initial=None
        prior=None
        for start in years:
            case=lookup[rate,start]
            assert D(case['upfront_CNY_m'])==1
            def pv(c):
                return sum(c*df[y] for y in years if y>=start)-scale
            lo,hi=D(0),scale*4
            assert pv(lo)<0<pv(hi)
            for _ in range(150):
                mid=(lo+hi)/2
                if pv(mid)>0:hi=mid
                else:lo=mid
            if initial is None:initial=mid
            if prior is not None:assert mid>prior
            if start in last:assert mid>last[start]
            last[start]=prior=mid
            growth=mid/initial-1
            fact=sum(df[y] for y in years if y>=start)
            delta=mid-scale*D(case['level_CNY_m_per_year'])
            assert abs(delta)<D('1e-22') and abs(D(case['PV_factor'])-fact)<D('1e-28')
            assert abs(growth-D(case['increase_vs_2027']))<D('1e-28')
            assert abs(pv(mid))<D('1e-32')
            refs.append([case[k] for k in ('rate','first_FCFF_year','upfront_CNY_m','PV_factor','level_CNY_m_per_year','increase_vs_2027','claim_ids','assumption_ids','source_ids','status')])
            results.append([rate,start,days[start],round(fact,12),round(mid,6),round(growth*100,5),f'{delta:.3E}','PASS','B5-CLM-046','B5-ASM-002|B5-ASM-003|B5-ASM-004','B5-CTL-05'])
            if rate==D('0.10') and start in (2028,2029):
                for net in [5000,10000]:
                    count=0
                    while pv(D(count)*net)<=0:count+=1
                    assert pv(D(count-1)*net)<=0<pv(D(count)*net)
                    links.append([start,rate,net,count,count*2,round(pv(D(count-1)*net),2),round(pv(D(count)*net),2),'PASS','B4b-CLM-077|B5-CLM-046','B4b-ASM-004|B5-ASM-002|B5-ASM-003|B5-ASM-004|B6-QA-AXIS','B5-CTL-05|B4b-CTL-MD'])
    if path.name!='B5_reference.csv':
        table('B5_reference.csv','rate first_FCFF_year upfront_CNY_m PV_factor level_CNY_m_per_year increase_vs_2027 claim_ids assumption_ids source_ids status',refs)
    table('timing.csv','rate first_year first_days PV_factor annual_FCFF_CNY change_vs_2027_pct diff_vs_B5_CNY result inherited_claim_ids inherited_assumption_ids inherited_source_ids',results)
    table('counts.csv','first_year rate axis_net_CNY_link strict_pairs_per_year two_ends_modules_per_year NPV_at_one_less_CNY NPV_at_min_CNY result inherited_claim_ids assumption_ids inherited_source_ids',links)
    rows=[]
    for f in map(D,['0.25','0.50','0.75']):
        # Algebraic unit interval. M0 loss = fraction of total units multiplied by M0 per-unit contribution.
        def excess(ratio):return (1-f)*ratio+f*(ratio-1)
        assert excess(f)==0 and excess(f-D('.01'))<0<excess(f+D('.01'))
        rows.append([f,f,1-f,'PASS','B5-CLM-042','B6-QA-AXIS','B5-CTL-05'])
    table('overlap.csv','replacing_fraction parity_unit_contribution_ratio parity_concession_fraction_of_M0_contribution result inherited_claim_ids assumption_ids inherited_source_ids',rows)
    print('PASS. 20 dated PV tests, 4 strict pair counts and 3 replacement boundaries.')
if __name__=='__main__':
    with localcontext() as ctx:
        ctx.prec=55
        run()
