import fs from 'node:fs/promises';
import {FileBlob, SpreadsheetFile} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(process.argv[2]));
const sheet=k=>wb.worksheets.getItem(k);
const D=sheet("Decision"),G=sheet("Gates");
const show=async(name,range)=>{const pic=await wb.render({sheetName:name,range,scale:0.78,format:"png"});await fs.writeFile(name+".png",new Uint8Array(await pic.arrayBuffer()));};
// Apply the W11 controls to a separate copy. Preserve the submitted formulas and inputs.
function patch(s,cell,prior,value){
 const r=s.getRange(cell);
 assert.ok(String(r.values[0][0]).includes(prior),s.name+" "+cell);
 r.values=[[value]];
}
patch(G,'C7','Engineering and quality leads','Engineering lead');
patch(G,'A20','G3','A    G3 requires written laser-specific rights and independent Quality approval. Price G3–G7 separately. Unknown limits block release.');
patch(G,'A21','S4','B    S4 needs the S3 record and new bench authority. No G09 or live trial. Require separate learning approval. S5 and scale remain withheld.');
patch(G,'A22','C3-A7','Sources    C3-A7 E7.1, C3-B7 E12.1 and v006 E14.8_gates_v002. Report actual progress at day 100 and six months. No dates confer authority.');
patch(D,'A2','v001',D.getRange("A2").values[0][0].replace('v001','v002'));
patch(D,'A8','Hypothetical','Time screen only    /    Check deadlines per file and compare sequences separately in C3-M02');
patch(D,'A21','v005','Source    Partner Release v006 and C2-H01 v002. See Controls_v006/HANDOVER.md for separate deadlines and sequence keys. PMO-035 stays open.');
wb.recalculate();
assert.equal(D.getRange('H10').values[0][0],'D0');
for (const k of ['F5','F6']) assert.equal(D.getRange(k).values[0][0],'Hold');
const result=await SpreadsheetFile.exportXlsx(wb);
await result.save('C3_Resources_v002.xlsx');
await show('Gates','A1:H22'); await show('Decision','A1:H21');
