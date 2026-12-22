import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import {execFileSync} from 'node:child_process';
const base=process.argv[2],file=process.argv[3]||'C4_measurement.xlsx';
const wb=Workbook.create(),letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ',navy='#102D45',teal='#00695F',blue='#144FAA',gray='#405868',mint='#E3F3EF',ice='#EDF4F9',paper='#FFFFFF',orange='#8E4418',sand='#FFF0D7';
const arr={};
const num='#,##0.000000;[Red](#,##0.000000);0.000000',pct='0.00%',qty='#,##0;[Red](#,##0);0';
const source=(name)=>JSON.parse(execFileSync(process.env.CODEX_PRIMARY_RUNTIME_PYTHON,['-c','import csv,json,sys;print(json.dumps(list(csv.DictReader(open(sys.argv[1],encoding="utf-8-sig")))))',base+'/EXHIBITS/'+name+'.csv'],{encoding:'utf8'}));
const range=(s,a)=>s.getRange(a),val=(s,a,v)=>range(s,a).values=[[v]],formula=(s,a,f)=>range(s,a).formulas=[['='+f]],row=(s,i,vs)=>s.getRange('A'+i+':'+letters[vs.length-1]+i).values=[vs];
const sty=(s,a,bg,fg=navy,bold=false,size=11)=>{let r=range(s,a);r.format.fill=bg;r.format.font={name:'Calibri',size,color:fg,bold};r.format.verticalAlignment='center';r.format.wrapText=true;};
function merge(s,a,v,bg=paper,fg=gray,bold=false,size=11){range(s,a).merge();val(s,a.split(':')[0],v);sty(s,a,bg,fg,bold,size)}
function tall(s,i,h){range(s,'A'+i).format.rowHeight=h;}
function make(n,title,desc,w,h,freeze=4){
const s=wb.worksheets.add(n),last=letters[w.length-1];arr[n]=last;
s.showGridLines=false;
const span='A1:'+last+h;
sty(s,span,paper);range(s,span).format.rowHeight=23;
w.forEach((v,i)=>range(s,letters[i]+'1').format.columnWidth=v);
merge(s,'A1:'+last+'1',title,navy,paper,true,16);tall(s,1,36);
merge(s,'A2:'+last+'2',desc,ice,gray,false,11);tall(s,2,36);
tall(s,3,7);s.freezePanes.freezeRows(freeze);return s}
function head(s,i,vs){row(s,i,vs);sty(s,'A'+i+':'+arr[s.name]+i,teal,paper,true);tall(s,i,30)}
function band(s,i,t){merge(s,'A'+i+':'+arr[s.name]+i,t,navy,paper,true);tall(s,i,25)}
function note(s,i,t){merge(s,'A'+i+':'+arr[s.name]+i,t,ice,gray);tall(s,i,33)}
function input(s,a,fmt){sty(s,a,'#EBF4FF',blue);if(fmt)range(s,a).setNumberFormat(fmt)}
const summary=make('Review','C4    /    Keep existing owners and withhold financial credit','C4 v002 research design    •    Evidence through 19 December 2026    •    v005 and v006 controls    •    No live case or spending authority',[29,24,32,55],25);
const control=make('Case','One case, one version, one scenario','Blue cells are inputs. Start from a clean copy for every revision. A blank is unknown. Use explicit zeros only with evidence. Enter group cash in CNY millions.',[34,25,78],40);
const cash=make('Cash','After-tax group free cash flow by complete path','F01 and F05    /    Nominal CNY millions, ACT/365 fixed. Use all eight dates. A signed zero is required for a year with no cash. Never combine actual and projected performance as realized.',[36,16,16,16,16,16,16,16,16],65,5);
const lot=make('Laser','Laser exposure by lot, site and week','A02 and A06    /    Use one homogeneous bin with fixed pieces per module. For multiple colors, allocate eligible serials jointly outside this sheet and verify every bin. The limiting released set governs.',[38,18,18,18,51],23);
const sens=make('Parity','What timing changes are worth','Isolated sensitivities from A6 and B6. No company assumptions or targets. One synthetic laser block represents 100 sets. Commercial parity assumes only an entry outlay and equal annual receipts.',[34,21,21,21,21],23);
const d=source('E14.10_dictionary'),pop=source('E14.12_B_population');
const screen=make('Screens','Commercial screens remain outside underwriting','GB2-D01    /    Frozen purchase keys only. One row per decision across all sellers and channels. C = conditional, P = specific gate pass, U = unknown. G09 is separate.',[21,26,38,21,19,16,17],52);
const dict=make('Metrics','E14.10    /    Proposed metric dictionary','Each metric has a proposed owner. Company results and targets remain unverified. Read the baseline, dependency and evidence columns before using a measure.',[15,32,17,20,17,57,24,39,37,29,25,36,47,37,23,36,30,31,31],46);
let s=control;
head(s,4,['Case control','Input or test','Required external evidence and interpretation']);
const fields=[
['Case and revision','Immutable obligation, plant, lot, buyer or service ID and signed revision.'],
['Scenario','Enter DN, REF, UP or FAIL. Use identical shocks across all paths.'],
['Initiative','A or B. Repeat the test for each distinct decision.'],
['Best alternative ID','Select once by maximum whole-path PV among feasible other routes. Document all exclusions.'],
['Signed cash reference','Attach dated path schedules, native currencies, tax, FX and reconciliation.'],
['Signed admission reference','A needs the applicable approval record. B requires independent G09.'],
['Funding and tail reference','Obtain independent gross limits, expiry, failure and payer evidence.'],
['Materiality rule reference','Document the decision standard. A numerical hurdle is not supplied.'],
['Nominal CNY discount rate','Enter a supported annual decimal rate. Sensitivities on Parity are separate.'],
['Opening and 13-week low','Minimum post-floor surplus across entry and every week. Strictly positive.'],
['61-month low','Minimum after floor over all 61 months. Nonnegative.'],
['Tail low','Minimum through last liability after month 61. Nonnegative.'],
['Gross commitments','Full calls, guarantees, contracted minima and other unavoidable exposure.'],
['Available gross funding','Approved, transferable funding after all prior claims and local restrictions.'],
['Written gross cap','No authority to substitute this for the loss cap.'],
['No-recovery loss','Include unavoidable amounts, failure and termination. Assume no unverified recovery.'],
['Written loss cap','Independent binding ceiling, even if the cash path is otherwise attractive.'],
['Coverage confirmed','Enter YES only after all paths, dates, terms, authorities and limits are independently verified.'],
['Evidence consistency','Check Case keys against Evidence. A match cannot authenticate actual documents.'],
['Funding test','Native payer tests required first. Input minima above as CNY m equivalents.'],
['Combined diagnostic','A positive PV cannot confer admission, a right to act or financial credit.']];
fields.forEach(([a,b],j)=>{let i=j+5;row(s,i,[a,null,b]);tall(s,i,34);if(i%2)sty(s,'A'+i+':C'+i,ice);});
input(s,'B5:B12');input(s,'B13',pct);input(s,'B14:B21',num);input(s,'B22');sty(s,'A23:B25',sand,orange,true);
// v002. Separate evidence consistency from economic arithmetic and authority.
const proof=make('Evidence','Match each case to a separately checked record','Column B reads Case. Column C requires independent transcription from the signed evidence file. The workbook cannot verify a signature or issue operational clearance.',[28,30,30,18,45],26);
head(proof,4,['Scope or proof','Proposed record','Independent record','Check','Accepted form']);
const ids=[
[5,'Obligation and revision','REV-','Signed version and economic parent'],
[6,'Scenario','', 'DN, REF, UP or FAIL'],
[7,'Initiative','','A or B'],
[8,'Alternative','ALT-','Distinct feasible path. Exclude M0, M00 and SQ.'],
[9,'Cash schedule','CASH-','Same payer, currency and dates'],
[10,'Independent admission','','A6- plus ID for A, G09- plus ID for B'],
[11,'Funding and tail','FUND-','Dated payer ladder'],
[12,'Signed threshold','RULE-','Materiality and risk limit'],
[29,'Product / configuration','SKU-','Exact part, firmware and revision'],
[30,'Plant or endpoints','SITE-','Approved scope'],
[31,'Payer and currency','PAY-','Restricted funds checked separately'],
[32,'Technical release','TECH-','Independent Quality or both-end evidence'],
[33,'Signed source mapping','MAP-','Original or verified equivalent, including B6'],
[34,'Operating sequence','','NONE, A_ONLY, B_ONLY, A_THEN_B, B_THEN_A or JOINT'],
[35,'External record index','FILE-','Controlled evidence bundle, including effective dates']
];
const option=(addr,xs)=>'OR('+xs.map(x=>addr+'="'+x+'"').join(',')+')';
for (const [index,[k,label,pref,guide]] of ids.entries()){
 const i=index+5,b='B'+i,ref='C'+i;
 if(k>=29){row(control,k,[label,null,guide]);input(control,'B'+k);tall(control,k,36)}
 row(proof,i,[label,null,null,null,guide]);tall(proof,i,36);input(proof,ref);
 formula(proof,b,'IF(ISBLANK(Case!B'+k+'),"",Case!B'+k+')');
 let prefix=k==10?'IF(B7="A","A6-","G09-")':'"'+pref+'"';
 let rule='AND(LEFT('+b+',LEN('+prefix+'))='+prefix+',LEN('+b+')>LEN('+prefix+'),ISERROR(SEARCH("MISSING",'+b+')),ISERROR(SEARCH("UNKNOWN",'+b+')),ISERROR(SEARCH("NO-G09",'+b+')),ISERROR(SEARCH("N/A",'+b+')),ISERROR(SEARCH("NONE",'+b+')),ISERROR(SEARCH(" ",'+b+')))';
 if(k==6)rule=option(b,['DN','REF','UP','FAIL']);
 if(k==7)rule=option(b,['A','B']);
 if(k==8)rule='AND('+rule+',NOT('+option(b,['ALT-M0','ALT-M00','ALT-SQ','ALT-S0','ALT-INIT'])+'))';
 if(k==34)rule='OR('+option(b,['A_THEN_B','B_THEN_A','JOINT'])+',AND(B7="A",B18="A_ONLY"),AND(B7="B",B18="B_ONLY"))';
 formula(proof,'D'+i,'IFERROR(IF(AND(ISTEXT('+b+'),ISTEXT('+ref+'),EXACT('+b+','+ref+'),EXACT('+b+',UPPER(TRIM(CLEAN('+b+')))),'+rule+'),"Match","Hold"),"Hold")');
}
band(proof,20,'Independent review is mandatory. A match checks consistency only.');
note(proof,21,'The 45 screens contain zero G09 admissions. No input here can release an opportunity. Validate the original notice, mapping, payer ladder, dates and authority outside this file.');
note(proof,22,'For matched tests only, use uppercase keys with a prefix and an identifier. A blank, a placeholder, a different revision or a mismatched reference holds the case.');
band(control,28,'Evidence keys    /    Independently cross-check every field on Evidence');
formula(control,'B23','IFERROR(IF(AND(COUNTIF(Evidence!D5:D19,"Match")=15,COUNT(B13:B21)=9,B13>=0,MIN(B17:B21)>=0,B22="YES",B20<=B17),"Matched inputs","Hold"),"Hold")');
formula(control,'B24','IF(COUNT(B14:B21)<>8,"Unknown",IF(AND(B14>0,B15>=0,B16>=0,MIN(B17:B21)>=0,B17<=B18,B17<=B19,B20<=B21),"In bounds","Stop"))');
formula(control,'B25','IF(B24="Stop","Stop",IF(OR(B23<>"Matched inputs",B24<>"In bounds",B37<>"Test only",B38="Hold",B6="FAIL"),"Hold",IF(B36="Positive","Diagnostic only",IF(B36="Unknown","Hold","Stop"))))');
for(const [k,l,desc] of [[36,'PV arithmetic','Positive only if both complete cash differences exceed zero.'],[37,'Technical inputs','A requires integer paths, measurable bounds and incremental delivery capacity. B requires matched references.'],[38,'Observed units','Excess or missing A units block this combined diagnostic. B requires an independent transaction ledger.'],[39,'Operating authority','No action or signing permission in this review.'],[40,'Realized credit','Unknown unless independently tied to accepted obligations, accounting and cash.']]){
 row(control,k,[l,null,desc]);tall(control,k,39);sty(control,'B'+k,k<39?mint:sand,k<39?teal:orange,true)}
formula(control,'B36','IF(COUNT(Cash!B60:C60)<>2,"Unknown",IF(MIN(Cash!B60:C60)>0,"Positive","Nonpositive"))');
formula(control,'B37','IF(B23<>"Matched inputs","Hold",IF(B7="B","Test only",IF(AND(COUNT(Laser!B9:D10)=6,COUNT(Laser!B15:D15)=3,Laser!B9>0,Laser!D15>MAX(Laser!B15:C15)),"Test only","Hold")))');
formula(control,'B38','IF(B23<>"Matched inputs","Hold",IF(B7="B","Unverified",IF(COUNT(Laser!B17:C17)=2,"Delta only","Hold")))');
val(control,'B39','Withheld');val(control,'B40','Withheld');
note(control,27,'Decision arithmetic is illustrative only. Loss above comparable gross exposure needs a separate signed reconciliation. No approval or realization is inferred.');

s=cash;const dates=[Date.UTC(2026,11,19),...Array.from({length:7},(_,i)=>Date.UTC(2027+i,11,31))].map(x=>x/86400000+25569);
row(s,4,['Date of cash',...dates]);sty(s,'A4:I4',teal,paper,true);range(s,'B4:I4').setNumberFormat('dd mmm yy');
val(s,'A5','Discount factor');range(s,'B5:I5').setNumberFormat(num);
for(const c of 'BCDEFGHI')formula(s,c+'5','IF(AND(ISNUMBER(Case!B13),Case!B13>=0),1/(1+Case!B13)^(('+c+'4-$B$4)/365),"")');
const labs=['Net recognized group sales','Variable production cost','Variable support and fees','Displaced contribution','Verified savings outside costs','Fixed costs incl. trial and failed work','Operating contribution after fixed costs','Unlevered cash tax','Cash capex','Increase in operating working capital','Other investment and exit outlays','Net recoveries','Group FCFF','Discounted FCFF'];
for(const [j,z] of [6,21,36].entries()){
band(s,z,['SQ    /    Forward plan S0 or M0','ALT    /    Best feasible complete alternative','INIT    /    Candidate after all costs'][j]);
labs.forEach((l,k)=>{let i=z+k+1;val(s,'A'+i,l);if([7,13,14].includes(k+1))sty(s,'A'+i+':I'+i,mint,teal,true);else input(s,'B'+i+':I'+i,num)});
for(const c of 'BCDEFGHI'){
const x=i=>c+(z+i);
formula(s,x(7),'IF(AND(COUNT('+x(1)+':'+x(6)+')=6,MIN('+x(2)+':'+x(4)+')>=0,'+x(6)+'>=0),'+x(1)+'-SUM('+x(2)+':'+x(4)+')+'+x(5)+'-'+x(6)+',"")');
formula(s,x(13),'IF(AND(COUNT('+x(7)+':'+x(12)+')=6,'+x(9)+'>=0,'+x(11)+'>=0),'+x(7)+'-SUM('+x(8)+':'+x(11)+')+'+x(12)+',"")');
formula(s,x(14),'IF(COUNT('+x(13)+','+c+'5)=2,'+x(13)+'*'+c+'5,"")');
}}
range(s,'B7:I50').setNumberFormat(num);
band(s,51,'Cash differences by payment date    /    Keep adverse periods and catch-up reversals');
for(const [i,l,a] of [[52,'INIT less SQ',19],[53,'INIT less ALT',34]]){
val(s,'A'+i,l);for(const c of 'BCDEFGHI')formula(s,c+i,'IF(COUNT('+c+'49,'+c+a+')=2,'+c+'49-'+c+a+',"")')}
range(s,'B52:I53').setNumberFormat(num);
head(s,55,['PV by path','Entry + core','2027–31 only','2032–33','Full PV','Tail / total','', '', '']);
for(const [i,l,k] of [[56,'SQ',20],[57,'ALT',35],[58,'INIT',50]]){
val(s,'A'+i,l);for(const [c,a,b] of [['B','B','G'],['C','C','G'],['D','H','I'],['E','B','I']]){
let t=a+k+':'+b+k;formula(s,c+i,'IF(COUNT('+t+')='+(letters.indexOf(b)-letters.indexOf(a)+1)+',SUM('+t+'),"Unknown")')}
formula(s,'F'+i,'IF(AND(ISNUMBER(E'+i+'),E'+i+'<>0),D'+i+'/E'+i+',"Unknown")')}
range(s,'B56:E58').setNumberFormat(num);range(s,'F56:F58').setNumberFormat(pct);
row(s,59,['Full PV edge','vs SQ','vs ALT','Lower edge']);sty(s,'A59:D59',navy,paper,true);
val(s,'A60','Net edge, CNY m');
for(const [c,i] of [['B',56],['C',57]])formula(s,c+'60','IF(COUNT(E56:E58)=3,E58-E'+i+',"Unknown")');
formula(s,'D60','IF(COUNT(B60:C60)=2,MIN(B60:C60),"Unknown")');
sty(s,'B60:D60',mint,teal,true);range(s,'B60:D60').setNumberFormat(num);
note(s,62,'Operating contribution after fixed costs must tie to EBIT plus D&A, with cash leases and warranty provisions reconciled. Record increases in working capital as positive uses. Enter costs as positive deductions.');
note(s,63,'MD09–15. Record signed tax, working capital and adjustments. Use separate dated review for interim events or later obligations. Keep minority investment flows separate. No perpetuity.');
note(s,64,'B6-M02 exports CNY millions. Convert once to CNY for B7-M01. Never add a second trial payment to a path that already includes it. Document a zero for every inapplicable period.');
s=lot;head(s,4,['Matched bin and week','SQ','ALT','INIT','Evidence or interpretation']);
const lrows=[['Firm need, lower bound','Good pieces required, identical obligation.'],['Firm need, upper bound','Include only evidenced demand range.'],['Eligible cover, lower bound','Net prior claims. All conditions on the same lots.'],['Eligible cover, upper bound','Exclude late or unreleased material.'],['Shortage L, good pieces','Lower need less upper cover, floored at zero.'],['Shortage U, good pieces','Upper need less lower cover, floored at zero.'],['Accepted good pieces available','Eligible pieces on time, after rejects and release.'],['Pieces per whole module','Use the same approved bill of materials.'],['Demand ceiling, modules','Same firm release for all three paths.'],['Other constrained capacity','Modules after DSP, labor, test and other bins.'],['Deliverable whole modules','A physical ceiling. Verify actual delivery separately.'],['Observed accepted modules','Sales acceptance evidenced by order and serial.'],['Net accepted difference','INIT less each comparator. Do not sum.'],['Common paid pieces','Equal scope and landed terms. Exclude new volume.'],['Net landed price, CNY/piece','Match payment, credit, returns, yield and FX.'],['Savings memo, CNY m','Only add if absent from unit cost in Cash.']];
lrows.forEach(([a,b],k)=>{let i=k+5;row(s,i,[a,null,null,null,b]);tall(s,i,36);if([9,10,15,17,20].includes(i))sty(s,'A'+i+':D'+i,mint,teal,true);else input(s,'B'+i+':'+([5,6,12,13].includes(i)?'B':i===18?'C':'D')+i,i===19?num:qty)});
for(const c of 'BCD'){
const isWhole=ns=>ns.map(i=>c+i+'=INT('+c+i+')').join(',');
for(const i of [5,6,12,13])if(c!='B')formula(s,c+i,'IF(ISNUMBER(B'+i+'),B'+i+',"")');
for(const [i,j,k] of [[9,5,8],[10,6,7]])formula(s,c+i,'IFERROR(IF(AND(COUNT('+c+'5:'+c+'8)=4,'+isWhole([5,6,7,8])+','+c+'5>=0,'+c+'7>=0,'+c+'5<='+c+'6,'+c+'7<='+c+'8),MAX(0,'+c+j+'-'+c+k+'),"Unknown"),"Unknown")');
formula(s,c+'15','IFERROR(IF(AND(COUNT('+c+'11:'+c+'14)=4,'+isWhole([11,12,13,14])+',MIN('+c+'11:'+c+'14)>=0,'+c+'12>0),INT(MIN('+c+'11/'+c+'12,'+c+'13,'+c+'14)),"Unknown"),"Unknown")');
if(c!='D'){
formula(s,c+'17','IF(AND(COUNT(D15:D16,'+c+'15:'+c+'16)=4,D16<=D15,'+c+'16<='+c+'15,MIN(D16,'+c+'16)>=0,INT(D16)=D16,INT('+c+'16)='+c+'16),D16-'+c+'16,"Unknown")');
formula(s,c+'20','IF(AND(COUNT('+c+'18:'+c+'19,D19)=3,MIN('+c+'18:'+c+'19,D19)>=0),'+c+'18*('+c+'19-D19)/1000000,"Unknown")')}}
range(s,'B20:C20').setNumberFormat(num);
note(s,22,'A7 T02–04 and T10. This worksheet does not allocate shared lots or prove the causal incident. Disputes stay off the credited ledger. Retain the adverse delta if actual deliveries fall short.');
s=sens;head(s,4,['Nominal rate, sensitivity only',0.08,0.10,0.12,0.15]);range(s,'B4:E4').setNumberFormat(pct);
for(let i=5;i<=9;i++)val(s,'A'+i,'Discount factor, Dec '+(2022+i));
band(s,10,'A    /    Alternative coverage determines the value of protection');
['PV of avoiding CNY 1 loss in 2027','PV of moving CNY 1 from 2028 to 2027','Sets needed each year, 2027–31','PV edge if equal swap renews, blocks'].forEach((l,i)=>val(s,'A'+(11+i),l));
band(s,15,'B    /    Annual cash at parity, CNY per CNY 1m paid on 19 December 2026');
for(let i=16;i<=20;i++)val(s,'A'+i,'First year-end '+(2011+i)+', through 2031');
for(const c of 'BCDE'){
for(let i=5;i<=9;i++)formula(s,c+i,'1/(1+'+c+'4)^((DATE('+(2022+i)+',12,31)-DATE(2026,12,19))/365)');
formula(s,c+'11',c+'5');formula(s,c+'12',c+'5-'+c+'6');formula(s,c+'13','INT(100*(1+'+c+'5)/SUM('+c+'5:'+c+'9))+1');formula(s,c+'14','SUM('+c+'5:'+c+'9)-1-SUM('+c+'5:'+c+'9)');
for(let i=16;i<=20;i++)formula(s,c+i,'1000000/SUM('+c+(i-11)+':'+c+'9)')}
range(s,'B5:E12').setNumberFormat(num); range(s,'B13:E14').setNumberFormat(qty);range(s,'B16:E20').setNumberFormat('#,##0.000');
for(const r of ['C11:C14','C16:C20'])sty(s,r,mint,teal,true);
note(s,21,'A6 E6.3_duration. S2 pays one block up front. Row 13 beats an S1 exchange for 100 sets in 2027 only. Row 14 tests identical full coverage each year.');
note(s,22,'B6 E11.3_timing. No other cash flows. Strictly exceed unrounded parity against both comparisons. Equality fails. See C4-ASM-008.');
s=screen;head(s,4,['Purchase key','Project aliases','Scope','GB2','G01–08','G09','Projects']);
pop.forEach((v,j)=>{let i=5+j;row(s,i,[v.opportunity_id,v.project_ids,v.scope.replaceAll('•','·'),v.approved_GB2,v.B4b_G01_G08,v.G09_release,Number(v.project_count)]);if(j%2===0)sty(s,'A'+i+':G'+i,ice);tall(s,i,54)});
note(s,51,'Source C4-SRC-07. G09 indicates research admission only. Actual buyer demand and pipeline are unknown. Verify access, timing and service before any change.');
s=dict;
const keys='metric_id metric stage dimension timing formula unit_period baseline_reference measurement_record proposed_accountable_owner frequency aggregation threshold_method controllability upstream_rule observed_status claim_ids source_ids assumption_ids'.split(' ');
head(s,4,['ID','Measure','Stage','Dimension','Signal','Definition and calculation','Unit and period','Comparator','Record','Proposed owner','Frequency','Aggregation','Threshold method','Control','Rule','Current evidence','Claim IDs','Sources','Inputs']);
d.forEach((v,j)=>{let i=5+j;row(s,i,keys.map(k=>v[k]));if(j%2===0)sty(s,'A'+i+':S'+i,ice);sty(s,'A'+i+':B'+i,j%2===0?mint:paper,teal,true);tall(s,i,111)});
s=summary;head(s,4,['Decision','Status or result','Measurement basis','Condition to change the decision']);
const main=[['Existing owners','Retain','GC1-D01','Prove a preventable material loss after simpler remedies.'],['Laser supply','Defer','GA3-D01. S0 stays in place.','Find a profitable order with a qualified shortfall after current mitigation.'],['Commercial route','Retain M0','GB3-D01. Screen only.','Show a distinct uncommitted purchase, buyer access and support.'],['Projects reviewed',null,'Project IDs in GB2','Merged projects can share one purchase decision.'],['Purchase screens',null,'Distinct purchase keys','These are research records. Demand is unknown.'],['G09 admissions',null,'Keys admitted to underwriting','Admission is separate from permission to pilot or sign.']];
main.forEach((v,j)=>{let i=5+j;row(s,i,v);if(j%2==0)sty(s,'A'+i+':D'+i,ice);tall(s,i,37)});
formula(s,'B8','SUM(Screens!G5:G49)');formula(s,'B9','COUNTA(Screens!A5:A49)');formula(s,'B10','COUNTIF(Screens!F5:F49,"YES")');
band(s,11,'Conditional calculations    /    A positive screen requires independent review');
for(const [j,l,f,t,k] of [[12,'Evidence','Case!B23','Required fields','Check original records and delegated authority.'],[13,'Downside funding','Case!B24','Weekly, monthly and tail lows','Check each entity and currency before aggregation.'],[14,'Net PV vs plan','Cash!B60','CNY m at 19 Dec 2026','Full path including entry and extensions.'],[15,'Net PV vs alternative','Cash!C60','CNY m at 19 Dec 2026','Use the same alternative throughout each path.'],[16,'Combined diagnostic','Case!B25','No operating authority','Both advantages must be positive. Missing evidence blocks release.']]){
row(s,j,[l,null,t,k]);formula(s,'B'+j,f);tall(s,j,37);sty(s,'B'+j,j==16?sand:mint,j==16?orange:teal,true)}
range(s,'B14:B15').setNumberFormat(num);
band(s,17,'Review the last evidenced stage at day 100 and month six');
for (const [i,label,k,memo] of [[21,'Cash arithmetic',36,'Both PV edges before reliance checks.'],[22,'Technical screen',37,'A single bin cannot establish site-wide feasibility.'],[23,'Observation screen',38,'Independent acceptance and cash records still required.'],[24,'Authority',39,'No company action is authorized.'],[25,'Realized credit',40,'No verified increment.']]){
 row(s,i,[label,null,'Case review',memo]);formula(s,'B'+i,'Case!B'+k);tall(s,i,36);sty(s,'B'+i,sand,orange,true)
}
note(s,18,'The first binding stop governs each file. Day 100 and six months are observations. Neither changes authority. Transfer duties to an accepting owner.');
note(s,19,'This is a reconciliation aid. It cannot confer admission, verify rights or certify actual performance. Preserve the A6, B6, B7 and C1 controlled models. See REPORT.md and E14.12_tests.csv.');
note(s,20,'Key assumptions and evidence IDs are in Metrics and the accompanying SOURCES.csv. The Parity sensitivities do not feed a live case. Blue input cells are blank by design.');
range(summary,'B8:B10').format.horizontalAlignment='center';dict.freezePanes.freezeColumns(2);
for(let [n,a] of [['Review','A1:D25'],['Case','A1:C40'],['Evidence','A1:E22'],['Cash','A1:I20'],['Laser','A1:E22'],['Parity','A1:E22'],['Screens','A1:G11'],['Metrics','A1:H8']]){
let b=await wb.render({sheetName:n,range:a,scale:0.83,format:'png'});await fs.writeFile(n+'.png',new Uint8Array(await b.arrayBuffer()))}
await (await SpreadsheetFile.exportXlsx(wb)).save(file);
