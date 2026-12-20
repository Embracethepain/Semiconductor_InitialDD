"""Read-only PMO structural checks. Run from a repository checkout."""
import csv, re, hashlib
from pathlib import Path
from graphlib import TopologicalSorter

Q = Path(__file__).resolve().parent
root = Q.parent
R = root / '03_Registers'
plan = (root/'RESEARCH_PLAN.md').read_text(encoding='utf-8')
bp = (root/'SLIDE_BLUEPRINT.md').read_text(encoding='utf-8')
def rows(name, base=Q, expected=None):
    with (base/name).open(encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        if expected is not None:
            assert reader.fieldnames == expected, name
        result = list(reader)
        assert all(None not in row and None not in row.values() for row in result), name
        return result

def by(records, key):
    result = {r[key]: r for r in records}
    assert '' not in result and len(result) == len(records)
    return result

def split(s):
    return s.split('|') if s else []

assert __debug__, 'Do not disable assertions'
schemas = re.findall(r'^.([A-Z_]+\.csv). *[^\n]*\n\x60{3}csv\n(.*)', plan, re.M)
assert len(schemas) == 12
data = {n: rows(n, Q if (Q/n).is_file() else R, h.split(',')) for n,h in schemas}
t = by(data['TASK_TRACKER.csv'], 'assignment_id')
g = by(data['GATE_LOG.csv'], 'gate_id')
c = by(rows('ASSIGNMENT_CHECKS.csv'), 'assignment_id')
x = by(rows('EXHIBIT_INDEX.csv'), 'exhibit_id')
s = by(rows('SLIDE_MAP.csv'), 'slide_id')
ids = '00 A1 A2 A3 A4 A5a A5b A6 A7 B1 B2 B3 B4a B4b B5 B6 B7 C1 C2 C3 C4 C5 D1 D2 D3'.split()
assert list(t) == list(c) == ids and len(g) == 11
assert set(g) == set('G0 GA1 GA2 GA3 GB1 GB2 GB3 GC1 GC2 GD1 GD2'.split())
assert [r['lead_assignment'] for r in s.values()] == 'D1 D1 A3 A4 A5b A6 A7 B2 B4b B5 B6 B7 C5 C2'.split()
for folder in ['00_Sources/Restricted', '00_Sources/Public_Research','01_Prompts','02_Research','03_Registers','04_Financial_Models','05_Quality_Control','06_Final_Synthesis']:
    assert (root/folder).is_dir(), folder
files = rows('INPUT_MANIFEST.csv')
assert len(files) == len({f['sha256'] for f in files}) == 44
offline = {'INV-%03d' % i for i in range(7,15)}
assert {row['source_id'] for row in data['SOURCE_INVENTORY.csv'] if row['access_status']=='OFFLINE'} == offline
included = [f for f in files if f['id'] not in offline]
assert len(included)==36
for f in included:
    assert hashlib.sha256((root/f['path']).read_bytes()).hexdigest() == f['sha256'], f['path']
print('PASS   36 shared files match manifest, 8 offline sources excluded, 12 schemas, 25 assignments, 11 gates')
edges = {}
for a in ids:
    assert (root/'02_Research'/a).is_dir()
    assert c[a]['hard_prerequisite_ids'] == t[a]['hard_prerequisite_ids']
    assert c[a]['entry_gate_ids'] == t[a]['gate_ids']
    edges[a] = split(t[a]['hard_prerequisite_ids'])
    assert set(edges[a]) <= t.keys() and a not in edges[a]
    assert set(split(t[a]['gate_ids'])) == {k for k in g if a in split(g[k]['release_assignment_ids'])}
    assert set(split(c[a]['triggers_gate_ids'])) == {k for k in g if a in split(g[k]['trigger_assignment'])}
    prompt = (root/c[a]['prompt_path']).read_text(encoding='utf-8')
    assert prompt.splitlines()[0] == '# ZJI DD '+a+' — '+t[a]['assignment_name']
    assert '**Slide alignment:** '+c[a]['prompt_slide_role'] in prompt
    assert '**Prerequisite inputs:** '+c[a]['prompt_inputs'] in prompt
    expected = re.findall(r'^(E(?:-D)?\d+\.\d+) ',prompt,re.M)
    assert expected == split(c[a]['exhibit_ids']) == [e for e,v in x.items() if v['assignment_id']==a]
    assert set(expected) <= set(split(t[a]['required_deliverables']))
    for e in expected:
        line = prompt.splitlines()[int(x[e]['line_number'])-1]
        assert line == e+' '+x[e]['prompt_requirement']
    if a.startswith('D'):
        matrix = [line for line in prompt.splitlines() if re.match(r'^\d+ \| ',line)]
        assert len(matrix)==14
        for line in matrix:
            n,question,teams,core = line.split(' | ')
            norm = lambda z: re.sub(r'[(), ]|evidence-backed only','',z.replace(' (evidence-backed only)',''))
            assert s[n]['decision_question']==question
            assert norm(s[n]['matrix_roles']) == norm(teams)
            assert norm(s[n]['core_exhibit']) == norm(core)
assert len(x)==79
for n, row in s.items():
    header = bp.split('### Slide '+n+' — ')[1].split('**Purpose')[0]
    assert '**Lead:** '+row['lead_assignment'] in header
    expected = []
    for prefix,start,end in re.findall(r'(E(?:-D)?\d+)\.(\d+)(?:–E(?:-D)?\d+\.(\d+))?',header.split('**Exhibits:**')[1]):
        expected.extend(prefix+'.'+str(i) for i in range(int(start),int(end or start)+1))
    assert set(split(row['specific_exhibit_ids']))==set(expected),n
non_slide = set(x) - {e for row in s.values() for e in split(row['specific_exhibit_ids'])}
assert non_slide == {'E-D1.2','E-D2.1','E-D2.2','E-D2.3','E-D3.1','E-D3.2','E-D3.3','E-D3.4'}
print('PASS   14 slide leads, 3 integration maps, 79 unique prompt exhibits with exact line references')
assert [a for a in ids if not edges[a]]==['00']
assert 'B3' not in edges['B2'] and 'B2' in edges['B3']
assert 'C3' in edges['C4'] and 'A7' in edges['C5']
assert set(edges['D1'])==set(ids[:22])
for i in [23,24]:
    assert set(edges[ids[i]])==set(ids[:i])
graph = {a: deps+split(t[a]['gate_ids']) for a,deps in edges.items()}
for k,v in g.items():
    graph[k] = split(v['trigger_assignment'])+split(v['required_review_ids'])
    assert set(graph[k]+split(v['release_assignment_ids'])) <= t.keys()
for overlap in [False, True]:
    test = dict(graph)
    if overlap:
        test['C5'] = graph['C5']+['B1','B2']
    order = list(TopologicalSorter(test).static_order())
    assert len(order)==36 and order[0]=='00' and order[-1]=='D3'
    for k,deps in test.items():
        assert all(order.index(d)<order.index(k) for d in deps)
print('PASS   Assignment and gate graph acyclic with or without C5 overlap. Sole starting ID = 00')
print('       One feasible order (does not grant releases)')
print('       '+' '.join(order))
