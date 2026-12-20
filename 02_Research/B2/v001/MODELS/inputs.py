"""From a fresh build directory run python /path/to/MODELS/inputs.py to stage workbook inputs."""
import csv, pathlib, json
v = pathlib.Path(__file__).resolve().parent.parent
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
data = {k: rows(v/'EXHIBITS'/('E8.'+file+'.csv')) for k,file in zip(['seg','apps','bench','gate','edge'],['5_segments','4_applications','6_benchmarks','6_gates','6_edges'])}
data['sources'] = rows(v/'SOURCES.csv')
with open('inputs.json','w',encoding='utf-8') as f:
    json.dump(data,f)
