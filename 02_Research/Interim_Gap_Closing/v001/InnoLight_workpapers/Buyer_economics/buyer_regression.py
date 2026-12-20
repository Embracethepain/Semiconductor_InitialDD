"""Reproduce B2-07 on disposable copies only.

Python 3 with openpyxl, LibreOffice soffice on PATH.
python buyer_regression.py [path/to/B2_buyer_tests.xlsx]
All prices, watts and tariffs are synthetic inputs, never supplier quotes.
"""
from pathlib import Path
import tempfile,openpyxl,subprocess,csv,hashlib,sys
source=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('original_B2_buyer_tests.xlsx'))
baseline=hashlib.sha256(source.read_bytes()).hexdigest()
print('Original workbook SHA256',baseline)
tests={
'control':{},
'invalid-currency':{'E8':'ZZZ'},
'missing-benchmark-price':{'C11':None},
'missing-candidate-price':{'C12':None},
'zero-line-rate':{'Link cases!E12':0},
'zero-demand':{'Link cases!B20':0},
'failed-eligibility':{'C8':'NO'},
'double-path-only':{'G8':2},
'double-path-matched':{'G8':2,'D11':2000,'D12':2800,'C18:G18':144,'C26:G26':118,'E11':1000,'E12':600},
'blank-energy':{'C18':None},
'zero-price':{'C12':0},
'negative-quote':{'C12':-1},
'invalid-path':{'G8':3},
}
inputs={'C8':'YES','E8':'USD','C11':1000,'C12':1700,'D11':1000,'D12':1400,'E11':500,'E12':300,'C16:G16':1.2,'C17:G17':0.1,'C18:G18':72,'C26:G26':59}
for i in [20,21,22,28,29,30]:inputs[f'C{i}:G{i}']=0
with tempfile.TemporaryDirectory() as td:
 tmp=Path(td)
 out=tmp/'after'
 out.mkdir()
 for label,changes in tests.items():
  w=openpyxl.load_workbook(source)
  for key,val in (inputs|changes).items():
   sheet,cell=key.split('!') if '!' in key else ('Buyer cost',key)
   if ':' in cell:
    for row in w[sheet][cell]:
     for c in row:c.value=val
   else:w[sheet][cell].value=val
  w.save(tmp/(label+'.xlsx'))
 result=subprocess.run(['soffice','-env:UserInstallation='+(tmp/'lo').as_uri(),'--headless','--convert-to','xlsx','--outdir',str(out),*map(str,tmp.glob('*.xlsx'))],capture_output=True,check=True)
 cells=['C6','C7','C32','C38','B11','B12','G11','G12']
 with open('buyer_regression.csv','w',encoding='utf-8',newline='') as f:
  writer=csv.writer(f)
  writer.writerow(['case','edits','unit ceiling C6','savings C7','2027 saving C32','parity check C38','incumbent modules B11','candidate modules B12','incumbent total G11','candidate total G12'])
  for label,changes in tests.items():
   r=openpyxl.load_workbook(out/(label+'.xlsx'),data_only=True)['Buyer cost']
   writer.writerow([label,repr(changes),*[r[k].value for k in cells]])
assert baseline==hashlib.sha256(source.read_bytes()).hexdigest()
print(Path('buyer_regression.csv').read_text())
