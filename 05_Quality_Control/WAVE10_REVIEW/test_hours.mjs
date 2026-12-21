// In-memory only. Pass the original C2 workbook as argv[2]. No export or modification of the submission.
import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(process.argv[2]));
const d=wb.worksheets.getItem('Decision'),h=wb.worksheets.getItem('Hours');
const read=(s,k)=>s.getRange(k).values[0][0];
const set=(s,k,n)=>s.getRange(k).values=[[n]];
const observed=()=>['D5','D6','E5','E6','I5','I6'].map(k=>read(d,k));
wb.recalculate();
const original=[40,24,0,0,'Hold','Hold'];
assert.deepEqual(observed(),original);
assert.deepEqual(['D18','D19','D20'].map(k=>read(h,k)),['Unknown','Unknown','Unknown']);
for(const k of ['D18','D19','D20'])set(h,k,1);
wb.recalculate();
assert.deepEqual(observed(),original);
const independent=[0,0];
for(let i=4;i<=20;i++)independent[read(h,'A'+i)==='A'?0:1]+=Number(read(h,'D'+i));
assert.deepEqual(independent,[41,26]);
console.log('Additional hour per unitemized duty | displayed',observed(),'| independent',independent);
set(h,'D4',9);set(h,'D14',9);wb.recalculate();
assert.deepEqual(observed(),[41,25,-1,-1,'Hold','Hold']);
console.log('Positive control | add 1h to D4 and D14 | displayed',observed());
let cases=0;
for(const [cost,rate,days] of [[1,.08,1],[1,.1,10],[2,.12,365],[.75,.15,30],[1,0,10],[0,.1,10],[1,.1,0],[1,.1,366],[1,.1,1.5]]){
 set(d,'B9',cost);set(d,'B10',rate);set(d,'B11',days);
 wb.recalculate();
 if(cost<=0||rate<=0||days<1||days>365||!Number.isInteger(days)){
  for(const k of ['B12','C17','I17'])assert.equal(read(d,k),'Check');
 }else{
  assert.equal(read(d,'B12'),'Ready');
  const df=days=>(1+rate)**(-days/365);
  const target=cost/(df(377-days)-df(377));
  assert.ok(Math.abs(read(d,'C17')-target)<1e-8);
  assert.equal(read(d,'C17'),-read(d,'D17'));
  for(const k of ['I16','I17','I18','I19'])assert.ok(Math.abs(read(d,k))<1e-8);
 }
 cases++;
}
console.log('PASS',cases,'sensitivity cases. Four valid schedules and five invalid inputs. Original file untouched.');
