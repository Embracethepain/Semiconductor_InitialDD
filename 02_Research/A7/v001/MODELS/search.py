"""Run Hyperresearch on a local corpus of public transcriptions. See QA_REPORT.md."""
import pathlib,csv,json,subprocess,re,sys
base=pathlib.Path(sys.argv[1])
docs={p.stem:re.sub(r'\s+','',p.read_text().lower()) for p in (base/'public').glob('*.md')}
with open('REVIEW/HYPERRESEARCH.csv','w',encoding='utf-8-sig') as f:
 w=csv.writer(f);w.writerow(['query','indexed_documents','hits','source_keys','additional_literal_matches','use'])
 for term in 'qualifying new suppliers|master purchase agreement|supply chain resilience|advance|capacity access rights|prorate|non-binding estimates|Evaluation Information|1271|1311|firm order|prior consent|Mergers|1260H|non-controlling|end-use|受限|供应商|预付款|导入新供应商|自始无效|30 天|在手订单|决定性影响|两用物项|预付条款|100mW'.split('|'):
  j=json.loads(subprocess.check_output(['hyperresearch','search',term,'--limit','50','--no-body','--json'],cwd=base/'vault'))['data']
  ids={k['title'] for k in j['results']};literal={k for k,v in docs.items() if re.sub(r'\s+','',term.lower()) in v}
  w.writerow([term,len(docs),len(ids),'|'.join(sorted(ids)),'|'.join(sorted(literal-ids)),'Discovery only. Inspect original before reliance.'])

