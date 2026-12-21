import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import assert from 'node:assert/strict';
const data=JSON.parse(await fs.readFile('build.json','utf8')),w=Workbook.create();
const [s,p,b,g]=['Decision','Assumptions','Annual','Order'].map(t=>w.worksheets.add(t));
const col='ABCDEFGHIJKLMNOPQRSTUVWXYZ',navy='#16324A',teal='#08726B',green='#087149',blue='#164DC1',cream='#FFF1C7',pale='#E3F2EF',muted='#465D70',num='#,##0.0000;(#,##0.0000);"-"',units='#,##0;(#,##0);"-"',int='#,##0';
const R=(s,a)=>s.getRange(a),V=(s,a,v)=>R(s,a).values=[[v]],F=(s,a,f)=>{R(s,a).formulas=[['='+f]];R(s,a).format.font.color=s===w.worksheets.getItem('Decision')?navy:f.includes('!')?green:'#111111'},row=(s,r,arr)=>s.getRangeByIndexes(r-1,2,1,arr.length).values=[arr],font=(s,a,c,sz=10,bold=false)=>R(s,a).format.font={name:'Arial',color:c,bold,size:sz};
function setup(sh,title,ws,last){
 sh.showGridLines=false;let r=R(sh,'A1:'+col[ws.length+1]+last);r.format.rowHeight=19;r.format.verticalAlignment='center';r.format.font={name:'Arial',size:10,color:navy};
 [11,10,...ws].forEach((a,i)=>R(sh,col[i]+'1').format.columnWidthPx=a);
 V(sh,'C2',title);font(sh,'C2',navy,14,true);R(sh,'C2').format.rowHeight=26;
 R(sh,'C2:'+col[ws.length+1]+'2').format.borders={bottom:{style:'thin',color:teal}};
 if(sh!==g){V(sh,'C4','Case selected');if(sh!==p){F(sh,'D4','Assumptions!D4');font(sh,'D4',green,10,true)}R(sh,'D4').format.horizontalAlignment='center';R(sh,'D4').format.borders={preset:'outside',style:'dashed',color:teal}}
}
function band(sh,r,txt,last='I'){V(sh,'C'+r,txt);let k='C'+r+':'+last+r;R(sh,k).format.fill=navy;font(sh,k,'#FFFFFF',10,true);R(sh,k).format.rowHeight=22}
function hi(sh,a){R(sh,a).format.fill=pale;R(sh,a).format.font.bold=true}
function input(sh,a){R(sh,a).format.fill=cream;font(sh,a,blue,10,true)}
function note(sh,a,txt){V(sh,a,txt);font(sh,a,muted)}
setup(s,'Laser supply decision',[300,150,25,355,145],24);s.tabColor=navy;
setup(p,'Illustrative cases',[262,99,86,86,83,87,82,87,85,87,87,85],32);p.tabColor=teal;
setup(b,'Cash by year',[280,112,112,112,112,112,112],32);
setup(g,'One order and delivery week',[288,145,145,24,490],25);
V(p,'D4','REF');input(p,'D4');R(p,'D4').dataValidation={rule:{type:'list',values:data.cases.map(x=>x[0])}};
V(p,'F4','Annual rate');V(p,'H4',.1);input(p,'H4');R(p,'H4').setNumberFormat('0.0%');R(p,'H4').dataValidation={rule:{type:'decimal',operator:'between',formula1:0,formula2:1}};
note(p,'J4','Sensitivity only. No corporate hurdle.');
row(p,6,['Case description','Code','Gap yrs','Swap yrs','Late yrs','New A','Test cap','Catch-up','Outlay','Refund','Min yrs','Cost']);
R(p,'C6:N6').format.fill=navy;font(p,'C6:N6','#FFFFFF',10,true);
R(p,'C6:N6').format.horizontalAlignment='center';
R(p,'C8:N21').values=data.cases.map(([id,n,...a])=>[n,id,...a]);
R(p,'E8:N21').setNumberFormat(int);R(p,'L7:L21').setNumberFormat('0%');font(p,'E8:N21',blue);
for(let ch of 'CEFGHIJKLMN')F(p,ch+7,'IF(COUNTIFS($D$8:$D$21,$D$4)=1,IF(ISNUMBER(MATCH($D$4,$D$8:$D$21,0)),INDEX('+ch+'8:'+ch+'21,MATCH($D$4,$D$8:$D$21,0)),"Check"),"Check")');
F(p,'D7','D4');hi(p,'C7:N7');R(p,'I7').setNumberFormat(int);
band(p,23,'Fixed inputs for the four-color example','N');
row(p,24,['Modules and good emitters','Demand','A','B','C','D','Block','Days/yr']);row(p,25,['One emitter of each color',10000,9900,10100,10000,10000,100,365]);R(p,'D25:K25').setNumberFormat(int);
note(p,'C26','A6 v001 E6.1_scenarios and A6-ASM-001 to 009. A7-ASM-006 to 008. Each exposed year has an independent order.');
note(p,'C27','Swap yrs = exchange window. Late yrs = missed S2 years. New A = approved extra units of color A. Test cap = whole modules per year.');
note(p,'C28','Catch-up = 1 reverses next year. Outlay = initial cost. Refund = fraction returned in 2028. Min yrs and cost cover unused annual minimums.');
note(p,'C29','Use the amber controls. Blue case rows reproduce the fixed A6 tests. One full block is one post-tax cash unit. No FX, terminal value or probabilities.');
note(p,'C30','Use Cases.csv for the original settings. Rebuild the dated cash paths for actual quotes. No funding authority follows from this workbook.');
F(p,'D31','IF(AND(COUNTIFS(D8:D21,D4)=1,ISNUMBER(H4),H4>=0,H4<=1,COUNT(E7:N7)=10,MIN(E7:N7)>=0,E7=INT(E7),F7=INT(F7),G7=INT(G7),H7=INT(H7),I7=INT(I7),J7=INT(J7),M7=INT(M7),E7<=5,F7<=5,G7<=5,H7<=I25,J7<=1,L7<=1,M7<=5,OR(J7=0,E7<5),COUNT(INDEX(E8:N21,MATCH(D4,D8:D21,0),0))=10),"Valid","Check")'.replace('IF(AND','IFERROR(IF(AND')+',"Check")');
V(p,'C31','Selected input check');p.freezePanes.freezeRows(7);
const names=['Cash date','Days from 19 Dec 2026','Discount factor','Exposed year','Available exchange, B for A','Extra A under additional right','S0 current sets','S1 sets with exchange','S2 sets with additional right','S1 gain','Reversal of S1 timing','S1 net cash vs S0','S2 gain','Reversal of S2 timing','S2 upfront cost','S2 refund','Unused minimum cost','S2 net cash vs S0','S2 less S1','Present value of S1 vs S0','Present value of S2 vs S0','S2 cumulative net cash'];
names.forEach((v,i)=>V(b,'C'+(6+i),v));R(b,'D6:I6').values=[data.dates.map(a=>new Date(a+'T00:00:00Z'))];R(b,'D6:I6').setNumberFormat('dd-mmm-yy');hi(b,'C6:I6');R(b,'D7:I7').setNumberFormat(int);R(b,'D8:I8').setNumberFormat(num);R(b,'D9:I14').setNumberFormat(units);R(b,'D15:I27').setNumberFormat(num);
for(let i=0;i<6;i++){
 const c='DEFGHI'[i],v='CDEFGH'[i],z='Assumptions!',j='(COLUMN('+c+'6)-COLUMN($D$6))';
 const formulas=[c+'6-$D$6','(1+Assumptions!$H$4)^(-'+c+'7/Assumptions!$J$25)',i?'IF('+j+'<=Assumptions!$E$7,1,0)':'0',
 'IF(AND('+c+'9=1,'+j+'<=Assumptions!$F$7),Assumptions!$I$25,0)','IF(AND('+c+'9=1,'+j+'>Assumptions!$G$7),Assumptions!$H$7,0)',
 c+'9*MIN(Assumptions!$D$25:$H$25,Assumptions!$I$7)',...['+@10,Assumptions!$F$25-@10','+@11,Assumptions!$F$25'].map(part=>c+'9*MIN(Assumptions!$D$25,Assumptions!$E$25'+part.replaceAll('@',c)+',Assumptions!$G$25:$H$25,Assumptions!$I$7)'),
 '('+c+'13-'+c+'12)/Assumptions!$I$25',i?'-'+v+'15*Assumptions!$J$7':'0','SUM('+c+'15:'+c+'16)','('+c+'14-'+c+'12)/Assumptions!$I$25',i?'-'+v+'18*Assumptions!$J$7':'0',i?'0':'-Assumptions!$K$7',i===2?'-$D$20*Assumptions!$L$7':'0',i?'IF('+j+'<=Assumptions!$M$7,-(1-'+c+'18)*Assumptions!$N$7,0)':'0','SUM('+c+'18:'+c+'22)',c+'23-'+c+'17',c+'17*'+c+'8',c+'23*'+c+'8','SUM($D23:'+c+'23)'];
 formulas.forEach((f,x)=>F(b,c+(7+x),f));
}
for(let n of [17,23,24])hi(b,'C'+n+':I'+n);
note(b,'F4','Sets and normalized cash units. All values are illustrative.');
note(b,'C29','Each period uses a separate, fully matched order. Annual totals cannot certify availability in a particular week.');
note(b,'C30','Operating volumes and payments outside these tests remain unknown. A dash means zero in this illustration only.');
note(b,'C31','Use only if the selected input check reads Valid. The normalization assumptions and source are on Assumptions.');
b.freezePanes.freezeRows(6);
F(s,'F4','Assumptions!C7');F(s,'G4','Assumptions!H4');R(s,'G4').setNumberFormat('0.0%');
band(s,6,'Proposed authority for one internal review','G');
for(let [n,v,a] of [[7,'Maximum working days',10],[8,'Maximum existing staff hours',40],[9,'New cash or liability (CNY)',0],[10,'Actual investment value (CNY m)','Unknown']])row(s,n,[v,a]);
note(s,'F7','Stop earlier at the first irreversible deadline.');note(s,'F8','No overtime or external staff. Capacity unconfirmed.');note(s,'F9','No outreach, agreement, purchase or investment.');note(s,'F10','GA2 and GA3 remain open. No amount has approval.');
band(s,12,'Illustration only. Each cash unit represents the net proceeds of 100 additional sets.','G');
let metric=['S1 exchange vs current plan','S2 additional right vs current plan','S2 less S1','Smaller S2 advantage','S2 annual peak deficit','Outlay plus unused minimums','Value of moving one unit forward','Economic screen only'];
let expr=['SUM(Annual!D25:I25)','SUM(Annual!D26:I26)','D14-D13','MIN(D14,D15)','MAX(0,-MIN(Annual!D27:I27))','-SUM(Annual!D20:I20,Annual!D22:I22)','Annual!E8-Annual!F8','IF(D16>0,"Review only","Reject")'];
let memo=['S0 is the zero reference for both paths.','Includes upfront charges, unused minimums and refunds.','Both paths face the same demand and test limits.','A tie fails. Actual cost, timing and funding remain open.','Net annual cash cannot establish a legal ceiling.','Stress the full contract, including all additional liabilities.','End of 2028 to end of 2027, before intervention costs.','A positive illustration grants no authority.'];
metric.forEach((v,i)=>{V(s,'C'+(13+i),v);F(s,'D'+(13+i),'IF(Assumptions!D31="Valid",'+expr[i]+',"Check inputs")');note(s,'F'+(13+i),memo[i])});R(s,'D13:D19').setNumberFormat(num);hi(s,'C16:D16');
note(s,'C22','Use the selector on Assumptions. Annual shows the cash schedule. Order is an independent blank screen for one approved grade and week.');
note(s,'C23','Zhongji InnoLight     A7 v001     Evidence through 19 December 2026     Internal discussion only');
V(g,'C4','Grade and delivery week');input(g,'D4:E4');note(g,'G4','Enter the revision and bin, then the delivery week. One sheet per record.');
row(g,6,['Accepted units','Low','High']);hi(g,'C6:E6');V(g,'C7','Need');V(g,'C8','Current eligible coverage');V(g,'C9','Residual range');input(g,'D7:E8');R(g,'D7:E9').setNumberFormat(int);
R(g,'D7:E8').dataValidation={rule:{type:'whole',operator:'greaterThanOrEqual',formula1:0}};
V(g,'C10','Arithmetic only');F(g,'D10','IF(COUNT(D7:E8)<>4,"Unknown",IF(AND(MIN(D7:E8)>=0,D7<=E7,D8<=E8,D7=INT(D7),E7=INT(E7),D8=INT(D8),E8=INT(E8)),"Valid","Check bounds"))');
for(let [c,expr] of [['D','D7-E8'],['E','E7-D8']])F(g,c+'9','IF(D10="Valid",MAX(0,'+expr+'),"Unknown")');
V(g,'C11','Volume test');F(g,'D11','IF(OR(D10<>"Valid",COUNTA(D4:E4)<2),"Hold",IF(E9=0,"Close",IF(D9>0,"Investigate","Hold")))');
note(g,'G7','Use one signed order and the actual bill of materials. Blank means unknown.');
note(g,'G8','Count jointly eligible serials only, after senior claims and prior allocations.');
note(g,'G9','Low above zero opens a comparison. The promise must cover the high bound.');
note(g,'G11','No screening result permits engagement. Check cash, slack and bottlenecks.');
band(g,13,'Later exposure limits, if separately authorized (nominal CNY millions)','G');
row(g,14,['Maximum incremental liability','New ceiling','Cumulative']);hi(g,'C14:E14');input(g,'D15:D19');R(g,'D15:E19').setNumberFormat('#,##0.000;(#,##0.000);0.000');
['G3   Learning','G4   Diligence','G5   Binding obligations','G6   Additional release','G7   New tail or renewal'].forEach((v,i)=>{let n=i+15;V(g,'C'+n,v);F(g,'E'+n,'IF(AND(COUNT(D$15:D'+n+')=ROWS(D$15:D'+n+'),MIN(D$15:D'+n+')>=0),SUM(D$15:D'+n+'),"Unknown")')});
note(g,'G15','Enter a documented zero only for an explicitly excluded category.');
note(g,'G16','Use non-overlapping caps and count future binding amounts at signature.');
note(g,'G17','Include options, fees, deposits, guarantees, minimums and break costs.');
note(g,'G18','Do not count invoices already charged to a binding ceiling.');
note(g,'G19','A cumulative ceiling is separate from PV or available liquidity.');
note(g,'C21','A7-ASM-004, 009 and 011. Require signed ledger, approval references and matched time windows outside this calculator.');
note(g,'C22','A7-ASM-001 to 003 set the proposed review limits. W3-03 governs timing. E7.2_resources specifies the 40-hour split.');
const val=(sh,a)=>R(sh,a).values[0][0];let report=[];
for(let z of data.summary){V(p,'D4',z[0]);w.recalculate();let test=['D13','D14','D15','D16','D17','D18'].map(a=>val(s,a));console.log(z[0],test);test.forEach((x,i)=>assert(typeof x==='number'&&Math.abs(x-z[4+i])<1e-8));report.push([z[0],...test])}
V(p,'D4','REF');R(p,'E8').clear({applyTo:'contents'});w.recalculate();assert.equal(val(s,'D20'),'Check inputs');V(p,'E8',1);V(p,'H4',.15);V(p,'D4','DN-D');w.recalculate();assert.equal(val(s,'D20'),'Reject');V(p,'H4',.1);V(p,'D4','REF');V(g,'D4','test');V(g,'E4','period');R(g,'D7:E8').values=[[30,40],[10,20]];w.recalculate();assert.equal(val(g,'D11'),'Investigate');R(g,'D7:E8').clear({applyTo:'contents'});R(g,'D4:E4').clear({applyTo:'contents'});w.recalculate();assert.equal(val(g,'D11'),'Hold');
console.log((await w.inspect({kind:'sheet',include:'id,name',maxChars:420})).ndjson);
await fs.writeFile('tests.json',JSON.stringify(report));
for(let [a,r] of [[s,'A1:G23'],[p,'A1:N31'],[b,'A1:I31'],[g,'A1:G23']])await fs.writeFile(a.name+'.png',new Uint8Array(await(await w.render({sheetName:a.name,range:r,scale:1})).arrayBuffer()));
await(await SpreadsheetFile.exportXlsx(w)).save('A7_Gates.xlsx');

