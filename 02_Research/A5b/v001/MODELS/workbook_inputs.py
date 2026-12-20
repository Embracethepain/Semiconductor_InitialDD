"""Populate the workbook builder from the delivered tables. Run from a scratch folder."""
from pathlib import Path
import csv,json
root=Path(__file__).resolve().parents[1]
def read(n):
    with open(root/'EXHIBITS'/(n+'.csv'),encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))
data={'fin':read('E5.4_financials'),'a':read('E5.6_inputs'),'f':read('E5.5_funnel')[:5]}
Path('input.json').write_text(json.dumps(data),encoding='utf8')
Path('final').mkdir(exist_ok=True)
