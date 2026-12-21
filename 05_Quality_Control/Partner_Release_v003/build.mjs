import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import assert from 'node:assert/strict';
const root=process.env.REPO, out=process.env.OUTPUT;
const sources={B6:'B6/v002/MODELS/B6_underwriting_v002', B7:'B7/v001/MODELS/B7_decision',B2:'B2/v001/MODELS/B2_buyer_tests',B4b:'B4b/v001/EXHIBITS/B4b_review',A7:'A7/v001/A7_Gates',B1:'B1/v001/repository/B1_Baseline_v2'};
const load=async path=>SpreadsheetFile.importXlsx(await FileBlob.load(path+'.xlsx'));
const original=k=>load(root+'/02_Research/'+sources[k]);
const sh=(w,n)=>w.worksheets.getItem(n), r=(s,c)=>s.getRange(c), f=(s,c,v)=>r(s,c).formulas=[['='+v]], val=(s,c,v)=>r(s,c).values=[[v]], get=(s,c)=>r(s,c).values[0][0], form=(s,c)=>r(s,c).formulas[0][0].replace(/^=/,'');
async function render(w,s,c,n){let b=await w.render({sheetName:s,range:c,scale:0.87,format:'png'});await fs.writeFile(n+'.png',new Uint8Array(await b.arrayBuffer()))}

// Recreate the B7 v001 layout, keeping the B6 Decision tab separate.
function addB7(book){
const [O,R,S,P]=['B7 decision','Recovery','Sensitivity','Pilot'].map(n=>book.worksheets.add(n));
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
v(P,'A25','Financial screen');style(P,'A25:B25',pale,teal,true);wide(P,'C25:I25','Review is not authorization. A failed trial must withstand full gross calls in this conservative test.',gold,red,true);
wide(P,'A27:I27','B7-ASM-006/012/014. One matched case per copy. Use signed, after-tax group FCFF including all other costs, with no perpetual value.');
wide(P,'A28:I28','Use the approved cash schedule if available. Re-date any material in-year flows and extend obligations beyond 2033 separately before reliance.');
wide(P,'A29:I29','No separate benefit for saved costs already embedded. Verify legal access, entity transfers, delivery by freeze and repeat economics outside this screen.');

v(O,'A2','B7 v002   •   19 Dec 2026   •   GB3 retains M0. No work, external contact or payment authorized.');
v(O,'A23','B7-M01   /   Start on Mandate. Transfer converts B6 cash to CNY. Use the reviewed schedule only.');
v(R,'C5','Linked to Controls B6. One nominal group discount rate across both models.');
f(R,'B5','IF(ISNUMBER(Controls!B6),Controls!B6,"Check")');style(R,'B5',pale,teal,true);
v(S,'A30','104 pairs exceed 100 in the supplied test. These are separate illustrations. Never use as an order estimate.');
v(S,'A31','Annual pool test');sf('B31','IF(MAX(B7,B21)>B8,"Exceeds pool","Within pool")');
style(S,'A31:B31',gold,red,true);
v(P,'A2','Linked CNY cash   •   Complete Mandate and Transfer. Only B22–24 are manual entries on this sheet.');
v(P,'A28','Use a separate signed model for in-year timing or later obligations. A missing date or liability blocks use.');
style(P,'B7:I10',light,ink);rng(P,'B5:I25').format.columnWidth=16;
const M=book.worksheets.add('Mandate'),T=book.worksheets.add('Transfer');
pg(M,[28,20,19,21,21,20,18],34,'B6   /   Match each route to one approved purchase','Research screen only   •   Blue inputs need signed records. Enter one revision, case and buyer per copy.');
const txt=x=>'AND(ISTEXT('+x+'),LEN(TRIM('+x+'))>0,EXACT(TRIM('+x+'),'+x+'),'+['UNKNOWN','N/A','TBD','-','NONE','0','HOLD','NA','PENDING'].map(a=>x+'<>"'+a+'"').join(',')+')';
const safe=(s,cell,query,fail='"Unknown"')=>f(s,cell,'IFERROR('+query+','+fail+')');
bar(M,4,'01    Approved scope and evidence references','G');
for(const [i,l,h] of [
[5,'Purchase scope ID','Buyer, service, endpoints, lot, revision, window and currency.'],
[6,'Reference product ID','M0 must match this exact ID. Case and spaces matter.'],
[7,'Controller sign-off','Signed schedule with scope, case, all routes and product crosswalk.'],
[8,'Signed case number','1–4. Must match Controls and each route stamp on Cash.'],
[9,'Candidate number','1, 2 or 3 for M1, M2 or M3. M0 is the forward plan.'],
[10,'G09 release ID','Separate signed purchase admission. None in this release.'],
[11,'Funding decision ID','Written payer, transfer rights, gross cap and loss authority.'],
[12,'Final liability record','All obligations extinguished by 2033 and no omitted interim flows.'],
[13,'Trial allocation record','Signed trial and other pre-sales split by date. No duplicated costs.'],
[14,'Signed CNY rate','Must match Controls B6. Actual days divided by 365.']]){
v(M,'A'+i,l);inp(M,'B'+i);wide(M,'C'+i+':G'+i,h,i%2?light:white)}
fmt(M,'B14',pct);
bar(M,16,'02    Match all four slots. For exclusions enter the signed reason reference in F.','G');
hd(M,17,['Route','Feasible','Cash product','Signed product','Signed scope','Exception ref','Status']);
const a=sh(book,'Cash'), c=sh(book,'Comparison'), bases=[7,66,125,184], cols=[...'BCDEFGHI'];
v(sh(book,'Decision'),'A2','B6 v003   /   19 Dec 2026. Start on Mandate for B6 and B7. No G09 admission. Live economics withheld.');
v(a,'A2','B6 v003   /   Enter route flags, case and exact product IDs. Complete Mandate before using Comparison.');
for(const [i,b] of bases.entries()){
const j=18+i;
v(M,'A'+j,['M0   Forward plan','M1   Direct','M2   Partner','M3   Integrated service'][i]);
inp(M,'D'+j+':F'+j);
safe(M,'B'+j,'IF(ISNUMBER(Cash!B'+b+'),Cash!B'+b+',"Unknown")');
safe(M,'C'+j,'IF(ISTEXT(Cash!D'+b+'),Cash!D'+b+',"Unknown")');
const approved='AND(B'+j+'=1,'+txt('D'+j)+',EXACT(C'+j+',D'+j+'),OR(EXACT(D'+j+',$B$6),'+(i?txt('F'+j):'FALSE()')+'))';
const excluded=i?'AND(B'+j+'=0,'+txt('F'+j)+')':'FALSE()';
safe(M,'G'+j,'IF(AND(ISNUMBER(Cash!C'+b+'),Cash!C'+b+'=$B$8,EXACT(E'+j+',$B$5),OR('+approved+','+excluded+')),"OK","Hold")','"Hold"');
safe(c,'B'+(6+i),'IF(Mandate!$B$23="Matched",Cash!B'+b+',"Unknown")');
const factors=r(a,'C'+(b+44)+':I'+(b+44)),fx=factors.formulas;
factors.format.numberFormat='0.000000000000';factors.formulas=fx;
for(const x of cols){
 const cell=x+(b+55);
 safe(a,cell,form(a,cell).replace('IF(AND(ISNUMBER(','IF(AND(Mandate!$B$23="Matched",ISNUMBER('));
}
}
wide(M,'A22:G22','Different product? D must match Cash, E must match B5 and F must identify signed equivalence to B6.',gold,red,true);
function result(i,label,expr,note){
v(M,'A'+i,label);safe(M,'B'+i,expr,'"Hold"');style(M,'A'+i+':B'+i,pale,teal,true);wide(M,'C'+i+':G'+i,note,light)}
result(23,'B6 identity','IF(AND('+[5,6,7].map(i=>txt('B'+i)).join(',')+',COUNTIF(G18:G21,"OK")=4,ISNUMBER(B8),B8=Controls!B5,Controls!B16<>"Check",ISNUMBER(B14),B14>0,B14=Controls!B6,Controls!B17=DATE(2026,12,19),Cash!B5="19 Dec 26",'+cols.slice(1).map((x,i)=>'Cash!'+x+'5='+(2027+i)).join(',')+'),"Matched","Hold")','All slots require signed scope and case. M0 must be feasible.');
result(24,'Best other route','IF(AND(B23="Matched",ISNUMBER(B9),OR(B9=1,B9=2,B9=3)),CHOOSE(B9,Comparison!B28,Comparison!B29,Comparison!B30),"Hold")','One whole path, including exit costs. Never optimize by year.');
result(25,'Other route index','IF(B24="M0",0,IF(B24="M1",1,IF(B24="M2",2,IF(B24="M3",3,"Hold"))))','0 = M0. A missing route blocks the transfer.');
result(26,'B7 evidence','IF(AND(B23="Matched",ISNUMBER(B25),B9<>B25,'+[10,11,12,13].map(i=>txt('B'+i)).join(',')+',Recovery!B5=B14,Recovery!B7="Valid",COUNTIF(Checks!E20:E23,"Pass")=SUM(B18:B21)),"Ready","Hold")','Requires four records above and reconciled feasible routes.');
bar(M,28,'03    Payer downside after reserves and prior claims   /   CNY','G');
for(const [i,l,h] of [[29,'Lowest opening / 13 weeks','Strictly positive through week 13, including inception.'],[30,'Lowest of 61 months','Nonnegative after obligations. Use a dated treasury schedule.'],[31,'Lowest through final tail','All remaining liabilities. Document zero if none remain.'],[32,'Gross committed cash','All absolute calls including costs on failure, before recoveries.'],[33,'Signed gross ceiling','Separate from loss authority. The outer S4 ceiling still applies.']]){
v(M,'A'+i,l);inp(M,'B'+i);fmt(M,'B'+i,num);wide(M,'C'+i+':G'+i,h,light)}
wide(M,'A34:G34','These fields record signed evidence. Verify the documents separately before relying on any result.',gold,red,true);
pg(T,[32,15,15,15,15,15,15,15,15],24,'Cash transfer   /   One path for all eight dates','From B6 in CNY millions to B7 in CNY. Only rows 7 and 8 are inputs. Enter documented zeros explicitly.');
hd(T,4,['Matched date','Entry','2027','2028','2029','2030','2031','2032','2033']);
for(const [i,l] of [[5,'B6 payment date'],[6,'Combined expense, CNY m'],[7,'Signed trial only, CNY m'],[8,'Other pre-sales, CNY m'],[9,'Allocation check'],[11,'M0 net, CNY'],[12,'Best other net, CNY'],[13,'Candidate net, CNY'],[14,'Trial once, CNY'],[15,'Before trial, CNY'],[17,'Pilot date, rate and amounts'],[18,'Pilot net after trial'],[20,'All dates'],[21,'PV check vs M0, CNY'],[22,'PV check vs other, CNY'],[23,'Integrity']])v(T,'A'+i,l);
inp(T,'B7:I8');fmt(T,'B5:I5','dd mmm yy');fmt(T,'B6:I8','0.000000');fmt(T,'B11:I15',num);
bar(T,10,'01    Signed group cash   /   nominal CNY','I');bar(T,16,'02    Each date must reconcile to B6 before B7 can report a result','I');
const lock='Mandate!$B$26="Ready"';
for(const [k,x] of cols.entries()){
const pick=(index,offset,start)=>'CHOOSE('+index+','+bases.slice(start).map(b=>'Cash!'+x+(b+offset)).join(',')+')';
safe(P,x+6,'IF(Recovery!B7="Valid",1/(1+Recovery!B5)^(('+x+'5-$B$5)/365),"Check")','"Check"');
const test=(cell,cond,expr)=>safe(T,x+cell,'IF('+cond+','+expr+',"Unknown")');
f(T,x+5,k?'DATE(Cash!'+x+'5,12,31)':'Controls!B17');
test(6,lock,pick('Mandate!$B$9',25,1));
test(9,'AND('+lock+',COUNT('+x+'6:'+x+'8)=3,MIN('+x+'7:'+x+'8)>=0,ROUND('+x+'6-SUM('+x+'7:'+x+'8),11)=0)','"OK"');
for(const [i,expr] of [[11,'Cash!'+x+'50'],[12,pick('Mandate!$B$25+1',43,0)],[13,pick('Mandate!$B$9',43,1)],[14,x+7]]){
test(i,x+'9="OK"','('+expr+')*1000000')}
test(15,x+'9="OK"',x+'13+'+x+'14');
for(const [i,j] of [[7,11],[8,12],[9,15],[10,14]])safe(P,x+i,'Transfer!'+x+j);
test(17,'AND('+x+'9="OK",Pilot!'+x+'5='+x+'5,ISNUMBER(Pilot!'+x+'6),ABS(Pilot!'+x+'6-Cash!'+x+'51)<0.00000001,COUNT(Pilot!'+x+'7:'+x+'10)=4,'+[11,12,15,14].map((j,i)=>'Pilot!'+x+(7+i)+'='+x+j).join(',')+')','"OK"');
for(const [i,expr] of [[11,x+'9-'+x+'10'],[12,x+'11-'+x+'7'],[13,x+'11-'+x+'8'],[14,x+'10*'+x+'6']])safe(P,x+i,'IF(Transfer!'+x+'17="OK",'+expr+',"Unknown")');
test(18,'AND('+x+'17="OK",ABS(Pilot!'+x+'11-'+x+'13)<0.000001)','"OK"');
}
safe(T,'B20','IF(AND('+lock+',COUNTIF(B18:I18,"OK")=8),"OK","Hold")','"Hold"');
for(let i=17;i<=21;i++)safe(P,'B'+i,form(P,'B'+i).replace('AND(COUNT','AND(Transfer!B20="OK",COUNT'));
for(const [i,x] of [[21,'F'],[22,'G']]){
safe(T,'B'+i,'IF(B20="OK",Pilot!B'+(i-2)+'-1000000*CHOOSE(Mandate!B9,Comparison!'+x+'7,Comparison!'+x+'8,Comparison!'+x+'9),"Unknown")');
wide(T,'C'+i+':I'+i,'Residual must be less than half a cent in absolute value.',light)}
fmt(T,'B21:B22','0.000000');style(T,'A23:B23',pale,teal,true);
safe(T,'B23','IF(AND(B20="OK",COUNT(B21:B22)=2,ABS(B21)<0.005,ABS(B22)<0.005),"Tied","Hold")','"Hold"');
wide(T,'C23:I23','A tie here means the transfer reconciles. Economic parity still fails Pilot.',gold,red,true);
safe(P,'B25',`IF(AND(Transfer!B23="Tied",COUNT(B17:B24)=8,COUNT(Mandate!B29:B33)=5,ISNUMBER('B7 decision'!F10)),IF(AND(MIN(B22:B24)>=0,B19>0,B20>0,Mandate!B29>0,MIN(Mandate!B30:B33)>=0,B21<=Mandate!B32,Mandate!B32<=MIN(B24,Mandate!B33,'B7 decision'!F10,25000),B23<=B22,B23>=B21),"Review","Stop"),"Unknown")`);
v(P,'C25','Review requires independent sign-off. Check Mandate 29–33 and Transfer 23. No authority to spend.');
}

const save=async(w,n)=>{
 w.recalculate();
 console.log((await w.inspect({kind:"match",searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10},maxChars:500})).ndjson);
 await (await SpreadsheetFile.exportXlsx(w)).save(out+'/'+n+'.xlsx');
};
const main='B6_v003_B7_v002';
async function build(){
 const w=await original('B6');addB7(w);
 await save(w,main);
 console.log((await w.inspect({kind:'table',range:'Pilot!A18:C25',include:'values,formulas',tableMaxRows:9,tableMaxCols:3,maxChars:750})).ndjson);
 for(const [s,c] of Object.entries({Mandate:'A1:G34',Transfer:'A1:I23',Pilot:'A1:I29',Decision:'A1:H7','B7 decision':'A1:H23',Cash:'A1:I7',Recovery:'A1:H10',Sensitivity:'A19:H31',Comparison:'A1:H11'}))await render(w,s,c,s+'new');
}
if(process.argv.includes('build'))await build();
const testdir='cases3';await fs.mkdir(testdir,{recursive:true});
const exportTest=async(w,n)=>{await(await SpreadsheetFile.exportXlsx(w)).save(testdir+'/'+n+'.xlsx')};
function trial(w){
 const a=sh(w,'Cash'),m=sh(w,'Mandate'),p=sh(w,'Pilot'),t=sh(w,'Transfer');
 for (let [i,b] of [7,66,125,184].entries()){
 r(a,'B'+b+':D'+b).values=[[1,2,"X"]];
 r(m,'D'+(18+i)+':E'+(18+i)).values=[["X","LOT-TEST"]];
 for(let d of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])
 r(a,'B'+(b+d)+':I'+(b+d)).values=[Array(8).fill(0)];
 val(a,'B'+(b+37),0);
 for(let d of [1,2,3,8])val(a,'D'+(b+d),100);
 if(i){val(a,'D'+(b+6),1);val(a,'D'+(b+10),100);val(a,'D'+(b+11),[0,200,160,0][i]);val(a,'B'+(b+25),.01)}
 }
 val(a,"D196",.014);
 r(m,'B5:B14').values=['LOT-TEST','X','CTRL-TEST',2,1,'G09-TEST','CASH-TEST','TAIL-TEST','SPLIT-TEST',.10].map(v=>[v]);
 r(m,'B29:B33').values=[[1],[0],[0],[10000],[25000]];
 r(t,'B7:I8').values=[[.01,0,0,0,0,0,0,0],Array(8).fill(0)];
 r(p,'B22:B24').values=[[50000],[50000],[50000]];
}
async function replay(){
 const w=await load(out+'/'+main);
 // Reapply exact formula precision on artifact-tool import (loaded date styles can round a fraction to milliseconds).
 for(const j of [51,110,169,228]){
 const rg=r(sh(w,'Cash'),'C'+j+':I'+j),fx=rg.formulas;
 rg.format.numberFormat='0.000000000000';rg.formulas=fx;
 }
 trial(w);
 let results=[];
 async function run(name,edits,save=false){
 let undo=[];
 for(let [tab,k,x] of edits){
 const s=sh(w,tab),v=get(s,k),expr=form(s,k);
 undo.push(()=>expr?f(s,k,expr):val(s,k,v));val(s,k,x);
 }
 w.recalculate();
 const rows=(s,range)=>r(sh(w,s),range).values.flat();
 const line=[name,...rows('Mandate','B23:B26'),...rows('Checks','E20:E23'),...rows('Transfer','B20:B23'),...rows('Pilot','B19:B21'),...rows('Pilot','B25')];
 console.log(line.join('|'));results.push(line);
 if(save)await exportTest(w,name);
 for(let fn of undo.reverse())fn();
 }
 await run('valid',[],true);if(process.argv.includes('quick'))return;
 console.log('DF',r(sh(w,'Cash'),'B51:I51').values,'inputs',r(sh(w,'Transfer'),'B9:I15').values);
 const ca='Cash',ma='Mandate',pi='Pilot',tr='Transfer',co='Controls';
 for(const [name,tab,k,x,more=[],save=false] of [
 ['mismatch',ca,'D66','Y',[],true],['wrongCase',ca,'D66','x'],['blank',ca,'D66',null],['alteredMaster',ma,'B6','Y'],
 ['unapprovedMap',ca,'D66','Y',[[ma,'D19','Y']]],['approvedMap',ca,'D66','Y',[[ma,'D19','Y'],[ma,'F19','XW-TEST']],true],
 ['changedLot',ma,'E20','LOT-2'],['excludeWithoutReason',ca,'B125',0],['excludeM2',ca,'B125',0,[[ma,'F20','EX-TEST']],true],
 ['wrongScenario',co,'B5',4],['staleRate',co,'B6',.08],['noG09',ma,'B10',null],['noTail',ma,'B12',null],['missingFee',tr,'I7',null],['missingExpense',ca,'I91',null],
 ['negativeCost',ca,'D91',-1],['excess',ca,'D76',101],['lateLoss',ca,'I106',.015,[],true],
 ['badSplit',tr,'B7',.009],['split',tr,'B7',.006,[[tr,'B8',.004]],true],
 ['manualALT',pi,'D8',0,[],true],['doubleFee',pi,'B9',-10000,[],true],['wrongUnits',pi,'B10',.01],['badDate',pi,'I5',49000],['wrongFactor',pi,'C6',1],
 ['lossCap',pi,'B22',49999],['grossCap',ma,'B33',9999],['unfunded',pi,'B24',9999],['S4',ma,'B32',25001,[[ma,'B33',30000]]],
 ['weekZero',ma,'B29',0,[],true],['monthNegative',ma,'B30',-1],['tailNegative',ma,'B31',-1],['missingGross',ma,'B32',null],
 ['parity',ca,'D77',160,[],true],['switchM2',ma,'B9',2],['switchM3',ma,'B9',3],['bestM0',ca,'D136',0,[[ca,'D196',0]],true],
 ['capacity29',ca,'D72',.29,[[ca,'D76',29]]],['below29',ca,'D72',.289999999,[[ca,'D76',29]]]
 ])await run(name,[[tab,k,x],...more],save);
 await fs.writeFile('bridge.csv','case,identity,alt,index,release,M0,M1,M2,M3,transfer,residualM0,residualAlt,PVtie,netM0,netAlt,grossTrial,screen\n'+results.map(x=>x.join(',')).join('\n')+'\n');
}
if(process.argv.includes('replay'))await replay();
async function upstream(){
 const b1=await original('B1'),os=sh(b1,'E8.1 OSNR');
 assert.equal(get(os,'D9'),24.3);
 val(os,'D9',24);
 val(os,'A2','B1-S23 Table 1   •   GR06 T07 corrects Rx E / Tx C to 24.0 dB. Anonymous test data only.');
 await save(b1,'B1_OSNR_v002');await render(b1,'E8.1 OSNR','A1:I14','osnr');
 const w=await original('B2'),b=sh(w,'Buyer cost'),c=sh(w,'Campus cost'),l=sh(w,'Link cases');
 const guard=(sheet,k,cond)=>f(sheet,k,'IFERROR(IF('+cond+','+form(sheet,k)+',"Unknown"),"Unknown")');
 const codes=['USD','CNY','EUR','GBP','HKD','JPY','SGD','AUD','CAD','CHF','INR','KRW','TWD','SEK','NOK','DKK','PLN','BRL','AED','SAR'];
 const currency=k=>'OR('+codes.map(x=>'EXACT('+k+',"'+x+'")').join(',')+')';
 function band(s,n,str){
 s.mergeCells('A'+n+':G'+n);
 val(s,'A'+n,str);let g=r(s,'A'+n+':G'+n);g.format.fill='#16445B';g.format.font={name:'Calibri',size:10,color:'#FFFFFF',bold:true};g.format.rowHeight=22;
 }
 function marker(s,k,title){
 val(s,'A'+k,title);const typed=r(s,'C'+k);typed.format.fill='#EAF3FF';typed.format.font={name:'Calibri',size:10,bold:true,color:'#154EAD'};r(s,'A'+k+':G'+k).format.rowHeight=20
 }
 const ref=x=>'AND(ISTEXT('+x+'),LEN(TRIM('+x+'))>=3,'+['UNKNOWN','TBD','N/A','NONE','PENDING'].map(a=>x+'<>"'+a+'"').join(',')+')';
 for(let i=6;i<=17;i++){
 let rate=get(l,'E'+i),paths=get(l,'G'+i);
 guard(l,'F'+i,'AND($B$20=800,$D$20=2,E'+i+'='+rate+',G'+i+'='+paths+',H'+i+'=2)');
 guard(l,'I'+i,'ISNUMBER(F'+i+')');guard(l,'K'+i,'AND(ISNUMBER(I'+i+'),ISNUMBER(J'+i+'),J'+i+'>0)');
 }
 val(b,'A3','B2 v002   /   100 km, 2 × 400GE. Complete quote controls in rows 44–46. Blank means unknown.');
 band(b,43,'Quote control   /   Confirm installed equipment, support, power and other costs for all equipped paths.');
 marker(b,44,'Paths priced in full (1 or 2)');marker(b,45,'Five-year quote record ID');
 val(b,'A46','Buyer comparison');band(b,47,codes.join('   '));
 f(b,'C46','IFERROR(IF(AND(EXACT(C8,"YES"),'+currency('E8')+',OR(G8=1,G8=2),G8=C44,'+ref('C45')+',B11=4*G8,B12=2*G8,ISNUMBER(C11),C11>0,OR(ISBLANK(C12),AND(ISNUMBER(C12),C12>0)),COUNT(D11:E12)=4,MIN(D11:E12)>=0,COUNT(C23:G23,C31:G31)=10,MIN(C20:G21,C28:G29)>=0),"Valid","Hold"),"Hold")');
 for(let i of [11,12]){guard(b,'B'+i,"ISNUMBER('Link cases'!I"+(i==11?8:12)+")");guard(b,'F'+i,'AND(ISNUMBER(C'+i+'),C'+i+'>0,MIN(D'+i+':E'+i+')>=0)');guard(b,'G'+i,'$C$46="Valid"')}
 for(let k of ['C6','C7','C38',...[...'CDEFG'].map(x=>x+32)])guard(b,k,'$C$46="Valid"');
 val(c,'A3','B2 v002   /   Complete the five-year quote record in row 25 before evaluating a service.');
 band(c,24,'Require matched effective dates, support, pair rights and a single currency for all five years.');
 marker(c,25,'Five-year quote record ID');band(c,27,codes.join('   '));val(c,'A26','Campus comparison');
 f(c,'C26','IFERROR(IF(AND(EXACT(C6,"YES"),'+currency('E6')+',G6=5,'+ref('C25')+',COUNT(C7:C8,C11:G13)=17,C8>=0,MIN(C11:G13)>=0),"Valid","Hold"),"Hold")');
 for(const k of ['C17','C18','C19','C20',...[...'CDEFG'].flatMap(x=>[x+14,x+15])])guard(c,k,'$C$26="Valid"');
 await save(w,'B2_buyer_tests_v002');
 for(let [s,k] of [['Buyer cost','A5:G12'],['Campus cost','A5:G27'],['Link cases','A5:L20'],['Buyer cost','A38:G47']])await render(w,s,k,s+k.slice(0,3));
}
if(process.argv.includes('upstream'))await upstream();
async function buyers(){
 const w=await load(out+'/B2_buyer_tests_v002'),b=sh(w,'Buyer cost'),l=sh(w,'Link cases'),c=sh(w,'Campus cost');
 const results=['case,status,ceiling,saving,firstYear,check,incumbent,candidate,campusK,campusRent,campusSaving,campusCheck,campusYear'];
 function fill(s,between,x){r(s,between).values=[Array(5).fill(x)]}
 async function test(name,mods={},save=false){
 const inputs={C8:'YES',E8:'USD',G8:1,C11:1000,C12:1700,D11:1000,D12:1400,E11:500,E12:300,C44:1,C45:'TEST-5Y','lB20':800,'lE12':800,'lD20':2,'cC6':'YES','cE6':'USD','cC7':60,'cC8':10,'cC25':'TEST-CAMPUS','c#11':2,'c#12':0,'c#13':13,'#16':1.2,'#17':.1,'#18':72,'#26':59,'C18':72};
 for(const n of [20,21,22,28,29,30])inputs['#'+n]=0;
 for(let [k,x] of Object.entries({...inputs,...mods})){
 const s=k[0]=='l'?l:k[0]=='c'?c:b;
 if(s!==b)k=k.slice(1);
 if(k[0]=='#')fill(s,'C'+k.slice(1)+':G'+k.slice(1),x);else val(s,k,x);
 }
 w.recalculate();const line=[name,...['C46','C6','C7','C32','C38','B11','B12'].map(k=>get(b,k)),...['C17','C18','C19','C20','C15'].map(k=>get(c,k))].join(',');
 console.log(line);results.push(line);if(save)await exportTest(w,name);
 }
 await test('buyerValid',{},true);
 for(const [name,edits] of Object.entries({
 currency:{E8:'ZZZ',cE6:'???'},noBenchmark:{C11:null},noQuote:{C12:null},line:{lE12:0},demand:{lB20:0},eligibility:{C8:'NO',cC6:'NO'},pathOnly:{G8:2},bothPaths:{G8:2,C44:2,D11:2000,D12:2800,'#18':144,C18:144,'#26':118,E11:1000,E12:600},energy:{C18:null},free:{C12:0},negative:{C12:-1},badPath:{G8:3},endpoints:{lD20:1},noRecord:{C45:null,cC25:null},noRent:{cC8:0,'c#13':0},wave2:{C11:10,C12:18,D11:0,D12:0,E11:0,E12:0,'#16':1,'#17':0,'#18':0,C18:0,'#26':0}
 }))await test(name,edits,['demand','bothPaths','eligibility'].includes(name));
 val(b,'G8',2);val(b,'C44',2);val(b,'G30',4);w.recalculate();
 assert.deepEqual(['C6','C7','C38'].map(k=>get(b,k)),[19,4,0]);
 await fs.writeFile('buyers.csv',results.join('\n')+'\n');
}
if(process.argv.includes('buyers'))await buyers();
