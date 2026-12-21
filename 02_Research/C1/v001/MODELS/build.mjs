import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const out=process.argv[2]; if(!out)throw Error('Pass C1 v001 output directory');
const wb=Workbook.create(),u=wb.worksheets.add('Thresholds'),p=wb.worksheets.add('Paths');
const dark='#102F46',teal='#046E68',muted='#465C6A',soft='#E5F3F0',pale='#F1F5F7',white='#FFFFFF',green='#087248',blue='#1455B8';
const money='#,##0.000000;(#,##0.000000);"-"',pct='0.0%;(0.0%);"-"',num='0.0000;(0.0000);"-"',day='dd mmm yyyy';
const rg=(s,a)=>s.getRange(a),val=(s,a,v)=>rg(s,a).values=[[v]],fm=(s,a,f)=>rg(s,a).formulas=[['='+f]],form=(s,a,fmt)=>rg(s,a).setNumberFormat(fmt);
function paint(s,a,fill,color,bold=false,size=10){let r=rg(s,a);r.format.fill=fill;r.format.font={name:'Calibri',size,color,bold};r.format.verticalAlignment='center';}
function merge(s,a,v){rg(s,a).merge();val(s,a.split(':')[0],v)}
function bar(s,i,v,fill=dark,size=11){let a='A'+i+':H'+i;merge(s,a,v);paint(s,a,fill,white,true,size);rg(s,a).format.rowHeight=25;}
function note(s,i,v){let a='A'+i+':H'+i;merge(s,a,v);paint(s,a,pale,muted);rg(s,a).format.rowHeight=22;}
function row(s,i,v){rg(s,'A'+i+':H'+i).values=[v]}
function input(s,a){paint(s,a,'#FFF2D0',blue);rg(s,a).format.horizontalAlignment='right'}
function head(s,i,vs){row(s,i,vs);let a=rg(s,'A'+i+':H'+i);paint(s,'A'+i+':H'+i,teal,white,true);a.format.wrapText=true;a.format.rowHeight=34;}
function warn(s,a,f){rg(s,a).conditionalFormats.addCustom(f,{fill:'#FBEAE3',font:{bold:true,color:'#99370E'}});}
for(let s of [u,p]){
 s.showGridLines=false;s.tabColor=s===u?teal:dark;
 paint(s,'A1:H48',white,'#141E24');rg(s,'A1:H48').format.rowHeight=20;rg(s,'A1:A48').format.columnWidth=33;rg(s,'B1:H48').format.columnWidth=16.5;
}
bar(u,1,'C1    /    What would extra ownership have to change?',dark,15);
note(u,2,'Provisional GC1 screen, 19 Dec 2026. Amounts in nominal CNY millions. Unit tests isolate one benefit at a time. Equality fails.');
note(u,3,'Existing owners remain the default. Yellow cells hold editable sensitivities. The separate Paths sheet has no company figures.');
bar(u,4,'Illustrative assumptions     /     Actual resource costs and benefits remain unknown.',teal);
for(const [i,label,v,fmt,text] of [
[5,'Incremental cost PV (K)',1,money,'C1-ASM-004. Unit present cost above one comparator. Repeat with the other comparator.'],
[6,'Calendar days earlier',10,'0','C1-ASM-005. Shift a 31 Dec 2027 receipt. Independent of the working-day review limits.'],
[7,'Exposure PV divided by K',100,'0.0"x"','C1-ASM-006. Late receipt PV for timing, or success less failure PV for decision quality.'],
[8,'Selected annual rate',0.10,pct,'C1-ASM-002. Nominal CNY sensitivity. The company hurdle is unknown.'],
[9,'Valuation date',new Date('2026-12-19T00:00:00Z'),day,'C1-ASM-001. MD01 and MD14. ACT/365 fixed to actual 31 December dates.']]){
 val(u,'A'+i,label);val(u,'B'+i,v);if(i!==9)input(u,'B'+i);form(u,'B'+i,fmt);merge(u,'C'+i+':H'+i,text);rg(u,'C'+i+':H'+i).format.font={size:10,color:muted};
}
fm(u,'B10','IF(COUNT(B5:B8)<4,"Check inputs",IF(AND(B5>0,B6>0,B6=INT(B6),B6<=C21-B9,B7>0,B8>0),"Ready","Check inputs"))');
val(u,'A10','Illustrative inputs');merge(u,'C10:H10','Use positive inputs. The shifted receipt must stay on or after the valuation date.');warn(u,'B10','=B10<>"Ready"');
bar(u,12,'Break-even by mechanism     /     CNY m, days or percentage points');
head(u,13,['Test','Rate','Lost cash restored\n2027','2028 cash to 2027','Short shift\nfrom 2027','Level annual\n2027–31','Days to parity\nat PV ratio','Quality gain\n(pp)']);
for(let i=14;i<=18;i++){
 val(u,'A'+i,i===14?'Selected sensitivity':'MD14 reference grid');
 if(i===14)fm(u,'B14','IF(B10="Ready",B8,"Check")');else val(u,'B'+i,[.08,.1,.12,.15][i-15]);
 const d='(1+B'+i+')',t1='(($C$21-$B$9)/365)',t2='(($D$21-$B$9)/365)';
 let fx=['$B$5*'+d+'^'+t1,'$B$5/('+d+'^(-'+t1+')-'+d+'^(-'+t2+'))','$B$5*'+d+'^'+t1+'/('+d+'^($B$6/365)-1)','$B$5/('+[...'CDEFG'].map(c=>d+'^(-($'+c+'$21-$B$9)/365)').join('+')+')','365*LN(1+1/$B$7)/LN('+d+')','100/$B$7'];
 [...'CDEFGH'].forEach((c,j)=>fm(u,c+i,'IF(AND($B$10="Ready",ISNUMBER(B'+i+'),B'+i+'>0),'+fx[j]+',"Check")'));
}
paint(u,'A14:H14',soft,dark,true);form(u,'B14:B18',pct);form(u,'C14:F18',money);form(u,'G14:H18',num);
bar(u,20,'Cash schedules at the selected rate     /     Each row is a separate break-even test. PV should equal zero.');
val(u,'A21','Nominal FCFF change');fm(u,'B21','B9');val(u,'H21','Net PV');
[...'CDEFG'].forEach((c,j)=>fm(u,c+'21','DATE('+(2027+j)+',12,31)'));form(u,'B21:G21',day);paint(u,'A21:H21',pale,dark,true);
val(u,'A22','Discount factor');for(const c of 'BCDEFG')fm(u,c+22,'IF(B10="Ready",(1+$B$8)^(-('+c+'21-$B$9)/365),"Check")');
form(u,'B22:G22',money);
for(let [i,label,cash] of [[23,'Recover 2027 loss',['C14',0,0,0,0]],[24,'Advance 2028 receipt',['D14','-D14',0,0,0]],[25,'Five equal receipts',['F14','F14','F14','F14','F14']]]){
 val(u,'A'+i,label);['-$B$5',...cash].forEach((x,j)=>fm(u,'BCDEFG'[j]+i,'IF($B$10="Ready",'+x+',"Check")'));fm(u,'H'+i,'IF(B10="Ready",ROUND(SUMPRODUCT(B'+i+':G'+i+',$B$22:$G$22),10),"Check")');
}
form(u,'B23:H25',money);warn(u,'H23:H25','=ABS(H23)>0.0000001');
note(u,27,'Short shift uses the exact day count. The original receipt reverses on its original date. See E14.3_annual.csv for the fixed examples.');
note(u,28,'Days use the delayed cash PV. Quality uses the payoff spread instead. Reject infeasible gains above available time or probability.');
note(u,29,'Sources    00 financial dictionary MD01, MD14–18. C1-ASM-001, 002, 004–006, 009. Unit cases omit all other flows and terminal value.');
note(u,30,'The separate Paths sheet uses the selected rate. A positive comparison alone cannot establish authority, funding or causality.');
bar(p,1,'C1    /    Compare three ownership models on one matched case',dark,15);
note(p,2,'Nominal CNY m. Enter Neither and the selected case, or all four states for Both. Blank yellow cells are unknown. Document any zero.');
val(p,'A3','Annual rate from Thresholds');fm(p,'B3','IF(AND(ISNUMBER(Thresholds!B8),Thresholds!B8>0),Thresholds!B8,"Unknown")');form(p,'B3',pct);rg(p,'B3').format.font={color:green};
merge(p,'C3:H3','One scenario and one obligation per copy. Identify the alternative and proposal in the case reference.');
val(p,'A4','Scenario and case reference');input(p,'B4');rg(p,'B4').dataValidation={rule:{type:'list',values:['DN','REF','UP']}};rg(p,'C4:H4').merge();input(p,'C4:H4');rg(p,'C4:H4').format.horizontalAlignment='left';
val(p,'A5','Portfolio state');input(p,'B5');rg(p,'B5').dataValidation={rule:{type:'list',values:['Neither','A only','B only','Both']}};
merge(p,'C5:H5','Choose Neither, A only, B only or Both. Apply one common operating state across ownership paths.');
val(p,'A6','Approval threshold PV');input(p,'B6');form(p,'B6',money);merge(p,'C6:H6','C1-ASM-014. Signed materiality floor required. This tool cannot authenticate a case reference or approval.');
val(p,'A7','Cash date or tail PV');val(p,'H7','Tail PV at t0');paint(p,'A7:H7',teal,white,true);
for(const c of 'BCDEFG'){fm(p,c+7,'Thresholds!'+c+21);fm(p,c+8,'IF(ISNUMBER($B$3),(1+$B$3)^(-('+c+'7-$B$7)/365),"Unknown")')}
form(p,'B7:G7',day);val(p,'A8','Discount factor');fm(p,'H8','1');form(p,'B8:H8',money);
p.freezePanes.freezeRows(8);
for(let [k,label] of [[9,'SQ     Current teams and credible plans'],[19,'ALT     Best feasible complete alternative'],[29,'INIT     Proposed ownership arrangement']]){
 bar(p,k,label);
 ['Neither initiative','A only','B only','Both initiatives','Additional cash cost','Additional displaced FCFF','Interaction, diagnostic only','Net economic cash'].forEach((t,j)=>val(p,'A'+(k+j+1),t));
 input(p,'B'+(k+1)+':H'+(k+6));form(p,'B'+(k+1)+':H'+(k+8),money);
 for(const c of 'BCDEFGH'){
  let a=j=>c+(k+j), full=a(1)+':'+a(6),four=a(1)+':'+a(4);
  fm(p,a(7),'IF(COUNT('+four+')=4,'+a(4)+'-'+a(2)+'-'+a(3)+'+'+a(1)+',"Unknown")');
  let chosen='IF($B$5="Both",'+a(4)+',IF($B$5="A only",'+a(2)+',IF($B$5="B only",'+a(3)+','+a(1)+')))';
  let ready='OR($B$5="Neither",AND($B$5="A only",ISNUMBER('+a(2)+')),AND($B$5="B only",ISNUMBER('+a(3)+')),AND($B$5="Both",COUNT('+four+')=4))';
  fm(p,a(8),'IF(AND(ISNUMBER('+a(1)+'),COUNT('+a(5)+':'+a(6)+')=2,'+ready+',MIN('+a(5)+':'+a(6)+')>=0),'+chosen+'-'+a(5)+'-'+a(6)+',"Unknown")');
 }
 paint(p,'A'+(k+8)+':H'+(k+8),soft,dark,true);
 warn(p,'B'+(k+5)+':H'+(k+6),'=B'+(k+5)+'<0');
}
head(p,38,['Ownership case','PV to 2031\nincl. inception','Tail PV','Total PV','INIT vs SQ','INIT vs ALT','Lower edge','Above floor?']);
for(let [i,k,label] of [[39,17,'SQ'],[40,27,'ALT'],[41,37,'INIT']]){
 val(p,'A'+i,label);fm(p,'B'+i,'IF(AND(COUNT(B'+k+':G'+k+')=6,ISNUMBER(B3)),SUMPRODUCT(B'+k+':G'+k+',B8:G8),"Unknown")');fm(p,'C'+i,'IF(ISNUMBER(H'+k+'),H'+k+',"Unknown")');fm(p,'D'+i,'IF(COUNT(B'+i+':C'+i+')=2,B'+i+'+C'+i+',"Unknown")');
}
for(let [cell,i] of [['E41',39],['F41',40]])fm(p,cell,'IF(AND(ISNUMBER(D41),ISNUMBER(D'+i+')),D41-D'+i+',"Unknown")');
fm(p,'G41','IF(COUNT(E41:F41)=2,MIN(E41:F41),"Unknown")');fm(p,'H41','IF(OR(COUNT(G41,B6)<2,B6<0,LEN(TRIM(C4))=0,AND(B4<>"DN",B4<>"REF",B4<>"UP")),"Hold",IF(G41>MAX(0,B6),"PV only","No"))');
paint(p,'A41:H41',soft,dark,true);form(p,'B39:G41',money);warn(p,'H41','=H41<>"PV only"');
note(p,43,'Input complete state FCFF after embedded A6 and B6 costs. Deduct only residual costs of the selected state. Never add interaction.');
note(p,44,'Use positive deductions for marginal cash costs and distinct displaced cash. The tail column is already discounted to 19 Dec 2026.');
note(p,45,'Re-enter cost rows and refresh the case reference when changing portfolio state. No clearance for funding, staffing or disclosure.');
note(p,46,'C1-ASM-003, 007–008, 014–015. Sources    MD04, MD09–18, A6-M01 v002, B6-M02 v002 and W8-01–05. See MODELS/README.md.');
rg(u,'H21').format.horizontalAlignment='center';rg(p,'H7').format.horizontalAlignment='center';
for(let i=5;i<=10;i++)rg(u,'C'+i+':H'+i).format.horizontalAlignment='center';
for(let i of [3,5,6])rg(p,'C'+i+':H'+i).format.horizontalAlignment='center';
const read=(s,c)=>rg(s,c).values[0][0], assert=(ok,t)=>{if(!ok)throw Error(t)};
wb.recalculate();
assert(Math.abs(read(u,'E14')-422.02674055)<1e-6,'timing');
assert(read(p,'H41')==='Hold','Unknown guard');
val(u,'B5',2);wb.recalculate();assert(Math.abs(read(u,'C14')-2*1.10345223985)<1e-6,'cost change');val(u,'B5',1);
val(u,'B6',0);wb.recalculate();assert(read(u,'E14')==='Check','bad lag');val(u,'B6',10);
val(p,'B4','REF');val(p,'C4','Disposable');val(p,'B5','Both');val(p,'B6',0);
for(let k of [9,19,29]){rg(p,'B'+(k+1)+':H'+(k+6)).values=Array.from({length:6},()=>Array(7).fill(0))}
wb.recalculate();assert(read(p,'H41')==='No','tie');
val(p,'C33',2);val(p,'C32',1);val(p,'C34',0.5);wb.recalculate();
assert(read(p,'H41')==='PV only'&&Math.abs(read(p,'G41')-1.5/1.10345223985)<1e-6 && read(p,'C36')===1,'positive');
val(p,'B5','B only');rg(p,'C31').clear({applyTo:'contents'});wb.recalculate();assert(Math.abs(read(p,'G41')-0.5/1.10345223985)<1e-6,'single branch');
val(p,'B5','Both');wb.recalculate();assert(read(p,'H41')==='Hold','missing state');val(p,'C31',0);val(p,'C23',3);wb.recalculate();assert(read(p,'H41')==='No','alternative wins');val(p,'C23',0);
val(p,'B6',5);wb.recalculate();assert(read(p,'H41')==='No','materiality');val(p,'B6',0);
val(p,'C34',-1);wb.recalculate();assert(read(p,'H41')==='Hold','negative deduction');
for(let k of [9,19,29])rg(p,'B'+(k+1)+':H'+(k+6)).clear({applyTo:'contents'});
rg(p,'B4:B6').clear({applyTo:'contents'});rg(p,'C4:H4').clear({applyTo:'contents'});
wb.recalculate();assert(read(p,'H41')==='Hold'&&read(p,'G41')==='Unknown','restoration');
for(let range of ['Thresholds!A14:H14','Paths!A39:H41'])console.log((await wb.inspect({kind:'table',range,include:'values,formulas',tableMaxRows:4,tableMaxCols:8,maxChars:750})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10}})).ndjson);
for(let [sheetName,range] of [['Thresholds','A1:H30'],['Paths','A1:H46']]){
 const buf=await wb.render({sheetName,range,scale:1.05,format:'png'});await fs.mkdir(out+'/review/previews',{recursive:true});await fs.writeFile(out+'/review/previews/'+sheetName+'.png',new Uint8Array(await buf.arrayBuffer()));
}
await (await SpreadsheetFile.exportXlsx(wb)).save(out+'/MODELS/C1_Thresholds.xlsx');
