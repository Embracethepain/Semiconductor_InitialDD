import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2],book=Workbook.create(),sheets=['Decision','Recovery','Sensitivity','Pilot'].map(n=>book.worksheets.add(n)),[O,R,S,P]=sheets;
const col=i=>String.fromCharCode(i+65),rng=(s,a)=>s.getRange(a),v=(s,a,x)=>{rng(s,a).values=[[x]]},f=(s,a,x)=>{rng(s,a).formulas=[['='+x]]},rw=(s,n,x)=>{rng(s,'A'+n+':'+col(x.length-1)+n).values=[x]},fmt=(s,a,x)=>{rng(s,a).setNumberFormat(x)};
const navy='#162E45',teal='#00695F',ink='#21384B',white='#FFFFFF',light='#EFF5F7',pale='#E1F3EE',gold='#FFF2DB',red='#844422',num='#,##0;(#,##0);0',pct='0.00%;(0.00%);0.00%',dec='#,##0.00000;(#,##0.00000);0.00000';
function style(s,a,bg,fg=ink,b=false,sz=10){let g=rng(s,a);g.format.fill=bg;g.format.font={name:'Calibri',size:sz,color:fg,bold:b};g.format.verticalAlignment='center'}
function wide(s,a,x,bg=light,fg=ink,bol=false,sz=10){s.mergeCells(a);v(s,a.split(':')[0],x);style(s,a,bg,fg,bol,sz)}
function bar(s,i,x,z='H'){wide(s,'A'+i+':'+z+i,x,teal,white,true,11)}
function hd(s,i,x){rw(s,i,x);style(s,'A'+i+':'+col(x.length-1)+i,navy,white,true)}
function inp(s,a){style(s,a,'#EAF3FF','#154EAD',true)}
function pg(s,w,n,title,desc){s.showGridLines=false;let z=col(w.length-1),a='A1:'+z+n;style(s,a,white);rng(s,a).format.rowHeight=21;w.forEach((v,i)=>rng(s,col(i)+'1:'+col(i)+n).format.columnWidth=v);wide(s,'A1:'+z+'1',title,navy,white,true,16);rng(s,'A1').format.rowHeight=35;wide(s,'A2:'+z+'2',desc,gold,red,true);rng(s,'A2').format.rowHeight=26;s.freezePanes.freezeRows(3)}
pg(O,[14,29,18,14,15,16,16,23],24,'B7   /   Current channels remain the default','Provisional   •   19 Dec 2026 evidence cutoff   •   Only the internal review is proposed. All new spending and contact remain withheld.');
pg(R,[31,17,17,17,17,17,17,17],25,'01    Cash required to recover a one-time investment','Group CNY, nominal and unlevered. Blue cells are editable tests. No account data or price assumptions enter this sheet.');
pg(S,[33,17,17,17,17,17,17,17],31,'02    Repeat orders and support costs','Isolated sensitivity only. The buyer price comes from an undated example. It supplies no forecast or InnoLight margin.');
pg(P,[30,15,15,15,15,15,15,15,15],30,'03    How much could a trial justify?','Blue blanks are unknown. Supply complete, independently reviewed cash paths for one release and one case. No automatic approval.');
bar(O,4,'E12.1    Proposed limits by decision, subject to separate approvals');
hd(O,5,['Step','Decision','Window','Hours','Total hours','CNY cap','Total cap','Current request']);
let stages=[['S0','Internal review','5–10 workdays',24,0],['S1','Discovery','1–2 weeks',8,0],['S2','Buying conditions','1–3 weeks',16,0],['S3','Feasibility','2–4 weeks',16,0],['S4','Bench qualification','4–12 weeks',40,25000],['S5','Order decision','2–8 weeks',24,75000],['S6','Transfer review','4–8 weeks',16,0]];
for(let [i,[id,x,t,h,k]] of stages.entries()){let j=i+6;rw(O,j,[id,x,t,h,null,k,null,i?'Withheld':'Request only']);style(O,'A'+j+':H'+j,i?i%2?light:white:pale,ink,!i);f(O,'E'+j,'SUM(D$6:D'+j+')');f(O,'G'+j,'SUM(F$6:F'+j+')')}
fmt(O,'D6:G12',num);
wide(O,'A13:H13','Source   B7-ASM-003/004. Gross caps include commitments. S5 timing ends at the order decision. Collections follow contract terms.');
bar(O,15,'E12.3    Timing test from Recovery and live decision from Pilot');
for(let [i,lab,x,note] of [[16,'First year-end receipt','Recovery!B6','Conditional start. Replace the assumed timing with the actual acceptance and payment calendar.'],[17,'Annual parity, CNY','Recovery!B16','After all other outflows. A positive return requires more than parity against each comparator.'],[18,'Minimum pairs per year','Sensitivity!B21','Isolated vendor sensitivity. See net retention on Sensitivity. No assigned customer volume.'],[19,'Pre-fee headroom, CNY','Pilot!B18','Lower advantage over both paths. No authorized trial follows from this calculation.'],[20,'Pilot funding screen','Pilot!B25','Financial screen only. Review qualification, conflicts, risk and materiality independently.']]){wide(O,'A'+i+':B'+i,lab,light,ink,true);f(O,'C'+i,x);style(O,'C'+i,pale,teal,true);wide(O,'D'+i+':H'+i,note,white);rng(O,'D'+i+':H'+i).format.wrapText=true;rng(O,'A'+i).format.rowHeight=31}
fmt(O,'C17:C19',num);wide(O,'A22:H22','No released purchase. Reconcile one SURF record against past orders and the forward plan. Keep an unidentified buyer or part on hold.',gold,red,true);
wide(O,'A23:H23','Model B7-M01   /   Review E12.1_data.csv for owners and approval rights. Full definitions and exclusions are in MODELS/README.md.');
function ctl(s,i,l,x,desc,form=num){v(s,'A'+i,l);if(x!==null)v(s,'B'+i,x);inp(s,'B'+i);fmt(s,'B'+i,form);wide(s,'C'+i+':H'+i,desc,i%2?light:white)}
ctl(R,4,'Entry at 19 Dec 2026, CNY',1000000,'B7-ASM-008. One extra t0 payment per comparator. This is a unit normalization.');
ctl(R,5,'Nominal annual rate',.1,'B7-ASM-007. Use 8%, 10%, 12% or 15% for shared tests. No approved hurdle.',pct);
ctl(R,6,'First receipt year',2028,'B7-ASM-008. UP 2027, REF 2028, DN 2029. Stress 2030 or 2031. No terminal value.','0');
v(R,'A7','Input check');f(R,'B7','IF(AND(COUNT(B4:B6)=3,B4>0,B5>=0,B5<1,B6>=2027,B6<=2031,INT(B6)=B6),"Valid","Check")');wide(R,'C7:H7','MD01, MD14, MD15, MD18. ACT/365 fixed. Re-date actual flows and include any exit costs.',light);
hd(R,9,['Annual cash schedule','Entry','2027','2028','2029','2030','2031','Total']);
for(let [i,t] of [[10,'Date'],[11,'Actual days from entry'],[12,'PV factor'],[13,'Active factor'],[14,'Break-even net FCFF, CNY'],[15,'Discounted amount, CNY'],[16,'Annual parity, CNY']])v(R,'A'+i,t);
for(let i=1;i<=6;i++){let c=col(i);f(R,c+10,i===1?'DATE(2026,12,19)':'DATE('+String(2025+i)+',12,31)');f(R,c+11,c+'10-$B$10');f(R,c+12,'IF($B$7="Valid",1/(1+$B$5)^('+c+'11/365),"Check")');f(R,c+13,'IF($B$7="Valid",IF(YEAR('+c+'10)>=$B$6,'+c+'12,0),"Check")');f(R,c+14,'IF($B$7="Valid",'+(i===1?'-$B$4':'IF('+c+'13>0,$B$16,0)')+',"Check")');f(R,c+15,'IF($B$7="Valid",'+c+'12*'+c+'14,"Check")')}
f(R,'H13','IF(B7="Valid",SUM(C13:G13),"Check")');f(R,'H15','IF(B7="Valid",ROUND(SUM(B15:G15),5),"Check")');f(R,'B16','IF(B7="Valid",B4/H13,"Check")');
style(R,'A16:B16',pale,teal,true);fmt(R,'B10:G10','dd mmm yy');fmt(R,'B12:H13',dec);fmt(R,'B14:H16',num);
wide(R,'C16:H16','H15 should be zero at parity. The unrounded annual amount drives each cash flow.');
bar(R,18,'Annual net cash parity through 2031    /    CNY per year, fixed rate comparisons');
hd(R,19,['First cash year','Payments','8%','10%','12%','15%','Active rate','One receipt¹']);
for(let j=20;j<=24;j++){v(R,'A'+j,2007+j);f(R,'B'+j,'2032-A'+j);for(let i=2;i<=5;i++){let term=Array.from({length:25-j},(_,k)=>'1/(1+'+[.08,.1,.12,.15][i-2]+')^('+col(j-18+k)+'11/365)').join('+');f(R,col(i)+j,'IF(B7="Valid",$B$4/('+term+'),"Check")')}f(R,'G'+j,'IF(B7="Valid",B4/SUM('+col(j-18)+'12:G12),"Check")');f(R,'H'+j,'IF(B7="Valid",B4/'+col(j-18)+'12,"Check")');if(j%2===0)style(R,'A'+j+':H'+j,light)}
fmt(R,'C20:H24',num);wide(R,'A25:H25','¹ One receipt recovers entry in the indicated year alone. Other columns assume level annual receipts from that year through 2031.');
ctl(S,4,'USD buyer spend per pair',1000,'B7-ASM-009. Salumanus hardware example B6-SRC-002. Article date unknown. Excluded from the base.');
ctl(S,5,'CNY per USD',6.70269,'B7-ASM-009. RTHK B6-SRC-003, 18 Dec 2026 onshore close. Actual treasury rates unknown.',dec);
ctl(S,6,'Net cash retained after all costs',.5,'B7-ASM-010. Net of everything except entry. Includes service. This is not a product gross margin.',pct);
ctl(S,7,'Fresh pairs per active year',104,'B7-ASM-010. Whole annual awards outside M0. A two-end pair is two pluggable modules.');
ctl(S,8,'Separate eligible pool per year',100,'B7-ASM-013. Separate penetration test. The annual schedule above is independent of this pool.');
ctl(S,9,'Pre-support retained fraction',.75,'B7-ASM-010. Separate service test at full pool capture. Deduct fixed support once, starting in 2027.',pct);
v(S,'A10','Input check');f(S,'B10','IF(AND(Recovery!B7="Valid",COUNT(B4:B9)=6,B4>0,B5>0,B6>0,B6<=1,B7>=0,INT(B7)=B7,B8>0,INT(B8)=B8,B9>=0,B9<=1),"Valid","Check")');
hd(S,12,['Test, nominal CNY','Entry','2027','2028','2029','2030','2031','Total']);
for(let [j,t] of [[13,'New pairs'],[14,'Net cash after entry'],[15,'Present value'],[16,'Cumulative cash'],[17,'Failure, zero recovery']])v(S,'A'+j,t);
const sf=(a,x)=>f(S,a,'IF($B$10="Valid",'+x+',"Check")');
for(let i=1;i<=6;i++){let c=col(i);sf(c+13,'IF(Recovery!'+c+'13>0,$B$7,0)');sf(c+14,i==1?'-Recovery!B4':c+'13*$B$4*$B$5*$B$6');sf(c+15,c+'14*Recovery!'+c+'12');sf(c+16,'SUM($B14:'+c+'14)');sf(c+17,i==1?'-Recovery!B4':'0')}
for(let j of [13,14,15,17])sf('H'+j,'SUM(B'+j+':G'+j+')');style(S,'A15:H15',pale,teal,true);fmt(S,'B13:H17',num);
bar(S,19,'Boundary conditions    /    Full precision drives strict tests');
for(let [j,t,x,b,m] of [[20,'Net cash per pair, CNY','B4*B5*B6','Selected all-in net cash per pair after channel, tax, capital and service.',num],[21,'Minimum annual pairs','INT(Recovery!B16/B20)+1','Strictly positive PV needs one more whole pair than the integer part of parity.',num],[22,'Minimum annual modules','2*B21','Only for this simple two-plug design.',num],[23,'Share of pool at parity','Recovery!B16/(B8*B20)','Over 100% is infeasible. A ratio of exactly 100% only reaches parity.',pct],[24,'Net retention at full pool parity','Recovery!B16/(B8*B4*B5)','Requires every distinct pair in the separate eligible pool.',pct],[25,'Annual support parity, CNY','(B8*B4*B5*B9*Recovery!H13-Recovery!B4)/SUM(Recovery!C12:G12)','Separate pre-support case. A negative amount fails before fixed service costs.',num]]){v(S,'A'+j,t);sf('B'+j,x);fmt(S,'B'+j,m);wide(S,'C'+j+':H'+j,b,j%2?light:white)}
hd(S,27,['FX stress only','−10%','Flat','+10%']);v(S,'A28','PV after entry, CNY');for(let i=1;i<4;i++)sf(col(i)+28,'$B$7*$B$20*'+[0,.9,1,1.1][i]+'*Recovery!H13-Recovery!B4');fmt(S,'B28:D28',num);
wide(S,'A30:H30','One comparator at a time. A delayed repeat schedule can make a marginally positive result uneconomic. Never use as an order estimate.',gold,red,true);

hd(P,4,['Matched group cash, CNY','Entry','2027','2028','2029','2030','2031','2032','2033']);
for(let [n,t] of [[5,'Date'],[6,'Factor at Recovery rate'],[7,'SQ   Forward plan'],[8,'ALT   Best feasible other'],[9,'INIT   Before trial cost'],[10,'Extra trial cash (+ out)'],[11,'INIT   After trial cost'],[12,'Increment vs SQ'],[13,'Increment vs ALT'],[14,'PV of trial cash']])v(P,'A'+n,t);
inp(P,'B7:I10');fmt(P,'B5:I5','dd mmm yy');fmt(P,'B6:I6',dec);fmt(P,'B7:I14',num);
for(let i=1;i<=8;i++){let c=col(i);f(P,c+5,i<=6?'Recovery!'+c+'10':'DATE('+(2025+i)+',12,31)');f(P,c+6,'IF(Recovery!B7="Valid",1/(1+Recovery!B5)^(('+c+'5-$B$5)/365),"Check")');
 for(let [n,calc] of [[11,c+'9-'+c+'10'],[12,c+'11-'+c+'7'],[13,c+'11-'+c+'8'],[14,c+'10*'+c+'6']])f(P,c+n,'IF(AND(Recovery!B7="Valid",COUNT('+c+'7:'+c+'10)=4,'+c+'10>=0),'+calc+',"Unknown")')}
bar(P,16,'Whole-path tests    /    Enter documented zeros for inactive years, including tails','I');
const pf=(a,calc)=>f(P,a,'IF(AND(COUNT(B7:I10)=32,MIN(B10:I10)>=0,Recovery!B7="Valid"),'+calc+',"Unknown")');
for(let [i,l,expr,h] of [[17,'Trial cash PV','SUM(B14:I14)','Incremental pilot payment only. Include failure and exit costs once in the appropriate path.'],[18,'Lower pre-fee PV advantage','MIN(B19,B20)+B17','Maximum economic payment PV at parity. Spend strictly less. Negative values fail.'],[19,'Net PV vs SQ','SUMPRODUCT(B12:I12,B6:I6)','Lower of rows 19 and 20 must be strictly positive after the incremental trial cash.'],[20,'Net PV vs best other','SUMPRODUCT(B13:I13,B6:I6)','Use one coherent, separately verified feasible alternative across all dates.'],[21,'Gross nominal trial calls','SUM(B10:I10)','Use gross committed cash once, before any recovery. See proposed outer cap on Decision.']]){v(P,'A'+i,l);pf('B'+i,expr);wide(P,'C'+i+':I'+i,h,i%2?light:white)}
fmt(P,'B17:B24',num);inp(P,'B22:B24');
for(let [i,l,t] of [[22,'Approved loss limit','Approved maximum unrecoverable exposure in CNY.'],[23,'No-recovery loss','Include cancellation, remediation and exit. Unknown liability blocks the test.'],[24,'Available gross funding','Approved available liquidity for this commitment after downside cash floors.']]){v(P,'A'+i,l);wide(P,'C'+i+':I'+i,t,light)}
v(P,'A25','Financial screen');f(P,'B25','IF(AND(COUNT(B17:B24)=8,MIN(B22:B24)>=0),IF(AND(B19>0,B20>0,B21<=Decision!F10,B21<=B24,B23<=B22,B23>=B21),"Review","Stop"),"Unknown")');style(P,'A25:B25',pale,teal,true);wide(P,'C25:I25','Review is not authorization. A failed trial must withstand full gross calls in this conservative test.',gold,red,true);
wide(P,'A27:I27','B7-ASM-006/012/014. One matched case per copy. Use signed, after-tax group FCFF including all other costs, with no perpetual value.');
wide(P,'A28:I28','Use the approved cash schedule if available. Re-date any material in-year flows and extend obligations beyond 2033 separately before reliance.');
wide(P,'A29:I29','No separate benefit for saved costs already embedded. Verify legal access, entity transfers, delivery by freeze and repeat economics outside this screen.');
const cell=(s,a)=>rng(s,a).values[0][0],check=(name,x,y)=>{if(typeof y==='number'?typeof x!=='number'||Math.abs(x-y)>.01:x!==y)throw Error(name+' '+JSON.stringify([x,y]));console.log(name,x)};
if(process.argv[3]==='test'){
 book.recalculate();check('start',cell(R,'B16'),348197.87583);check('thin',cell(S,'H15'),982.2121);check('missing',cell(P,'B25'),'Unknown');
 v(R,'B6',2029);book.recalculate();check('delay',cell(S,'H15'),-286091.12);check('pairs',cell(S,'B21'),146);
 v(S,'B7',103.5);book.recalculate();check('fractional',cell(S,'B21'),'Check');
 v(S,'B7',0);book.recalculate();check('no sales',cell(S,'H15'),-1000000);
 for(let i=7;i<=10;i++)rng(P,'B'+i+':I'+i).values=[Array(8).fill(0)];v(P,'B9',30000);v(P,'B10',25000);v(P,'B22',25000);v(P,'B23',25000);v(P,'B24',25000);book.recalculate();check('complete',cell(P,'B25'),'Review');v(P,'B8',5000);book.recalculate();check('parity',cell(P,'B25'),'Stop');v(P,'B8',0);v(P,'I9',-20000);book.recalculate();check('tail reversal',cell(P,'B25'),'Stop');process.exit(0)}
book.recalculate();
for(let [sh,a] of [[R,'B16'],[S,'B21'],[S,'B25'],[P,'B25'],[O,'C19']])console.log(sh.name,a,cell(sh,a));
console.log((await book.inspect({kind:'table',range:'Decision!A16:C20',include:'values,formulas',tableMaxRows:6,tableMaxCols:3})).ndjson);
console.log((await book.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10}})).ndjson);
for(let [sh,area] of [['Decision','A1:H23'],['Recovery','A1:H25'],['Sensitivity','A1:H30'],['Pilot','A1:I29']]){const pic=await book.render({sheetName:sh,range:area,scale:1,format:'png'});await fs.writeFile(sh+'.png',new Uint8Array(await pic.arrayBuffer()))}
const out=await SpreadsheetFile.exportXlsx(book);await out.save(root+'/MODELS/B7_decision.xlsx');

