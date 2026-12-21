"""Verify the frozen v002 review from a project checkout. No network or writes."""
import csv
import io
import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SNAPSHOT = '5107817f2264581b696e7fb4a79e7d903a7be29e'


def rows(path):
    if isinstance(path, str):
        raw = subprocess.check_output(['git', 'show', SNAPSHOT + ':' + path], cwd=ROOT)
    else:
        raw = path.read_bytes()
    return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))


def index(records, key):
    result = {row[key]: row for row in records}
    assert len(records) == len(result) and '' not in result, key
    return result


def verify():
    tables = {file.stem: rows(file) for file in HERE.glob('*.csv')}
    for name, records in tables.items():
        assert records and all(None not in row and None not in row.values() for row in records), name
        assert all(not v.startswith(('=', '+', '@', '-')) for row in records for v in row.values()), name

    queue = index(tables['RESEARCH_QUEUE'], 'Brief ID')
    assert len(queue) == 63
    assert Counter(i['Priority'] for i in queue.values()) == {'High': 36, 'Medium': 24, 'Low': 3}
    assert Counter(i['Evidence gap'] for i in queue.values()) == {
        'Missing': 30, 'Mixed': 6, 'Low confidence': 27}
    assert Counter(i['Primary evidence needed'] for i in queue.values() if i['Priority'] == 'High') == {
        'Company records': 24, 'Technical evidence': 5, 'Legal review': 4, 'Public sources': 3}
    assert [k for k, i in queue.items() if i['Priority'] == 'High'
            and i['Primary evidence needed'] == 'Public sources'] == ['B01', 'L13', 'P02']
    assert len({i['Specific follow-up research question'] for i in queue.values()}) == 63
    assert all(all(v for k, v in i.items() if k != 'Prior gap IDs') for i in queue.values())

    prior = index(rows('03_Registers/RESEARCH_GAP_REGISTER.csv'), 'gap_id')
    wave = index(rows('05_Quality_Control/WAVE8_REVIEW/INTERIM_RECONCILIATION.csv'), 'gap_id')
    cross = index(tables['GAP_CROSSWALK'], 'Prior gap ID')
    assert prior.keys() == wave.keys() == cross.keys() and len(prior) == 112
    linked = [k for i in queue.values() for k in i['Prior gap IDs'].split()]
    assert len(linked) == len(set(linked)) == 108
    assert set(prior) - set(linked) == {'A2-10', 'A3-09', 'A4-04', 'B2-07'}
    for k, orig in prior.items():
        target = cross[k]['Brief ID']
        assert orig['status'] == wave[k]['recommended_status'] == cross[k]['Inherited status']
        assert cross[k]['Interim PDF page'] == orig['report_page']
        if orig['status'] == 'CLOSED':
            assert target == 'Scoped closure'
        else:
            assert k in queue[target]['Prior gap IDs'].split()
    assert sum(bool(i['Prior gap IDs']) for i in queue.values()) == 55

    claims = rows('03_Registers/CLAIM_REGISTER.csv')
    assumptions = rows('03_Registers/ASSUMPTION_REGISTER.csv')
    for owner in 'A5a B4b A5b B5 A6 B6 A7 B7'.split():
        claims.extend(rows(f'02_Research/{owner}/v001/CLAIMS.csv'))
        assumptions.extend(rows(f'02_Research/{owner}/v001/ASSUMPTIONS.csv'))
    assert len(index(claims, 'claim_id')) == 1173
    assert len(index(assumptions, 'assumption_id')) == 222
    assert index(assumptions, 'assumption_id').keys() == index(tables['ASSUMPTION_INDEX'], 'Assumption ID').keys()
    labels = {i['claim_id']: i.get('inference_status') or i.get('conclusion') for i in claims}
    assert Counter(labels.values()) == {
        'CONDITIONAL': 250, 'INSUFFICIENT': 75, 'CONTRADICTED': 31, 'SUBSTANTIATED': 817}
    exceptions = index(tables['CLAIM_EXCEPTIONS'], 'Claim ID')
    assert {k: v for k, v in labels.items() if v != 'SUBSTANTIATED'} == {
        k: i['Inference as recorded'] for k, i in exceptions.items()}
    mapping = index(tables['FINDINGS_MAP'], 'Finding')
    expected = {next(iter(i.values())) for n in range(5, 9)
                for i in rows(f'05_Quality_Control/WAVE{n}_REVIEW/FINDINGS.csv')}
    assert set(mapping) == expected and len(mapping) == 21
    controls = index(tables['CONTROL_ACTIONS'], 'Control')
    assert len(controls) == 7
    assert all(set(i['Brief or control IDs'].split()) <= queue.keys() | controls.keys()
               for i in mapping.values())
    assert len(tables['SOURCE_LIMITS']) == 27
    population = rows('02_Research/B7/v001/EXHIBITS/E12.2_population.csv')
    assert len(index(population, 'opportunity_id')) == 45 and all(i['G09_release'] == 'NO' for i in population)
    assert Counter(i['proposed_GB2'] for i in population) == {'CONDITIONAL': 38, 'EXCLUDE': 7}
    for i in rows('05_Quality_Control/WAVE8_REVIEW/TIMING_BRIDGE.csv'):
        if float(i['rate']) == 0.1 and i['first_cash'] in ('2028', '2029'):
            assert (round(float(i['B7_CNY'])), round(float(i['PV_104_pairs_CNY']))) == (
                (348198, 982) if i['first_cash'] == '2028' else (488213, -286091))
    html = (HERE / 'GAP_REVIEW.html').read_text(encoding='utf-8')
    data = json.JSONDecoder().raw_decode(html.split('const data=', 1)[1])[0]
    assert data == [list(i.values()) for i in queue.values()]
    prompts = json.JSONDecoder().raw_decode(html.split(',prompts=', 1)[1])[0]
    md = (HERE / 'RESEARCH_PROMPTS.md').read_text(encoding='utf-8')
    assert prompts.keys() == queue.keys()
    for k, prompt in prompts.items():
        assert prompt in md and queue[k]['Specific follow-up research question'] in prompt
    for link in re.findall(r'\]\(([^)#]+)', (HERE / 'REVIEW.md').read_text(encoding='utf-8')):
        assert (HERE / link).exists(), link
    if shutil.which('pdftotext'):
        pdf = subprocess.check_output(['pdftotext', str(HERE / 'GAP_REVIEW.pdf'), '-']).decode()
        pages = [p for p in pdf.split('\f') if p.strip()]
        assert len(pages) == 24
        assert all(k in pdf and i['Specific information or confidence gap'] in ' '.join(pdf.split())
                   for k, i in queue.items())
        print('PASS 24 PDF pages and all 63 brief titles')
    print('PASS 112 earlier items, 63 briefs, 1173 claim rows, 222 assumptions, 21 findings, controls, prompts and links')


if __name__ == '__main__':
    verify()
