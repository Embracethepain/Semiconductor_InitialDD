"""Read-only PMO verification against pinned input revisions and PR blobs.
Run from the project checkout with the full Git history, Python 3.10+ and normal assertions.
"""
import csv
import hashlib
import io
import json
import math
import re
import subprocess
import zipfile
from collections import Counter
from datetime import date
from decimal import Decimal as D
from functools import lru_cache
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
BASE = '7a0d054c291e8e376e3708d9ccfc0e8e3a40ed5d'
BRANCHES = {
    1: (15, 'a643082d1abecae18a256114f5531da109cbc931'),
    2: (20, '7a403be46d4852988a45a26284b12749ca3ae437'),
    3: (16, '7f62ba09725981faa457a25e94040ac17845252c'),
    4: (21, 'f561664aef7018a273251389e81b78034f301260'),
    5: (22, '1f7dea68a4434053fce159a7278da856a32cbd26'),
    6: (17, '51112ed527dcf1921017ffa0344e7f97bad38905'),
    7: (19, '0b84bec5a023e44d917851d456961feac8a8d027'),
    8: (18, '1ac3667e741643f5742bb03d9d96501dae2db93f'),
}
GAP = Path('02_Research/Gap_Review_v002')
QC = Path('05_Quality_Control/Gap_Review_v002_Reconciliation')
INITIAL = Path('05_Quality_Control/RESEARCH_GAP_REVIEW_v002')
DIRS = {int(p.parent.name[:2]): p for p in sorted(GAP.glob('0*/v001'))}
LOGS = ['READ_LOG','READ_LOG','READ_LOG','PROJECT_READS','EXHIBITS/18_project_read_log',
        'Materials','Tables/Materials','EVIDENCE/Read_log']
VERDICTS = ['VERDICTS','VERDICTS','EXHIBITS/Brief_verdicts','VERDICTS',
            'EXHIBITS/15_verdicts','EXHIBITS/Brief_verdicts','CLAIMS','Verdicts']


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as h:
        return list(csv.DictReader(h))


def tab(n, name):
    return read(DIRS[n] / (name + '.csv'))


@lru_cache(None)
def tree(rev):
    assert re.fullmatch('[a-f0-9]{40}', rev)
    return {path: meta.split()[2] for line in git('ls-tree','-r','--full-tree','-z',rev).decode().split('\0')
            if line for meta,path in [line.split('\t',1)]}


@lru_cache(None)
def digest(blob):
    return sha(git('cat-file','blob',blob))


def verify_inputs():
    rows = []
    for i, log in enumerate(LOGS, 1):
        for rec in tab(i,log):
            p = next(rec[k] for k in ('file','path','record_in_supplied_repo','repository_path','main_path') if k in rec)
            rev = rec.get('revision',rec.get('commit',BASE))
            ref = rec.get('git_blob','')
            h = rec.get('sha256',rec.get('local_sha256',rec.get('content_sha256','')))
            b = tree(rev).get(p,'')
            state = 'checked'
            if not b:
                state = 'no file'
            elif len(ref) == 40 and ref != b or len(h) == 64 and digest(b) != h:
                state = 'mismatch'
            elif len(ref) != 40 and len(h) != 64:
                state = 'path only'
            rows.append([str(i),log,p,rev,b,state])
    return rows


def inventory():
    result = []
    for i,d in DIRS.items():
        pr, rev = BRANCHES[i]
        assert git('merge-base',BASE,rev).decode().strip() == BASE
        files = {f.relative_to(d).as_posix():f for f in d.rglob('*') if f.is_file()}
        changes = git('diff','--name-status',BASE,rev).decode().splitlines()
        assert {f'A\t{f}' for f in files.values()} == set(changes)
        manifest = {s[66:]:s[:64] for s in (d/'SHA256SUMS.txt').read_text().splitlines()}
        assert len(manifest) == len((d/'SHA256SUMS.txt').read_text().splitlines())
        for name,h in manifest.items():
            assert sha(files[name].read_bytes()) == h
        archived = {}
        with zipfile.ZipFile(next(d.rglob('*.zip'))) as z:
            assert not z.testzip()
            tag = next(n for n in z.namelist() if n.endswith('SHA256SUMS.txt'))
            prefix = tag[:-14]
            src = {s[66:]:s[:64] for s in z.read(tag).decode().splitlines()}
            assert src.keys() == manifest.keys()
            assert len(z.namelist()) == len(src) + 1
            for name in list(src) + ['SHA256SUMS.txt']:
                data = z.read(prefix + name)
                if name in src:
                    assert sha(data) == src[name]
                archived[name] = sha(data)
                if files[name].read_bytes() != data:
                    assert i == 2 and name in ('rebuild.py','SHA256SUMS.txt')
                    if name == 'rebuild.py':
                        assert data.rstrip(b'\r\n') == files[name].read_bytes().rstrip(b'\r\n')
                    else:
                        assert [k for k in src if src[k] != manifest[k]] == ['rebuild.py']
        for name,f in sorted(files.items()):
            raw = f.read_bytes()
            blob = tree(rev)[str(f)]
            assert raw and hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest() == blob
            assert not raw.startswith(b'version https://git-lfs')
            units = ''
            if f.suffix == '.csv':
                reader = csv.reader(io.StringIO(raw.decode('utf-8-sig')),strict=True)
                header = next(reader)
                data = list(reader)
                assert all(len(line)==len(header) for line in data) and len(set(header))==len(header)
                units = str(len(data))
            elif f.suffix == '.pdf':
                assert raw.startswith(b'%PDF') and b'%%EOF' in raw[-1024:]
            elif f.suffix == '.xlsx':
                with zipfile.ZipFile(f) as z:
                    assert not z.testzip()
                    assert not any('vbaProject' in k or 'externalLinks/' in k for k in z.namelist())
                    for k in z.namelist():
                        if k.endswith(('.xml','.rels')):
                            ET.fromstring(z.read(k))
            elif f.suffix != '.zip':
                raw.decode('utf-8-sig')
            h = sha(raw)
            status = 'outside archive' if name not in archived else 'identical' if archived[name]==h else '02 normalization'
            result.append([str(i),str(pr),rev,str(f),str(len(raw)),units,blob,h,
                           'match' if name in manifest else 'supplement or manifest',archived.get(name,''),status])
    return result


def links():
    def tuples(data, fields):
        return {tuple(row[k] for k in fields.split()) for row in data}

    pop = read(Path('02_Research/B7/v001/EXHIBITS/E12.2_population.csv'))
    frozen = tuples(pop, 'opportunity_id project_ids B4b_G01_G08 proposed_GB2 G09_release')
    a = tab(5,'EXHIBITS/01_universe')
    b = tab(7,'Tables/Population')
    c = tab(8,'EXHIBITS/Population')
    assert len(pop) == len(frozen) == len(a) == len(b) == 45 and len(c) == 57
    assert {t[-1] for t in frozen} == {'NO'}
    assert frozen == tuples(a,'key project_ids historical_G01_G08 historical_flag historical_G09')
    assert frozen == tuples(b,'research_key project_keys G01_08 provisional_scope independent_G09_on_file')
    assert frozen == tuples([x for x in c if 'OPP' in x['input_ID']],
                            'input_ID project_or_path mode_or_screen classification admission')
    assert Counter(x['test_open_lot'] for x in a) == {'unresolved':38,'contradicted':7}
    assert {x['complete_purchase_key'] for x in a} == {'NO'}
    assert Counter(x['verdict'] for x in tab(5,'EXHIBITS/08_gates')) == {'unresolved':312}
    assert len(tab(5,'EXHIBITS/11_state_inputs')) == 54
    assert {x['admission'] for x in c} == {'NO'}
    assert [int(r['variants_in_screen']) for r in sorted(tab(8,'EXHIBITS/Physical_match'),
                                                        key=lambda r:r['requirement'])] == [7,3,2,0,0,0,0,0]
    assert Counter(x['verdict'] for x in tab(8,'EXHIBITS/Margins')) == {'unresolved':198}
    assert len(tuples(tab(8,'EXHIBITS/Weekly_conflicts'), 'tier state period')) == 3168
    weeks = tab(1,'EXHIBITS/06_weekly_shortage')
    grid = tab(3,'EXHIBITS/Weekly_01')
    dates = tuples(weeks,'ISO_label_only from_inclusive through_inclusive')
    assert len(dates) == 27 and dates == tuples(grid,'ISO_week from_inclusive to_inclusive')
    assert len(tuples(grid,'screen example_center_nm_or_band ISO_week')) == 47*27 == len(grid)
    assert tuples(weeks,'L U') == {('Unknown',)*2}
    assert tuples(grid,'Nlo Nhi Clo Chi residual_low residual_high') == {('Unknown',)*6}
    supply = tab(2,'EXHIBITS/AVAILABILITY')
    assert len(supply) == 352 and tuples(supply,'InnoLight_low_chips InnoLight_high_chips') == {('Unknown',)*2}
    for path, n in [('WEEK_13',1300),('MONTH_61',6100),('TAIL',2500)]:
        assert len(tab(4,'EXHIBITS/'+path)) == n
    funds = tab(4,'EXHIBITS/HEADROOM')
    assert len(tuples(funds,'lane purpose')) == 300
    assert tuples(funds,'result first_missing_evidence first_actual_breach') == {
        ('no positive amount certified','2026-12-19','UNKNOWN')}


def challenge():
    k = {r['id']: D(r['result']) for r in tab(2,'EXHIBITS/CALCULATIONS')}
    cash = {r['metric']:r for r in tab(4,'EXHIBITS/OPERATING')}
    hist = {r['item']:D(r['result']) for r in tab(8,'EXHIBITS/Historical_bridge')
            if not r['item'].startswith(('Conditional','Guanghe'))}
    assert k['K4'] == D('953622834.48') + D('1605456503.58') + D('178653217.63') == hist['H1 combined prepayment proxy']
    assert k['K6'] == D('3183862401.46') - k['K4']
    assert k['K7'] == D('953622834.48') - D('948705015.17') == hist['H1 current prepayments aged over one year']
    assert k['K8'] == D('813565692.24') - k['K7']
    for factor, item in [('OCF_less_long_asset_cash','9M operating cash less long asset purchases'),
                         ('CCE_close','Sep group CCE')]:
        assert D(cash[factor]['9M_2026'])*10**6 == hist[item]
    for metric in ('OCF','Long_asset_cash','Customer_cash','OCF_less_long_asset_cash'):
        r = cash[metric]
        assert D(r['9M_2026']) - D(r['H1_2026']) == D(r['Q3_2026'])
    for p in ('9M_2026','Q3_2026','H1_2026'):
        assert D(cash['OCF'][p])+D(cash['Long_asset_cash'][p]) == D(cash['OCF_less_long_asset_cash'][p])
    net = hist['Offer base net'] + D('7938.7')
    assert net == hist['Estimated combined net']
    for rate, purpose in [('0.07','Supplier'),('0.03','Commercial')]:
        assert net*D(rate) == hist[purpose+' pro rata planning reference']
    paths = tab(3,'EXHIBITS/Optical_screen')
    assert len(paths) == 30
    for r in paths:
        loss = float(r['draft_OMA_min_dBm']) + float(r['stress_debit_incl_reserve_dB'])
        m = 10*math.log10(float(r['assumed_hot_EOL_mW']) / float(r['split'])) - loss
        assert abs(m-float(r['margin_to_draft_dB'])) < 1e-5
    rx = tab(6,'EXHIBITS/OSNR')
    assert len(rx) == 49
    assert [(x['Rx'], x['Tx'], D(x['required_dB']), D(x['B1_workbook_dB'])) for x in rx
            if D(x['required_dB']) != D(x['B1_workbook_dB'])] == [('E','C',D('24.0'),D('24.3'))]
    times = tab(7,'Tables/Timing_tie')
    assert len(times)==20
    for row in times:
        rate, first = float(row['rate']), int(row['first_YE'])
        factors = [(1+rate)**(-(date(y,12,31)-date(2026,12,19)).days/365) for y in range(first,2032)]
        pv = sum(factors)
        unit = 1000*6.70269*0.5
        for field,computed in [('PV_factor',pv),('independent_CNY',1e6/pv),('one_cash_parity_CNY',1e6/factors[0]),
                               ('PV_cap100_CNY',pv*100*unit-1e6),('PV_104_unconstrained_CNY',pv*104*unit-1e6)]:
            assert abs(float(row[field])-computed) < 1e-6
        assert int(row['strict_annual_pairs_50pct']) == math.floor(1e6/(pv*unit))+1
    checks = {r['control_in_memory']:r for r in tab(7,'Tables/B6_checks')}
    positive, mismatch = checks['positive'], checks['product mismatch']
    for row in [positive, mismatch]:
        assert all(row['M%d_E%d'%(j,20+j)]=='Pass' for j in range(4))
    assert positive['M1_product'] != mismatch['M1_product'] and positive['M1_G7_m'] == mismatch['M1_G7_m']
    pilot = {r['fixture']:r for r in tab(7,'Tables/Pilot_tests')}
    assert pilot['manual unsupported']['Pilot_B25'] == pilot['positive']['Pilot_B25'] == 'Review'
    assert pilot['double']['Pilot_B25'] == pilot['tail']['Pilot_B25'] == 'Stop'
    assert abs(float(pilot['positive']['Pilot_B20_CNY'])-float(pilot['double']['Pilot_B20_CNY'])-10000) < 1e-6


def evidence_index():
    fields = ['url_or_record_or_supporting_claim_ids', 'evidence_ids', 'evidence_IDs',
              'source_ids_join_SOURCES', 'source_ids', 'source_ids', 'source_or_test_IDs', 'sources']
    rows = []
    for i,field in enumerate(fields,1):
        def keys(f):
            return {next(iter(r.values())) for r in tab(i,f)}
        ids = keys('SOURCES') | keys('CLAIMS') | keys('ASSUMPTIONS')
        if i==2:
            ids.update(keys('READ_LOG'))
        for x in tab(i,'CLAIMS'):
            key = next(iter(x.values()))
            ref = x[field]
            if i==1 and key in keys('SOURCES'):
                ref = key
            elif i==4 and key=='C23':
                assert ref=='ADMIN'
                ref='PJ05 PJ06 PJ07 PJ08 PJ09 PJ10 PJ11 PJ19 PJ20 PJ21 PJ24 PJ25'
                ids.update(keys('PROJECT_READS'))
            assert ref and set(re.split('[ |,;]+',ref))<=ids, (i,key,ref)
            def value(*fields):
                return next(x[k] for k in fields if k in x)
            rows.append(['GR%02d/%s'%(i,key),str(DIRS[i]/'CLAIMS.csv'),key,
                         value('type','evidence_type'),x.get('verdict',''),
                         value('claim','statement','tested_proposition'),ref,
                         value('confidence','confidence_in_finding'),
                         value('limitation','limitations','limitation_or_contrary','limitation_or_reversal',
                               'contrary_evidence_or_limit','limits_and_contrary_evidence'),'NO'])
    assert len({r[0] for r in rows})==len(rows)==514
    return rows


def reconciliation():
    assert evidence_index()==[list(r.values()) for r in read(QC/'CLAIM_INDEX.csv')]
    prefix = DIRS[7]
    h, p = (prefix/'repository/ARCHIVE.sha256').read_text().strip().split('  ')
    assert sha((prefix/p).read_bytes()) == h
    assert {r['control'] for r in read(QC/'CONTROL_DISPOSITION.csv')} == {'C%02d'%j for j in range(1,8)}
    assert all(r['release']=='NO' for r in read(QC/'CONTROL_DISPOSITION.csv'))
    assert len(read(QC/'HANDOFFS.csv'))==9
    for result, name in [(inventory(),'FILE_CHECKS'),(verify_inputs(),'INPUT_CHECKS')]:
        assert result == [list(r.values()) for r in read(QC/(name+'.csv'))]
    assert Counter(r[-1] for r in result) == {'checked':541,'path only':1,'no file':1}
    work = read(QC/'WORKBOOK_CHECKS.csv')
    assert len(work)==33 and sum(int(r['Formulas']) for r in work)==2212
    assert all(list(r.values())[5:8] == ['0']*3 for r in work)
    submissions = read(QC/'TEST_INDEX.csv')
    assert Counter((r['Level'],r['Submitted verdict']) for r in submissions)=={
        ('component','supported'):37, ('component','contradicted'):74,
        ('component','unresolved'):98, ('brief','unresolved'):36}
    tests = {}
    for i,table in list(enumerate(VERDICTS,1))+[(3,'EXHIBITS/Test_register'),(3,'EXHIBITS/Method_verdicts')]:
        table = 'CLAIMS' if i==6 else table
        for line in tab(i,table):
            key = (str(i),table,next(iter(line.values())))
            assert key not in tests
            tests[key] = (line.get('proposition') or line.get('tested_proposition') or line.get('configuration'),
                          line['verdict'])
    assert len(tests)==len(submissions)
    assert tests == {(r['Review'],r['Table within v001'],r['Local ID']):
                     (r['Read proposition with verdict'], r['Submitted verdict']) for r in submissions}
    high = {r['Local ID']:int(r['Review']) for r in submissions if r['Level']=='brief'}
    statuses = read(Path('03_Registers/GAP_REVIEW_STATUS.csv'))
    assert len(statuses)==63 and all(r['grants_release']=='NO' for r in statuses)
    assert high == {r['brief_id']:int(r['review'][2:]) for r in statuses if r['priority']=='High'}
    assert set(high)=={r['brief_id'] for r in statuses if r['decision_evidence']=='UNRESOLVED'}
    assert high == {x['Review v002 ID']:int(x['Prompt'].split()[-1])
                    for x in read(Path('01_Prompts/Gap_Review_v002/Coverage.csv'))}
    path = Path('03_Registers/RESEARCH_GAP_REGISTER.csv')
    prior = list(csv.DictReader(io.StringIO(git('show',BASE+':'+str(path)).decode('utf-8-sig'))))
    current = read(path)
    assert len(current)==len(prior)==112
    assert all(all(x[k]==v for k,v in y.items()) for x,y in zip(current,prior))
    assert Counter(r['review_v002_decision_evidence'] for r in current)=={
        'UNRESOLVED':62,'OUTSIDE THIS ROUND':46,'SCOPED CLOSURE RETAINED':4}


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    reconciliation()
    links()
    challenge()
    print('PASS | 8 heads, 326 files, 543 read records, 36 briefs, 112 legacy rows, cross-checks and sensitivities.')
    print('No release. External originals and workbook recalculation are separately recorded tests.')
