"""Reproduce the isolated B09 boundary checks. No historic workbook is opened.
Numbers enter as decimal strings or integers. A row is an already validated,
non-duplicated, compatible and simultaneously routed directional capacity pool.
No allocation or statistical multiplexing is inferred from a route count.
"""
from fractions import Fraction as F
from pathlib import Path
import csv
def q(x):
    if x is None or x in ('','Unknown'):raise LookupError('missing input')
    if type(x) not in (int,str):raise ValueError('decimal strings or integers only')
    if isinstance(x,str) and not x.replace('.','',1).isdecimal():raise ValueError('decimal required')
    v=F(x)
    if v<0:raise ValueError('negative value')
    return v
def ceil(x):return -(-x.numerator//x.denominator)
def calc(existing,ordinary,ai,usable,nominal,util):
    b,g,a,c,w,u=map(q,(existing,ordinary,ai,usable,nominal,util))
    if not w or not 0<u<=1:raise ValueError('invalid rate or utilization')
    # c is TOTAL jointly usable existing capacity after retirements, reservations
    # and failed resources. b is existing busy load including restored clients.
    loads=(b,b+g,b+g+a)
    residuals=tuple(max(F(0),d-c) for d in loads)
    return (max(F(0),c-b),residuals,tuple(ceil(x/(w*u)) for x in residuals))
def envelope(rows):
    # one physical, fully fungible, full-duplex pair pool only. Each row is
    # one direction, slot and state. No aggregation of non-interchangeable legs.
    if not rows: raise LookupError('missing states')
    n=[calc(*r)[2] for r in rows]
    peak=[max(c) for c in zip(*n)]
    return peak[0],peak[1]-peak[0],peak[2]-peak[1],peak[2]
def run():
    out=[]
    for i,(x,n) in enumerate([('115.999999',1),('116',1),('116.000001',2),('0',0)],1):
        p=calc('0','0',x,'0','400','0.29')[2][-1]
        assert p==n
        out.append(['C02-'+str(i),'model assumption','Boundary check only',x,400,'0.29',116,p,p*2,n,'YES','INT02'])
    assert envelope([('90','20','10','100',400,'0.29'),('90','20','20','100',400,'0.29')])==(0,1,0,1)
    assert envelope([('0','0','116','0',400,'0.29'),('0','0','116','0',400,'0.29')])==(0,0,1,1)
    assert calc('85','10','5',100,400,'0.29')[2]==(0,0,0)
    for bad in [('',1),('-1',1),('10','1.1'),('10',0),(116.0,1)]:
        try:calc(0,0,bad[0],0,400,bad[1])
        except (ValueError,LookupError):continue
        raise AssertionError('input admitted')
    with (Path(__file__).parent/'EXHIBITS/12_boundary.csv').open('w',newline='',encoding='utf-8-sig') as f:
        w=csv.writer(f)
        w.writerow('claim_id type scope net_Gbit_s nominal_Gbit_s utilization_fraction usable_Gbit_s whole_pairs two_ends_if_one_unregenerated_span expected_pairs pass source'.split())
        w.writerows(out)
if __name__=='__main__':run()
