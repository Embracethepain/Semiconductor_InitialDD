"""Reproduce the conditional schedules with Python 3.10+ and no network.
This script generates methods and screens, never a customer record.
"""
import csv, math, itertools, datetime as dt, calendar
from pathlib import Path
from collections import Counter
ROOT=Path(__file__).resolve().parent
X=ROOT/'EXHIBITS'
X.mkdir(exist_ok=True)
U='Unknown'
def write(name,head,rows):
    cols=head.split()
    with (X/(name+'.csv')).open('w',newline='',encoding='utf-8-sig') as f:
        out=csv.writer(f)
        out.writerow(cols)
        for row in rows:
            assert len(cols)==len(row),(name,cols,row)
            out.writerow(row)
def db(mw):return 10*math.log10(mw)
def rr(x):return round(x,6)
def count(k):return (1,2,4) if k==3 else (1,2) if k==2 else (1,)
# P01, R06. These are mutually exclusive screen definitions, not an installed BOM.
routes=[
(2,800,'DR8',8,100,'EML',1,1,'08'),(3,800,'DR8',8,100,'CW',1,3,'CP06'),
(4,800,'DR4',4,200,'EML',1,1,'03'),(5,800,'DR4',4,200,'CW',1,3,'CP06'),
(6,800,'FR4',4,200,'EML',1,1,'03'),(7,800,'FR4',4,200,'CW',1,1,'CP07'),
(25,800,'2x400G FR4',8,100,'EML',2,1,'08'),(26,800,'2x400G FR4',8,100,'CW',2,2,'CP07'),
(8,1600,'DR8',8,200,'EML',1,1,'03'),(9,1600,'DR8',8,200,'CW',1,3,'01'),
(10,1600,'2x800G FR4',8,200,'EML',2,1,'03'),(11,1600,'2x800G FR4',8,200,'CW',2,2,'02'),
(27,1600,'2xDR4',8,200,'CW',2,3,'CP06')]
grid=(1271,1291,1311,1331)
approvals=[]; grades=[]; lanes=[]; masks=[]
for r,speed,pmd,n,rate,kind,banks,levels,req in routes:
    wdm='FR' in pmd
    ar='A2-AR-%02d'%r
    ref='A3-REQ-'+req if req.isdigit() else 'A2-CP-'+req[2:]
    for k in count(levels):
        tag=f'AR{r:02}-K{k}'
        # k for CW is qualified path count in a hypothesis only. EML is one modulator per lane.
        per=n//k
        qty=per//4 if wdm else per
        assert (n%k)==0 and (not wdm or qty*4==per)
        rule='One independent driven site per lane' if kind=='EML' else ('Same color branches across two banks only if approved' if wdm and k>1 else 'No cross-color sharing' if wdm else 'Split within each DR4 group only' if r==27 else 'Same-line fan-out only')
        label='CW emitter' if kind=='CW' else 'active EML site'
        tests='Q01 Q05-Q10 '+('Q03 ' if wdm else '')+('Q04' if kind=='EML' else 'Q02')
        approvals.append([tag,ar,ref,speed,pmd,n,rate,banks,kind,k,per,qty,label,rule,tests]+[U]*16+['unresolved','C03 C04 C05 M01'])
        for col in (grid if wdm else ['DR single band']):
            # Bin and wavelength identifiers must be supplied by the released design.
            grades.append([tag,str(col),kind,rate,qty,label,'No pooling',U,U,'M01 C03'])
            if wdm:
                masks.append([tag,col,banks,qty,'Independent banks' if k==1 else 'Shared color pair',col-6.5 if rate==200 else 'n/a',col+6.5 if rate==200 else 'n/a']+[U]*10+['unresolved','C07 M01 P09'])
        if kind!='CW':continue
        for i in range(n):
            col=grid[i%4] if wdm else 'DR single band'
            bank=1+i//(n//banks)
            # Illustrative routing index only. No actual serial or port assignment.
            source=i%4+1 if wdm and k==2 else i//k+1
            lanes.append([tag,i+1,bank,col,source,k,rr(db(k))]+[U]*22+['unresolved','M01 M02 C06'])
write('Approval_matrix','screen A2_route requirement_or_control speed_Gbps interface lanes lane_Gbps groups_or_banks technology paths_per_source active_per_module per_color_or_band active_unit mix_assumption required_checks order_line customer module_revision site_line reach_m BOM_ECO released_laser_code wafer_process_lot package_driver_FW qualified_alternate mix_limit customer_approval_expiry residual_shelf_days burnin_rework_policy usable_active_qty arrival_date verdict claims',approvals)
write('Grades','screen example_center_nm_or_band technology lane_Gbps active_per_module_in_grade unit grouping signed_mask_grade purchase_pieces_per_module claims',grades)
write('FR_masks','screen example_center_nm banks active_per_color topology proposal_min_nm proposal_max_nm signed_min_nm signed_max_nm min_observed_hot_cold_EOL_nm max_observed_hot_cold_EOL_nm measurement_uncertainty_nm SMSR_dB mux_loss_dB crosstalk_dB compatibility_group joint_pass_n_over_N verdict claims',masks)
write('Optical_lanes','screen logical_lane bank example_center_nm_or_band source_index split ideal_split_dB signed_output_plane worst_T_C life_h hot_EOL_min_facet_mW attach_input_dB excess_split_dB imbalance_dB path_mux_dB coupling_out_dB connector_inside_plane_dB reflection_effect_dB CW_to_OMA_dB reserve_dB measured_OMA_dBm signed_min_OMA_dBm worst_margin_dB average_launch_dBm signed_average_min_dBm signed_average_max_dBm cold_BOL_peak_dBm RIN_dB_per_Hz overload_limit_dBm verdict claims',lanes)
# Synthetic screen. D is the sum of ALL deductions apart from ideal division.
opt=[]
for r,ks,target in [(9,[1,2,4],1.5),(11,[1,2],2.4)]:
    for k,p in itertools.product(ks,[70,100]):
        maximum=db(p)-db(k)-target
        for D in (11,12.5,14):
            margin=maximum-D
            optical_min=k*10**((target+D)/10)
            opt.append([f'AR{r:02}-K{k}',p,k,8//k,2.5,target,rr(db(p)),rr(db(k)),rr(db(p/k)),rr(maximum),D,rr(margin),rr(optical_min),'Sensitivity only',U,'M02 M03 P07 P08'])
assert abs(db(100/4)-1.5-12.5+0.02059991328)<1e-8
write('Optical_screen','screen assumed_hot_EOL_mW split active_per_module Qeye_dB draft_OMA_min_dBm assumed_facet_dBm ideal_split_dB ideal_CW_per_branch_dBm max_combined_debit_dB stress_debit_incl_reserve_dB margin_to_draft_dB break_even_hot_EOL_mW scope signed_result claims',opt)
# Clipped ISO week convention, calendar coverage only. No customer-week assignment.
start=dt.date(2027,1,1); end=dt.date(2027,6,30)
def weeks():
    d=start
    while d<=end:
        e=min(end,d+dt.timedelta(days=6-d.weekday()))
        yield (d.strftime('%G-W%V'),d,e)
        d=e+dt.timedelta(days=1)
assert sum((b-a).days+1 for _,a,b in weeks())==181
write('Weekly_01','ISO_week from_inclusive to_inclusive screen example_center_nm_or_band lane_Gbps active_per_module_in_grade unit signed_bin order_week Q_accepted_modules Nlo Nhi Clo Chi residual_low residual_high first_usable_date status claims',
      ([w,a,b,t,c,rate,m,unit]+[U]*10+['Calendar only. Do not sum alternatives.','C01 C02 C09 M01 M04'] for w,a,b in weeks() for t,c,kind,rate,m,unit,*_ in grades))
# If matched assembly sets are consumed together use integer starts. No lost-stage duplication.
def bounds(qlo,qhi,a,spares_lo,spares_hi,ylo,yhi,clo,chi):
    if None in [qlo,qhi,a,spares_lo,spares_hi,ylo,yhi,clo,chi]:return (U,)*4
    assert 0<ylo<=yhi<=1 and 0<=qlo<=qhi and 0<=clo<=chi and a>0 and 0<=spares_lo<=spares_hi
    from fractions import Fraction
    lo=a*math.ceil(qlo/Fraction(str(yhi)))+spares_lo
    hi=a*math.ceil(qhi/Fraction(str(ylo)))+spares_hi
    return lo,hi,max(0,lo-chi),max(0,hi-clo)
assert bounds(1,1,4,0,0,1,1,3,3)==(4,4,1,1)
assert bounds(1,1,4,0,0,None,1,3,3)==(U,)*4
# A3-09. Inputs here are sets of zero-based test indices, never production serials.
def eligible(pools):
    seen=set(); ok=Counter()
    for color,ids,approved,intime,released,prior,defect in pools:
        if any(v is None for v in (ids,approved,intime,released,prior,defect)):return None
        if seen & ids: raise ValueError('duplicate')
        if not (approved|intime|released|prior|defect)<=ids:raise ValueError('foreign key')
        seen |= ids
        ok[color]+=len((ids & approved & intime & released)-prior-defect)
    return ok
def stock(c,start,n,res=0,bad=0):
    s=set(range(start,start+n))
    return c,s,s,s,s,set(range(start,start+res)),set(range(start,start+bad))
def output(pools,recipe,cap):
    ok=eligible(pools)
    if ok is None or cap is None:return U
    return min([cap]+[ok[k]//v for k,v in recipe.items()])
tests=[]
for initial,inc,want in [(399,1,1),(396,3,0),(400,8,0)]:
    s=[stock('x',0,initial)]
    b=output(s,{'x':4},100);a=output(s+[stock('x',1000,inc)],{'x':4},100)
    assert a-b==want
    tests.append([f'{initial} + {inc} at 4 per set',100,b,a,a-b,want,'sets','M05'])
s=set(range(100)); joint=('x',s,set(range(60)),set(range(40,100)),s,set(),set())
assert output([joint],{'x':1},100)==20
assert output([(*joint[:3],None,*joint[4:])],{'x':1},100)==U
try:eligible([stock('x',0,399),stock('x',398,2)])
except ValueError:dup='blocked'
else:raise AssertionError()
tests += [['60 timely, 60 qualified, same 20',100,'n/a',20,'n/a',20,'joint units','M05'],['Unproved intersection',100,'n/a',U,'n/a',U,'units','M05'],['Overlapping serials',100,'n/a',dup,'n/a','blocked','control','M05']]
base=[9900,10100,10000,10000]
def pool(x):return [stock(j,20000*j,n) for j,n in enumerate(x)]
for name,changes,cap,res,want in [('wrong bin',[0,100,0,0],10000,0,0),('even',[25]*4,10000,0,25),('scarce',[100,0,0,0],10000,0,100),('test cap',[100,0,0,0],9940,0,40),('senior claim',[100,0,0,0],10000,100,0)]:
    recipe={j:1 for j in range(4)}
    before=output(pool(base),recipe,cap)
    after=output(pool(base)+[stock(i,90000+500*i,n,res if i==0 else 0) for i,n in enumerate(changes)],recipe,cap)
    assert after-before==want
    tests.append([name,cap,before,after,after-before,want,'sets','M05'])
assert len(tests)==11
write('A309_replay','control cap before after delta_or_NA expected_delta_or_result unit claims',tests)
# Unrestricted compatibility only. Results are ceilings until actual mixed sets can be matched.
colors=[]
for m,cap in itertools.product([1,2],[10000,9950,9940,9900]):
    for name,add,held,bad,basebad in [('stock',[0]*4,0,0,0),('one scarce',[1,0,0,0],0,0,0),('scarce 100',[100,0,0,0],0,0,0),('swap 100', [100,-100,0,0],0,0,0),('surplus 100',[0,100,0,0],0,0,0),('even 100',[25]*4,0,0,0),('senior on addition',[100,0,0,0],100,0,0),('common defect on A and added A',[100,0,0,0],0,100,9900),('alternate late or unreleased',[100,0,0,0],100,0,0)]:
        pre=base.copy();pre[0]-=basebad
        post=[x+y for x,y in zip(pre,add)];post[0]-=held+bad
        raw0=min(pre)//m; raw1=min(post)//m
        b,a=min(cap,raw0),min(cap,raw1)
        rem=[x-raw1*m for x in post]; unused=[x-a*m for x in post]
        assert min(rem)<m and min(rem)>=0
        if cap==9940 and name=='scarce 100' and m==1:assert a-b==40
        if name=='one scarce' and cap==10000:assert a-b==(1 if m==1 else 0)
        colors.append([name,m,cap,*pre,*add,held,bad,*post,raw0,raw1,*rem,b,a,a-b,*unused,'M05 M06'])
write('FR_sets','stress each_color_per_module test_cap_modules before_A before_B before_C before_D change_A change_B change_C change_D A_excluded_prior_or_late A_add_defective after_A after_B after_C after_D matched_before matched_after leftover_A leftover_B leftover_C leftover_D capped_before capped_after delta unused_A unused_B unused_C unused_D claims',colors)
# Time normalized to one module test equivalent. Same hours/rate and demand in each paired test.
compare=[]
for cap in (10000,9950,9940,9900):
    for route,addition,swap,extra in [('stock',0,0,0),('eligible +100 A',100,0,0),('permitted swap',100,100,0),('alternate misses freeze',0,0,0),('redesign misses freeze',0,0,0),('redesign timely, equal conversion',100,0,0),('redesign timely, retest load',100,0,100)]:
        before=min(9900,cap)
        after=min(10000,9900+addition,10100-swap,cap-extra)
        best_swap=min(cap,10000)
        compare.append([cap,route,addition,swap,extra,before,after,after-before,after-best_swap,'M06'])
write('Fixed_test','fixed_slots route net_eligible_A_add B_surrendered incremental_test_slots_consumed stock_output capped_output delta_vs_stock delta_vs_feasible_swap claims',compare)
# Backward screen only. Benchmark clocks are alternatives. No retest or downstream day assumed for an order.
def shift(d,n):
    yy,mm=divmod(d.year*12+d.month-1+n,12)
    return dt.date(yy,mm+1,min(d.day,calendar.monthrange(yy,mm+1)[1]))
def latest(d,n):
    # latest x with shift(x,n) <= d. Shifting a month end can truncate days.
    a=shift(d,-n)
    while shift(a+dt.timedelta(days=1),n)<=d:a+=dt.timedelta(days=1)
    return a
cut=dt.date(2026,12,19)
times=[]
for month in (6,18,12,24):
    for bound in (dt.date(2027,3,31),end):
        l=latest(bound,month)
        assert shift(l,month)<=bound<shift(l+dt.timedelta(days=1),month)
        times.append(['general' if month in (6,18) else 'high end',month,cut,shift(cut,month),bound,l,(bound-shift(cut,month)).days,'Calendar ceiling only. Omitted stages consume slack.','P15 M07'])
write('Calendar_screen','sector_example months hypothetical_origin qualification_only_finish quarter_edge latest_origin_if_zero_other_time gross_slack_days limitation claims',times)
print('Verified',len(approvals),'route/split screens,',len(lanes),'CW lane rows,',len(grades),'grade rows x',len(list(weeks())),'weeks and',len(tests),'A3-09 controls')
