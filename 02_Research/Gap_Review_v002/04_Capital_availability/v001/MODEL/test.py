"""Abstract mathematical unit tests only. Never imported as case data."""
from frontier import solve,kinds
from datetime import date,timedelta
from fractions import Fraction as R
import csv
from pathlib import Path
d=date(2026,12,19)
def row(t,k='floor',s=10,a=1,b=1,j=0):
 return dict(state='unit',lane='math',time_local=str(t),kind=k,proof_id='unit-only',sequence=j,slack=s,a=a,b=b)
r=[row(d+timedelta(days=i*7)) for i in range(14)]
r+=[row(date(2026+(i+11)//12,(i+11)%12+1,28)) for i in range(61)]
r+=[row(d if k!='tail' else date(2034,1,1),k,20) for k in sorted(kinds-{'floor'})]
def go(x,w=1):return solve(x,w,1)
assert go([])['result']=='unresolved'
assert go(r[1:])['result']=='unresolved'
assert go(r[:-1])['result']=='unresolved'
assert go(r)['quantized_total']=='9'
for s in [-1,0]:
 assert 'failure' in go([row(d,s=s)]+r[1:]).get('result','').replace('fails','failure')
assert go([row(d,s=1)]+r[1:])['quantized_total']=='0'
assert go(r+[row(date(2027,3,21),s=0)])['quantized_total']=='0'
assert go(r+[row(date(2027,3,20),s=0,j=2)])['result'].startswith('baseline fails')
assert go(r+[row(date(2037,1,1),'tail',3)])['quantized_total']=='3'
assert go(r+[row(d,'route',6,1,2,j=1)],'1/2')['quantized_total']=='4'
assert go(r+[row(d,'loss',2,1,2,j=1)])['quantized_total']=='2'
assert go(r+[row(d,s=0,j=4),row(d,s=99,j=5)])['result'].startswith('baseline fails')
assert go(r+[row(d,'consent','unknown',j=1)])['result']=='unresolved'
assert go(r+[{**x,'lane':'second','slack':1} for x in r])['quantized_total']=='0'
assert go(r+[row(d,'gross',5,j=1)])['exclusive']==False
assert go(r+[row(d,'authority',10,j=1)])['exclusive']==True
for n in [2,3,5,7,9]:
 assert go(r+[row(d,'purpose',n,j=1)])['quantized_total']==str(n)
assert go([{**x,'time_local':'2033-12-31'} if x['kind']=='tail' else x for x in r])['result']=='unresolved'
assert go(r+[{**x,'state':'alt','lane':'another'} for x in r])['result']=='unresolved'
assert go(r+[{**x,'state':'alt'} for x in r])['quantized_total']=='9'
print('25 arithmetic / coverage assertions passed')
