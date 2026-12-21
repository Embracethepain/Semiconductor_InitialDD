// Run with Node and @oai/artifact-tool. Only a disposable in-memory workbook is exercised.
import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(process.argv[2]));
const sheet=k=>wb.worksheets.getItem(k);
const [D,H,P,C]=['Decision','Hours','Parity','Cost'].map(sheet);
const get=(s,k)=>s.getRange(k).values[0][0];
const set=(s,k,v)=>{s.getRange(k).values=[[v]]};
console.log('test,cell,expected,observed,result');
function check(id,s,k,v){
  wb.recalculate();
  const actual=get(s,k);
  const ok=typeof v==='number'? typeof actual==='number' && Math.abs(actual-v)<1e-8:actual===v;
  console.log([id,s.name+'!'+k,v,actual,ok?'PASS':'CHECK'].join(','));
  assert.ok(ok,id+' '+actual);
}
check('default',D,'H10','D0');
check('no-calendar-A',D,'F5','Hold'); check('no-calendar-B',D,'F6','Hold');
for(const i of [19,20,21,25,26]){
 set(H,'G'+i,'REF-'+i);set(H,'H'+i,1);
 if(i<25){set(H,'D'+i,1);set(H,'E'+i,1)}
}
set(D,'A10',4);check('compatibility-unknown',D,'H10','Hold');
set(D,'G10',1);check('separate-reviews-only',D,'H10','Review separately');
for(const [i,v] of [[25,'REF-'],[25,'REF-26'],[25,'REF-25 '],[26,'REF-21'],[21,'REF-20']]){
 set(H,'G'+i,v);check('invalid-G'+i+'-'+v.trim()+(v.endsWith(' ')?'-space':''),D,'H10','Hold');set(H,'G'+i,'REF-'+i)
}
set(H,'H26',0);check('no-proof',D,'F6','Hold');set(H,'H26',1);
set(H,'E19',0);set(H,'E20',0);set(H,'E21',0);
check('over-A',D,'D5',41);check('over-B',D,'D6',26);
check('hold-both',D,'H10','Hold');check('ceiling-A',D,'F5','Over cap');check('ceiling-B',D,'F6','Over cap');
set(H,'E19',1);set(H,'E20',1);set(H,'E21',2);check('overembedded',D,'F6','Hold');
for(const n of [20,21]){set(H,'D'+n,13);set(H,'E'+n,13)}
check('aggregate-overembedded',D,'D6','Unknown');
for(const n of [20,21]){set(H,'D'+n,1);set(H,'E'+n,1)}
set(D,'A10',5);check('conflict',D,'H10','Refer or hold');
set(D,'A10',2);check('single',D,'H10','Review only');
check('missing-rate',D,'G5','Unknown');
for(let n=5;n<=21;n++)if(n!==14){set(C,'E'+n,2);set(C,'G'+n,0);set(C,'H'+n,0)}
check('loaded-A',D,'G5',80);check('loaded-B',D,'G6',48);check('cash-distinct',D,'H5',0);
set(C,'H8',7);check('residual-displacement',D,'H5',7);
set(C,'D5',40);check('window-FTE',C,'C32',.2);
for(const rate of [.08,.1,.12,.15]){
 set(P,'C5',rate);set(P,'B5',2);
 const df=d=>(1+rate)**((Date.parse('2026-12-19')-Date.parse(d))/86400000/365);
 const [a,b,c,d,e]=[2027,2028,2029,2030,2031].map(y=>df(y+'-12-31'));
 [a,df('2027-12-21')-a,a-b,b+c+d+e,c+d+e].forEach((v,i)=>check('parity-'+rate,P,'B'+(17+i),2/v));
}
set(P,'C5',0);check('no-time-value',P,'B18','Unknown');
