"""Read-only PMO verification of the DD 00 repository copy. Run with Python and PyMuPDF."""
from pathlib import Path
import csv, io, re, hashlib, math, datetime, zipfile, fitz
from xml.etree import ElementTree as ET
from collections import Counter
q=Path(__file__).resolve().parent
root=q.parent
d=root/'02_Research/00/v001/repository'
assert __debug__
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,strict=True))
def data(pattern):return rows(next((d/'data').glob(pattern+'.csv')))
def close(x,y):return math.isclose(float(x),float(y),rel_tol=1e-11,abs_tol=1e-7)
print('DD 00 v2.0 / PMO receipt v001')
for p in sorted(d.glob('ZJI*')):
    print(p.name,hashlib.sha256(p.read_bytes()).hexdigest())
with zipfile.ZipFile(d/'ZJI_DD00_data.zip') as archive:
    assert archive.testzip() is None
    assert all(archive.read(k)==(d/'data'/k).read_bytes() for k in archive.namelist())
    manifest=data('00_Manifest')
    assert set(archive.namelist())=={r['File'] for r in manifest}|{'README.txt','00_Manifest.csv'}
    for r in manifest:
        assert len(rows(d/'data'/r['File']))==int(r['Data rows']),r['File']
    print('Archive members',len(archive.namelist()),'manifest tables with matching row counts',len(manifest))
with fitz.open(d/'ZJI_DD00_brief.pdf') as doc:
    assert all(p.get_text().strip() and p.get_pixmap(matrix=fitz.Matrix(.5,.5)).width>0 for p in doc)
    print('PDF pages opened and rendered',len(doc))
ns='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
cells={}; ff={}; errors=[]
with zipfile.ZipFile(d/'ZJI_DD00.xlsx') as z:
    assert z.testzip() is None
    wb=ET.fromstring(z.read('xl/workbook.xml'))
    ss=[''.join(t.itertext()) for t in ET.fromstring(z.read('xl/sharedStrings.xml'))] if 'xl/sharedStrings.xml' in z.namelist() else []
    sheets=wb.find(ns+'sheets')
    for i,tab in enumerate(sheets,1):
        name=tab.get('name')
        xml=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
        for c in xml.iter(ns+'c'):
            loc=name+'!'+c.get('r')
            if c.get('t')=='e':errors.append(loc)
            v=c.findtext(ns+'v')
            if c.get('t')=='s':v=ss[int(v)]
            if c.get('t')=='inlineStr':v=''.join(c.find(ns+'is').itertext())
            cells[loc]=v
            if c.find(ns+'f') is not None: ff[loc]=c.findtext(ns+'f')
    print('Worksheets',len(sheets),'Excel errors',len(errors),'formula cells',len(ff))
    assert not errors
    idx=data('Formula_index')
    mismatches=[r['Sheet']+'!'+r['Cell'] for r in idx if ff.get(r['Sheet']+'!'+r['Cell'])!=r['Excel formula without leading equals']]
    print('Formula-index differences',len(mismatches),mismatches[:5])
    assert len(idx)==len(ff) and not mismatches
def same(x,y):
    if x==y:return True
    try:return close(x,y)
    except (ValueError,TypeError):return False
bad=[r['Workbook locator'] for r in data('*Financial_long') if not same(cells.get(r['Workbook locator']),r['Comparable or house value'])]
print('Long series',len(data('*Financial_long')),'raw locator differences',len(bad),bad[:20])
assert len(bad)==14
for r in data('*Financial_long'):
    loc=r['Workbook locator']
    if loc in bad:
        assert loc.startswith('Forecasts!G') and r['Key']=='Cap' and close(-float(cells[loc]),r['Comparable or house value']) and close(cells[loc.replace('!G','!H')],r['Comparable or house value'])
print('All 14 are disclosed sign changes from signed G to positive spend H. No unexplained differences.')
print('Reported controls',Counter(r['Result'] for r in data('*Checks')))
for r in data('*Checks'):
    assert abs(float(r['Calculated'])-float(r['Reference']))<=float(r['Tolerance'])
for t in ('Claims','Sources','Dictionary','Requests','Register','Reported'):
    items=data('*_'+t);keys=[next(iter(r.values())) for r in items]
    print(t,len(items),'distinct IDs',len(set(keys)))
    assert len(items)==len(set(keys))
control=rows(q/'G0_SPOT_CHECK.csv')
flows={r['Consolidated PRC']:r for r in data('*Flows')}
for r in control:
    name={'Cash purchases of long-term assets':'Long-asset cash purchases','Cash and equivalents':'Closing cash and equivalents','Financing inflow, net':'Financing cash flow'}.get(r['metric'],r['metric'])
    period=r['2026_period'].replace('30 September','9M')+':26'
    assert close(flows[name][period],float(r['recalculated_CNY'])/1e6)
print('Matches to prior filing checks',len(control))
count=0
for r in list(flows.values())[:27]:
    for yr,nperiod in [('25',4),('26',3)]:
        periods=['Q1:'+yr,'H1:'+yr,'9M:'+yr,'FY'+yr]
        for j in range(1,nperiod):
            previous,current,quarter=r[periods[j-1]],r[periods[j]],r[f'Q{j+1}:'+yr]
            if any(k in ('Unknown','n/a','') for k in [previous,current,quarter]):continue
            assert close(float(current)-float(previous),quarter),(r,yr,j)
            count+=1
print('Quarter differences tested',count)
for r in data('*_PV'):
    factors=[(1+float(r['Rate']))**(-((datetime.date(year,12,31)-datetime.date(2026,12,19)).days/365)) for year in range(2027,2032)]
    assert close(float(r['Example cost'])/sum(factors),r['Annual FCFF needed'])
    assert all(close(r[str(2027+j)],v) for j,v in enumerate(factors))
print('All four ACT/365 sensitivities and 20 discount factors agree')
alloc=data('*Proceeds')
assert close(sum(float(r['Share']) for r in alloc[:-1]),1)
assert close(sum(float(r['Full model']) for r in alloc[:-1]),52891+7938.7)
buy=data('*Repurchases')
assert sum(int(r['Shares']) for r in buy)==882662 and close(sum(float(r['Price paid, CNY']) for r in buy),401944718.94)
print('Proceeds allocation and repurchase totals reconcile within submission')
names={'S140':'2026_Q1_Report','S081':'2026_HY1_Report','S034':'2026_Q3_Report','S167':'2025_FY_Report','S155':'2025_FY_Accompanying report'}
for k,stem in names.items():
    with fitz.open(root/'00_Sources'/(stem+'.pdf')) as doc:
        pages=[''.join(p.get_text().split()) for p in doc]
    vals=[r for r in data('*Reported') if r['Source'].startswith(k) and r['Reported CNY']!='Unknown']
    misses=[]
    for r in vals:
        v=format(float(r['Reported CNY']),',.2f')
        if not any(v in p for p in pages):misses.append(r['Data ID'])
    print(k,'amount occurrence only (not line/column verification)',len(vals)-len(misses),'of',len(vals),'exceptions',misses[:10])
