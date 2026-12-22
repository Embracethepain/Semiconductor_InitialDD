// Run from a scratch folder using the primary runtime. Argument 1 is the absolute project root.
// Replays the v003 controlled workbook on synthetic inputs. Does not publish or edit the source.
import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import {createHash} from 'node:crypto';
import assert from 'node:assert/strict';
import path from 'node:path';
const repo=path.resolve(process.argv[2]), file=repo+'/04_Financial_Models/Controls_v003/B6_v003_B7_v002.xlsx';
const hash=async p=>createHash('sha256').update(await fs.readFile(p)).digest('hex');
const digest='e2afc9c28132b497a42a310147bf2203ec95e70b9b36140120cc6c3cff310a5f';
assert.equal(await hash(file),digest,'Historical controlled model required.');
const expectedRows=(await fs.readFile(repo+'/05_Quality_Control/Partner_Release_v003/bridge.csv','utf8')).trim().split(/\r?\n/).slice(1).map(s=>s.split(','));
const key=new Map(expectedRows.map(d=>[d[0],d]));
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(file)),sheet=k=>wb.worksheets.getItem(k);
const ca=sheet('Cash'),ma=sheet('Mandate'),pi=sheet('Pilot'),tr=sheet('Transfer'),co=sheet('Controls'),cm=sheet('Comparison');
const range=(tab,k)=>tab.getRange(k);
const set=(tab,k,val)=>range(tab,k).values=[[val]];
const get=(tab,k)=>range(tab,k).values[0][0];
const cells=(tab,k)=>range(tab,k).values.flat();
const eq=(a,b,tol=1e-6)=>assert.ok(a===b||Number.isFinite(a)&&Number.isFinite(+b)&&Math.abs(a-b)<tol,'variance '+a+' vs '+b);
for(const row of [51,110,169,228]){
 // Preserve the original expression and avoid rounding on import of cells with date-like formats.
 const r=range(ca,'C'+row+':I'+row),fx=r.formulas;
 r.format.numberFormat='0.000000000000';r.formulas=fx;
}
let results=[];
async function run(id,edits=[],outcome=null,limitation=false,exportCopy=false){
 const undo=[];
 for(const [tab,k,x] of edits){
  const cell=range(tab,k),expr=cell.formulas[0][0],v=get(tab,k);
  undo.push(()=>{if(expr){cell.formulas=[['='+expr.replace(/^=/,'')]];}else{set(tab,k,v);}});
  set(tab,k,x);
 }
 wb.recalculate();
 const vals=[id,...cells(ma,'B23:B26'),...cells(sheet('Checks'),'E20:E23'),...cells(tr,'B20:B23'),...cells(pi,'B19:B21'),get(pi,'B25')];
 const target=key.get(id);
 if(target)vals.forEach((v,i)=>eq(v,target[i]));
 const expected=target?.[16]??outcome;
 assert.equal(vals[16],expected,id);
 const candidatePV=vals[13],otherPV=vals[14],gross=vals[15];
 if(vals[12]==='Tied'){
  assert.ok(Math.max(Math.abs(vals[10]),Math.abs(vals[11]))<.005);
  const cf=row=>cells(ca,'B'+row+':I'+row).map(v=>v*1e6), cols=['B','C','D','E','F','G','H','I'];
  const cand=get(ma,'B9'),alt=get(ma,'B25');
  const candCF=cf(50+59*cand),baseCF=cf(50),altCF=cf(50+59*alt);
  let p=0,q=0,t=0;
  for(const [i,c] of cols.entries()){
   const days=i?(Date.UTC(2026+i,11,31)-Date.UTC(2026,11,19))/86400000:0;
   const df=1.1**(-days/365),trial=get(tr,c+7)*1e6,other=get(tr,c+8)*1e6;
   eq(get(pi,c+6),df);eq(get(pi,c+7),baseCF[i]);eq(get(pi,c+8),altCF[i]);
   eq(get(pi,c+9),candCF[i]+trial);eq(get(pi,c+10),trial);eq(get(pi,c+11),candCF[i]);
   eq(trial+other,get(ca,c+(75+59*cand-43))*1e6); // Cash rows 91, 150, 209
   p+=df*(candCF[i]-baseCF[i]);q+=df*(candCF[i]-altCF[i]);t+=trial;
  }
  eq(p,candidatePV);eq(q,otherPV);eq(t,gross);
  eq(get(cm,'F'+(6+cand))*1e6,p);eq(get(cm,'G'+(6+cand))*1e6,q);
 }
 if(id==='split'||id==='twoDatedCalls'){
  for(const r of [7,8,9,10,11])console.log(id,r,cells(pi,'B'+r+':I'+r));
 }
 if(exportCopy)await(await SpreadsheetFile.exportXlsx(wb)).save(id+'.xlsx');
 const status=limitation?'UPSTREAM LIMIT':'PASS';
 console.log(id,vals[1],vals[4],vals[12],candidatePV,otherPV,gross,vals[16],status);
 results.push([id,expected,vals[16],status,vals[1],vals[4],vals[2],vals[12],candidatePV,otherPV,gross,vals[10],vals[11]]);
 for(const f of undo.reverse())f();
}
await run('blankFile',[],'Unknown');
for(const [i,b] of [7,66,125,184].entries()){
 range(ca,'B'+b+':D'+b).values=[[1,2,"X"]];range(ma,'D'+(18+i)+':E'+(18+i)).values=[["X","LOT-TEST"]];
 for(let d of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])
  range(ca,'B'+(b+d)+':I'+(b+d)).values=[Array(8).fill(0)];
 set(ca,'B'+(b+37),0);
 for(let d of [1,2,3,8])set(ca,'D'+(b+d),100);
 if(i){set(ca,'D'+(b+6),1);set(ca,'D'+(b+10),100);set(ca,'D'+(b+11),[0,200,160,0][i]);set(ca,'B'+(b+25),.01);}
}
set(ca,'D196',.014);
range(ma,'B5:B14').values=['LOT-TEST','X','CTRL-TEST',2,1,'G09-TEST','CASH-TEST','TAIL-TEST','SPLIT-TEST',.10].map(v=>[v]);
range(ma,'B29:B33').values=[[1],[0],[0],[10000],[25000]];
range(tr,'B7:I8').values=[[.01,0,0,0,0,0,0,0],Array(8).fill(0)];
range(pi,'B22:B24').values=[[50000],[50000],[50000]];
await run('valid',[],null,false,true);
const cases=[
 ['mismatch',ca,'D66','Y'],['wrongCase',ca,'D66','x'],['blank',ca,'D66',null],['alteredMaster',ma,'B6','Y'],
 ['unapprovedMap',ca,'D66','Y',[[ma,'D19','Y']]],['approvedMap',ca,'D66','Y',[[ma,'D19','Y'],[ma,'F19','XW-TEST']]],
 ['changedLot',ma,'E20','LOT-2'],['excludeWithoutReason',ca,'B125',0],['excludeM2',ca,'B125',0,[[ma,'F20','EX-TEST']]],
 ['wrongScenario',co,'B5',4],['staleRate',co,'B6',.08],['noG09',ma,'B10',null],['noTail',ma,'B12',null],['missingFee',tr,'I7',null],['missingExpense',ca,'I91',null],
 ['negativeCost',ca,'D91',-1],['excess',ca,'D76',101],['lateLoss',ca,'I106',.015],
 ['badSplit',tr,'B7',.009],['split',tr,'B7',.006,[[tr,'B8',.004]]],
 ['manualALT',pi,'D8',0],['doubleFee',pi,'B9',-10000],['wrongUnits',pi,'B10',.01],['badDate',pi,'I5',49000],['wrongFactor',pi,'C6',1],
 ['lossCap',pi,'B22',49999],['grossCap',ma,'B33',9999],['unfunded',pi,'B24',9999],['S4',ma,'B32',25001,[[ma,'B33',30000]]],
 ['weekZero',ma,'B29',0],['monthNegative',ma,'B30',-1],['tailNegative',ma,'B31',-1],['missingGross',ma,'B32',null],
 ['parity',ca,'D77',160],['switchM2',ma,'B9',2],['switchM3',ma,'B9',3],['bestM0',ca,'D136',0,[[ca,'D196',0]]],
 ['capacity29',ca,'D72',.29,[[ca,'D76',29]]],['below29',ca,'D72',.289999999,[[ca,'D76',29]]]
];
for(const [name,tab,k,x,more=[]] of cases)await run(name,[[tab,k,x],...more],null,false,['mismatch','split','doubleFee','lateLoss'].includes(name));
assert.equal(key.size,40);
await run('missingLiteral',[[ma,'B10','MISSING']],'Review',true,true);
await run('negativeAdmissionLiteral',[[ma,'B10','NO-G09']],'Review',true,true);
await run('missingEquivalenceLiteral',[[ca,'D66','Y'],[ma,'D19','Y'],[ma,'F19','MISSING']],'Review',true);
await run('twoDatedCalls',[[tr,'B7',.006],[tr,'B8',.004],[ca,'C91',.0015],[tr,'C7',.001],[tr,'C8',.0005]],'Review',false,true);
await run('twoDatedMismatch',[[tr,'B7',.006],[tr,'B8',.004],[ca,'C91',.0015],[tr,'C7',.001],[tr,'C8',.0004]],'Unknown');
await run('negativeWorkingFloor',[[ma,'B29',-1]],'Stop');
await run('excessLotSpace',[[ma,'E18','LOT-TEST ']],'Unknown');
assert.equal(await hash(file),digest);
const head='case,expected_arithmetic_screen,observed_arithmetic_screen,assessment,identity,record_check,best_alternative,pv_reconciliation,PV_vs_M0_CNY,PV_vs_alt_CNY,trial_calls_CNY,residual_M0_CNY,residual_alt_CNY';
await fs.writeFile('TRANSFER_TESTS.csv',[head,...results.map(r=>r.join(','))].join('\n')+'\n');
console.log('Total',results.length);
