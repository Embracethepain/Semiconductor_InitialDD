// Run from a fresh scratch directory after the Wave 7 v002 fixtures have been generated.
// Only reimported copies are mutated. No company or buyer data are assumed.
import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
import {join} from 'node:path';
const repo=process.argv[2];
const load=async file=>SpreadsheetFile.importXlsx(await FileBlob.load(file));
const b=await load(join(repo,'02_Research/B7/v001/MODELS/B7_decision.xlsx'));
const sheet=(w,key)=>w.worksheets.getItem(key);
const pilot=sheet(b,'Pilot');
const put=(s,c,x)=>s.getRange(c).values=[[x]];
const get=(s,c)=>s.getRange(c).values[0][0];
const records=[];
const df=y=>1.1**(-(Date.UTC(y,11,31)-Date.UTC(2026,11,19))/86400000/365);
const close=(v,n)=>assert(typeof v==='number' && Math.abs(v-n)<.001,JSON.stringify([v,n]));
function test(key,expected,expectedSQ=null,expectedAlt=null){
 b.recalculate();
 const vals=[17,18,19,20,21,25].map(i=>get(pilot,'B'+i));
 assert.equal(vals[5],expected,key);
 if(expectedSQ!==null){close(vals[2],expectedSQ);close(vals[3],expectedAlt)}
 records.push([key,expected,...vals,'PASS']);
}
// Synthetic stress. Scale every cash flow by 1% for a below-cap handoff. Preserve ACT/365 dates.
const factor=1e6*.01;
for(const name of ['positive','tail','sign','case','below']){
 const w=await load('tests/B-'+name+'.xlsx');
 const cash=sheet(w,'Cash'),comp=sheet(w,'Comparison'),checks=sheet(w,'Checks');
 const allowed=[0,1,2,3].every(i=>get(checks,'E'+(20+i))==='Pass' && typeof get(comp,'E'+(6+i))==='number');
 assert.equal(allowed,['positive','tail'].includes(name));
 if(!allowed){
   pilot.getRange('B7:I10').values=Array.from({length:4},()=>Array(8).fill(null));
   test('Reject B6 '+name+' before transfer','Unknown');continue;
 }
 assert(get(comp,'E8')>get(comp,'E9') && get(comp,'E8')>get(comp,'E6'));
 const row=i=>cash.getRange('B'+i+':I'+i).values[0].map(v=>v*factor);
 const cost=row(91),net=row(109),pre=net.map((v,i)=>v+cost[i]);
 assert.equal(cost[0],10000);
 pilot.getRange('B7:I10').values=[row(50),row(168),pre,cost];
 pilot.getRange('B22:B24').values=[[50000],[50000],[50000]];
 const sq=20000*df(2028)-10000-(name==='tail'?15000*df(2033):0);
 const alt=sq-16000*df(2028)+10000;
 close(get(comp,'F7')*factor,sq);close(get(comp,'G7')*factor,alt);
 test('B6 '+name+' scaled to 1 percent',name==='tail'?'Stop':'Review',sq,alt);
 if(name==='positive'){
   pilot.getRange('B9:I9').values=[net];test('Duplicate trial charge','Stop',sq-10000,alt-10000);
   pilot.getRange('B9:I9').values=[pre];put(pilot,'D10',-1);test('Negative trial','Unknown');put(pilot,'D10',0);
   put(pilot,'B24',9999);test('Funding short by CNY 1','Stop');put(pilot,'B24',50000);
   put(pilot,'B23',50001);test('Loss above limit by CNY 1','Stop');put(pilot,'B23',50000);
   put(pilot,'B23',9999);test('Loss below gross cost','Stop');put(pilot,'B23',50000);
   put(pilot,'I9',null);test('Missing last cash date','Unknown');put(pilot,'I9',0);
   pilot.getRange('B8:I8').values=[net];test('Exact alternative tie','Stop',sq,0);
   pilot.getRange('B8:I8').values=[row(168)];
   put(pilot,'D9',100000);put(pilot,'B10',25001);test('Above proposed S4 cap','Stop');
   put(pilot,'B10',25000);test('At proposed S4 cap','Review');
   put(pilot,'B10',0);test('Zero trial payment with unsupported cash','Review');
 }
}
// Deliberate misuse of signed FCFF to expose a missing connection to the cost ledger.
pilot.getRange('B7:I10').values=Array.from({length:4},()=>Array(8).fill(0));
put(pilot,'D9',20000);put(pilot,'B10',10000);
test('Unverified signed FCFF only','Review',20000*df(2028)-10000,20000*df(2028)-10000);
put(pilot,'D8',20001);test('Superior whole alternative','Stop');
const out=[['Test','Expected','Trial_PV_CNY','Lower_pre_fee_CNY','Net_vs_M0_CNY','Net_vs_ALT_CNY','Gross_calls_CNY','Actual','Result'],...records];
await fs.writeFile('BRIDGE_TESTS.csv',out.map(r=>r.join(',')).join('\n')+'\n');
console.log(records.length,'transfer and boundary tests passed');
