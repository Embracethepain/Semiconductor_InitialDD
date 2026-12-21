import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const out=process.argv[2]; if(!out)throw Error('Pass temporary output directory');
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
note(u,2,'C1 v002  /  Diagnostic only. 19 Dec 2026. Amounts in nominal CNY millions. Unit tests isolate one benefit at a time. Equality fails.');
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
note(u,30,'Paths requires a matched Signed schedule. Even a positive result cannot establish authority, funding or causality.');
bar(p,1,'C1    /    Compare three ownership models on one matched case',dark,15);
note(p,2,'Nominal CNY m. Enter Neither and the selected case, or all four states for Both. Blank yellow cells are unknown. Document any zero.');
val(p,'A3','Annual rate from Thresholds');fm(p,'B3','IF(AND(ISNUMBER(Thresholds!B8),Thresholds!B8>0),Thresholds!B8,"Unknown")');form(p,'B3',pct);rg(p,'B3').format.font={color:green};
merge(p,'C3:H3','Match Signed for every path. C4 format is C1-123456-01 (case and revision). No operational authority.');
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
 val(p,'A'+i,label);fm(p,'B'+i,'IF(AND(Signed!$B$38="Matched",COUNT(B'+k+':G'+k+')=6,ISNUMBER(B3)),SUMPRODUCT(B'+k+':G'+k+',B8:G8),"Unknown")');fm(p,'C'+i,'IF(AND(Signed!$B$38="Matched",ISNUMBER(H'+k+')),H'+k+',"Unknown")');fm(p,'D'+i,'IF(COUNT(B'+i+':C'+i+')=2,B'+i+'+C'+i+',"Unknown")');
}
for(let [cell,i] of [['E41',39],['F41',40]])fm(p,cell,'IF(AND(ISNUMBER(D41),ISNUMBER(D'+i+')),D41-D'+i+',"Unknown")');
fm(p,'G41','IF(COUNT(E41:F41)=2,MIN(E41:F41),"Unknown")');fm(p,'H41','IFERROR(IF(OR(Signed!B38<>"Matched",COUNT(G41,B6)<2),"Hold",IF(G41>MAX(0,B6),"PV only","No")),"Hold")');
paint(p,'A41:H41',soft,dark,true);form(p,'B39:G41',money);warn(p,'H41','=H41<>"PV only"');
note(p,43,'Input complete state FCFF after embedded A6 and B6 costs. Deduct only residual costs of the selected state. Never add interaction.');
note(p,44,'Use positive deductions for marginal cash costs and distinct displaced cash. The tail column is already discounted to 19 Dec 2026.');
note(p,45,'Re-enter cost rows and refresh the case reference when changing portfolio state. No clearance for funding, staffing or disclosure.');
note(p,46,'C1-ASM-003, 007–008, 014–015. Sources    MD04, MD09–18, A6-M01 v002, B6 v003 to B7 v002. See Controls_v004.');
rg(u,'H21').format.horizontalAlignment='center';rg(p,'H7').format.horizontalAlignment='center';
for(let i=5;i<=10;i++)rg(u,'C'+i+':H'+i).format.horizontalAlignment='center';
for(let i of [3,5,6])rg(p,'C'+i+':H'+i).format.horizontalAlignment='center';

// PMO v002. Independent comparison schedule and payer checks. All test inputs stay in temporary copies.
const g=wb.worksheets.add('Signed');
g.showGridLines=false;g.tabColor=teal;
paint(g,'A1:H41',white,'#141E24');rg(g,'A1:H41').format.rowHeight=21;rg(g,'A1:A41').format.columnWidth=30;
rg(g,'B1:H41').format.columnWidth=18;
bar(g,1,'C1    /    Check independent schedule and funding records',dark,15);
note(g,2,'Use only independently signed records. Enter one revision, its three path IDs and matching cash. A match is a diagnostic only.');
head(g,3,['Path','Case + revision','Scenario','Portfolio','Rate','Floor (CNY m)','Schedule ID','Identity']);
g.freezePanes.freezeRows(3);
const keys=['SQ','ALT','INIT'], cols=[...'BCDEFGH'];
const validID='EXACT(Paths!C4,"C1-"&TEXT(VALUE(MID(Paths!C4,4,6)),"000000")&"-"&TEXT(VALUE(RIGHT(Paths!C4,2)),"00")),VALUE(MID(Paths!C4,4,6))>0,VALUE(RIGHT(Paths!C4,2))>0';
for(const [i,key] of keys.entries()){
 const j=i+4;val(g,'A'+j,key);input(g,'B'+j+':G'+j);form(g,'E'+j,pct);form(g,'F'+j,money);
 fm(g,'H'+j,`IFERROR(IF(AND(${validID},EXACT(B${j},Paths!C4),EXACT(C${j},Paths!B4),OR(EXACT(C${j},"DN"),EXACT(C${j},"REF"),EXACT(C${j},"UP")),EXACT(D${j},Paths!B5),OR(EXACT(D${j},"Neither"),EXACT(D${j},"A only"),EXACT(D${j},"B only"),EXACT(D${j},"Both")),COUNT(E${j}:F${j},Paths!B3,Paths!B6)=4,E${j}>0,F${j}>=0,E${j}=Paths!B3,F${j}=Paths!B6,EXACT(G${j},"${key}-"&RIGHT(B${j},9))),"OK","Hold"),"Hold")`);
}
note(g,7,'For case C1-123456-01 use SQ-123456-01, ALT-123456-01 and INIT-123456-01. The signed record identifies each owner and event.');
val(g,'A8','Signed cash dates');input(g,'B8:G8');form(g,'B8:G8',day);val(g,'H8','Tail PV at t0');paint(g,'H8',teal,white,true);
const dates=[...'BCDEFG'].map((c,i)=>c+'8=DATE('+(i===0?'2026,12,19':(2026+i)+',12,31')+'),'+c+'8=Paths!'+c+'7').join(',');
for(let i=0;i<3;i++){
 const j=9+i*7,k=9+i*10;
 val(g,'A'+j,keys[i]+'   /   FCFF and costs');paint(g,'A'+j+':H'+j,teal,white,true);
 for(let h=1;h<=6;h++)val(g,'A'+(j+h),['Neither initiative','A only','B only','Both initiatives','Additional cash cost','Additional displaced FCFF'][h-1]);
 input(g,'B'+(j+1)+':H'+(j+6));form(g,'B'+(j+1)+':H'+(j+6),money);
 for(const c of cols){
  const checks=Array.from({length:6},(_,h)=>{
   let a=c+(j+h+1),b='Paths!'+c+(k+h+1);
   const paired=`AND(ISNUMBER(${a}),ISNUMBER(${b}),${a}=${b})`;
   return h>=1&&h<=3?`OR(${paired},AND(ISBLANK(${a}),ISBLANK(${b})))`:paired;
  });
  fm(g,c+j,`IFERROR(IF(AND(${checks.join(',')},ISNUMBER(Paths!${c}${k+8})),"OK","Hold"),"Hold")`);
 }
}
bar(g,30,'Payer evidence    /    Independent minima and approved limits in CNY m',dark);
head(g,31,['Signed funding ID','Entry + 13 wk','61 months','Remaining tail','Gross calls','Gross limit','Maximum loss','Loss limit']);
input(g,'A32:H32');form(g,'B32:H32',money);
note(g,33,'Use FIN-123456-01 for the example above. Enter verified post-floor minima including intraperiod lows. Zero at entry or week 1-13 fails.');
for(let [n,label,formula,comment] of [
[34,'Identity and floor','COUNTIF(H4:H6,"OK")=3','All three paths must match one event, revision, scenario, state, rate and floor.'],
[35,'Dates and discounting','AND(COUNT(B8:G8)=6,'+dates+',Paths!H8=1)','ACT/365 fixed. Any cash outside these dates requires separate reconciliation.'],
[36,'Signed values','AND(COUNTIF(B9:H9,"OK")=7,COUNTIF(B16:H16,"OK")=7,COUNTIF(B23:H23,"OK")=7)','Compare all three paths including costs and tail PV. Do not copy the modeled values here.'],
[37,'Payer and exposure','AND(EXACT(A32,"FIN-"&RIGHT(B4,9)),COUNT(B32:H32)=7,B32>0,MIN(C32:H32)>=0,E32<=F32,G32<=H32)','Verify each payer, currency and authority outside the workbook. Use the tightest supported limits.'],
[38,'Control status','COUNTIF(B34:B37,"OK")=4','A match only permits the Paths PV comparison. All operating and spending decisions remain withheld.']]){
 val(g,'A'+n,label);fm(g,'B'+n,'IFERROR(IF('+formula+',"'+(n===38?'Matched':'OK')+'","Hold"),"Hold")');
 merge(g,'C'+n+':H'+n,comment);
}
paint(g,'A38:H38',soft,dark,true);warn(g,'B34:B38','=B34="Hold"');
note(g,40,'C1-M01 v002   /   W9-02. Validate approvals and signed evidence externally. Workbook inputs cannot authenticate records.');
val(p,'A48','Signed record check');fm(p,'B48','Signed!B38');merge(p,'C48:H48','Review Signed rows 34-38. No authority to execute, assign staff or spend.');paint(p,'A48:H48',soft,dark,true);
for(const [sheet,end] of [[u,30],[p,48],[g,40]]){
 let group=rg(sheet,'A1:H'+end);group.format.wrapText=true;
 for(let row=1;row<=end;row++)rg(sheet,'A'+row+':H'+row).format.rowHeight=Math.max([13,38,31,3].includes(row)?35:26,26);
}
for (const sheet of [u,p])rg(sheet,'B1:H48').format.columnWidth=18;
const get=(s,a)=>rg(s,a).values[0][0];
const save=async name=>{await (await SpreadsheetFile.exportXlsx(wb)).save(out+'/'+name+'.xlsx')};
const verify=(ok,msg)=>{if(!ok)throw Error(msg)};
wb.recalculate();
verify(get(p,'H41')==='Hold'&&get(g,'B38')==='Hold','blank must hold');
await save('C1_Thresholds_v002');
for(let [sheetName,range] of [['Thresholds','A1:H30'],['Paths','A1:H48'],['Signed','A1:H40']]){
 const buf=await wb.render({sheetName,range,scale:.82,format:'png'});await fs.writeFile(out+'/'+sheetName+'.png',new Uint8Array(await buf.arrayBuffer()));
}
const set=(s,a,v)=>v===null?rg(s,a).clear({applyTo:'contents'}):val(s,a,v);
function setup(){
 for(let [a,v] of [['B4','REF'],['C4','C1-123456-01'],['B5','Both'],['B6',0]])val(p,a,v);
 val(u,'B8',0.10);
 for(let i=0;i<3;i++){
  rg(g,'B'+(4+i)+':G'+(4+i)).values=[['C1-123456-01','REF','Both',.1,0,keys[i]+'-123456-01']];
  for(let [sheet,j] of [[p,9+10*i],[g,9+7*i]]){
   rg(sheet,'B'+(j+1)+':H'+(j+6)).values=Array.from({length:6},()=>Array(7).fill(0));
   if(i===2){val(sheet,'C'+(j+4),2);val(sheet,'C'+(j+5),.5);}
  }
 }
 rg(g,'B8:G8').values=[[...Array.from({length:6},(_,j)=>new Date(Date.UTC(2026+j,11,j?31:19)))]];
 rg(g,'A32:H32').values=[['FIN-123456-01',1,0,0,2,2,1,1]];
}
const scenarios=[
 ['valid','PV only',[]],['placeholder','Hold',[[p,'C4','Unknown']]],['blankID','Hold',[[p,'C4',null]]],
 ['malformed','Hold',[[p,'C4','C1-000000-00'],...[4,5,6].map(j=>[g,'B'+j,'C1-000000-00'])]],
 ['version','Hold',[[p,'C4','C1-123456-02']]],['switch','Hold',[[p,'B4','UP']]],['state','Hold',[[p,'B5','A only']]],
 ['rate','Hold',[[u,'B8',.12]]],['floor','Hold',[[p,'B6',.01]]],['date','Hold',[[g,'B8',1]]],
 ['schedule','Hold',[[g,'G5','SQ-123456-01']]],['wrongOwner','Hold',[[g,'G6',null]]],['cash','Hold',[[p,'C33',3]]],
 ['inception','Hold',[[g,'B10',1]]],['missingZero','Hold',[[g,'B10',null]]],['missingJoint','Hold',[[p,'C31',null],[g,'C25',null]]],
 ['negativeCost','Hold',[[p,'C34',-1],[g,'C28',-1]]],['cost','Hold',[[g,'C28',1]]],['displacement','Hold',[[p,'C35',1]]],
 ['tail','Hold',[[g,'H27',1]]],['noFunding','Hold',[[g,'A32','Unknown']]],['weeklyZero','Hold',[[g,'B32',0]]],
 ['monthly','Hold',[[g,'C32',-1]]],['fundTail','Hold',[[g,'D32',-1]]],['gross','Hold',[[g,'E32',3]]],['loss','Hold',[[g,'G32',2]]],
 ['equal','No',[[p,'C33',.5],[g,'C27',.5]]],['bestALT','No',[[p,'C23',3],[g,'C20',3]]],
 ['highFloor','No',[[p,'B6',2],...[4,5,6].map(j=>[g,'F'+j,2])]],['lateLiability','No',[[p,'H33',-2],[g,'H27',-2]]],
 ['resetState','PV only',[[p,'B4','DN'],...[4,5,6].map(j=>[g,'C'+j,'DN'])]]
];
let results=['case,expected,actual,identity,dates,cash,funding,edge'];
for(let [name,expected,changes] of scenarios){
 setup();for(let [s,a,v] of changes)set(s,a,v);wb.recalculate();
 let x=get(p,'H41'),e=get(p,'G41');
 const res=[name,expected,x,...[34,35,36,37].map(n=>get(g,'B'+n)),e];console.log(res.join(','));
 verify(x===expected&&(x!=='Hold'||e==='Unknown'),res.join(',')+' '+JSON.stringify(rg(g,'H4:H6').values));
 if(name==='valid')verify(Math.abs(e-1.5/1.103452239846571)<1e-8,'PV mismatch');
 results.push(res.join(','));
 if(['valid','switch','weeklyZero','equal','placeholder','tail','lateLiability','missingZero'].includes(name))await save(name);
}
await fs.writeFile(out+'/C1_TESTS.csv',results.join('\n')+'\n');
