import fs from 'node:fs/promises';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(process.argv[2]));
const sheet=k=>wb.worksheets.getItem(k);
const control=sheet("Case"),cash=sheet("Cash"),lot=sheet("Laser");
const range=(s,k)=>s.getRange(k);
const val=(s,k,v)=>{range(s,k).values=[[v]]};
const get=(s,k)=>range(s,k).values[0][0];
const results=[['test','case_B23','funding_B24','decision_B25','plan_PV','alt_PV','lower','upper','SQ_ceiling','accepted_delta']];
function snap(id) {wb.recalculate();results.push([id,...['B23','B24','B25'].map(k=>get(control,k)),get(cash,'B60'),get(cash,'C60'),...['B9','B10','B15','B17'].map(k=>get(lot,k))])}
snap('Blank');
const vals=['TEST-REV01','REF','B','M02','SIGNED-1','G09-TEST','LADDER-1','RULE-1',0.10,1,0,0,1,1,1,1,1,'YES'];
vals.forEach((v,j)=>val(control,'B'+(5+j),v));
for(let z of [6,21,36]) for(let i of [1,2,3,4,5,6,8,9,10,11,12]) range(cash,'B'+(z+i)+':I'+(z+i)).values=[Array(8).fill(0)];
val(cash,'D37',0.02);val(cash,'B42',0.01);val(cash,'D22',0.016);val(cash,'B27',0.01);
for(const [k,v] of Object.entries({B5:120,B6:140,B7:80,B8:90,B11:80,B12:2,B13:60,B14:60,D11:120,D14:45,D16:45,B16:40,B18:80,B19:10,D19:8}))val(lot,k,v);
snap('Synthetic positive');
for(const [id,tab,key,value] of [['PV tie',cash,'D37',.016],['Early zero',control,'B14',0],['Missing cash',cash,'D37',null],['Late outflow',cash,'I47',.015],['Loss cap',control,'B21',.9],['Gross cap',control,'B19',.9],['Negative cost',cash,'D38',-1],['Unknown evidence',control,'B10','Unknown'],['Monthly negative',control,'B15',-0.1],['Tail negative',control,'B16',-.1],['Missing literal',control,'B10','MISSING'],['No admission',control,'B10','NO-G09'],['Same plan',control,'B8','M0'],['Loss above gross within cap',control,'B17',.5]]){
 const reset=get(tab,key);val(tab,key,value);snap(id);val(tab,key,reset);
}
val(control,'B7','A');val(control,'B8','M03');val(control,'B10','A6-TEST');
for(const [id,key,value] of [['A above delivered ceiling','D16',46],['A fractional BOM','B12',1.5],['A inverted range','B5',160],['A absent units','D16',null]]){
 const reset=get(lot,key);val(lot,key,value);snap(id);val(lot,key,reset);
}
console.log(results.map(row=>row.join(',')).join('\n'));
