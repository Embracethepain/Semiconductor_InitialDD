import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const {hrs,stage,cost}=JSON.parse(await fs.readFile('inputs.json','utf8')),wb=Workbook.create();
const D=wb.worksheets.add('Decision'), H=wb.worksheets.add('Hours'), L=wb.worksheets.add('Cost'), G=wb.worksheets.add('Gates'), P=wb.worksheets.add('Parity');
const ink='#152C45',teal='#006B68',green='#00664A',grey='#536B7D',blue='#104EAF',sand='#FFF0CC',pale='#E9F5F1';
const col=i=>String.fromCharCode(i+65),R=(s,k)=>s.getRange(k);
function set(s,k,v){R(s,k).values=[[v]]}
function f(s,k,v){R(s,k).formulas=[['='+v]]}
function row(s,n,vals){R(s,'A'+n+':'+col(vals.length-1)+n).values=[vals]}
function bar(s,n,end,v,bg=teal,fg='white',sz=11,h=28){let a=R(s,'A'+n+':'+end+n);a.merge();set(s,'A'+n,v);a.format.fill=bg;a.format.font={name:'Calibri',size:sz,bold:true,color:fg=='white'?'#FFFFFF':fg};a.format.rowHeight=h;a.format.wrapText=true}
function head(s,n,a){row(s,n,a);let b=R(s,'A'+n+':'+col(a.length-1)+n);b.format.fill='#D8E6EC';b.format.font={bold:true,color:ink,size:10};b.format.wrapText=true;b.format.rowHeight=34}
function init(s,w,n,title,desc){s.showGridLines=false;let r=R(s,'A1:'+col(w.length-1)+n);r.format.font={name:'Calibri',size:10,color:ink};r.format.rowHeight=29;r.format.verticalAlignment='center';r.format.wrapText=true;
 w.forEach((v,i)=>{R(s,col(i)+'1:'+col(i)+n).format.columnWidth=v});
 for(let i=5;i<=n;i+=2)R(s,'A'+i+':'+col(w.length-1)+i).format.fill='#F3F7F9';
 bar(s,1,col(w.length-1),title,ink,'white',16,38);bar(s,2,col(w.length-1),desc,'#E7EFF3',grey,10,33);s.freezePanes.freezeRows(4)}
function edit(s,addr){let r=R(s,addr);r.format.fill='#E9F1FF';r.format.font={color:blue,size:10}}
function num(s,addr,fmt='#,##0.00;[Red](#,##0.00);0.00'){R(s,addr).setNumberFormat(fmt)}
function link(s,k,v){f(s,k,v);R(s,k).format.font={color:green,bold:true,size:10}}
const blank='“Unknown” means unverified. Enter only synthetic inputs in blue cells. Never enter private records.';
init(D,[18,14,13,16,14,16,19,21],22,'C3    /    Keep both reviews on hold','Zhongji InnoLight     •     E14.9     /     v001     /     Evidence through 19 December 2026     /     Diagnostic only');
bar(D,3,'H','Current decision     D0     /     No incremental work. Procurement and Sales retain their separate responsibilities.',teal);
head(D,4,['File','Itemized h','Limit h','All-in h','Spare h','Time test','Loaded cost CNY','Residual cost PV CNY']);
for(let [n,t] of [[5,'A   /   G1'],[6,'B   /   S0']]){
 set(D,'A'+n,t); for(let [c,ref] of [['B','B'],['C','C'],['D','D'],['E','E'],['F','I']])link(D,c+n,"'Hours'!"+ref+(n+20));
 link(D,'G'+n,"'Cost'!F"+(n+18)); link(D,'H'+n,"'Cost'!I"+(n+18));
}
num(D,'B5:E6');num(D,'G5:H6');R(D,'F5:F6').format.fill=sand;
bar(D,8,'H','Hypothetical sequencing after each independent time check');
head(D,9,['Case code','1    Neither','2    A only','3    B only','4    Both','5    Conflict','Joint slots 1/0','Outcome']);
set(D,'A10',1);edit(D,'A10');edit(D,'G10');
f(D,'H10','IF(A10=1,"D0",IF(A10=2,F5,IF(A10=3,F6,IF(A10=5,"Refer or hold",IF(AND(A10=4,F5="Review only",F6="Review only",ISNUMBER(G10),G10=1),"Review separately","Hold")))))');
R(D,'H10').format.fill=sand;
bar(D,11,'H','Enter one case code. For 4, G10 = 1 only after separate evidence of compatible people, dates, assets and obligations. A repaired pre-start conflict requires fresh entry.','#EEF4F7',ink,10,37);
bar(D,13,'H','Before any request');
for(let [n,v] of [[14,'1    Permission and authority precede access. Each time test also needs signed availability, backups, displacement, the safe deadline and exact scope.'],[15,'2    The earliest hard stop controls. A can use at most ten working days. B targets five to ten business days. Neither limit can be extended or transferred.'],[16,'3    CNY 0 new outlay and liability per initial review. Cost shows internal use separately from residual PV. Unknown benefits and losses block economic ranking.'],[17,'4    A time result of Review only permits discussion of arithmetic. It confers no company authority. Revocation, expiry or missing evidence overrides every result.']])bar(D,n,'H',v,'#F1F6F8',ink,10,35);
bar(D,19,'H','Main constraints     /     Independent ceilings     /     No allocation, approval, role or pilot',teal);
bar(D,20,'H','The itemized split exhausts each cap. Every unembedded permission, Quality or sponsor minute requires a narrower plan or deferral. No credit for a shared label.',pale,teal,11,40);
bar(D,21,'H','Source     Partner Release v005, W10-01 to W10-04. See C3-M5 and C3-P6 to P8. PMO-035 remains open.','#FFFFFF',grey,10);
init(H,[13,31,12,11,12,13,19,15,17],31,'Hours    /    Test each ceiling separately',blank);
bar(H,3,'I','Fixed proposals     /     C2 E14.4 and C2-H01 v002. R09 included once. R10 triggers a new plan.');
head(H,4,['File','Function or extra duty','Itemized h','Gross h','Inside h','Net h','Allocation ID','Proof 1/0','Row test']);
for(let [i,x] of hrs.entries()){
 let n=i+5;row(H,n,[x.file+'  '+x.line,x.duty,i<14?+x.proposed_person_hours:null]);
 if(i<14){f(H,'F'+n,'C'+n);set(H,'I'+n,i===9?'No initial scope':'Itemized')}
 else{
  f(H,'F'+n,'IF(AND(COUNT(D'+n+':E'+n+')=2,MIN(D'+n+':E'+n+')>=0,E'+n+'<=D'+n+'),D'+n+'-E'+n+',"Unknown")');
  f(H,'I'+n,'IF(AND(ISNUMBER(F'+n+'),LEFT(G'+n+',4)="REF-",LEN(TRIM(G'+n+'))>4,G'+n+'=TRIM(G'+n+'),COUNTIF($G$19:$G$21,G'+n+')=1,COUNTIF($G$25:$G$26,G'+n+')=0,ISNUMBER(H'+n+'),H'+n+'=1),"Check record","Hold")');
 }
}
edit(H,'D19:E21');edit(H,'G19:H21');num(H,'C5:F21');R(H,'A19:B21').format.fill=sand;R(H,'A19:A21').format.rowHeight=38;
bar(H,23,'I','All-in demand     /     Gross less evidenced embedded effort on the same file only');
head(H,24,['File','Itemized h','Limit h','All-in h','Spare h','Inside test','Calendar ID','Proof 1/0','Time test']);
for(let [n,t,block,extra,check,emb,cap] of [[25,'A','C5:C14','F19','I19','E19',40],[26,'B','C15:C18','F20:F21','I20:I21','E20:E21',24]]){
 set(H,'A'+n,t);f(H,'B'+n,'SUM('+block+')');set(H,'C'+n,cap);
 f(H,'F'+n,'IF(AND(COUNT('+extra+')='+(n-24)+',SUM('+emb+')<=B'+n+'),"Valid","Unknown")');
 f(H,'D'+n,'IF(F'+n+'="Valid",B'+n+'+SUM('+extra+'),"Unknown")');f(H,'E'+n,'IF(ISNUMBER(D'+n+'),C'+n+'-D'+n+',"Unknown")');
 f(H,'I'+n,'IF(F'+n+'<>"Valid","Hold",IF(E'+n+'<0,"Over cap",IF(AND(COUNTIF('+check+',"Check record")='+(n-24)+',LEFT(G'+n+',4)="REF-",LEN(TRIM(G'+n+'))>4,G'+n+'=TRIM(G'+n+'),COUNTIF($G$25:$G$26,G'+n+')=1,COUNTIF($G$19:$G$21,G'+n+')=0,ISNUMBER(H'+n+'),H'+n+'=1),"Review only","Hold")))');
}
num(H,'B25:E26');edit(H,'G25:H26');R(H,'I25:I26').format.fill=sand;
for(let [n,s] of [[28,'Gross h includes the entire duty. Inside h is the documented portion in its own fixed lines. Enter explicit zeros. Use a unique REF- code per record.'],[29,'Proof = 1 only after external verification of distinct assignments, nonoverlapping embedded minutes and an authorized, current calendar including backup, expiry and displacement.'],[30,'Set proof to 0 on revocation, conflict, expiry or failure. Codes cannot authenticate records. See E14.9 slots for synthetic calendar tests.'],[31,'Sources     C3-M5, C3-C2, E14.4_hours. Recheck all roles including executive, records, Quality and sponsors. Each cap stands alone.']])bar(H,n,'I',s,'#EEF4F7',grey,10,32);
init(L,[14,29,11,12,14,15,15,16,16],29,'Cost    /    Keep resource use and cash separate','Illustrative inputs only. Rates are CNY per person-hour. Columns G and H are residual present costs in CNY at 19 December 2026.');
bar(L,3,'I','Track one event once. Charge the originating file and price only additional adaptation for the second file.');
head(L,4,['File','Function','Net h','FTE hours¹','Loaded rate','Loaded CNY','Cash PV²','Lost FCFF PV²','Net cost PV']);
for(let [i,x] of hrs.entries()){
 let n=i+5;row(L,n,[x.file+'  '+x.line,x.duty]);link(L,'C'+n,"'Hours'!F"+n);
 if(i===9){for(let c of ['F','I'])set(L,c+n,0);continue}
 edit(L,'D'+n+':E'+n);edit(L,'G'+n+':H'+n);
 f(L,'F'+n,'IF(AND(ISNUMBER(C'+n+'),ISNUMBER(E'+n+'),E'+n+'>=0),C'+n+'*E'+n+',"Unknown")');
 f(L,'I'+n,'IF(AND(COUNT(G'+n+':H'+n+')=2,MIN(G'+n+':H'+n+')>=0,ISNUMBER(C'+n+')),SUM(G'+n+':H'+n+'),"Unknown")');
}
for(let [n,t,r1,r2,z,end,req] of [[23,'A',5,14,19,19,11],[24,'B',15,18,20,21,6]]){
 set(L,'A'+n,t);set(L,'B'+n,'Total across distinct lines');
 for(let c of ['F','I']){let addr=c+r1+':'+c+r2+','+c+z+':'+c+end;f(L,c+n,'IF(AND(COUNT('+addr+')='+req+',ISNUMBER(Decision!D'+(n-18)+')),SUM('+addr+'),"Unknown")')}
}
num(L,'C5:I24');R(L,'A23:I24').format.fill=pale;
for(let [n,s] of [[26,'¹ Enter normal hours per FTE for the exact review window on each line. See below for equivalent use. R10 is outside the initial authorization design.'],[27,'² Cash PV includes only changed payroll or backfill outside existing path cash. Lost cash is the remaining displaced alternative, net of mitigation. Use explicit supported zeros.'],[28,'Loaded cost is a capacity measure only. Never deduct it again. Embedded duties must be priced at the correct blended rate in their host lines.'],[29,'Source     E14.9_resources and C3-M0 MD09–18. Reconcile amounts to dated payer schedules and match shared event keys before relying on totals.']])bar(L,n,'I',s,'#EEF4F7',grey,10,34);
bar(L,31,'I','Equivalent FTE over the signed window     /     Net person-hours divided by normal local hours per FTE');
for(let i=0;i<17;i++){let b=i+5,n=i+32;set(L,'A'+n,hrs[i].file+'  '+hrs[i].line);set(L,'B'+n,hrs[i].duty);f(L,'C'+n,i===9?'0':'IF(AND(ISNUMBER(C'+b+'),ISNUMBER(D'+b+'),D'+b+'>0),C'+b+'/D'+b+',"Unknown")')}
num(L,'C32:C48','0.000');R(L,'A32:C48').format.wrapText=true;R(L,'A32:C48').format.rowHeight=30;
init(G,[11,29,24,28,12,16,17,25],23,'Gates    /    Later stages need new authority','All amounts are outer proposals. No approval or forecast. A later costs are unpriced. Every B stage is incremental to the preceding stage.');
bar(G,3,'H','Separate limits     /     Gross exposure at commitment. Count cash at settlement once.');
head(G,4,['Gate','Decision','Lead','Timing from clearance','Step h','Gross cap CNY','Cumulative CNY','Authority in C3']);
for(let [i,x] of stage.entries()){
 let n=i+5;row(G,n,[x.file+'  '+x.gate,x.stage,x.accountable,i<7?['Up to 10 workdays','Before last safe start','Backward from freeze','Before quote expires','Before long-stop','By lot and site','To last liability'][i]:x.after_clearance,x.proposed_h,x.proposed_step_ceiling_CNY,null,i===0||i===7?'Design only':'Withheld']);
 let z=i<7?5:12;f(G,'G'+n,'IF(COUNT(F$'+z+':F'+n+')='+(n-z+1)+',SUM(F$'+z+':F'+n+'),"Unknown")');R(G,'A'+n+':H'+n).format.rowHeight=i>15?60:41;
}
num(G,'E5:G18','#,##0');bar(G,20,'H','A    G3–G7 add separately priced learning, diligence, binding exposure, new release and exit. Unknown caps block release. No automatic progression.','#EEF4F7',ink,10,35);
bar(G,21,'H','B    S4 is a one-bench outer limit. S5 is an additional first lot. Strictly lower economic headroom, loss, funding and approved limits bind. No scale budget.','#EEF4F7',ink,10,35);
bar(G,22,'H','Sources     C3-A7 E7.1, C3-B7 E12.1, C3-M3, C3-P7. See E14.8_gates for evidence and stop conditions.','#EEF4F7',grey,10);
init(P,[24,15,15,15,15,15,15,15],24,'Parity    /    How much incremental cash covers the cost?','Nominal group after-tax FCFF in CNY million. ACT/365 fixed to 19 December 2026. Each row is an isolated example. Equality fails.');
head(P,4,['Sensitivity','Cost PV','Rate','Days advanced','Year days','T0','2027 end','2028 end']);row(P,5,['Diagnostic only',1,0.10,10,365,null,null,null]);
function serial(s){return (Date.parse(s+'T00:00:00Z')-Date.UTC(1899,11,30))/86400000}
for(let [c,d] of [['F','2026-12-19'],['G','2027-12-31'],['H','2028-12-31']])set(P,c+'5',serial(d));
edit(P,'B5:C5');num(P,'C5','0.0%');num(P,'F5:H5','dd mmm yy');
bar(P,7,'H','Annual schedules at break-even     /     Enter positive cost and a positive nominal rate. No terminal credit.');
set(P,'A8','Cash date');f(P,'B8','F5');f(P,'C8','G5-D5');f(P,'D8','G5');f(P,'E8','H5');for(let i=5;i<8;i++)set(P,col(i)+'8',serial((2024+i)+'-12-31'));num(P,'B8:H8','dd mmm yy');
set(P,'A9','Discount factor');for(let i=1;i<8;i++)f(P,col(i)+'9','IF(AND(COUNT(B5:C5)=2,MIN(B5:C5)>0),(1+$C$5)^(-('+col(i)+'8-$B$8)/$E$5),"Unknown")');
let names=['Restore 2027 loss','Advance 10 days','Advance one year','B starts 2028','B starts 2029'],factors=['D9','C9-D9','D9-E9','SUM(E9:H9)','SUM(F9:H9)'],vectors=[[0,1,0,0,0,0],[1,-1,0,0,0,0],[0,1,-1,0,0,0],[0,0,1,1,1,1],[0,0,0,1,1,1]];
head(P,16,['Test','Required flow','PV check','Unit','Reversal','Start','End','Meaning']);
for(let i=0;i<5;i++){
 let n=10+i,b=17+i;set(P,'A'+n,names[i]);row(P,b,[names[i],null,null,'CNYm',i===1?'2027':i===2?'2028':'None',i===3?2028:i===4?2029:2027,i<2?2027:i===2?2028:2031,i>2?'Annual':'One-off']);
 f(P,'B'+b,'IF(COUNT(B9:H9)=7,IF(('+factors[i]+')>0,$B$5/('+factors[i]+'),"Unknown"),"Unknown")');
 f(P,'B'+n,'IF(ISNUMBER(B'+b+'),-$B$5,"Unknown")');
 for(let j=0;j<6;j++)f(P,col(j+2)+n,'IF(ISNUMBER($B'+b+'),'+['-$B'+b,'0','$B'+b][vectors[i][j]+1]+',"Unknown")');
 f(P,'C'+b,'IF(COUNT(B'+n+':H'+n+')=7,SUMPRODUCT(B'+n+':H'+n+',$B$9:$H$9),"Unknown")')
}
num(P,'B9:H14','0.000000;(0.000000);0.000000');num(P,'B17:C21','0.000000;(0.000000);0.000000');R(P,'B17:B21').format.fill=pale;
bar(P,23,'H','C3-M0, C3-C2, C3-B6. Example rates 8%, 10%, 12%, 15%. T0 cost is a normalization. Moving a receipt reverses it on the original date.','#EEF4F7',grey,10,37);
wb.recalculate();
for(let [s,range] of [[D,'A4:H10'],[H,'A23:I26'],[L,'A23:I24'],[G,'A16:H18'],[P,'A17:C21']]){
 let z=await wb.inspect({kind:'table',range:s.name+'!'+range,include:'values,formulas',tableMaxRows:7,tableMaxCols:9});console.log(z.ndjson.slice(0,480));
}
const er=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME[?]|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10}});console.log(er.ndjson);
for(let [s,range] of [[D,'A1:H21'],[H,'A1:I31'],[L,'A1:I48'],[G,'A1:H22'],[P,'A1:H23']])await fs.writeFile(s.name+'.png',new Uint8Array(await (await wb.render({sheetName:s.name,range,scale:1.0})).arrayBuffer()));
const output=await SpreadsheetFile.exportXlsx(wb);await output.save(process.argv[2]+'/C3_Resources.xlsx');

// Stress the in-memory copy after export. The file delivered is always the untouched hold case.
const test=(cell,expected)=>{wb.recalculate();const v=R(D,cell).values[0][0];if(v!==expected)throw Error(cell+' '+v+' expected '+expected);console.log('PASS',cell,v)};
test('H10','D0');test('F5','Hold');test('F6','Hold');
for(let n of [19,20,21,25,26]){set(H,'G'+n,'REF-SIM'+n);set(H,'H'+n,1);if(n<=21){set(H,'D'+n,1);set(H,'E'+n,1)}}
set(D,'A10',4);test('H10','Hold');set(D,'G10',1);test('H10','Review separately');
set(D,'A10',2);test('H10','Review only');set(D,'A10',3);test('H10','Review only');
set(D,'A10',5);test('H10','Refer or hold');set(H,'E19',0);test('F5','Over cap');test('D5',41);
set(H,'E20',0);set(H,'E21',0);test('F6','Over cap');test('D6',26);
set(H,'E21',2);test('F6','Hold');set(H,'E20',1);set(H,'E21',1);set(H,'G21','REF-SIM20');test('F6','Hold');
set(H,'G21','REF-   ');test('F6','Hold');set(H,'G21','REF-SIM21');set(H,'H26',0);test('F6','Hold');set(H,'H26',1);
set(H,'E19',1);set(H,'D19',-1);test('F5','Hold');set(H,'D19',1);
for(let n=5;n<=21;n++)if(n!==14){set(L,'E'+n,2);set(L,'G'+n,0);set(L,'H'+n,0)}
test('G5',80);test('G6',48);test('H5',0);set(L,'H8',7);test('H5',7);

set(H,'D20',13);set(H,'E20',13);set(H,'D21',12);set(H,'E21',12);test('D6','Unknown');test('F6','Hold');
