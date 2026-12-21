"""Read-only workbook tests. Supply the directory of LibreOffice recalculations as argument 1."""
import math,sys,csv,pathlib,openpyxl,datetime as dt
path=pathlib.Path(sys.argv[1])
expected={'C4_measurement':'Hold','valid':'Review only','tie':'Stop','weekly':'Stop','month':'Stop','missing':'Hold','tail':'Stop','loss':'Stop','gross':'Stop','invalid':'Hold','excess':'Review only','stale':'Hold'}
dt0=dt.date(2026,12,19)
def df(y):return 1.1**(-(dt.date(y,12,31)-dt0).days/365)
out=[]
for k,v in expected.items():
    book=openpyxl.load_workbook(path/(k+'.xlsx'),data_only=True)
    err=[(s.title,c.coordinate) for s in book for row in s for c in row if c.data_type=='e']
    assert not err,(k,err)
    review=book['Review']
    assert [review['B'+str(i)].value for i in [8,9,10]]==[46,45,0]
    assert review['B16'].value==v,(k,review['B16'].value)
    x,y=[review['B'+str(i)].value for i in [14,15]]
    if k in ['missing','invalid','C4_measurement']:assert x==y=='Unknown'
    else:
        z=(.016 if k=='tie' else .020)*df(2028)-.01-(.015*df(2033) if k=='tail' else 0)
        assert math.isclose(x,z,abs_tol=1e-12) and math.isclose(y,z+.01-.016*df(2028),abs_tol=1e-12)
    l=book['Laser']
    assert l['B17'].value==('Unknown' if k in ['C4_measurement','excess'] else 5)
    if k!='C4_measurement':
        assert (l['B9'].value,l['B10'].value,l['B20'].value)==(30,60,.00016)
    p=book['Parity']
    assert p['C13'].value==51 and math.isclose(p['C12'].value,df(2027)-df(2028))
    assert math.isclose(p['C17'].value,1e6/sum(df(a) for a in range(2028,2032)))
    out.append([k,v,review['B16'].value,x,y,l['B17'].value,len(err),'PASS','Arithmetic only. Synthetic inputs except blank delivery.'])
w=csv.writer(sys.stdout);w.writerow(['case','expected_cash_screen','actual_cash_screen','vs_SQ_CNY_m','vs_ALT_CNY_m','Laser_delta_units','formula_errors','result','limits']);w.writerows(out)
