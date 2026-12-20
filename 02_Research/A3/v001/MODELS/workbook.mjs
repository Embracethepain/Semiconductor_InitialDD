import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const d=JSON.parse(await fs.readFile('inputs.json','utf8')),dest=process.argv[2],wb=Workbook.create();
const ink='#142F48',sea='#126C68',fade='#E7F2F1',gray='#EAF0F5',blue='#164EC0',gold='#FFF2D8',paper='#FCFDFE';
const integer='#,##0;[Red](###,##0);0',pct='0.0%;[Red](0.0%);0.0%',num='#,##0.000';
const names=['Decision','Controls','Demand','Projects','Coverage','Supply','Scenarios','Colors','Global','Rates','Heatmap','Suppliers','Checks','Cash'];
const [D,C,Q,J,A,S,X,F,G,R,H,B,K,Y]=names.map(n=>wb.worksheets.add(n));
const col=i=>String.fromCharCode(i+65),r=(s,a)=>s.getRange(a),put=(s,a,v)=>r(s,a).values=[[v]],fx=(s,a,v)=>r(s,a).formulas=[['='+v]],nf=(s,a,f)=>r(s,a).setNumberFormat(f);
const fill=(s,a,c)=>r(s,a).format.fill=c;
function band(s,addr,txt,bg=fade,size=11,fg=sea){
 let p=r(s,addr);p.merge();put(s,addr.split(':')[0],txt);p.format={fill:bg,font:{name:'Calibri',bold:true,size,color:fg},rowHeight:24,verticalAlignment:'center',horizontalAlignment:'left'};
}
function head(s,i,labels){let a=s.getRangeByIndexes(i-1,0,1,labels.length);a.values=[labels];a.format={fill:ink,font:{name:'Calibri',bold:true,size:10,color:'#FFFFFF'},wrapText:true,rowHeight:34,verticalAlignment:'center'};}
function page(s,label,widths,n,sub,h=23){
 let last=col(widths.length-1);s.showGridLines=false;
 let a=r(s,'A1:'+last+n);a.format={font:{name:'Calibri',size:10,color:ink},rowHeight:h,verticalAlignment:'center',fill:paper};
 widths.forEach((v,i)=>{r(s,col(i)+'1:'+col(i)+n).format.columnWidth=v});
 r(s,'A1').format.rowHeight=8;
 band(s,'A2:'+last+'2',label,'#FFFFFF',16,ink);r(s,'A2').format.rowHeight=32;
 band(s,'A3:'+last+'3',sub,gray,10,ink);s.freezePanes.freezeRows(5);
}
function input(s,a,missing=false){let p=r(s,a);p.format.fill=missing?gold:'#EAF2FF';p.format.font={name:'Calibri',size:10,bold:true,color:blue}}
function matrix(s,row,arr){s.getRangeByIndexes(row-1,0,arr.length,arr[0].length).values=arr}
function list(s,a,t){r(s,a).dataValidation={rule:{type:'list',values:t}}}
const allYears=[2027,2028,2029,2030,2031],asm=n=>+d.ASSUMPTIONS[n-1].value;
page(C,'Operating assumptions    /    A3-M01',[32,16,16,16,16,16,22],27,'Blue cells are editable. Market load and engineering case are independent. Identical inputs apply to each alternative.');
head(C,5,['Market scale','Selection','Engineering','Selection','Event','Selection','Unit shock']);
put(C,'B6','REF');put(C,'D6','ENG_REF');put(C,'F6','Persistent');put(C,'G6',asm(4));nf(C,'G6',pct);
for(let s of ['B6','D6','F6','G6'])input(C,s);
list(C,'B6',['DN','REF','UP']);list(C,'D6',['ENG_DN','ENG_REF','ENG_UP']);list(C,'F6',['Persistent','Normalization','Disruption','Substitution']);
head(C,8,['Test inputs',...allYears,'Source / basis']);
matrix(C,10,[...['DN','REF','UP'].map((m,i)=>[m+'   •   matched units',...allYears.map(()=>asm(i+1)),'A3-ASM-00'+(i+1)]),['DR8   •   EML share',1,1,1,1,1,'AR08 only at 100%'],['Remaining assembly yield',1,1,1,1,1,'Active basis at 100%']]);
put(C,'A9','Selected cohort');
for(let j of 'BCDEF')fx(C,j+9,'IF($B$6="DN",'+j+'10,IF($B$6="UP",'+j+'12,'+j+'11))');
input(C,'B10:F14');nf(C,'B9:F12',integer);nf(C,'B13:F14',pct);
band(C,'A16:G16','Independent sensitivities   /   controls affect the DR8 comparison, never the released evidence');
matrix(C,17,[['Ramp slip   •   whole years',0,'0, 1 or 2'],['Approval lag   •   whole years',0,'0, 1 or 2'],['Pool retained for test',1,'0 to 100%'],['Value per unit   •   CNY',1,'Coefficient'],['Unrecovered yield stress',asm(5),'A3-ASM-005']]);input(C,'B17:B21');nf(C,'B19',pct);nf(C,'B21',pct);
C.dataValidations.add({range:'B10:F12',rule:{type:'whole',operator:'greaterThan',formula1:0}});
C.dataValidations.add({range:'B17:B18',rule:{type:'whole',operator:'between',formula1:0,formula2:2}});
for(let p of ['B13:F14','B19','B21','G6'])C.dataValidations.add({range:p,rule:{type:'decimal',operator:'between',formula1:0,formula2:1}});
band(C,'A23:G23','DN / REF / UP are half, one and two million matched units per year. No volume forecast or probability.',gray,10,ink);
band(C,'A24:G24','Use 0–100% EML in Demand. The balance uses CW. Scenarios starts with a separate all-EML block.',gray,10,ink);
band(C,'A25:G25','Amber fields require evidence. Unknown quantities cannot support a decision. A3-ASM-001 to 023.',gold,10,ink);
page(R,'E3.8    /    Physical conversions',[15,15,14,30,11,11,14,11,12,12,13,12],87,'Engineering cases only. One row per released route and case. A2 case_inputs.csv contains individual sources and release tests.');
head(R,5,['A2 route','Engineering','Tech','Functional unit','Lanes / carriers','Colors','Operation','Factor','Outputs / pack','Active','ELS packs','A2 check']);
let cases=d.case_inputs;
matrix(R,6,cases.map(z=>[z.architecture_id,z.engineering_case,z.technology,z.active_unit,+z.lanes_or_carriers,+z.distinct_colors,z.operation=='multiply'?'Multiply':'Divide',+z.factor,z.outputs_per_ELS=='N/A'?'N/A':+z.outputs_per_ELS]));
r(R,'J6:L86').formulas=cases.map((z,k)=>{let i=k+6;return ['=IF(G'+i+'="Multiply",E'+i+'*H'+i+',F'+i+'*ROUNDUP(E'+i+'/F'+i+'/H'+i+',0))','=IF(ISNUMBER(I'+i+'),ROUNDUP(J'+i+'/I'+i+',0),"N/A")','=IF(J'+i+'='+z.expected_active+',"Pass","Check")']});fill(R,'J6:K86',fade);
page(Q,'E3.8    /    InnoLight design sensitivity',[11,15,15,14,14,15,15,15,16,18],29,'Each row is a conditional block on one route. Only rows with the same year and complementary shares form a DR8 mix.');
head(Q,5,['Year','Route','Engineering','Selected units','Sites per unit','All on route','DR8 mix','Assigned units','Active need in mix','Gross need incl. attrition']);
function intensity(ar){let i=cases.findIndex(z=>z.architecture_id===ar)+6;return 'IF(Controls!$D$6="ENG_DN",Rates!J'+i+',IF(Controls!$D$6="ENG_UP",Rates!J'+(i+2)+',Rates!J'+(i+1)+'))'}
for(let b=0;b<4;b++)for(let j=0;j<5;j++){
 let i=6+5*b+j,c=col(1+j),ar='A2-AR-'+String(b+8).padStart(2,'0');
 put(Q,'A'+i,2027+j);put(Q,'B'+i,ar);fx(Q,'C'+i,'Controls!$D$6');fx(Q,'D'+i,'Controls!'+c+'9');fx(Q,'E'+i,intensity(ar));fx(Q,'F'+i,'D'+i+'*E'+i);
 if(b<2){fx(Q,'G'+i,(b?'1-':'')+'Controls!'+c+'13');fx(Q,'H'+i,b?'D'+i+'-H'+(i-5):'ROUND(D'+i+'*G'+i+',0)');fx(Q,'I'+i,'H'+i+'*E'+i);fx(Q,'J'+i,'IF(Controls!'+c+'14>0,ROUNDUP(I'+i+'/Controls!'+c+'14,0),"Unknown")')}
 else put(Q,'G'+i,'Separate');
 if(b%2)fill(Q,'A'+i+':J'+i,gray);
}
nf(Q,'D6:F25',integer);nf(Q,'G6:G15',pct);nf(Q,'H6:J15',integer);
band(Q,'A27:J27','AR08 / AR10 use 200G EML. AR09 / AR11 use CW. Dual FR4 needs matched colors. All four alternatives cannot be added.',gold,10,ink);
page(J,'E3.10    /    Proposed expansion and bridge test',[11,14,15,15,15,16,17,15,17,16],21,'Shijia Hebi • incremental units only. A hypothetical DR8 build uses one 100 mW chip per CW emitter. Actual approved allocation is unknown.');
head(J,5,['Year¹','100 mW design','100 mW planned','400 mW CoC plan','Shifted chips','After lag and retention²','DR8 CW if all on AR09','Share of plan needed','Other units at test ceiling','Gross with loss stress']);
for(let j=0;j<5;j++){let i=6+j;let entry=d.project[j];matrix(J,i,[[2027+j,1e6*entry.unit_design_mn_per_year,Math.round(1e6*entry.planned_output_mn_per_year),Math.round(1e6*d.project[j+5].planned_output_mn_per_year)]]);
 fx(J,'E'+i,'IF(Controls!$B$17=0,C'+i+',IF(Controls!$B$17=1,'+(j?'C'+(i-1):'0')+','+(j>=2?'C'+(i-2):'0')+'))');
 fx(J,'F'+i,'IF(A'+i+'<$A$6+Controls!$B$17+Controls!$B$18,0,ROUNDDOWN(E'+i+'*Controls!$B$19,0))');
 fx(J,'G'+i,'Demand!F'+(i+5));fx(J,'H'+i,'IF(C'+i+'>0,G'+i+'/C'+i+',"Unknown")');fx(J,'I'+i,'MAX(0,G'+i+'-F'+i+')');fx(J,'J'+i,'IF(Controls!$B$21<1,ROUNDUP(G'+i+'/(1-Controls!$B$21),0),"Unknown")');
}
nf(J,'B6:J10',integer);nf(J,'H6:H10',pct);fill(J,'H6:H10',fade);
band(J,'A12:J12','¹  T+4 = 2030 inferred from matching both products. Source A3-SRC-101, pp. 7-1-55, 62 and 88. No pooling with 400 mW CoCs.',gray,10,ink);
band(J,'A13:J13','²  Stress ceiling assumes every retained chip fits and is accessible. All actual capacity stages stay unknown. See A3-ASM-008 to 010.',gray,10,ink);
head(J,15,['Date','Backlog ratio >','Chips >','T+1 & 2 sum','Unit','Existing lines','C-1 changes','Customer K','Buyer link','Allocation']);
matrix(J,16,[['Nov 30',0.4,null,null,'chips','May supply','Permitted','Prepay terms','Unknown','Unknown']]);fx(J,'C16','B16*B6');fx(J,'D16','C6+C7');nf(J,'B16',pct);nf(J,'C16:D16',integer);
band(J,'A18:J18','Dec 2026–Oct 2028 delivery windows span existing operations. Do not subtract backlog from expansion. A3-SRC-105, pp. 7-1-6 to 8.',gold,10,ink);
page(A,'E3.8    /    Existing protection by deadline',[11,15,15,14,15,15,15,15,14,14,18],21,'Single approved DR8 CW part, one buyer and site per run. Enter verified disjoint net units in amber. Build the matched lot ledger first.');
head(A,5,['Year','Accepted orders','AR09 share','Active / module','Net survival','Gross units','Usable stock','Firm external','Ordinary on time','Internal good','Ledger cleared?']);
for(let j=0;j<5;j++){let i=j+6;put(A,'A'+i,2027+j);fx(A,'F'+i,'IF(AND(COUNT(B'+i+':E'+i+')=4,B'+i+'>=0,C'+i+'>=0,C'+i+'<=1,D'+i+'>0,E'+i+'>0,E'+i+'<=1),ROUNDUP(ROUND(B'+i+'*C'+i+',0)*D'+i+'/E'+i+',0),"Unknown")');put(A,'K'+i,'Pending');list(A,'K'+i,['Pending','Cleared'])}
for(let a of ['B6:E10','G6:K10'])input(A,a,true);
nf(A,'B6:J10',integer);nf(A,'C6:C10',pct);nf(A,'E6:E10',pct);
head(A,12,['Year','Gross units','Verified SQ','Residual','Above need','Other limits','Eligible adds','Possible sets¹','ASM ref.','Proof','Status']);
for(let j=0;j<5;j++){let i=j+6,k=i+7;
 fx(A,'A'+k,'A'+i);fx(A,'B'+k,'F'+i);fx(A,'C'+k,'IF(AND(K'+i+'="Cleared",COUNT(G'+i+':J'+i+')=4,MIN(G'+i+':J'+i+')>=0,LEN(J'+k+')>0),SUM(G'+i+':J'+i+'),"Unknown")');
 for(let [b,x] of [['D','B'+k+'-C'+k],['E','C'+k+'-B'+k]])fx(A,b+k,'IF(COUNT(B'+k+':C'+k+')=2,MAX(0,'+x+'),"Unknown")');
 fx(A,'H'+k,'IF(AND(COUNT(D'+k+',F'+k+',G'+k+')=3,MIN(F'+k+':G'+k+')>=0),MIN(F'+k+',ROUNDDOWN(MIN(D'+k+',G'+k+')*E'+i+'/D'+i+',0)),"Unknown")');put(A,'I'+k,'017–021');fx(A,'K'+k,'IF(ISNUMBER(D'+k+'),IF(D'+k+'>0,"Review","Covered"),"Unknown")')
}
input(A,'F13:G17',true);input(A,'J13:J17',true);nf(A,'B13:H17',integer);
band(A,'A19:K19','¹  Other limits in modules and eligible adds in good emitters. Set count is conservative on incremental units. Check timing, rounding and inventory reuse.',gray,10,ink);
band(A,'A20:K20','Only clear with proof in J13:J17. Net releases against receipts and reservations. Enter verified zero explicitly. Retest each quarter before underwriting.',gold,10,ink);
page(S,'E3.8    /    One physical production pool',[11,15,13,12,12,14,13,13,15,15,16],20,'Choose one class, common stage, site and period. Inputs are in physical sites or chips. Keep wafer data and mixed-equivalent figures outside this sheet.');
head(S,5,['Year','Installed sites','Operating %','Utilization','Class mix','Good bin yield','Merchant %','Qualified %','Prior claims¹','Global need²','Scope proof']);
head(S,12,['Year','Operational','Utilized','Target runs','Saleable','Merchant','Qualified','Uncommitted','Other needed²','Unit','Pool']);
for(let j=0;j<5;j++){let i=6+j,k=13+j;put(S,'A'+i,2027+j);fx(S,'A'+k,'A'+i);
 for(let c=1;c<=6;c++){let a=col(c+1),prev=c===1?'B'+i:col(c-1)+k;
 fx(S,col(c)+k,'IF(AND(ISNUMBER('+prev+'),ISNUMBER('+a+i+'),'+prev+'>=0,'+a+i+'>=0,'+a+i+'<=1),ROUNDDOWN('+prev+'*'+a+i+',0),"Unknown")')}
 fx(S,'H'+k,'IF(AND(COUNT(G'+k+',I'+i+')=2,I'+i+'>=0,I'+i+'<=G'+k+'),G'+k+'-I'+i+',"Unknown")');
 fx(S,'I'+k,'IF(AND(COUNT(G'+k+',J'+i+')=2,J'+i+'>=0,LEN(K'+i+')>0),MAX(0,J'+i+'-G'+k+'),"Unknown")');put(S,'J'+k,'Sites / chips');put(S,'K'+k,'One only');
}
input(S,'B6:K10',true);nf(S,'B6:J10',integer);nf(S,'C6:H10',pct);nf(S,'B13:I17',integer);
band(S,'A19:K19','¹  All prior claims within qualified output, including buyer reservations. Uncommitted availability is not an entitlement. One release per unit.',gold,10,ink);
band(S,'A20:K20','²  Need of the same qualified merchant market. The remainder must come from other pools. Global deficit requires all competing demand and sources.',gray,10,ink);
page(X,'E3.10    /    Annual consequence for A6',[11,18,14,14,14,14,15,16,16,17],18,'Separate all-EML DR8 block. A 1 pp shortfall affects complete sets proportionally. Switches use only timely approved CW substitutes.');
head(X,5,['Year','Scenario','Cohort','Affected','EML after switch','CW added','Missing EML','Loss ceiling¹','CNY m loss slope','CNY m cost slope']);
for(let j=0;j<5;j++){let i=j+6;put(X,'A'+i,2027+j);fx(X,'B'+i,'Controls!$F$6');fx(X,'C'+i,'Demand!D'+i);
 fx(X,'D'+i,'IF(OR(B'+i+'="Persistent",AND(B'+i+'="Normalization",A'+i+'=2027),AND(B'+i+'="Disruption",A'+i+'=2028),AND(B'+i+'="Substitution",A'+i+'>=2028)),ROUND(C'+i+'*Controls!$G$6,0),0)');
 fx(X,'E'+i,'(C'+i+'-IF(B'+i+'="Substitution",D'+i+',0))*Demand!E'+i);fx(X,'F'+i,'IF(B'+i+'="Substitution",D'+i+'*Demand!E'+(i+5)+',0)');fx(X,'G'+i,'IF(B'+i+'="Substitution",0,D'+i+'*Demand!E'+i+')');fx(X,'H'+i,'G'+i+'/Demand!E'+i);
 for(let [to,from] of [['I','H'],['J','G']])fx(X,to+i,from+i+'*Controls!$B$20/1000000');
}
nf(X,'C6:H10',integer);nf(X,'I6:J10',num);
band(X,'A12:J12','¹  Potential unrecovered shipments range from zero to column H. No approved margin, fee or FCFF. Use one of columns I and J per matched set.',gold,10,ink);
band(X,'A13:J13','I multiplies permanently lost modules by a CNY contribution. J multiplies fully replaced EML sites by a CNY premium. Delay requires catch-up reversal.',gray,10,ink);
band(X,'A14:J14','Controls sets the shock. Persistent spans all years. Normalization affects 2027, disruption 2028, and a switch replaces EML from 2028.',gray,10,ink);
page(F,'E3.10    /    One weak wavelength can block a complete set',[14,15,15,15,15,15,15,15],16,'Dual FR4 at one emitter per color. Bin B absorbs the same quantity that bin A loses. Other colors hold steady. A3-CLM-029.');
head(F,5,['Modules','Each color','Bin A','Bin B','Bin C','Bin D','Full sets','Short units']);
put(F,'A6',asm(16));put(F,'B6',1);input(F,'A6:B6');F.dataValidations.add({range:'A6:B6',rule:{type:'whole',operator:'greaterThan',formula1:0}});
r(F,'C6:H6').formulas=[['=ROUNDDOWN(A6*B6*(1-Controls!G6),0)','=2*A6*B6-C6','=A6*B6','=A6*B6','=ROUNDDOWN(MIN(C6:F6)/B6,0)','=A6-G6']];nf(F,'A6:H6',integer);
head(F,9,['Lower mW','Higher mW','Split ratio','Gain in dB','Cost in dB','Missing dB','Basis','Status']);matrix(F,10,[[70,100,2,null,null,null,'Same plane','Conditional']]);r(F,'D10:F10').formulas=[['=10*LOG10(B10/A10)','=10*LOG10(C10)','=E10-D10']];nf(F,'D10:F10',num);
band(F,'A12:H12','The optical comparison ignores reserve and excess losses. Measure actual post-attach margin. A2-SRC-008 pp.89–90.',gray,10,ink);
page(G,'E3.8    /    Global scale checks',[13,17,16,15,16,17,17,18],22,'External outlook for 2028 only. Per-point demand applies to one designated route at a time. Every other share remains open.');
head(G,5,['Rate Gbps','Modules¹','AR route','Active / unit','At one point','Route ceiling','Active unit','Global gap']);
for(let [j,n] of [2,3,4,5,8,9,10,11].entries()){
 let i=j+6,ar='A2-AR-'+String(n).padStart(2,'0');put(G,'A'+i,n<8?800:1600);if(j===0||j===4)put(G,'B'+i,asm(j?13:12));else fx(G,'B'+i,'B'+(j<4?6:10));put(G,'C'+i,ar);fx(G,'D'+i,intensity(ar));fx(G,'E'+i,'F'+i+'/100');fx(G,'F'+i,'B'+i+'*D'+i);put(G,'G'+i,n%2?'CW emitters':n==2?'100G sites':'200G sites');put(G,'H'+i,'Unknown')
}
nf(G,'B6:B13',integer);nf(G,'D6:F13',integer);
band(G,'A15:H15','¹  Shijia quoting Citi, pp.7-1-38–39. No direct report access. Mutually exclusive extremes. A3-CLM-024.',gray,10,ink);
head(G,16,['Year','EML, m','CW, m','HP CW, m','Total, m','Independent rounding','Rate split','Power split']);
matrix(G,17,d['E3.8_chart_readings'].map(z=>[+z.Year,+z.EML_millions,+z.CW_millions,+z.HP_CW_millions,+z.Total_millions,'Nearest 5m','Unknown','Unknown']));
band(G,'A22:H22','Intra-DC chips • Sumitomo p.9 citing LightCounting. Scope differs from the module outlook. Do not net.',gold,10,ink);
page(H,'E3.9    /    Control points',[14,33,20,14,26,14,29,25],28,'N / E / S / Q / F / C. Technical friction and commercial residual are different tests. See E3.9_spec.md for the rubric.');
head(H,5,['A2 ID','Control point','A2 ratings','A1 ID','Existing control','Residual','Condition','Decision']);
matrix(H,6,d['E3.9_heatmap'].map(z=>[z.control_id,z.control_point,z.A2_ratings.replaceAll(' / ','·'),z.A1_matrix,z.A1_control,z.A3_residual,z.driver,z.decision]));
r(H,'A6:H27').format.wrapText=true;r(H,'A6:H27').format.rowHeight=38;
fill(H,'F6:F27',gray);for(let i of [11,12,15])fill(H,'H'+i,gold);
page(B,'E3.7    /    Supplier evidence',[17,19,29,32,32,31,34,17,23],47,'Each row is an observation about a pool. No row implies an approved source. E3.7_capacity.csv carries all stages and distinct units.');
head(B,5,['ID','Tech','Entity / site','Geography','Reported stage','Target','Ramp','ZJI access','Sources']);
matrix(B,6,d['E3.7_capacity'].map(z=>[z.record_id,z.technology_id,z.supplier_fab,z.geography,z.stage,z.announced_design_or_target,z.commissioning_or_ramp,z.accessible_ZJI,z.source_ids.replaceAll('|','  ')]));
r(B,'A6:I46').format.wrapText=true;r(B,'A6:I46').format.rowHeight=82;fill(B,'H6:H46',gray);
page(D,'InnoLight    /    Verify qualified supply before committing capital',[13,17,16,16,17,17,18,15],23,'A3 v001    •    19 Dec 2026 cutoff    •    Validation only    •    A structural shortage remains unproven');
D.tabColor=ink;C.tabColor=sea;
head(D,5,['Market','Engineering','Event','DR8 units¹','CW / DR8','CW / 2×FR4','EML / DR8','Actual gap']);
r(D,'A6:G6').formulas=[['=Controls!B6','=Controls!D6','=Controls!F6','=Demand!D6','=Demand!E11','=Demand!E21','=Demand!E6']];fx(D,'H6','Coverage!D13');nf(D,'D6',integer);
band(D,'A8:H8','Single 100 mW project   /   conditional all-CW DR8 requirement   •   chips per calendar year');
head(D,9,['Year','Required²','Plan output','Test ceiling','Need / plan','Other needed³','Verified SQ⁴','Actual gap⁴']);
for(let j=0;j<5;j++){let i=j+10;put(D,'A'+i,j+2027);for(let [a,b] of [['B','G'],['C','C'],['D','F'],['E','H'],['F','I']])fx(D,a+i,'Projects!'+b+(j+6));for(let [a,b] of [['G','C'],['H','D']])fx(D,a+i,'Coverage!'+b+(j+13))}
nf(D,'B10:H14',integer);nf(D,'E10:E14',pct);fill(D,'E10:E14',fade);fill(D,'G10:H14',gray);
band(D,'A16:H16','¹  First-year sensitivity only. Controls changes volume, engineering and event independently. No production forecast.',gray,10,ink);
band(D,'A17:H17','²  One grade-matched chip per emitter, no loss. Shijia incremental plan only. No assumed supply link to InnoLight.',gray,10,ink);
band(D,'A18:H18','³  Other sources required if the test ceiling is fully accessible. A zero here cannot clear the actual gap.',gold,10,ink);
band(D,'A19:H19','⁴  Separate evidence ledger in Coverage. Actual demand and disjoint, approved deliveries are both required.',gray,10,ink);
band(D,'A21:H21','Decision   /   Match CW bins and 200G EML codes to the first uncovered customer deadline. No A4 release.',fade,10,sea);
page(K,'Review checks',[44,20,25,30],16,'The tests verify arithmetic and input readiness. A pass cannot establish actual protection.');
head(K,5,['Check','Result','Expected','Status']);
let tests=[['Rebuilt A2 cases','COUNTIF(Rates!L6:L86,"Pass")',81],['DR8 unit conservation','SUM(Demand!H6:H15)-SUM(Demand!D6:D10)',0],['Project two-year plan','Projects!D16',28800000],['4-color total difference','SUM(Colors!C6:F6)-4*Colors!A6*Colors!B6',0],['Years with evidence for residual','COUNT(Coverage!D13:D17)',5],['Years with scoped supply test','COUNT(Supply!I13:I17)',5],['Code and horizon','COUNT(Projects!A6:A10)',5]];
tests.forEach(([a,b,c],j)=>{let i=j+6;put(K,'A'+i,a);fx(K,'B'+i,b);put(K,'C'+i,c);fx(K,'D'+i,'IF(B'+i+'=C'+i+',"Pass","'+([4,5].includes(j)?'Evidence pending':'Check')+'")')});nf(K,'B6:C12',integer);fill(K,'D10:D11',gold);
page(Y,'E3.10    /    Annual cash-flow handover to A6',[11,11,12,16,15,14,15,14,14,14,14,14,18],34,'Nominal CNY million except year, time and IDs. Group view. One matched case at a time. Enter evidenced cash differences from one common operating plan.');
head(Y,5,['Year','Path','ACT / 365','Contribution¹','Cash opex²','Cash taxes','Cash capex','Change in OWC','Other invest.','Net recoveries','FCFF effect³','Path less SQ','Case proof ID']);
for(let [block,path] of ['SQ','ALT','INIT'].entries()){
 for(let j=0;j<5;j++){
 let i=6+block*5+j;put(Y,'A'+i,2027+j);put(Y,'B'+i,path);
 fx(Y,'C'+i,'(DATE(A'+i+',12,31)-DATE(2026,12,19))/365');
 fx(Y,'K'+i,'IF(AND(COUNT(D'+i+':J'+i+')=7,LEN(M'+i+')>0),D'+i+'-SUM(E'+i+':I'+i+')+J'+i+',"Unknown")');
 fx(Y,'L'+i,'IF(AND(COUNT(K'+i+',K'+(6+j)+')=2,M'+i+'=M'+(6+j)+'),K'+i+'-K'+(6+j)+',"Unknown")');
 }}
input(Y,'D6:J20',true);input(Y,'M6:M20',true);nf(Y,'C6:L20',num);fill(Y,'K6:L20',fade);
head(Y,22,['Year','Test','ACT / 365','INIT less ALT','INIT less SQ','Status']);
for(let j=0;j<5;j++){let i=j+23;put(Y,'A'+i,2027+j);put(Y,'B'+i,'FCFF');fx(Y,'C'+i,'C'+(j+6));fx(Y,'D'+i,'IF(COUNT(L'+(16+j)+',L'+(11+j)+')=2,L'+(16+j)+'-L'+(11+j)+',"Unknown")');fx(Y,'E'+i,'L'+(16+j));fx(Y,'F'+i,'IF(COUNT(D'+i+':E'+i+')=2,"Review","Pending")')}
nf(Y,'C23:E27',num);
band(Y,'A29:M29','¹  Signed margin change before depreciation and working capital. Permanent loss is negative. Net variable costs and displaced contribution. Count a purchase saving once.',gray,10,ink);
band(Y,'A30:M30','²  Costs, taxes, investment and increases in working capital are positive uses. Enter explicit verified zeros. Match the same proof bundle across all paths within each year.',gray,10,ink);
band(Y,'A31:M31','³  Reconcile EBIT plus depreciation. Re-date any stub, recovery or early spend. Exclude financing and dividends. Separate minority economics and parent distributions. MD01, MD09–13.',gray,10,ink);
band(Y,'A32:M32','No authorized spend or actual benefit. Scenarios gives endpoint coefficients only. Enter independently validated results here after the physical and commercial gates.',gold,10,ink);

wb.recalculate();
console.log((await wb.inspect({kind:'region',sheetId:'Decision',range:'A9:H14',tableMaxRows:6,tableMaxCols:8,maxChars:1200})).ndjson);
console.log(r(K,'A6:D12').values);
for(let [sheetName,range] of [['Decision','A1:H21'],['Controls','A1:G25'],['Cash','A1:M32'],['Suppliers','A1:I10'],['Coverage','A1:K20']]){
 const pic=await wb.render({sheetName,range,scale:0.87,format:'png'});await fs.writeFile(sheetName+'.png',new Uint8Array(await pic.arrayBuffer()));
}
await (await SpreadsheetFile.exportXlsx(wb)).save(dest+'/A3_model.xlsx');

// Exercise only the in-memory copy after saving. No synthetic evidence is written to the output.
const check=(s,a,v)=>{let actual=r(s,a).values[0][0];if(actual!==v)throw Error(a+' expected '+v+' observed '+actual)};
check(Y,'D23','Unknown');check(Y,'C6',377/365);check(D,'H6','Unknown');check(F,'H6',100);check(D,'B10',4000000);
put(C,'B6','UP');put(C,'D6','ENG_UP');put(C,'F6','Substitution');put(C,'B17',1);put(C,'B19',.5);
for(let [k,v] of Object.entries({B6:1000,C6:1,D6:2,E6:1,G6:1000,H6:800,I6:0,J6:0,K6:'Cleared',F13:70,G13:500}))put(A,k,v);
for(let [k,v] of Object.entries({B6:6400,C6:1,D6:.5,E6:.5,F6:.5,G6:.5,H6:.5,I6:100,J6:250,K6:'synthetic'}))put(S,k,v);
wb.recalculate();
check(Q,'D15',2000000);check(Q,'E11',2);check(Q,'E21',4);check(X,'F7',40000);check(X,'G7',0);check(J,'F6',0);check(J,'F7',3600000);
check(A,'D13','Unknown');check(S,'G13',200);check(S,'H13',100);check(S,'I13',50);
for(let [k,dol] of [[6,-10],[11,-4],[16,-3]]){r(Y,'D'+k+':J'+k).values=[[dol,0,0,0,0,0,0]];put(Y,'M'+k,'synthetic')}
put(A,'J13','synthetic');wb.recalculate();check(A,'D13',200);check(A,'H13',70);check(Y,'D23',1);check(Y,'E23',7);put(Y,'M11','other');
put(C,'B6','DN');put(C,'D6','ENG_DN');put(C,'F6','Disruption');wb.recalculate();
check(Y,'D23','Unknown');check(Q,'D15',500000);check(Q,'E11',8);check(X,'G6',0);check(X,'G7',40000);check(X,'G8',0);console.log('After-export checks passed');
