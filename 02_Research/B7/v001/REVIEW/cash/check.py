"""Recalculate the eight B6 E11.3 sensitivity tables used for B7. Stdlib only."""
from decimal import Decimal as D, getcontext
from datetime import date
from pathlib import Path
from functools import lru_cache
import csv
getcontext().prec = 35
here = Path(__file__).resolve().parent
src = here.parents[3] / 'B6' / 'v001' / 'EXHIBITS'
entry, pair = D(10)**6, D('1000')*D('6.70269')
start = {'UP':2027, 'REF':2028, 'DN':2029, 'FAIL':2032}
dates = date(2026,12,19)
@lru_cache(None)
def df(r,y,lag=0):
    return (1+r)**(-D((date(y,12,31)-dates).days+lag)/365)
def factor(r,f,last=2031,lag=0):
    return sum((df(r,y,lag) for y in range(f,last+1)),D('0'))
def minimum(unitpv):
    assert unitpv>0
    q=1+int(entry/unitpv)
    assert (q-1)*unitpv<=entry<q*unitpv
    return q
def expectations(k,x):
    r=D(x['rate'])
    def v(col): return D(x[col])
    start_field = {'timing':'first_FCFF','fixed':'first_receipt','replication':'start_year','scale':'first_cash','stress':'first_cash'}
    if k in start_field:
        year=x[start_field[k]]
        f=int(year) if year!='None' else 2032
    else: f=start[x['case' if k=='terms' else 'scenario']]
    a=factor(r,f)
    b=factor(r,2027)
    if k=='timing':
        return dict(PV_factor=a,annual_net_FCFF_CNY_m=1/a,uplift_vs_2027=b/a-1,one_off_CNY_m=1/df(r,f),strict_pairs_per_year_at_full_reference=minimum(pair*a),min_cash_per_module_at_100_pairs_CNY=entry/200/a)
    if k=='fixed':
        q=v('new_pairs_per_active_year')
        return dict(modules_per_active_year=2*q,receipt_factor=a,annual_burden_factor_2027_to_2031=b,required_CNY_per_module_per_CNY_m_entry=entry/2/q/a,additional_CNY_per_module_per_CNY_m_annual_fixed_from_2027=entry/2/q*b/a,additional_CNY_per_module_per_CNY_m_annual_fixed_from_first_receipt=entry/2/q,additional_annual_CNY_m_per_CNY_m_extra_PV_cost=1/a,max_annual_fixed_CNY_m_from_2027_at_full_reference_after_unit_entry=(pair*q*a/entry-1)/b,actual_fixed_cost='Unknown')
    if k=='replication':
        n=int(x['consecutive_distinct_100_pair_orders'])
        d=factor(r,f,f+n-1)
        p=d*pair*100/entry
        return dict(PV_factor=d,minimum_cash_per_pair_CNY=entry/100/d,required_fraction_of_buyer_spend=1/p,max_entry_full_reference_CNY_m=p,headroom_before_other_costs_CNY_m=p-1,PV_new_cash_if_half_retained_CNY_m=p/2)
    if k=='scale':
        h=v('cash_fraction_axis')
        cash=pair*h
        q=minimum(a*cash)
        size=int(x['benchmark_lot_links'])
        lots=(q+size-1)//size
        return dict(link_cash_CNY=cash,min_pairs_per_year=q,plugs_per_year=q*2,independent_400G_link_sum_Tbps_per_direction=q*D('.4'),min_whole_lots_per_year=lots,min_accounts_if_one_lot_each_year=lots,min_distinct_accounts_if_only_one_lot_ever_fixed_cadence=lots*(2032-f),min_OEM_wins_if_one_annual_lot_each=lots,strict_penetration_floor_fraction=entry/size/a/cash,cash_needed_per_link_full_capture_CNY=entry/size/a)
    if k=='heatmap':
        net=pair*v('all_in_cash_fraction')
        p=100*v('incremental_pair_capture')*a*net/entry-1
        return dict(CNY_per_pair_cash=net,delta_NPV_CNY_m=p,strict_positive=str(p>0))
    if k=='terms':
        lag=int(x['calendar_days'])
        z=factor(r,f,lag=lag)
        p=pair*100/entry
        tail=df(r,2031,lag)*p
        return dict(annual_buyer_price_test_CNY_m=p,annual_AR_at_1m_smooth_billing_CNY_m=D(lag)/365,PV_receipts_through_2031_CNY_m=z*p-tail,PV_last_invoice_2032_CNY_m=tail,extension_share_PV_receipts=tail/(z*p),gross_PV_less_K_including_tail_CNY_m=z*p-1,PV_lost_vs_same_day_CNY_m=(a-z)*p,min_annual_pairs_if_no_cost=minimum(z*pair))
    if k=='payback':
        c=pair*v('links_per_active_year')*v('incremental_cash_fraction')/entry
        end=2031 if x['cadence']=='annual' else min(f,2031)
        p=c*factor(r,f,end)
        pb=next((str(y) for y in range(f,end+1) if c*(y-f+1)>=1),'No recovery')
        return dict(annual_peak_funding_CNY_m=1,monthly_peak='Unknown',total_test_cash_less_K_CNY_m=c*(end-f+1)-1,PV_2027_31_receipts_CNY_m=p,NPV_incl_t0_CNY_m=p-1,undiscounted_payback_year=pb,delta_R_and_GP='Unknown')
    if k=='stress':
        c=pair*100/entry*v('residual_fraction')*v('accessible_of_residual')*v('delivery_or_position_factor')*v('net_retention_index')*v('FX_index') if f<=2031 else D('0')
        return dict(annual_cash_test_CNY_m=c,NPV_test_CNY_m=c*a-1)
    raise ValueError(k)
def run():
    out=[]
    for k,n in [('timing',20),('fixed',60),('replication',60),('scale',240),('heatmap',576),('terms',48),('payback',384),('stress',64)]:
        path=src / ('E11.3_'+k+'.csv')
        with path.open(encoding='utf-8-sig') as file: data=list(csv.DictReader(file))
        assert len(data)==n
        t=0
        for line,row in enumerate(data,2):
            for field,amt in expectations(k,row).items():
                actual=row[field]
                if isinstance(amt,str): ok=(amt==actual)
                else: ok=(abs(D(actual)-amt) <= D('1e-12')*max(1,abs(amt)))
                assert ok,(path.name,line,field,actual,amt)
                t+=1
        out.append([path.name,n,t,'PASS','B6-M01','B6-CLM-011|B6-CLM-012|B6-CLM-013|B6-CLM-014|B6-CLM-015|B6-CLM-021','B6-CTL-01|B6-CTL-08|B6-SRC-002|B6-SRC-003|H82','B6-ASM-003|B6-ASM-004|B6-ASM-005|B6-ASM-009|B6-ASM-010|B6-ASM-011|B6-ASM-013'])
    with (here/'replay.csv').open('w',newline='') as file:
        w=csv.writer(file)
        w.writerow(['B6_v001_csv','rows','comparisons','arithmetic_result','model','review_scope_claims','review_scope_sources','review_scope_axes'])
        w.writerows(out)
    print(sum(a[1] for a in out),'rows',sum(a[2] for a in out),'comparisons passed')
    r=D('.1')
    cols=['first_receipt','annual_net_parity_CNY','strict_min_pairs_half_retained','NPV_at_104_half_retained_CNY','required_fraction_100_per_year','annual_support_parity_CNY_100_pairs_75pct_before_support','assumption_ids','claim_ids','source_ids']
    with (here/'boundary.csv').open('w',newline='') as file:
        w=csv.writer(file)
        w.writerow(cols)
        for f in range(2027,2032):
            a=factor(r,f)
            c=a*pair
            w.writerow([f,round(entry/a,2),minimum(c/2),round(c*52-entry,2),round(entry/c/100,10),round((c*75-entry)/factor(r,2027),2),'B6-ASM-003|B6-ASM-004|B6-ASM-005|B6-ASM-009|B6-ASM-011|B6-ASM-013','B6-CLM-011|B6-CLM-012|B6-CLM-013|B6-CLM-014|B6-CLM-021','B6-CTL-01|B6-CTL-08|B6-SRC-002|B6-SRC-003'])
if __name__=='__main__': run()
