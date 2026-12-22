"""Reproduce the file, population and parity checks using Python and openpyxl."""
from pathlib import Path
import csv
from collections import Counter
import math
from datetime import date
from openpyxl import load_workbook
root=Path(__file__).resolve().parents[5]
def read(path):
    with open(root/path,encoding="utf-8-sig",newline="") as s:
        return list(csv.DictReader(s))
def exhibit(id, name):
    return read(f"02_Research/{id}/v001/EXHIBITS/{name}.csv")
def verify(v,u):
    assert math.isclose(float(v),u,rel_tol=1e-12,abs_tol=1e-10),(v,u)
def df(r,y):
    days=(date(y,12,31)-date(2026,12,19)).days
    return (1+r)**(-days/365)
def pv(r,first,last):
    return sum(df(r,y) for y in range(first,last+1))
def cash(r,first,last):
    return 1e6/pv(r,first,last)
a=exhibit("A6","E6.3_thresholds")
for row in a:
    r=float(row["rate"])
    end=2026+int(row["years"])
    k=cash(r,2027,end)
    verify(row["PV_factor"],pv(r,2027,end))
    verify(row["annual_net_per_1m"],k/1e6)
    verify(row["after_tax_CNY_per_unit_to_cover_1m"],k/int(row["paid_components_or_sets_per_year"]))
    assert int(row['minimum_whole_sets_per_year_of_100'])==math.floor(k/1e4)+1
b=exhibit("B6","E11.3_timing")
c=exhibit("B7","E12.3_timing")
for row in b:
    r=float(row["rate"])
    start=int(row["first_FCFF"])
    k=cash(r,start,int(row["last_FCFF"]))
    verify(row["annual_net_FCFF_CNY_m"],k/1e6)
    cross=[v for v in c if float(v["rate"])==r and int(v["first_year"])==start]
    assert len(cross)==1
    verify(cross[0]["parity_net_annual_CNY"],k)
assert (len(a),len(b),len(c))==(60,20,20)
print("A6 parity rows",len(a),"B6/B7 timings in each file",len(b))
for y in (2027,2028,2029):
    print(y,"–2031 at 10%, CNY annual parity per CNY 1m paid at entry",cash(.1,y,2031))
print("10% timing 2028 to 2027, PV per unit",df(.1,2027)-df(.1,2028),"permanent 2027 loss avoided",df(.1,2027))
a=exhibit("A6","E6.1_requirements")
assert len(a)==8 and all(v["actual_residual"]=="Unknown" for v in a)
a=exhibit("A6","E6.1_structures")
assert len(a)==len({v["structure_id"] for v in a})==12 and all(v["A6_import"]=="NO" for v in a)
b=read("05_Quality_Control/Partner_Release_v003/GB2_POPULATION.csv")
assert len(b)==len({v["opportunity_id"] for v in b})==45
assert len({j for v in b for j in v["project_ids"].split("|")})==46
assert Counter(v["approved_GB2"] for v in b)=={"CONDITIONAL":38,"EXCLUDE":7}
assert all(v["G09_release"]=="NO" for v in b)
print("8 A6 requirements unknown, 12 structures held. GB2 46 project IDs, 45 keys, 38 conditional and 7 exclusions. No G09.")
models={r['model_id']:r['accepted_model_path'] for r in read('03_Registers/MODEL_REGISTER.csv')}
assert models['B6-M02']==models['B7-M01']
for name,status in [('A6-M01',{'Access!B19':'Hold','Quote!B6':'Hold','Quote!F8':'Unknown','Quote!G8':'Withheld'}),('B6-M02',{'Mandate!B24':'Hold','Transfer!B23':'Hold','Pilot!B25':'Unknown'}),('C1-M01',{'Paths!H41':'Hold','Signed!B38':'Hold'})]:
    book=load_workbook(root/models[name],data_only=True)
    for cell,target in status.items():
        tab,ref=cell.split('!')
        assert book[tab][ref].value==target
    print(name, "cached states",status)
print("Passed. No user-input cases or company performance results inferred.")
