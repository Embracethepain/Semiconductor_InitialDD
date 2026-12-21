import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2], cases=JSON.parse(await fs.readFile(root+'/MODELS/cases.json','utf8')), w=Workbook.create();
const [d,s,g,v,a,q,l,c]=['Decision','Stress','Reversal','Bridge','Annual','Quote','Access','Audit'].map(t=>w.worksheets.add(t));
const col=i=>String.fromCharCode(65+i), rg=(t,x)=>t.getRange(x),val=(t,x,y)=>rg(t,x).values=[[y]],f=(t,x,y)=>rg(t,x).formulas=[['='+y]],line=(t,r,z)=>rg(t,'A'+r+':'+col(z.length-1)+r).values=[z];
const navy='#113451',teal='#006B61',ink='#172F40',cream='#FFF1CA',pale='#E3F3EF',blue='#1646AA',black='#141A1D',white='#FFFFFF';
const num='#,##0.0000;(#,##0.0000);0.0000',pct='0.00%;(0.00%);0.00%',int='#,##0;(#,##0);0',datefmt='dd mmm yy';
const fmt=(t,x,n)=>rg(t,x).setNumberFormat(n),input=(t,x)=>{rg(t,x).format.fill=cream;rg(t,x).format.font.color=blue},ft=(t,x)=>{rg(t,x).format.fill=pale;rg(t,x).format.font.bold=true};
function note(t,r,txt,last='H',color=ink,bg='#F0F5F7',ht=28){let x=rg(t,'A'+r+':'+last+r);x.merge();val(t,'A'+r,txt);x.format.fill=bg;x.format.font={name:'Calibri',size:11,color};x.format.rowHeight=ht;x.format.wrapText=true;x.format.horizontalAlignment='left'}
function hdr(t,r,labels){line(t,r,labels);let x=rg(t,'A'+r+':'+col(labels.length-1)+r);x.format.fill=navy;x.format.font={name:'Calibri',size:10,bold:true,color:white};x.format.rowHeight=32;x.format.wrapText=true}
function init(t,title,sub,widths,rows,last,freeze=5){
 let area=rg(t,'A1:'+col(widths.length-1)+rows);area.format.font={name:'Calibri',size:11,color:black};area.format.rowHeight=18;area.format.verticalAlignment='center';t.showGridLines=false;t.tabColor=t===d?navy:t===s?'#248C83':teal;
 widths.forEach((v,i)=>rg(t,col(i)+'1').format.columnWidth=v);
 note(t,2,title,last,navy,white,30);rg(t,'A2').format.font={name:'Calibri',size:17,bold:true,color:navy};
 note(t,3,sub,last,ink,pale,30);t.freezePanes.freezeRows(freeze)
}
const rt=[.08,.1,.12,.15], dates=['2026-12-19',...rt.map((x,i)=>(2027+i)+'-12-31'),'2031-12-31'].map(k=>Date.parse(k+'T00:00:00Z')/86400000+25569);
init(s,'A6    Conditions for the unit tests','Blue cells are editable tests. Each row describes a separate stress. One unit equals the cash from a full 100-set shortfall after tax. No customer prices are assumed.',[13,30,15,14,14,14,14,12,11,13,12,13,13],36,'L');
hdr(s,5,['Case','Stress','Years at risk','Swap years','S2 years late','S2 good A','Shared test cap','Catch up 0 / 1','K today','Refund in 2028','Floor years','Full penalty','Valid 1 / 0']);
cases.forEach((x,i)=>{let r=i+6;line(s,r,x);f(s,'M'+r,'IF(AND(COUNT(C'+r+':L'+r+')=10,MIN(C'+r+':L'+r+')>=0,C'+r+'<=5,D'+r+'<=5,E'+r+'<=5,F'+r+'<=$C$26,G'+r+'<=$C$25,H'+r+'<=1,J'+r+'<=1,K'+r+'<=5,OR(H'+r+'=0,C'+r+'<5),'+['C','D','E','F','G','H','K'].map(k=>k+r+'=INT('+k+r+')').join(',')+'),1,0)')});
input(s,'C6:L19');fmt(s,'J6:J19',pct);fmt(s,'G6:G19',int);
hdr(s,21,['Rate grid','MD14 sensitivity','8%','10%','12%','15%']);line(s,22,['Nominal CNY','No corporate hurdle',...rt]);fmt(s,'C22:F22',pct);
line(s,23,['Display','Nominal sensitivity']);val(s,'C23',.1);input(s,'C23');fmt(s,'C23',pct);
line(s,24,['Clock','Valuation date',dates[0]]);fmt(s,'C24',datefmt);
line(s,25,['Orders','Synthetic firm sets',10000]);line(s,26,['Deficit','Missing A, surplus B',100]);line(s,27,['Index','Cash per full cohort',1]);line(s,28,['Scale','CNY m test cost',100]);line(s,29,['Dates','t0 and year ends',...dates]);fmt(s,'C29:H29',datefmt);
for(let [i,txt] of ['00-ASM-001/002 and E00.4_PV supply ACT/365, the rate grid and the CNY 100m scale check. Dates stay fixed. Rate must be between 0% and 100%.','A4-ASM-008 and A5b-ASM-004/016 define a synthetic four-color set. Each later year tests a separate non-transferable cohort with one emitter of each color.','A6-ASM-003–008. K is incremental cash paid at inception. A refund applies to K only. Floor cost applies to the unused fraction each year, even after substitution.','One cash unit per 100 recovered sets is a numeraire. The index excludes all unpriced differences. It gives no credit for a stake or for hypothetical cost savings.','S1 tests a swap. S2 tests new scarce-color access. REF moves one receipt from 2028 to 2027. UP-X assumes that the swap cannot renew. DN-N, DN-A and DN-J include minima.'].entries())note(s,31+i,txt,'L');
init(a,'E6.1    Annual delivery and cash ledger','All stresses use one calculation per cohort. Quantities are synthetic approved sets or emitters. Cash is in normalized units relative to S0. Negative cash is an outflow.',[12,16,9,10,11,11,11,11,10,11,11,11,11,11,12,13,12,12,11,11,11,12,12,12,12,12],90,'L');
hdr(a,5,['Case','Cash date','t','Orders','A','B','C or D each','Other cap¹','Swap','New A','S0 sets','S1 sets','S2 sets','S1 cash','S2 cash','S1 reversal','S2 reversal','Outlay','Refund','Unused cost','S0 Δ','S1 Δ','S2 Δ','S2 – S1','DF','Cum. S2']);
for(let [i,x] of cases.entries()){
 let k=i+6, link=z=>'Stress!$'+z+'$'+k;
 for(let j=0;j<6;j++){
 let r=6+i*6+j,b=z=>z+r;
 let ff=[link('A'),'Stress!$'+col(2+j)+'$29','YEAR(B'+r+')-YEAR(Stress!$C$24)','IF(AND(C'+r+'>0,C'+r+'<='+link('C')+'),Stress!$C$25,0)','MAX(0,D'+r+'-Stress!$C$26)','IF(D'+r+'>0,D'+r+'+Stress!$C$26,0)','D'+r,'MIN(D'+r+','+link('G')+')','IF(C'+r+'<='+link('D')+',MAX(0,F'+r+'-G'+r+'),0)','IF(AND(D'+r+'>0,C'+r+'>'+link('E')+'),'+link('F')+',0)','MIN(D'+r+':H'+r+')','MIN(D'+r+',E'+r+'+I'+r+',F'+r+'-I'+r+',G'+r+',H'+r+')','MIN(D'+r+',E'+r+'+J'+r+',F'+r+':H'+r+')','(L'+r+'-K'+r+')/Stress!$C$26*Stress!$C$27','(M'+r+'-K'+r+')/Stress!$C$26*Stress!$C$27',j?'-N'+(r-1)+'*'+link('H'):'0',j?'-O'+(r-1)+'*'+link('H'):'0',j?'0':'-'+link('I'),j===2?link('I')+'*'+link('J'):'0','IF(AND(C'+r+'>0,C'+r+'<='+link('K')+'),-(1-O'+r+'/Stress!$C$27)*'+link('L')+',0)','0','N'+r+'+P'+r,'O'+r+'+Q'+r+'+SUM(R'+r+':T'+r+')','W'+r+'-V'+r,'(1+Stress!$C$23)^(-((B'+r+'-Stress!$C$24)/365))','SUM(W$'+(r-j)+':W'+r+')'];
 rg(a,'A'+r+':Z'+r).formulas=[ff.map(v=>'='+v)];if(i%2===0)rg(a,'A'+r+':Z'+r).format.fill='#F0F6F8'
 }}
fmt(a,'B6:B89',datefmt);fmt(a,'D6:M89',int);fmt(a,'N6:Z89',num);rg(a,'A6:B89').format.font.color=teal;
note(a,90,'¹ DSP and assembly match active orders in the test. The additional ceiling is final test. An inactive cohort has zero exposed orders only.','M');
init(d,'Laser supply economics    /    Defer new commitments','A6 v001     •     19 December 2026     •     No structure released. Actual S1 and S2 NPVs, capital and liquidity remain unknown. The table shows conditional arithmetic only.',[12,30,11,11,11,12,14,12,12,12,13],33,'K');
line(d,4,['Rate']);f(d,'B4','Stress!C23');fmt(d,'B4',pct);
hdr(d,5,['Case','Unit test','S0 Δ','S1 Δ','S2 Δ','S2 – S1','S2 vs better','Initial K','Peak S2¹','Unused PV','K tie²']);
cases.forEach((z,i)=>{let r=i+6,b=6+6*i,e=b+5,range=x=>'Annual!'+x+b+':'+x+e,p=x=>'SUMPRODUCT('+range(x)+','+range('Y')+')',active='AND(Stress!M'+r+'=1,ISNUMBER(Stress!$C$23),Stress!$C$23>=0,Stress!$C$23<=1)';
let fs=['Stress!A'+r,'Stress!B'+r,p('U'),p('V'),p('W'),'E'+r+'-D'+r,'MIN(E'+r+',F'+r+')','Stress!I'+r,'MAX(0,-MIN('+range('Z')+'))',p('T'),'IF(G'+r+'+H'+r+'-'+p('S')+'<=0,"None",(G'+r+'+H'+r+'-'+p('S')+')/(1-Stress!J'+r+'*Annual!Y'+(b+2)+'))'];
rg(d,'A'+r+':K'+r).formulas=[fs.map((x,h)=>'='+(h<2?x:'IF('+active+','+x+',"Check")'))]});
fmt(d,'C6:K19',num);ft(d,'G6:G19');rg(d,'A6:B19').format.font.color=teal;
for(let [i,txt] of ['S0 includes current arrangements. S1 tests a new exchange. S2 adds scarce-color supply. Read each figure per one full year of net cash benefit, before omitted terms.','¹ Peak is the deepest cumulative annual S2 cash deficit relative to S0. Treasury must clear weekly and monthly troughs separately. ² Pay strictly below the tie, including refunds.','Timing only reverses the earlier receipt in 2028. Matched recurring access removes the case for an extra supply premium. Test UP-X only if the cheaper alternative really expires.','E6.2 appears on Bridge. E6.3 on Reversal separates gross S2 output from S2-only gains. The blank Quote and Access schedules are separate from all synthetic values.'].entries())note(d,21+i,txt,'K');
hdr(d,26,['Path','Transaction evidence','NPV Δ','Status']);for(let j=0;j<3;j++){line(d,27+j,['S'+j,['Current plan','Best feasible contract','Differentiated right'][j]]);f(d,'C'+(27+j),j?'Quote!'+(j===1?'C':'D')+'8':'0');val(d,'D'+(27+j),j?'Held':'Baseline')}
note(d,31,'Source basis     MD01–18, A6-CLM-001–012, A6-ASM-001–008. Investment cash is separate from group operating cash. No forecast, probability, treasury limit or approved hurdle.','K');
init(v,'E6.2    What a one-year acceleration is worth','Reference test. Signed annual differences in cash units and discounted values at the selected rate. Baseline is zero by definition. Every unpriced commercial term remains outside this comparison.',[30,15,15,15,15,15,15,15,15],27,'I');
hdr(v,5,['Driver','19 Dec 26','2027','2028','2029','2030','2031','PV','Running PV']);
line(v,6,['Discount factor']);for(let j=0;j<6;j++)f(v,col(1+j)+6,'Annual!Y'+(6+j));
let runs=[[7,'S1 exchange',[['Receipt','N'],['Later sale reversed','P']]],[12,'S2 added supply',[['Receipt','O'],['Later sale reversed','Q'],['At-risk capital','R'],['Refund','S'],['Unused minimum','T']]]];
for(let [r,name,items] of runs){note(v,r,name+' versus S0','I',white,teal,21);for(let [i,[lab,ox]] of items.entries()){let n=r+1+i;val(v,'A'+n,lab);for(let j=0;j<6;j++)f(v,col(j+1)+n,'Annual!'+ox+(j+6));f(v,'H'+n,'SUMPRODUCT(B'+n+':G'+n+',$B$6:$G$6)');f(v,'I'+n,'SUM(H$'+(r+1)+':H'+n+')')}
let n=r+items.length+1;val(v,'A'+n,name+' total');for(let z of 'BCDEFGH')f(v,z+n,'SUM('+z+(r+1)+':'+z+(n-1)+')');ft(v,'A'+n+':I'+n)}
val(v,'A20','S2 less S1');for(let z of 'BCDEFGH')f(v,z+20,z+'18-'+z+'10');ft(v,'A20:I20');fmt(v,'B6:I20',num);
note(v,22,'Timing creates a small gain against S0. Equal delivery under S1 and S2 removes that gain from the ownership comparison. K is an incremental test outlay, with no attributed equity proceeds.','I');
val(v,'A24','Stress inputs');f(v,'B24','IF(ISNUMBER(Decision!D6),"Valid","Check inputs")');
init(g,'E6.3    How much supply must be unique to S2?','Each cell shows S2 less S1 in cash units at the selected rate. S1 fills 100 sets once in 2027. S2 pays one unit now and receives the indicated output each exposed year. Timing gains are excluded.',[21,16,15,15,15,15,16,15],36,'H');
hdr(g,5,['As of','Day count','PV factor','Cumul. DF','Tie share','Min. sets','Annual¹','S2 delay²']);
for(let j=0;j<5;j++){let r=6+j;f(g,'A'+r,'Stress!'+col(j+3)+'29');f(g,'B'+r,'A'+r+'-Stress!$C$24');f(g,'C'+r,'(1+Stress!$C$23)^(-B'+r+'/365)');f(g,'D'+r,'SUM(C$6:C'+r+')');f(g,'E'+r,'(Stress!$C$27+$C$6)/D'+r);f(g,'F'+r,'INT(E'+r+'*Stress!$C$26)+1');f(g,'G'+r,'Stress!$C$28/D'+r);f(g,'H'+r,'SUM(C'+r+':C$10)-$C$6-Stress!$C$27')}
fmt(g,'A6:A10',datefmt);fmt(g,'C6:D10',num);fmt(g,'E6:E10',pct);fmt(g,'G6:H10',num);
hdr(g,12,['Gross sets / year','1 year','2 years','3 years','4 years','5 years','Test size','Rate']);f(g,'G13','Stress!C26');f(g,'H13','Stress!C23');fmt(g,'H13',pct);
[0,25,50,51,75,100].forEach((n,i)=>{let r=i+13;val(g,'A'+r,n);for(let j=0;j<5;j++)f(g,col(j+1)+r,'$A'+r+'/$G$13*$D'+(6+j)+'-$C$6-Stress!$C$27')});fmt(g,'B13:F18',num);
rg(g,'B13:F18').conditionalFormats.add('cellIs',{operator:'greaterThan',formula:0,format:{fill:pale,font:{bold:true,color:teal}}});
note(g,20,'¹ CNY m of level annual net cash to recover CNY 100m against an otherwise equal alternative. ² S2 less S1 if first receipt falls in that row and sales continue through 2031.','H');
note(g,21,'The minimum is the first whole set above parity. Above 100 is impossible here. Extra sets must be qualified, allocated and deliverable after all other constraints.','H');
hdr(g,23,['Rate','2027','2028','2029','2030','2031','Annual¹','Min. sets']);
rt.forEach((x,i)=>{let r=i+24;f(g,'A'+r,'Stress!'+col(2+i)+'22');for(let j=0;j<5;j++)f(g,col(j+1)+r,'(1+$A'+r+')^(-$B$'+(6+j)+'/365)');f(g,'G'+r,'Stress!$C$28/SUM(B'+r+':F'+r+')');f(g,'H'+r,'INT((1+B'+r+')/SUM(B'+r+':F'+r+')*Stress!$C$26)+1')});
fmt(g,'A24:A27',pct);fmt(g,'B24:G27',num);note(g,29,'The rate table shows discount factors. Compare gross S2 sets here with the separate net-extra grid in E6.3_grid.csv. The latter already deducts S1 output.','H');

init(l,'Eligibility    /    External evidence required','Blank means unknown. Enter 1 only when documented, 0 on failure. Use the weakest downside across the three paths and all required stress cases. Record review references beside each gate.',[34,16,16,16,17,17,17,17],90,'H');
hdr(l,5,['Evidence required','0 or 1','Record ID','Reviewer','Date','Scope','Owner','Version']);
let gates=['GA2 release and cohort key','Order, margin and residual','Same lots and priority rights','Customer release by deadline','Proof of both comparators','R1–R9 and legal approvals','No B overlap or circular rebates','Tax, FX and cash timing signed','Recovery, expiry and tail cleared','Worst case within loss authority','No intraperiod liquidity breach','Supplier economics reconciled'];
gates.forEach((v,i)=>{val(l,'A'+(6+i),v)});input(l,'B6:H17');fmt(l,'E6:E17',datefmt);
val(l,'A19','All tests including liquidity');f(l,'B19','IF(AND(COUNTIFS(B6:B17,1)=12,COUNTA(C6:H17)=72,COUNT(B22:B34)=13,COUNTA(C22:C34)=13,COUNT(F22:F82)=61,COUNTA(G22:G82)=61,MIN(B22:B34)>=0,MIN(F22:F82)>=0),"Complete","Hold")');
hdr(l,21,['Payer week ending','Surplus¹','Record','','Month end','Surplus¹','Record','']);
for(let i=0;i<61;i++){let r=i+22;if(i<13)f(l,'A'+r,'Stress!$C$24+'+7*(i+1));f(l,'E'+r,'DATE(YEAR(Stress!$C$24),MONTH(Stress!$C$24)+'+(i+1)+',0)')}
input(l,'B22:C34');input(l,'F22:G82');fmt(l,'A22:A34',datefmt);fmt(l,'E22:E82',datefmt);fmt(l,'B22:B34',num);fmt(l,'F22:F82',num);
note(l,84,'¹ Enter minimum CNY m after lawful transfers, committed payments, stressed path cash and local liquidity floor. Include t0 in week one. Verify from the source ledger.','H');
note(l,85,'Use the tightest balance inside each interval. A positive year-end balance cannot cure an earlier deficit. Extend the horizon on all paths before considering a tail liability.','H');
init(q,'E6.1    Transaction worksheet    /    No priced case','One validated cohort and market state per copy. Amber inputs require records, including for any zero. Use nominal CNY m except where shown. Apply costs as positive amounts and retain signed changes.',[36,15,15,15,15,15,15,40],144,'H');
hdr(q,5,['External evidence','Access','S1 vs S0','S2 vs S0','S2 vs S1','Lower edge','K tie¹','Basis']);
val(q,'A6','Proof and cash complete');f(q,'B6','IF(AND(Access!B19="Complete",COUNT(B46:G46,B82:G82,B118:G118,B127:G127)=24,ISNUMBER(B10),B10>=0,ISNUMBER(Stress!C23),Stress!C23>=0,Stress!C23<=1,ISNUMBER(B11),B11>=0,ISNUMBER(B12),B12>=0),"Ready","Hold")');
val(q,'A8','Conditional net PV');f(q,'B8','B6');f(q,'C8','IF(B6="Ready",SUMPRODUCT(B82:G82,B14:G14)-SUMPRODUCT(B46:G46,B14:G14),"Unknown")');
f(q,'D8','IF(B6="Ready",SUMPRODUCT(B118:G118,B14:G14)-SUMPRODUCT(B46:G46,B14:G14)+SUMPRODUCT(B127:G127,B128:G128)-B11,"Unknown")');
f(q,'E8','IF(B6="Ready",D8-C8,"Unknown")');f(q,'F8','IF(B6="Ready",MIN(D8,E8),"Unknown")');f(q,'G8','IF(B6="Ready",IF(F8+B11>0,F8+B11,"None"),"Withheld")');val(q,'H8','¹ Fixed independent fee only.');ft(q,'A8:H8');fmt(q,'C8:G8',num);
line(q,10,['Investor discount rate']);line(q,11,['S2 extra fee at t0, net of tax']);line(q,12,['Opening operating WC, common']);input(q,'B10:B12');fmt(q,'B10',pct);
val(q,'A13','Cash dates');val(q,'A14','Operating factor');for(let j=0;j<6;j++){let z=col(j+1);f(q,z+13,'Stress!'+col(j+2)+'29');f(q,z+14,'(1+Stress!$C$23)^(-('+z+'13-$B$13)/365)')};fmt(q,'B13:G13',datefmt);fmt(q,'B14:G14',num);
let labels=['Firm accepted demand, modules','DSP capacity, modules','Assembly limit, modules','Final test slots, modules','Eligible complete sets¹','Billed and accepted modules','Net ASP, CNY per module','Variable cost, CNY per module','Displaced contribution','Net mix or procurement savings','Avoided distinct incident expense','Separate technology cash benefit','Later sale reversal, pre-tax','Development and qualification','Procurement premium','Reservation and unused minimum','Integration and setup','Ongoing, warranty and service','Exit and stranded cash costs','Depreciation and amortization','Cash tax, unlevered','Cash capital expenditure','Other operating investment','Closing operating working capital','Working capital increase²','Verified net recovery','Contribution before D&A','EBIT','Valid row set','Group FCFF'];
let notes=['Order net of prior claims','Same order and period','Same order and period','Same order and period','Use matched lot records','Lesser of all five ceilings','Net of rebates and returns','Include standard laser once','Exclude allocated overhead','Only if outside unit cost','Separate charge, no lost margin','Exclude yield already in units','Only if absent in later volume','No duplicate capitalized spend','All affected purchases','Net incremental, avoid overlap','Include transaction costs','No allocated costs','Cash only, no write-off','Deduct and add back once','Entity with vs without','After payable timing','Exclude equity and advances','AR, stock, advances less AP','Remove noncash impairment','Exclude WC and equity recovery','Sales net of variable, displacement','After operating costs and D&A','All periods need source numbers','Excludes standalone stake'];
for(let m=0;m<3;m++){
 let h=16+36*m;
 note(q,h,['S0    Forward commitments and credible plans','S1    Best executable contract or development alternative','S2    New differentiated right before separate fee and stake'][m],'H',white,teal,21);
 labels.forEach((x,i)=>{val(q,'A'+(h+1+i),x);val(q,'H'+(h+1+i),notes[i])});fmt(q,'B'+(h+1)+':G'+(h+30),num);fmt(q,'B'+(h+1)+':G'+(h+6),int);
 for(let [i,j] of [[1,5],[7,24],[26,26]])input(q,'B'+(h+i)+':G'+(h+j));
 for(let j=0;j<6;j++){let z=col(j+1),t=i=>z+(h+i),p=i=>col(j)+(h+i);
 f(q,t(6),'IF(COUNT('+t(1)+':'+t(5)+')=5,MIN('+t(1)+':'+t(5)+'),"Unknown")');
 f(q,t(25),'IF(COUNT('+t(24)+','+(j?p(24):'$B$12')+')=2,'+t(24)+'-'+(j?p(24):'$B$12')+'+'+t(32)+',"Unknown")');
 f(q,t(27),'IF(COUNT('+t(6)+':'+t(9)+')=4,'+t(6)+'*('+t(7)+'-'+t(8)+')/1000000-'+t(9)+',"Unknown")');
 f(q,t(28),'IF(COUNT('+t(10)+':'+t(20)+','+t(27)+')=12,'+t(27)+'+SUM('+t(10)+':'+t(12)+')-SUM('+t(13)+':'+t(20)+'),"Unknown")');
 f(q,t(29),'IF(AND(COUNT('+t(1)+':'+t(28)+')=28,MIN('+t(1)+':'+t(5)+')>=0,ISNUMBER('+t(32)+'),'+t(32)+'>=0,MIN('+t(13)+':'+t(20)+')>=0,MIN('+t(22)+':'+t(23)+')>=0),1,0)');
 f(q,t(30),'IF('+t(29)+'=1,'+t(28)+'+'+t(20)+'-SUM('+t(21)+':'+t(23)+')-'+t(25)+'+'+t(26)+',"Unknown")')}
 val(q,'A'+(h+32),'² WC loss added to change');input(q,'B'+(h+32)+':G'+(h+32));ft(q,'A'+(h+30)+':G'+(h+30));note(q,h+33,'¹ Use matched before-and-after sets after prior claims, net yield, partial inventory and customer approval. Carry actual residual stock forward. Enter only confirmed executable coverage.','H');
}
note(q,122,'S2    Minority investor cash only. No consolidation of supplier earnings or terminal multiple.','H',white,teal,20);
['Subscription and follow-on calls','Net distributions','Net sale proceeds','Separate investor expenses','Investor cash','Investor factor'].forEach((x,i)=>val(q,'A'+(123+i),x));input(q,'B123:G126');
for(let z of 'BCDEFG'){f(q,z+127,'IF(AND(COUNT('+z+'123:'+z+'126)=4,MIN('+z+'123:'+z+'126)>=0),'+z+'124+'+z+'125-'+z+'123-'+z+'126,"Unknown")');f(q,z+128,'IF(ISNUMBER($B$10),(1+$B$10)^(-('+z+'13-$B$13)/365),"Unknown")')};
fmt(q,'B123:G128',num);ft(q,'A127:G127');
note(q,130,'Use an approved rate for investor cash. If no stake is in scope, enter documented zeros for that schedule and its unused rate. Put the independent S2 fee in B11 only. Recompute linked terms outside the fee shortcut.','H');
note(q,131,'Attribution excludes supplier EBITDA, borrower interest, intercompany transfers and B-workstream margin. Validate remit dates separately. Unknown inputs block comparisons.','H');
init(c,'Audit    /    Independent identities','A valid row returns zero within rounding. The last column checks whether the scenario inputs are valid. Technical eligibility and cash availability remain separate.',[18,19,19,19,19,19,19],25,'G');
hdr(c,5,['Case','Delta residual','S1 direct PV gap','S2 direct PV gap','Cash tie','Max sets over cap','Valid inputs']);
cases.forEach((x,i)=>{let r=6+i,b=6+6*i,e=b+5,ra=k=>'Annual!'+k+b+':'+k+e,p=k=>'SUMPRODUCT('+ra(k)+','+ra('Y')+')';let vals=['Stress!A'+r,'Decision!F'+r+'-('+p('X')+')','Decision!D'+r+'-'+p('N')+'-'+p('P'),'Decision!E'+r+'-'+['O','Q','R','S','T'].map(p).join('-'),'Annual!Z'+e+'-SUM('+ra('W')+')','MAX(0,MAX('+ra('L')+','+ra('M')+')-Stress!G'+r+')','Stress!M'+r];rg(c,'A'+r+':G'+r).formulas=[vals.map((b,j)=>'='+(j>0&&j<6?'IF(ISNUMBER(Decision!F'+r+'),ROUND('+b+',9),"Invalid")':b))]});
line(c,21,['S1 bridge']);f(c,'B21','IF(ISNUMBER(Decision!D6),ROUND(Bridge!H10-Decision!D6,9),"Invalid")');line(c,22,['S2 bridge']);f(c,'B22','IF(ISNUMBER(Decision!E6),ROUND(Bridge!H18-Decision!E6,9),"Invalid")');
rg(c,'B6:F19').conditionalFormats.add('cellIs',{operator:'notEqual',formula:0,format:{fill:'#FFDCBE'}});

for(let j of [0,1,2,3,4,5]){
 let z=col(j+1);
 for(let [i,label] of ['S1 less S0, operating','S2 less S0, operating net of fee','S2 less S0, investor','S2 less S1, total nominal','S2 less S1, discounted'].entries())val(q,'A'+(134+i),label);
 for(let [i,row] of [(z+'82-'+z+'46'),(z+'118-'+z+'46'+(j?'':'-$B$11')),z+'127',z+'135+'+z+'136-'+z+'134','('+z+'135-'+z+'134)*'+z+'14+'+z+'136*'+z+'128'].entries())f(q,z+(134+i),'IF($B$6="Ready",'+row+',"Unknown")')
}
note(q,133,'Annual differences after external evidence and all cash fields are complete','H',white,teal,20);fmt(q,'B134:G138',num);ft(q,'A138:G138');
if(process.env.TEST==='1'){
 let assert=(t,x,n)=>{w.recalculate();let k=rg(t,x).values[0][0];if(typeof n==='number'?typeof k!=='number'||Math.abs(k-n)>1e-7:k!==n)throw new Error(x+' '+k+' expected '+n);console.log(x,k)};
 assert(q,'B6','Hold');assert(d,'F8',1.87193021385);val(s,'F8',50);assert(d,'F8',-.01715826529);val(s,'F8',null);assert(d,'F8','Check');val(s,'F8',0);assert(d,'F8',-1.90624674443);
 for(let j=6;j<=17;j++)line(l,j,['Test',1,'ID','QA',46000,'S','T','v1']);
 for(let i=22;i<=82;i++){if(i<35){val(l,'B'+i,0);val(l,'C'+i,'ID')}val(l,'F'+i,0);val(l,'G'+i,'ID')}
 for(let r of [10,11,12])val(q,'B'+r,0);
 for(let z of 'BCDEFG'){
  for(let b of [16,52,88])for(let i of [1,2,3,4,5,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,26,32])val(q,z+(b+i),0);
  for(let r of [123,124,125,126])val(q,z+r,0)
 }
 assert(q,'B6','Ready');assert(q,'F8',0);assert(q,'G8','None');val(q,'C98',1);val(q,'B11',.5);assert(q,'F8',.40624674443);assert(q,'G8',.90624674443);
 val(l,'F82',-1);assert(q,'B6','Hold');val(l,'F82',0);val(l,'B25',-1);assert(q,'B6','Hold');val(l,'B25',0);val(q,'G126',null);assert(q,'B6','Hold');console.log('PASS');process.exit(0);
}
w.recalculate();
for(let [n,ran] of [['Decision','A2:K19'],['Stress','A2:M19'],['Reversal','A2:H27'],['Bridge','A2:I20'],['Annual','A2:Z13'],['Quote','A2:H24'],['Access','A2:H23'],['Audit','A2:G22']]){
 let s=w.worksheets.getItem(n);await fs.writeFile(n+'.png',new Uint8Array(await(await w.render({sheetName:n,range:ran,scale:0.87,format:'png'})).arrayBuffer()));
}
console.log((await w.inspect({kind:'table',range:'Decision!C6:K8',include:'values,formulas',tableMaxRows:3,tableMaxCols:9})).ndjson.slice(0,750));
console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10}})).ndjson.slice(0,480));
await (await SpreadsheetFile.exportXlsx(w)).save('A6_Economics.xlsx');await fs.copyFile('A6_Economics.xlsx',root+'/A6_Economics.xlsx');
