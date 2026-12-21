// Run in a temporary location following replay.sh. No company inputs required.
import {SpreadsheetFile, Workbook} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const dir=process.argv[2];
const data=JSON.parse(await fs.readFile('hours.json','utf8'));
const wb=Workbook.create(), sh=wb.worksheets.add('Hours');
sh.showGridLines=false;
const rg=k=>sh.getRange(k), val=(k,v)=>rg(k).values=[[v]], put=(k,f)=>rg(k).formulas=[['='+f]];
const ink='#152F46',teal='#215567',pale='#E9F1F6',blue='#1050AA';
function header(k,caption,bg=ink,sz=11){
 let r=rg(k); r.merge();r.values=[[caption]];
 r.format.fill=bg;r.format.font={name:'Arial',size:sz,color:'#FFFFFF',bold:true};
}
function row(i,labels){
 let r=rg('A'+i+':H'+i);r.values=[labels];r.format.fill=pale;r.format.font={name:'Arial',size:10,color:ink,bold:true};
}
function note(i,s){const r=rg('A'+i+':H'+i);r.merge();r.values=[[s]];r.format.font={name:'Arial',size:10,color:'#465971'};}
function input(k){rg(k).format.fill='#EFF5FF';rg(k).format.font={name:'Arial',size:10,color:blue};}
const err={fill:'#FFEBE8',font:{color:'#93251F',bold:true}};
function alert(k,formula){rg(k).conditionalFormats.add('expression',{formula,format:err});}
const body=rg('A1:H34');body.format.font={name:'Arial',size:10,color:ink};body.format.rowHeight=19;body.format.verticalAlignment='center';
[112,259,92,98,152,99,94,156].forEach((w,i)=>{rg('ABCDEFGH'[i]+'1').format.columnWidthPx=w;});
header('A1:H1','InnoLight   /   Separate review limits in person-hours',ink,15);
rg('A1').format.rowHeight=29;
note(2,'C2 v002   /   Scenario analysis only.  Neither review is authorized.  Resolve each duty within its own limit or narrow the scope.');
row(4,['File','Return','Ceiling','Itemized','Additional','Total','Margin','Assessment']);
rg('A5:C6').values=[['A','Procurement, one order',40],['B','Sales, overlap only',24]];
for (const [j,lo,hi,rl,rh,c] of [[5,10,10,21,30,16],[6,11,12,31,34,17]]){
 put('D'+j,'SUM(C'+rl+':C'+rh+')');
 put('E'+j,'IF(COUNT(F'+lo+':F'+hi+')='+ (hi-lo+1)+',SUM(F'+lo+':F'+hi+'),"Unknown")');
 put('F'+j,'IF(ISNUMBER(E'+j+'),D'+j+'+E'+j+',"Unknown")');
 put('G'+j,'IF(ISNUMBER(F'+j+'),C'+j+'-F'+j+',"Unknown")');
 put('H'+j,'IF(NOT(ISNUMBER(G'+j+')),"Hold",IF(G'+j+'<0,"Over cap",IF(AND(COUNTIF(H'+lo+':H'+hi+',"Cited")='+(hi-lo+1)+',H'+c+'="Cited"),"Review only","Hold")))');
}
rg('A5:H6').format.font={bold:true,name:'Arial',size:11,color:ink};
alert('H5:H6','H5<>"Review only"');alert('G5:G6','AND(ISNUMBER(G5),G5<0)');
header('A8:H8','1    Reconcile unitemized duties',teal);
row(9,['Record','Required work','Gross h','Inside cap¹','Evidence ID','Added h','File','Evidence']);
const signed=i=>'AND(ISTEXT(E'+i+'),LEFT(E'+i+',4)="REF-",LEN(TRIM(E'+i+'))>4,COUNTIF($E$10:$E$17,E'+i+')=1)';
for (let i=10;i<=12;i++){
 let a=data[i+4];
 val('A'+i,a.line);val('B'+i,['Executive and records permission','Quality calendar','Unit and sponsor review'][i-10]);val('G'+i,a.file);
 put('F'+i,'IF(AND(ISNUMBER(C'+i+'),ISNUMBER(D'+i+'),D'+i+'>=0,C'+i+'>=D'+i+',D'+i+'<=D'+(i===10?5:6)+(i===10?'':',SUM(D11:D12)<=D6')+'),C'+i+'-D'+i+',"Unknown")');
 put('H'+i,'IF(AND(ISNUMBER(F'+i+'),'+signed(i)+'),"Cited","Hold")');
}
input('C10:E12');alert('H10:H12','H10="Hold"');
note(13,'¹  Enter hours already counted in the itemized rows below. Use 0 for no overlap. A signed allocation must explain any overlap or zero effort.');
header('A14:H14','2    Test each calendar against its earliest binding deadline',teal);
row(15,['File','Outer window','Access','Slots fit','Evidence ID','In time','Backup','Evidence']);
rg('A16:B17').values=[['A','Up to 10 working days'],['B','5–10 business days, earlier freeze binds']];
for(let i=16;i<=17;i++)put('H'+i,'IF(AND(C'+i+'="Yes",D'+i+'="Yes",F'+i+'="Yes",G'+i+'="Yes",'+signed(i)+'),"Cited","Hold")');
input('C16:G17');alert('H16:H17','H16="Hold"');
for(const k of ['C16:D17','F16:G17'])rg(k).dataValidation={rule:{type:'list',values:['Yes','No','Unknown']}};
note(18,'Use a distinct REF- ID per signed record. Verify staff, dates, expiry, conflicts and displaced work outside this sheet. Blank inputs mean unknown.');
header('A19:H19','3    Proposed split from C2 v001, E14.4 hours and assumptions 002–005',teal);
row(20,['Line','Responsibility','Hours','File','Treatment','','','']);
for(let i=21;i<=34;i++){
 const a=data[i-21];rg('A'+i+':D'+i).values=[[a.file==='B'?'Step '+a.line:a.line,a.duty,Number(a.proposed_person_hours),a.file]];
 if(i%2===1)rg('A'+i+':H'+i).format.fill='#F3F7F9';
 const n=rg('E'+i+':H'+i);n.merge();n.values=[[i===29?'Coordinator counted once in A.':i===30?'If triggered, narrow the review or defer it.':i===31?'Keep B separate from A. No pooling.':'']];
}
for(const k of ['C5:G6','C10:D12','F10:F12','C21:C34'])rg(k).setNumberFormat('0.00;[Red](0.00);0.00');
rg('C5:G6').format.horizontalAlignment='center';
rg('C21:D34').format.horizontalAlignment='center';
rg('C10:D12').format.horizontalAlignment='center';
rg('A3').format.rowHeight=6;rg('A7').format.rowHeight=6;
wb.recalculate();
function result(){return [5,6].flatMap(i=>['F','G','H'].map(k=>rg(k+i).values[0][0]));}
const hold=['Unknown','Unknown','Hold'];
assert.deepEqual(result(),[...hold,...hold]);
console.log((await wb.inspect({kind:'table',range:'Hours!A4:H6',include:'values,formulas',tableMaxRows:3,tableMaxCols:8,maxChars:800})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10}})).ndjson);
const image=await wb.render({sheetName:'Hours',range:'A1:H34',scale:1,format:'png'});
await fs.writeFile('hours.png',new Uint8Array(await image.arrayBuffer()));
await fs.mkdir(dir,{recursive:true});
await (await SpreadsheetFile.exportXlsx(wb)).save(dir+'/C2_Hours_v002.xlsx');
// Exercise the same model only after saving the blank version. Keep synthetic cases out of Git.
const log=['case,A_total,A_margin,A_test,B_total,B_margin,B_test'];
async function test(id,expected,changes={}){
 for(const [k,v] of Object.entries(changes))val(k,v);
 wb.recalculate();
 assert.deepEqual(result(),expected,id+': '+JSON.stringify(result()));
 log.push([id,...result()].join(','));
 await (await SpreadsheetFile.exportXlsx(wb)).save(id+'.xlsx');
}
const qa=[40,0,'Review only'],qb=[24,0,'Review only'],oa=[41,-1,'Over cap'],ob=[26,-2,'Over cap'];
await test('missing',[...hold,...hold]);
await test('A_over',[...oa,...hold],{C10:1,D10:0});
await test('both_over',[...oa,...ob],{C11:1,C12:1,D11:0,D12:0});
await test('B_over',[40,0,'Hold',...ob],{D10:1});
await test('unsigned',[40,0,'Hold',24,0,'Hold'],{D11:1,D12:1});
await test('signed',[...qa,...qb],{C16:'Yes',D16:'Yes',F16:'Yes',G16:'Yes',C17:'Yes',D17:'Yes',F17:'Yes',G17:'Yes',E10:'REF-01',E11:'REF-02',E12:'REF-03',E16:'REF-04',E17:'REF-05'});
await test('collision',[...qa,24,0,'Hold'],{D17:'No'});
await test('expiry',[40,0,'Hold',...qb],{D17:'Yes',F16:'No'});
await test('duplicate',[40,0,'Hold',24,0,'Hold'],{F16:'Yes',E11:'REF-01'});
await test('excess_overlap',[...qa,...hold],{E11:'REF-02',D11:2});
await test('negative',[...hold,...qb],{D11:1,C10:-1});
await test('zero',[...qa,...qb],{C10:0,D10:0});
await test('missing_proof',[40,0,'Hold',...qb],{E10:null});
await test('revoked',[...qa,24,0,'Hold'],{E10:'REF-01',C17:'No'});
await test('double_claim',[...qa,...hold],{C11:14,D11:14,C12:14,D12:14,C17:'Yes'});
await fs.writeFile('HOURS_TESTS.csv',log.join('\n')+'\n');
console.log('PASS',log.length-1,'resource tests');
