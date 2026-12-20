import os,json,csv,sys
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
d={}
for k,n in zip('reg paths gates defs funnel queue sets rights src'.split(),'E5.1_register E5.1_paths E5.2_gates E5.2_definitions E5.2_funnel E5.3_matrix E5.3_sets MODELS/rights SOURCES'.split()):
 d[k]=list(csv.DictReader(open(('EXHIBITS/' if n.startswith('E5') else '')+n+'.csv',encoding='utf-8-sig')))
(Path(sys.argv[1])/'inputs.json').write_text(json.dumps(d,ensure_ascii=False))
