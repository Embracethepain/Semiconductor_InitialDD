"""B4b-M01. Static endpoint checks only. Run with Python 3, no account inputs."""
from pathlib import Path
from math import ceil
from fractions import Fraction


def decimal_input(value):
    """Use the supplied decimal, including scientific notation, without a binary product."""
    if isinstance(value, (str, bool, bytes)):
        raise ValueError("Numeric value required")
    try:
        return Fraction(str(value))
    except (ValueError, ZeroDivisionError, TypeError) as err:
        raise ValueError("Finite decimal input required") from err

import csv, io

def need(states, payload, load):
    """One physical pool. Each state = demand AB, BA, usable AB, BA in net Gbit/s."""
    if not states or payload is None or load is None:
        return None
    load, payload = map(decimal_input, (load, payload))
    if not 0 < load <= 1 or payload <= 0:
        raise ValueError('Invalid payload or engineering limit')
    lines = 0
    for s in states:
        if len(s) != 4:
            raise ValueError('Both directions for one simultaneous state required')
        if None in s:
            return None
        s = tuple(map(decimal_input, s))
        if min(s) < 0:
            raise ValueError('Net traffic and available capacity must be nonnegative')
        a,b,c,d=s
        lines=max(lines, ceil(max(0,a-c,b-d)/(payload*load)))
    return lines

def check():
    for load, pairs in ((.289999999, 2), (.29, 1), (.290000001, 1)):
        assert need([(116, 0, 0, 0)], 400, load) == pairs
    assert need([(116.000000001,0,0,0)], 400, .29)==2
    assert need([(116.1,0,.1,0)], 400, .29)==1
    assert need([(0,116,0,0),(116,0,0,0)], 400, .29)==1
    assert need([(800,400,0,0),(0,800,0,0)],400,1)==2
    assert need([(800,800,400,400)],400,1)==1
    assert need([(800,800,400,400)],400,.8)==2
    assert need([(0,0,0,0)],400,1)==0
    assert need([(400,800,400,0)],400,1)==2
    assert need([(800,400,None,0)],400,1) is None
    assert need([],400,1) is None
    assert need([(0,0,0,0)],None,1) is None
    for args in [([(1,0,0,0)],400,True), ([(float('nan'),0,0,0)],400,.29), ([(0,0,0,0)],float('inf'),.29), ([(1,1,1,1)],0,1), ([(1,1,1,1)],1,0), ([(1,-1,1,1)],400,1)]:
        try:
            need(*args)
        except ValueError:
            continue
        raise AssertionError('Invalid input accepted')

def static():
    stream=io.StringIO()
    csvout=csv.writer(stream,lineterminator='\n')
    csvout.writerow('model_id case design clients_400GE payload_each_direction_Gbps km fully_equipped_paths client_slots_per_line lines_each_path ends_each_line positions_all_paths power_W_one_path status source_ids claim_ids assumption_ids'.split())
    for case,design,n,k,power in [
          ('K2','2 x 400ZR peer A03',2,1,'72 maximum'),
          ('K3','Aggregate 800ZR peer A04',2,2,'59 maximum'),
          ('K4','P03 M03 aggregate 800ZR',2,2,'Unknown'),
          ('T1','P02 M02 one 400GE if accepted',1,1,'Unknown')]:
        for paths in (1,2):
            lines=ceil(n/k)
            assert lines==need([(400*n,400*n,0,0)],k*400,1)
            pos=lines*2*paths
            assert pos=={'K2':4,'K3':2,'K4':2,'T1':2}[case]*paths
            csvout.writerow(['B4b-M01',case+'-P'+str(paths),design,n,400*n,100 if n==2 else 'Unknown',paths,k,lines,2,pos,power,'Illustration only. No account or cost credit.','B4b-CTL-BT|B4b-CTL-MD|S081|A2-SRC-013','B4b-CLM-004|B4b-CLM-009|B4b-CLM-077','|'.join('B4b-ASM-%03d'%i for i in [2,3,4,5])])
    return stream.getvalue()

if __name__=='__main__':
    check()
    path=Path(__file__).with_name('structural.csv')
    assert path.read_bytes()==static().encode('utf-8')
    print('PASS B4b-M01 / 8 static endpoint cases, residual and unknown checks')
