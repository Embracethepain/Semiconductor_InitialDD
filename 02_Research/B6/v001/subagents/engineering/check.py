"""B6 desk check. Offline replay from original tables. Does not call the held B4b live helper."""
from pathlib import Path
from fractions import Fraction
from math import ceil
import csv
folder = Path(__file__).resolve().parent
project = folder.parents[4]
b4=project/'02_Research/B4b/v001'
def rows(f):
    with open(f,encoding='utf-8-sig',newline='') as s:return list(csv.DictReader(s))
def write(name, columns, data):
    with open(folder/name,'w',encoding='utf-8',newline='') as s:
        w=csv.writer(s);w.writerow(columns);w.writerows(data)
sources = {r['source_id']:r for r in rows(b4/'SOURCES.csv')}
checks = {
'A2-SRC-013':('Reopened, hash match','§§1–2 p9, Fig4 p12','Amplified single-span 80–120 km target dependent on received OSNR. 2×400GE and 1×800GE are distinct client mappings.'),
'B1-S19':('Reopened, hash match','Rendered slide 9','Terahop OSFP upper position 6 (8×100) and lower position 11 (2×400) in 100 km diagram. Positions do not identify host ports, releases or sales.'),
'B4a-SRC-C22':('Reopened, hash match','Nieuw netwerk, nieuwe hardware and Over Nomios','SURF names HPE routers, Salumanus coherent supply, Nomios intermediary. No new order identified in these passages.'),
'B4a-SRC-C27':('Reopened, hash match','PDF pp16,48–49 / print pp13,45–46','PTX10002-36QDD QSFP-DD800. Check power mode, compatibility, third-party JTAC and thermal restrictions. No assignment to a specific SURF lot.'),
'B4a-SRC-E09':('Reopened, HTML hash differs','Lead and From deployment to live network adoption','50% of IP/MPLS traffic and hundreds of installed plugs across 300–950 km are portfolio statements, no corridor allocation or repeat share.'),
'B3-SRC-EN02':('Reopened, HTML hash differs','Terrestrial rollout, automation and BRUSA paragraphs','Nokia ICE-X 800G ZR/ZR+ rollout. BRUSA demo at 400 Gb/s per wavelength across 5,600+ km cannot underwrite an 800ZR terrestrial span.'),
**{k:('HTTP 403','See B4b locator','No independent verification. Retain attribution and prior limits only.') for k in ['B4b-SRC-NW','B4a-SRC-L01','B4a-SRC-L02','B4a-SRC-C23','B2-SRC-023']}}
fields='source_id issuer title publication_date event_date reporting_period url'.split()
write('Primary_checks.csv',fields+['access_date','B6_read_status','B6_locator','B6_scope'],[[*(sources[k][f] for f in fields),'2026-12-20',*v] for k,v in checks.items()])
def count(states,line,loading,new_clients,slots):
    # Each simultaneous state has forward and reverse (required Gbit/s, available Gbit/s).
    if None in [line,loading,new_clients,slots] or any(None in pair for state in states for pair in state):return 'Unknown'
    c=Fraction(str(line))*Fraction(str(loading))
    if c<=0 or slots<=0 or not 0<loading<=1: return 'Invalid'
    peak=max(max(Fraction(str(a))-Fraction(str(b)),0) for state in states for a,b in state)
    return max(ceil(peak/c),ceil(Fraction(new_clients,slots)))
out=[]
def check(key,actual,expected,unit,source):
    assert expected==actual,(key,actual,expected)
    out.append([key,actual,expected,unit,'PASS',source])
def gate(key,states,line,u,n,s,expected):
    check(key,count(states,line,u,n,s),expected,'new lines on one segment','W5-05 | B4b-ASM-002–004')
for load,res in [(115,1),(116,1),(117,2)]:
    gate(f'{load} Gbit/s at 29% of 400', [((load,0),(0,0))],400,0.29,0,1,res)
gate('missing reverse load',[((115,0),(None,0))],400,1,0,1,'Unknown')
gate('missing spare',[((115,None),(0,0))],400,1,0,1,'Unknown')
gate('spare fully covers both directions',[((400,400),(400,400))],400,1,0,1,0)
gate('three unfilled fixed clients need two aggregate lines',[((600,0),(600,0))],800,1,3,2,2)
gate('shared restoration, alternate failures',[((400,0),(0,0)),((0,0),(400,0))],400,1,0,1,1)
gate('shared restoration, simultaneous obligations',[((800,0),(400,0))],400,1,0,1,2)
gate('asymmetric reverse binds',[((399,0),(401,0))],400,1,0,1,2)
for r in rows(b4/'MODELS/structural.csv'):
    case=r['case'].split('-')[0]
    line={'K2':400,'K3':800,'K4':800,'T1':400}[case]
    load=400 if case=='T1' else 800
    paths=int(r['case'][-1])
    q=count([((load,0),(load,0))],line,1,load//400,line//400)
    check(r['case'],q*2*paths,int(r['positions_all_paths']),'all-new line positions','B4b-CLM-077 | B4b-ASM-002–005')
d=rows(project/'05_Quality_Control/WAVE5_REVIEW/GB2_DISPOSITIONS.csv')
a=rows(b4/'EXHIBITS/E9.6_data.csv')
l=rows(b4/'EXHIBITS/E9.6_links.csv')
e=rows(b4/'EXHIBITS/E9.6_exclusions.csv')
h=rows(b4/'EXHIBITS/E9.6_include.csv')
o=lambda r:r['opportunity_id']
scope='GB2_DISPOSITIONS | B4b E9.6 | W5-03'
for name,actual,expected in [
    ('distinct purchase keys',len(set(map(o,d))),45),
    ('project IDs',len({p for r in d for p in r['project_ids'].split('|')}),46),
    ('conditional flags',sum(r['proposed_flag']=='CONDITIONAL' for r in d),38),
    ('scoped exclusions',sum(r['proposed_flag']=='EXCLUDE' for r in d),7),
    ('watch identifiers',len(set(map(o,a))),8),
    ('watch account labels',len(set(x['account_id'] for x in a)),8),
    ('unique link tests',len(set(x['link_id'] for x in l)),9),
    ('Newport legs',sum(o(r)=='B4a-OPP-001' for r in l),2),
    ('orphan link parents',len(set(map(o,l))-set(map(o,a))),0),
    ('distinct excluded subcases',len(set(x['exclusion_id'] for x in e)),14),
    ('orphan exclusions',len(set(map(o,e))-set(map(o,a))),0),
    ('G09/B6 permissions',sum(r['G09_release']!='NO' or r['B6_import']!='NO' for r in d),0),
    ('B4b eligible rows',len(h),0)]:
    check(name,actual,expected,'records, not demand',scope)
write('Independent_tests.csv',['test','actual','expected','units','result','basis'],out)
print(len(out),'checks passed')
