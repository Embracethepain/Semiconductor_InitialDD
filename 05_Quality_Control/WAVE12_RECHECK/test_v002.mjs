import fs from 'node:fs/promises';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(process.argv[2]));
const sheet=k=>wb.worksheets.getItem(k);
const control=sheet("Case"),cash=sheet("Cash"),lot=sheet("Laser");
const range=(s,k)=>s.getRange(k);
const val=(s,k,v)=>{range(s,k).values=[[v]]};
const get=(s,k)=>range(s,k).values[0][0];
const proof=sheet('Evidence');
const results=[['test','case_B23','funding_B24','decision_B25','plan_PV','alt_PV','lower','upper','SQ_ceiling','accepted_delta','arithmetic','technical','observations','authority','credit','expected','result']];
const stop=new Set(['PV tie','Early zero','Late outflow','Loss cap','Gross cap','Monthly negative','Tail negative']);
async function snap(id) {
 wb.recalculate();
 const target=stop.has(id)?'Stop':(['Synthetic positive','A measured test'].includes(id)?'Diagnostic only':'Hold');
 const items=[id,...['B23','B24','B25'].map(k=>get(control,k)),get(cash,'B60'),get(cash,'C60'),...['B9','B10','B15','B17'].map(k=>get(lot,k)),...['B36','B37','B38','B39','B40'].map(k=>get(control,k))];
 const pass=items[3]===target && items[13]==='Withheld' && items[14]==='Withheld' && !items.some(y=>String(y).startsWith('#'));
 results.push([...items,target,pass?'PASS':'FAIL']);
 if(!pass){console.error(id,items,Array.from({length:15},(_,j)=>get(proof,'D'+(5+j))))}
 if(process.argv[3]&&['Synthetic positive','No admission','A fractional BOM','A measured test','A above delivered ceiling','Early zero','PV tie','Matched placeholder'].includes(id))await (await SpreadsheetFile.exportXlsx(wb)).save(process.argv[3]+'/'+id+'.xlsx');
}
await snap('Blank');
const vals=['REV-01','REF','B','ALT-M02','CASH-1','G09-TEST','FUND-1','RULE-1',0.10,1,0,0,1,1,1,1,1,'YES'];
vals.forEach((v,j)=>val(control,'B'+(5+j),v));
const keys=['SKU-1','SITE-TWO','PAY-CNY','TECH-1','MAP-1','B_ONLY','FILE-1'];
keys.forEach((v,j)=>val(control,'B'+(29+j),v));
[...vals.slice(0,8),...keys].forEach((v,j)=>val(proof,'C'+(5+j),v));
for(let z of [6,21,36]) for(let i of [1,2,3,4,5,6,8,9,10,11,12]) range(cash,'B'+(z+i)+':I'+(z+i)).values=[Array(8).fill(0)];
val(cash,'D37',0.02);val(cash,'B42',0.01);val(cash,'D22',0.016);val(cash,'B27',0.01);
for(const [k,v] of Object.entries({B5:120,B6:140,B7:80,B8:90,B11:80,B12:2,B13:60,B14:60,C7:82,C8:94,C11:82,C14:55,C16:41,D7:120,D8:120,D11:120,D14:45,D16:45,B16:40,B18:80,B19:10,D19:8}))val(lot,k,v);
await snap('Synthetic positive');
for(const [id,tab,key,value] of [['PV tie',cash,'D37',.016],['Early zero',control,'B14',0],['Missing cash',cash,'D37',null],['Late outflow',cash,'I47',.015],['Loss cap',control,'B21',.9],['Gross cap',control,'B19',.9],['Negative cost',cash,'D38',-1],['Unknown evidence',control,'B10','Unknown'],['Monthly negative',control,'B15',-0.1],['Tail negative',control,'B16',-.1],['Missing literal',control,'B10','MISSING'],['No admission',control,'B10','NO-G09'],['Same plan',control,'B8','M0'],['Loss above gross within cap',control,'B17',.5]]){
 const reset=get(tab,key);val(tab,key,value);await snap(id);val(tab,key,reset);
}
function setBoth(i,t){val(control,'B'+i,t);val(proof,'C'+(i>=29?i-16:i),t)}
setBoth(7,'A');setBoth(8,'ALT-M03');setBoth(10,'A6-TEST');setBoth(34,'A_ONLY');
for(const [id,key,value] of [['A above delivered ceiling','D16',46],['A fractional BOM','B12',1.5],['A inverted range','B5',160],['A absent units','D16',null],['A measured test','D16',45],['A missing alternative','C16',null],['A no residual','B8',125],['A unmeasured cover','B8',null],['A fractional accepted','D16',44.3],['A invalid cover','B7',99]]){
 const reset=get(lot,key);val(lot,key,value);await snap(id);val(lot,key,reset);
}
for (const [k,v] of [[5,'REV-02'],[8,'ALT-M04'],[9,'CASH-2'],[10,'A6-OLD'],[11,'FUND-2'],[12,'RULE-2'],[29,'SKU-NEW'],[30,'SITE-3'],[31,'PAY-HKD'],[32,'TECH-2'],[33,'MISSING'],[34,'JOINT'],[35,null]]){
 const prev=get(control,'B'+k);val(control,'B'+k,v);await snap('Mismatch row '+k);val(control,'B'+k,prev);
}
for (const [id,i,v] of [['Matched placeholder',10,'A6-MISSING'],['Invalid approval',10,'NO-G09'],['Blank record',10,null],['Mismatched initiative',10,'G09-TEST'],['Baseline masquerading as ALT',8,'ALT-M00'],['Mapping absent',33,'MAP-MISSING'],['Stale version',5,'UNKNOWN'],['Forbidden identity',34,'B_ONLY'],['Stress cannot qualify',6,'FAIL']]){
 const prev=get(control,'B'+i);setBoth(i,v);await snap(id);setBoth(i,prev)
}
console.log(results.map(row=>row.join(',')).join('\n'));
assert.equal(results.filter(r=>r.at(-1)==='FAIL').length,0);
