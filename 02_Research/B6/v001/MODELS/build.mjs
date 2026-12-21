import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2],data=JSON.parse(await fs.readFile(root+'/MODELS/bookdata.json','utf8')),book=Workbook.create();
const [O,C,T,L,A,V,P,Q]=['Decision','Controls','Threshold','Architecture','Cash','Comparison','Population','Checks'].map(n=>book.worksheets.add(n));
const col=i=>String.fromCharCode(i+65),R=(s,r)=>s.getRange(r),val=(s,r,t)=>{R(s,r).values=[[t]]},fx=(s,r,f)=>{R(s,r).formulas=[['='+f]]},row=(s,i,arr)=>{R(s,'A'+i+':'+col(arr.length-1)+i).values=[arr]},style=(s,r,bg,fg,bold=false,sz=10)=>{let a=R(s,r);if(bg)a.format.fill=bg;a.format.font={name:'Calibri',size:sz,color:fg,bold}},fmt=(s,r,f)=>{R(s,r).format.numberFormat=f};
const navy='#12304B',teal='#076D67',blue='#1158AF',ink='#193345',ice='#EBF4F4',warm='#FFF2D8',paper='#F3F6F9',pale='#E8F3FF',red='#8E3B23',num='#,##0.000;(#,##0.000);0.000',pct='0.0%;(0.0%);0.0%',int='#,##0;(#,##0);0';
const fill=(s,r)=>style(s,r,pale,blue),wide=(s,r,text,bg=paper,fg=ink,bold=false,sz=10)=>{s.mergeCells(r);val(s,r.split(':')[0],text);style(s,r,bg,fg,bold,sz)},bar=(s,i,title,last='H')=>wide(s,'A'+i+':'+last+i,title,navy,'#FFFFFF',true,11),hdr=(s,i,ar)=>{row(s,i,ar);style(s,'A'+i+':'+col(ar.length-1)+i,teal,'#FFFFFF',true);R(s,'A'+i+':'+col(ar.length-1)+i).format.rowHeight=24},accent=(s,r)=>style(s,r,ice,teal,true);
function page(s,title,note,widths,n,freeze=4){
 let last=col(widths.length-1),a='A1:'+last+n;s.showGridLines=false;style(s,a,'#FFFFFF',ink);let g=R(s,a);g.format.rowHeight=19;g.format.verticalAlignment='center';widths.forEach((w,i)=>R(s,col(i)+'1:'+col(i)+n).format.columnWidth=w);
 wide(s,'A1:'+last+'1',title,'#FFFFFF',navy,true,16);R(s,'A1').format.rowHeight=33;wide(s,'A2:'+last+'2',note,warm,red,true);R(s,'A2').format.rowHeight=25;
 if(s!==C){val(s,'A3','Cash timing case');fx(s,'B3','Controls!B16');style(s,'A3:B3',ice,teal,true)}
 s.freezePanes.freezeRows(freeze)
}
page(O,'International connectivity   /   Defer a separate sales effort','B6  •  v001  /  Provisional as of 19 Dec 2026     |     No G09 approvals. Customer economics remain unknown.',[29,16,16,16,16,16,16,16],30);
page(C,'Inputs   /   Conditional tests','Blue cells drive a scale test only. Enter 1–4 in B5. Customer data never flow from the reference example.',[34,17,18,19,19,19,19,19],30);
page(T,'Cash needed to recover entry cost','E11.3    /    Group CNY m, unlevered. End-of-year cash through 2031. No terminal value. Zero in an inactive test year is explicit.',[30,15,15,15,15,15,16,17],38);
page(L,'From directional demand to equipped positions','E11.1    /    Static engineering tests only. One row per transparent span design. No project assignments or implicit rollouts.',[21,13,13,13,13,12,12,12,12,13,12,14],27);
page(A,'Annual path economics   /   One matched service, one SKU per path','E11.2    /    Empty input cells mean unknown. Repeat per SKU before adding common costs once. No account is admitted.',[39,14,14,14,14,14,14,14,14,49],248,5);
page(V,'Compare whole paths   /   Matched service only','No model can be ranked without documented feasibility for every candidate. A positive result must clear M0 and the best other feasible path.',[30,16,16,16,16,16,16,16,16],46);
page(P,'Purchase register   /   45 distinct tests','The PMO proposal remains pending. Scope exclusions apply only to the tested route. See E11.1_population.csv for reasons and inherited evidence.',[23,46,16,16,15,16,14,14],53);
page(Q,'Integrity checks   /   Evidence and calculations','Arithmetic passes do not establish an order or release a model. See E11.4_data.csv for the independent tests.',[34,20,20,18,19,19,18],29);
const setCtl=(i,name,x,note,fr)=>{val(C,'A'+i,name);if(x!==null)val(C,'B'+i,x);wide(C,'C'+i+':H'+i,note,i%2?paper:'#FFFFFF');if(fr)fmt(C,'B'+i,fr)};
bar(C,4,'01   /   Timing and reference inputs');
setCtl(5,'Case number',2,'1  DN  •  2  REF  •  3  UP  •  4  FAIL     /     Cash timing only. No weights.');
R(C,'B5').dataValidation={rule:{type:'whole',operator:'between',formula1:1,formula2:4}};
setCtl(6,'Annual nominal CNY rate',.10,'MD14  /  8%, 10%, 12%, 15% sensitivity. No board rate.',pct);
setCtl(7,'Incremental cost at t0  /  CNY m',1,'B6-ASM-003  /  Cost normalization for a single comparison. No budget.',num);
setCtl(8,'Buyer example  /  USD per pair',1000,'B6-SRC-002  /  GBC Photonics 400G OpenZR+ pair. No supplier quote.',int);
setCtl(9,'CNY per USD',6.70269,'B6-SRC-003  /  RTHK onshore close 18 Dec 2026 held flat. Stress ±10%.','0.00000');
setCtl(10,'Distinct links per active year',100,'Test denominator. One 400G path, two new plugs. Annual repetition is hypothetical.',int);
setCtl(11,'Net new pairs captured',.5,'One diagnostic axis, after technical fit, access, M0 and acceptance.',pct);
setCtl(12,'Cash retained per won pair',1,'Share of end price left after every non-entry outflow. 100% is a limiting case.',pct);
fill(C,'B5:B12');
setCtl(13,'First year-end receipt',null,'DN 2029   /   REF 2028   /   UP 2027   /   FAIL no receipt');
setCtl(14,'Reference CNY per pair',null,'This is a third-party hardware comparison. It excludes any service premium.','#,##0.00');
setCtl(15,'Cash per active year  /  CNY m',null,'Index only. Whole pairs required. The failure branch earns no receipts.',num);
setCtl(16,'Active case',null,'Cash schedules need a separate matching data stamp. Changing case invalidates stale inputs.');
setCtl(17,'Valuation date',null,'MD01  /  ACT/365 fixed. Explicit t0.','dd mmm yyyy');fx(C,'B17','DATE(2026,12,19)');
fx(C,'B16','IF(AND(ISNUMBER(B5),B5>=1,B5<=4,B5=INT(B5)),CHOOSE(B5,"DN","REF","UP","FAIL"),"Check")');
fx(C,'B13','IF(B16="Check","Check",CHOOSE(B5,2029,2028,2027,"None"))');
fx(C,'B14','IF(AND(COUNT(B8:B9)=2,MIN(B8:B9)>0),B8*B9,"Check")');
fx(C,'B15','IF(AND(B18="Valid",ISNUMBER(B14)),IF(B16="FAIL",0,B10*B11*B12*B14/1000000),"Check")');
setCtl(18,'Control range',null,'K, FX and price positive. Capture and cash fraction 0–100%. Whole positions.');
fx(C,'B18','IF(AND(COUNT(B5:B12)=8,B16<>"Check",MIN(B6:B10)>0,MAX(B11:B12)<=1,MIN(B11:B12)>=0,B10=INT(B10),ABS(B10*B11-ROUND(B10*B11,0))<0.0000001),"Valid","Check")');accent(C,'B13:B18');
bar(C,20,'02   /   Reported scale and commercial terms    •    contextual only');
[['9M 2026 revenue',69547.05772209,'S034  /  p. 10 • Group CNY m'],['9M 2026 operating cash',8008.44419449,'S034  /  p. 13 • Group CNY m'],['9M 2026 asset cash purchases',9160.87556449,'S034  /  p. 13 • Group CNY m. Includes intangibles and other long-term assets.'],['9M 2026 selling expense',231.23792156,'S034  /  p. 10 • Group CNY m. No cost allocation.'],['Q1 2026 Customer D',1401,'H82  /  p. 184 • CNY m, rounded, end use unknown'],['Q1 2026 distributor sales',288.5,'H82  /  p. 181 • CNY m, rounded'],['Direct credit, high end in days',75,'H82  /  p. 181 • Typical 30–75 days from invoice.'],['Reseller credit, high end in days',100,'H82  /  p. 182 • Typical 30–100 days from receipt of invoice.']].forEach(([a,b,c],i)=>setCtl(i+21,a,b,c,i<6?num:int));
wide(C,'A30:H30','Evidence IDs resolve in SOURCES.csv. Model assumptions and missing values resolve in ASSUMPTIONS.csv.',ice,teal);
bar(T,4,'01   /   Dated cash test    •    hypothetical incremental receipts against a single comparator');
hdr(T,5,['Period ending','t0','2027','2028','2029','2030','2031','Total']);
const labels=['Cash date','ACT days from t0','PV of one CNY','Receipt year active','Incremental receipt','Entry spend (outflow)','Free cash flow','Discounted flow','Cumulative cash','Active PV factor'];
labels.forEach((v,i)=>val(T,'A'+(6+i),v));fmt(T,'B6:G6','dd mmm yy');fmt(T,'B8:H15',num);fmt(T,'B9:G9',int);
for(let j=1;j<=6;j++){let c=col(j),p=col(j-1);fx(T,c+6,j===1?'Controls!B17':'DATE('+c+'5,12,31)');fx(T,c+7,c+'6-$B$6');let list=['1/(1+Controls!$B$6)^('+c+'7/365)','IF(AND(ISNUMBER(Controls!$B$13),YEAR('+c+'6)>=Controls!$B$13),1,0)',c+'9*Controls!$B$15',j===1?'Controls!$B$7':'0',c+'10-'+c+'11',c+'12*'+c+'8',(j===1?'':p+'14+')+c+'12',c+'9*'+c+'8'];list.forEach((f,i)=>fx(T,c+(8+i),'IF(Controls!$B$18="Valid",'+f+',"Check")'))}
for(let i of [10,11,12,13,15])fx(T,'H'+i,'IF(COUNT(B'+i+':G'+i+')=6,SUM(B'+i+':G'+i+'),"Check")');
accent(T,'A13:H13');accent(T,'A15:H15');
bar(T,17,'02   /   Annual net cash at parity by first receipt    •    CNY m for the same entry spend');
hdr(T,18,['First cash year',2027,2028,2029,2030,2031,'Selected','Pairs¹']);
[.08,.1,.12,.15].forEach((r,j)=>{let i=19+j;val(T,'A'+i,r);fmt(T,'A'+i,pct);for(let n=1;n<6;n++){let d=Array.from({length:6-n},(_,k)=>'1/(1+$A'+i+')^('+col(k+n+1)+'$7/365)').join('+');fx(T,col(n)+i,'IF(Controls!$B$18="Valid",Controls!$B$7/('+d+'),"Check")')}fx(T,'G'+i,'IF(Controls!B18<>"Valid","Check",IF(Controls!B16="FAIL","None",INDEX(B'+i+':F'+i+',1,Controls!B13-2026)))');fx(T,'H'+i,'IF(ISNUMBER(G'+i+'),INT(G'+i+'*1000000/Controls!B14)+1,"None")')});fmt(T,'B19:G22',num);accent(T,'G19:H22');
wide(T,'A23:H23','¹ Strict minimum whole annual pairs at full buyer reference retained. This deliberately ignores all outflows after entry.',paper);
bar(T,25,'03   /   NPV in CNY m    •    columns show net new capture, rows show cash retained per pair');
hdr(T,26,['Cash fraction  /  Capture',0,.1,.25,.5,.75,1,'Cash / pair']);fmt(T,'B26:G26','0%');
[0,.1,.25,.5,.75,1].forEach((x,j)=>{let i=j+27;val(T,'A'+i,x);fx(T,'H'+i,'IF(Controls!B18="Valid",Controls!$B$14*A'+i+',"Check")');for(let k=1;k<7;k++)fx(T,col(k)+i,'IF(Controls!$B$18="Valid",Controls!$B$10*'+col(k)+'$26*$H'+i+'*$H$15/1000000-Controls!$B$7,"Check")')});
fmt(T,'A27:A32','0%');fmt(T,'H27:H32',int);fmt(T,'B27:G32',num);
for(const [op,color,fg] of [['greaterThan','#C2E8DF',teal],['lessThanOrEqual','#FAE2D6',red]])R(T,'B27:G32').conditionalFormats.add('cellIs',{operator:op,formula:0,format:{fill:color,font:{color:fg}}});
wide(T,'A34:H34','Positive NPV requires both capture and cash retention. Matrix axes are continuous tests. Round procurement to whole pairs.',ice,teal);
wide(T,'A35:H35','The 100-link reference uses one path and two plugs per link. A new lot is required each year. See E11.3_scale.csv.',paper);
wide(T,'A36:H36','Only the optics comparison uses the vendor example. Rebuild service payments and costs for M3. No terminal cash is assumed.',paper);
bar(O,5,'01   /   What can enter the decision today');
hdr(O,6,['Purchase tests','Conditional','Excluded','G09 cleared','Watch IDs','Link tests','Paid pilots','Live NPV']);
['COUNTA(Population!A6:A50)','COUNTIF(Population!C6:C50,"CONDITIONAL")','COUNTIF(Population!C6:C50,"EXCLUDE")','COUNTIF(Population!F6:F50,"YES")','COUNTA(Population!H6:H50)','COUNTA(Architecture!A18:A26)'].forEach((z,i)=>fx(O,col(i)+7,z));val(O,'G7','Defer');val(O,'H7','Unknown');accent(O,'A7:H7');R(O,'A6:H7').format.horizontalAlignment='center';
wide(O,'A8:H8','No qualified lots. The account-to-cash schedules remain separate from the scale test. M0 includes planned sales and field support.');
bar(O,10,'02   /   What has to be true    •    one 400G pair per link, cash at year-end, hypothetical annual repetition');
const metric=(i,label,f,n,nf=num)=>{val(O,'A'+i,label);fx(O,'B'+i,f);fmt(O,'B'+i,nf);wide(O,'C'+i+':H'+i,n,i%2?paper:'#FFFFFF');accent(O,'B'+i);R(O,'B'+i).format.horizontalAlignment='center'};
metric(11,'Cost at entry, CNY m','IF(Controls!B18="Valid",Controls!B7,"Check")','Unit cost comparison against one alternative at a time. No spending authority.');
metric(12,'Cash needed, CNY m/year','IF(ISNUMBER(Threshold!H15),IF(Threshold!H15>0,B11/Threshold!H15,"No recovery"),"Check")','Strictly exceed this annual amount after operating, capital and tax outflows.');
metric(13,'New pairs per year¹','IF(ISNUMBER(B12),INT(B12*1000000/Controls!B14)+1,"—")','¹ Minimum if every dollar of buyer spend became cash. Actual need can be much higher.',int);
metric(14,'Required capture × retention','IF(ISNUMBER(B12),B12*1000000/Controls!B14/Controls!B10,"—")','At the selected link count and buyer reference. Above 100% fails even before costs.',pct);
metric(15,'Test NPV, CNY m','Threshold!H13','Reductions for overlap, pricing or costs must be applied once. See Threshold for both axes.');
metric(16,'One lot NPV, CNY m','IF(ISNUMBER(B12),Controls!B10*Controls!B14/1000000/(1+Controls!B6)^((DATE(Controls!B13,12,31)-Controls!B17)/365)-B11,"—")','Single lot at full capture and cash retention. No repeats, same first payment date.');
bar(O,18,'03   /   Existing business sets a demanding comparison');
metric(19,'Direct classification, CNY m','Controls!B25-Controls!B26','Q1 2026 Customer D lower bound from rounded data. Ultimate users remain unknown.');
metric(20,'OCF less purchases, CNY m','Controls!B22-Controls!B23','9M 2026 historical cash proxy. Financing and discretionary liquidity require separate schedules.');
metric(21,'1 bp of sales, CNY m','Controls!B21/10000','9M 2026 revenue reference only. The board has set no known materiality cutoff.');
wide(O,'A23:H23','First evidence request   /   Match a distinct SURF call-off to approved optics, issuer, support and existing coverage.',ice,teal,true);
wide(O,'A24:H24','Decision rule   /   Clear both M0 and the best feasible alternative, then validate liquidity, capacity and repeat orders.',ice,teal,true);
wide(O,'A26:H26','Adjust Controls for mechanical tests. Use Cash for a documented single-service comparison. The two calculations never mix.');
wide(O,'A27:H27','Source IDs and dates are in SOURCES.csv. See MODELS/README.md for scope, release controls and multi-product treatment.');
hdr(L,5,['Design','A→B Gbps','B→A Gbps','Spare A','Spare B','Line Gbps','Load bp','Clients','Slots','Paths','Lines','Positions']);
[...data.examples.map(z=>[z.test,z.A_B_Gbps,z.B_A_Gbps,0,0,z.net_line_Gbps,10000,+z.clients_400GE,z.slots,z.paths_equipped]),['W5-05',116,116,0,0,400,2900,0,1,1],['New test',null,null,null,null,null,null,null,null,null]].forEach((a,j)=>{let i=j+6;row(L,i,a);fill(L,'B'+i+':J'+i);let b='B'+i+':J'+i;let valid='COUNT('+b+')=9,MIN('+b+')>=0,MIN(F'+i+':G'+i+')>0,MIN(I'+i+':J'+i+')>0,G'+i+'<=10000,'+Array.from('BCDEFGHIJ',c=>c+i+'=INT('+c+i+')').join(',');
fx(L,'K'+i,'IF(AND('+valid+'),MAX(ROUNDUP(MAX(0,B'+i+'-D'+i+',C'+i+'-E'+i+')*10000/(F'+i+'*G'+i+'),0),ROUNDUP(H'+i+'/I'+i+',0)),"Unknown")');fx(L,'L'+i,'IF(ISNUMBER(K'+i+'),2*K'+i+'*J'+i+',"Unknown")')});
accent(L,'K6:L15');wide(L,'A16:L16','K2 separate 400ZR  •  K3 aggregate peer  •  K4 P03 aggregate  •  T1 P02 conditional. B4b static designs. W5-05 is a boundary test.',paper);
hdr(L,17,['Link ID','Account','Test','Role','Span km','Load bp','G06','G07','G08','M0 units','ASP','Release']);
data.links.forEach((v,j)=>row(L,j+18,[v.link_id,v.account_id.slice(-3),v.nominal_test.split(' ')[0],v.link_id.includes('001')?'Leg':'Check','Unknown','Unknown','U','U','U','Unknown','Unknown','Held']));
wide(L,'A27:L27','No summation of legs or designs. For the same equipment take the maximum state need, then sum unique span ends. See E11.1_links.csv.',ice,teal);
hdr(P,5,['Purchase ID','Public context','Entry','Review','G01–08','G09','Import','Watch ID']);
data.pop.forEach((z,i)=>{let a=data.accounts.find(x=>x.opportunity_id===z.opportunity_id),n=i+6;row(P,n,[z.opportunity_id,z.scope,z.proposed_flag,z.review_depth,z.submitted_G01_to_G08,z.G09_release,z.B6_import,a?a.account_id.slice(-3):null]);if(i%2)style(P,'A'+n+':H'+n,paper,ink);if(a)accent(P,'A'+n+':H'+n);if(z.proposed_flag==='EXCLUDE')style(P,'C'+n,warm,red,true)});
R(P,'B6:B50').format.wrapText=true;R(P,'A6:H50').format.rowHeight=34;wide(P,'A52:H52','B6-CTL-02 through 04   /   Research aliases only. 003 includes 004. Check 017 versus 019. G09 remains withheld for every key.',ice,teal);
wide(A,'A4:J4','Amounts in nominal CNY m, positive costs and balances unless labeled. Blue input cells require evidence, including explicit zeros. See README.',paper);
hdr(A,5,['Date / path level', '19 Dec 26',2027,2028,2029,2030,2031,2032,2033,'Scope    /    evidence required']);
const lines=[
['Eligible path flag • case • SKU','1 feasible, 0 unavailable. Other inputs below.'],
['New required positions','Distinct mapped terminals, with residual need.'],
['Technically eligible','Site, mode, factory and support by freeze.'],
['Accessible to route','Legal and contracting filters.'],
['Within accessible, covered by M0','Union of existing and planned coverage.'],
['Net incremental pool','Accessible minus covered, before award.'],
['Won fraction of new pool','Conditional share, no default probability.'],
['Retained or switched M0 units','Supplied again under this path, once.'],
['Good units available on time','Qualified and allocated to this obligation.'],
['Achievable units','Pool × share rounded down plus retained, capped.'],
['Accepted and recognized units','Known control transfer, bounded by achievable.'],
['Group net ASP • CNY per module','Reseller spread net. M3 embedded units use 0.'],
['External service sales','Exclude internal module sale. Recognized only.'],
['Net sales','Recognized units × net ASP plus external service.'],
['Variable factory • CNY per good unit','Materials, labor, yield, variable OH. No warranty.'],
['Allocated fixed factory OH in COGS','Incl. relevant D&A. Removed in contribution.'],
['Assurance warranty accrual','In optical COGS. Cash settlements below.'],
['Other variable external COGS','Delivery and services. No double cost.'],
['Comparable COGS','Input weighted-average issued cost.'],
['Comparable gross profit','Net sales less comparable COGS.'],
['Variable support outside COGS','No duplication of warranty.'],
['Agency fee outside net price','Explicit 0 if all fees in net price.'],
['Contribution before displacement','Gross profit + fixed OH less support and fee.'],
['Other displaced contribution','Only outside the modeled paths, after overlap.'],
['Economic contribution','Before fixed cash, tax and working capital.'],
['Pilot and pre-sales cash expensed','Lab, samples, qualification, customization.'],
['Scale payroll and field support','Loaded pay for incremental capacity.'],
['Other avoidable fixed operating cost','Include incremental factory fixed cash once.'],
['D&A on path assets','All relevant D&A, including factory.'],
['Economic EBIT','Contribution less operating spend and D&A.'],
['Unlevered cash tax','With/without entity schedule. No assumed shield.'],
['AR at close','Exclude financing.'],
['Inventory at close','Count stock once.'],
['Supplier advances at close','Separate from cash capex and inventory.'],
['Other operating assets at close','Exclude cash and tax.'],
['Trade and other operating liabilities','Exclude tax, warranty and capex payables.'],
['Operating working capital at close','AR + inventory + advances + other less liabilities.'],
['Opening operating working capital','Input t0 balance, then previous close.'],
['Change in working capital','A positive change uses cash.'],
['Warranty paid','Replaces accrual in cash flow.'],
['Cash capex','Tooling and test equipment actually paid.'],
['Other cash investment and closure','No double count of pilot, lease or OWC.'],
['Net recoveries outside OWC','Documented realizable value, no perpetuity.'],
['Unlevered free cash flow','Economic EBIT + D&A, cash and tax adjustments.'],
['Dated factor','ACT/365 fixed from 19 Dec 2026.'],
['Present value','No automatic post-2031 renewal.'],
['Δ recognized units vs M0','Same SKU only. Compare mixed paths in cash.'],
['Δ sales vs M0','Full-path difference, incorporates repricing.'],
['Δ GP vs M0','No group margin proxy.'],
['Δ contribution vs M0','Net economic contribution.'],
['Δ FCFF vs M0','Same dates and matched service.'],
['Cumulative Δ cash','Undiscounted, annual funding test only.'],
['PV of Δ FCFF','Extension kept separately in Comparison.'],
['Last deficit year marker','Sustained payback is the following period.'],
['Contribution reconciliation','Zero if cost bridge agrees.'],
['Status','Actual inputs and case stamp required.']
];
const bases=[7,66,125,184],names=['M0    /    Existing and planned','M1    /    Additional direct','M2    /    Partner route','M3    /    Integrated service'];
const ref=(c,b,k)=>c+(b+k), nums=(...x)=>'COUNT('+x.join(',')+')='+x.length, guard=(test,v)=>'IF('+test+','+v+',"Unknown")';
bases.forEach((b,m)=>{
 bar(A,b-1,names[m]+'     •     single scope per comparison    /    economic schedule, no approval flag','J');
 lines.forEach(([n,note],i)=>{val(A,'A'+(b+i),n);val(A,'J'+(b+i),note);if(i%2)style(A,'A'+(b+i)+':J'+(b+i),paper,ink);if([5,9,13,18,19,22,24,29,36,38,43,45,50,52,55].includes(i))accent(A,'A'+(b+i)+':I'+(b+i))});
 val(A,'A'+b,'Feasible 1/0  •  case ID  •  product ID');fill(A,'B'+b+':D'+b);wide(A,'E'+b+':I'+b,'Case ID = Controls B5. Document product and source in README copy.',warm,red);
 [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42].forEach(i=>fill(A,'B'+(b+i)+':I'+(b+i)));fill(A,'B'+(b+37));
 fmt(A,'B'+(b+1)+':I'+(b+54),num);fmt(A,'B'+(b+1)+':I'+(b+10),int);fmt(A,'B'+(b+6)+':I'+(b+6),pct);fmt(A,'B'+(b+53)+':I'+(b+53),'0');
 for(let j=1;j<=8;j++){
 let c=col(j),p=col(j-1),u=k=>ref(c,b,k),w=k=>ref(c,7,k),set=(k,f)=>fx(A,u(k),f),F=(k,v,...ar)=>set(k,guard(nums(...ar.map(u)),v)),sum=(a,z)=>'SUM('+u(a)+':'+u(z)+')';
 const unit=[1,2,3,4].map(u);
 set(5,guard('AND('+nums(...unit)+','+unit.map(x=>x+'=INT('+x+')').join(',')+','+u(1)+'>='+u(2)+','+u(2)+'>='+u(3)+','+u(3)+'>='+u(4)+','+u(4)+'>=0)',u(3)+'-'+u(4)));
 let valid='AND('+nums(...[5,6,7,8].map(u))+','+u(6)+'>=0,'+u(6)+'<=1,'+u(7)+'<='+u(4)+','+u(7)+'>=0,'+u(8)+'>=0,'+u(7)+'=INT('+u(7)+'),'+u(8)+'=INT('+u(8)+')'+(m===0?','+u(6)+'=0':'')+')';
 set(9,guard(valid,'MIN('+u(8)+','+u(7)+'+ROUNDDOWN('+u(5)+'*'+u(6)+',0))'));
 set(13,guard('AND('+nums(...[9,10,11,12].map(u))+','+u(10)+'>=0,'+u(10)+'=INT('+u(10)+'),'+u(10)+'<='+u(9)+','+u(11)+'>=0'+(m===3?','+u(11)+'=0':'')+')',u(10)+'*'+u(11)+'/1000000+'+u(12)));
 F(18,u(10)+'*'+u(14)+'/1000000+'+sum(15,17),10,14,15,16,17);F(19,u(13)+'-'+u(18),13,18);
 F(22,u(19)+'+'+u(15)+'-'+sum(20,21),19,15,20,21);F(24,u(22)+'-'+u(23),22,23);
 F(29,u(24)+'-'+sum(25,28),24,25,26,27,28);F(36,sum(31,34)+'-'+u(35),31,32,33,34,35);if(j>1)set(37,guard('ISNUMBER('+ref(p,b,36)+')',ref(p,b,36)));F(38,u(36)+'-'+u(37),36,37);
 F(43,u(29)+'+'+u(28)+'-'+u(30)+'-'+u(38)+'+'+u(16)+'-'+sum(39,41)+'+'+u(42),29,28,30,38,16,39,40,41,42);
 set(44,j===1?'1':'IF(AND(ISNUMBER(Controls!$B$6),Controls!$B$6>0),1/(1+Controls!$B$6)^((DATE('+c+'$5,12,31)-Controls!$B$17)/365),"Unknown")');
 F(45,u(43)+'*'+u(44),43,44);
 [10,13,19,24,43].forEach((k,l)=>{let cond='AND('+nums(u(k),w(k))+',$C$'+b+'=Controls!$B$5,$C$7=Controls!$B$5,ISNUMBER('+u(13)+'),ISNUMBER('+w(13)+')'+(k===10?',$D$'+b+'=$D$7,$D$7<>""':'')+')';set(46+l,guard(cond,u(k)+'-'+w(k)))});
 let prev=ref(p,b,51);set(51,j===1?guard('ISNUMBER('+u(50)+')',u(50)):guard(nums(u(50),prev),prev+'+'+u(50)));F(52,u(50)+'*'+u(44),50,44);F(53,'IF('+u(51)+'<0,'+(j===1?'2026':c+'$5')+',0)',51);
 F(54,u(22)+'-('+u(13)+'-'+u(10)+'*'+u(14)+'/1000000-'+u(16)+'-'+u(17)+'-'+sum(20,21)+')',22,13,10,14,16,17,20,21);
 set(55,'IF(AND(ISNUMBER('+u(43)+'),$C$'+b+'=Controls!$B$5,$D$'+b+'<>"",$B$'+b+'=1),"Entered","Unknown")')
 }
});
R(A,'J6:J240').format.wrapText=true;R(A,'J6:J240').format.rowHeight=29;
hdr(V,5,['Path / eligibility','Feasible','PV to 2031','Tail PV','Total PV','Δ vs M0','Δ vs ALT','Lower Δ','Annual peak¹']);
bases.forEach((b,m)=>{let i=6+m,act='Cash!B'+b;val(V,'A'+i,names[m]);fx(V,'B'+i,guard('AND(ISNUMBER('+act+'),OR('+act+'=1,'+act+'=0),Cash!C'+b+'=Controls!B5)',act));for(let [cl,l,r] of [['C','B','G'],['D','H','I']])fx(V,cl+i,guard('AND(ISNUMBER(Controls!B6),Controls!B6>0,Controls!B16<>"Check",B'+i+'=1,COUNTIF(Cash!B'+(b+55)+':I'+(b+55)+',"Entered")=8)','SUM(Cash!'+l+(b+45)+':'+r+(b+45)+')'));
 fx(V,'E'+i,guard(nums('C'+i,'D'+i),'C'+i+'+D'+i));fx(V,'F'+i,guard(nums('E'+i,'$E$6'),'E'+i+'-$E$6'));
 let other=[6,7,8,9].filter(n=>n!==i);
 fx(V,'G'+i,guard('AND(COUNT(B6:B9)=4,COUNT(E6:E9)=SUM(B6:B9),ISNUMBER(E'+i+'),B6=1,COUNT('+other.map(n=>'E'+n).join(',')+')>0)','E'+i+'-MAX('+other.map(n=>'E'+n).join(',')+')'));fx(V,'H'+i,guard(nums('F'+i,'G'+i),'MIN(F'+i+',G'+i+')'));fx(V,'I'+i,guard('AND(ISNUMBER(F'+i+'),COUNT(Cash!B'+(b+51)+':I'+(b+51)+')=8)','MAX(0,-MIN(Cash!B'+(b+51)+':I'+(b+51)+'))'))
});
fmt(V,'C6:I9',num);accent(V,'F6:H9');
wide(V,'A11:I11','¹ Peak cumulative incremental need vs M0 at scheduled dates only. Test monthly transferable liquidity separately. Unknown flags prevent ranking.',paper);
wide(V,'A12:I12','ALT is the highest whole-path PV among other confirmed feasible routes including M0. A tie with a substitute adds no value.',ice,teal);
hdr(V,14,['Δ FCFF against M0','Entry',2027,2028,2029,2030,2031,2032,2033]);
hdr(V,20,['Δ FCFF against best other','Entry',2027,2028,2029,2030,2031,2032,2033]);
hdr(V,26,['Path / timing','ALT ID','Payback¹','Δ sales²','Δ GP²','Δ contrib.²','Δ FCFF²','Tail Δ PV','Δ NPV']);
bases.forEach((b,m)=>{let i=6+m,o=i+21;
 for(let n of [i+9,i+15,o])val(V,'A'+n,names[m]);
 let opts=[6,7,8,9].filter(n=>n!==i);fx(V,'B'+o,guard('ISNUMBER(G'+i+')',opts.reduceRight((s,n)=>'IF(AND(ISNUMBER(E'+n+'),E'+n+'=MAX('+opts.map(x=>'E'+x).join(',')+')),"M'+(n-6)+'",'+s+')','"Unknown"')));
 let max='MAX(Cash!B'+(b+53)+':I'+(b+53)+')';
 fx(V,'C'+o,guard('ISNUMBER(F'+i+')','IF('+max+'=0,"No deficit",IF('+max+'=2033,"None",'+max+'+1))'));
 for(let j=1;j<=8;j++){let c=col(j);fx(V,c+(i+9),guard('ISNUMBER(F'+i+')','Cash!'+c+(b+50)));let alt=opts.reduceRight((s,n)=>'IF($B'+o+'="M'+(n-6)+'",Cash!'+c+(bases[n-6]+43)+','+s+')','0');fx(V,c+(i+15),guard('ISNUMBER(G'+i+')','Cash!'+c+(b+43)+'-'+alt))}
 for(let k=0;k<4;k++)fx(V,col(3+k)+o,guard('ISNUMBER(F'+i+')','SUM(Cash!B'+(b+47+k)+':G'+(b+47+k)+')'));
 fx(V,'H'+o,guard('ISNUMBER(F'+i+')','D'+i+'-D6'));fx(V,'I'+o,'F'+i)
});
fmt(V,'B15:I18',num);fmt(V,'B21:I24',num);fmt(V,'D27:I30',num);
wide(V,'A32:I32','¹ First year after the last annual deficit vs M0 through 2033.   ² Cumulative entry through 2031 versus M0, CNY m. Tail in H.',paper);
wide(V,'A33:I33','Use one service and annual qualification schedule across paths. No automatic 2032–33 recovery. Extend explicitly for obligations past the tail.',paper);
hdr(V,42,['PV composition','Entry–2031','Tail PV','Total PV','Tail / total','Δ vs M0','Tail Δ PV','Tail / Δ','Δ vs ALT']);
bases.forEach((b,m)=>{let i=6+m,k=43+m;val(V,'A'+k,names[m]);for(let [cl,link] of [['B','C'],['C','D'],['D','E'],['F','F'],['I','G']])fx(V,cl+k,link+i);fx(V,'G'+k,'H'+(27+m)); for(let [cl,tail,whole] of [['E','C','D'],['H','G','F']])fx(V,cl+k,'IF(ISNUMBER('+whole+k+'),IF(ABS('+whole+k+')<0.000000000001,"n.m.",'+tail+k+'/'+whole+k+'),"Unknown")')});fmt(V,'B43:I46',num);fmt(V,'E43:E46',pct);fmt(V,'H43:H46',pct);
bar(V,35,'Discount sensitivity    /    full PV by path, CNY m. Compare only documented feasible alternatives.','I');
hdr(V,36,['Nominal rate','M0','M1','M2','M3','M1 vs M0','M2 vs M0','M3 vs M0','Best PV']);
[.08,.1,.12,.15].forEach((r,j)=>{let i=j+37;val(V,'A'+i,r);fmt(V,'A'+i,pct);bases.forEach((b,m)=>{let str='Cash!B'+(b+43)+Array.from('CDEFGHI',c=>'+Cash!'+c+(b+43)+'/(1+$A'+i+')^((DATE(Cash!'+c+'5,12,31)-Controls!B17)/365)').join('');fx(V,col(m+1)+i,guard('ISNUMBER(E'+(m+6)+')',str));if(m)fx(V,col(m+4)+i,guard(nums(col(m+1)+i,'B'+i),col(m+1)+i+'-B'+i))});fx(V,'I'+i,guard('AND(COUNT(B6:B9)=4,B6=1,COUNT(B'+i+':E'+i+')=SUM(B6:B9))','MAX(B'+i+':E'+i+')'))});fmt(V,'B37:I40',num);
hdr(Q,5,['Control','Observed','Expected','Status','Basis','Scope','Source']);
const tests=[['Population','Decision!A7',45,'Keys','v001','Wave 5'],['Watch accounts','Decision!E7',8,'Aliases','v001','B5'],['Link checks','Decision!F7',9,'Legs','v001','B4b'],['Release count','Decision!D7',0,'G09','Unreleased','Wave 5'],['Entry bridge','Decision!B7+Decision!C7+Decision!D7',45,'Counts','v001','Wave 5'],['Decimal edge','Architecture!K14',1,'Lines','116 / 116','W5-05'],['ACT day count','Threshold!C7',377,'Days','Year 1','MD01'],['PV cash tie','IF(ISNUMBER(Threshold!H13),ROUND(Threshold!H13+Controls!B7-Controls!B15*Threshold!H15,8),"Unknown")',0,'CNY m','Test','MD14'],['FY27–31 delay slope','IF(COUNT(Threshold!B20:F20)=5,IF(Threshold!B20<Threshold!F20,1,0),"Unknown")',1,'10%','Timing','MD18'],['Cross-channel lower bound','ROUND(Decision!B19,1)',1112.5,'CNY m','Q1 2026','H82'],['Cash proxy','ROUND(Decision!B20,6)',-1152.43137,'CNY m','9M 2026','S034']];
tests.forEach(([n,f,x,u,s,d],j)=>{let i=j+6;row(Q,i,[n,null,x,null,u,s,d]);fx(Q,'B'+i,f);fx(Q,'D'+i,'IF(AND(ISNUMBER(B'+i+'),B'+i+'=C'+i+'),"Pass","Check")')});accent(Q,'D6:D16');
bar(Q,18,'Conditional account model    /    unreleased schedules display Unknown','G');
hdr(Q,19,['Path','FCFF count','PV tie','Cost tie','Status','Source','Scope']);
bases.forEach((b,m)=>{let i=20+m;row(Q,i,[names[m],null,null,null,null,'Cash','8 periods']);fx(Q,'B'+i,'COUNT(Cash!B'+(b+43)+':I'+(b+43)+')');fx(Q,'C'+i,guard('ISNUMBER(Comparison!F'+(6+m)+')','ROUND(Comparison!F'+(6+m)+'-SUM(Cash!B'+(b+52)+':I'+(b+52)+'),8)'));fx(Q,'D'+i,guard('B'+i+'=8','ROUND(MAX(MAX(Cash!B'+(b+54)+':I'+(b+54)+'),-MIN(Cash!B'+(b+54)+':I'+(b+54)+')),8)'));fx(Q,'E'+i,guard(nums('C'+i,'D'+i),'IF(AND(C'+i+'=0,D'+i+'=0),"Pass","Check")'))});
wide(Q,'A25:G25','A6 has no released shipment ledger. The model credits no A6 cash or capacity benefit. A live overlap test remains open.',warm,red);
if(process.env.TESTCASE==='1'){
 // Synthetic tokens in a separate validation run only.
 for(let [m,b] of bases.entries()){
 R(A,'B'+b+':D'+b).values=[[1,2,'X']];
 for(let i of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])R(A,'B'+(b+i)+':I'+(b+i)).values=[Array(8).fill(0)];val(A,'B'+(b+37),0);
 for(let [k,x] of Object.entries({1:12,2:10,3:8,4:4,6:m?0.5:0,7:4,8:8,10:m?6:4,11:m===3?0:m?8:10,12:m===3?0.000048:0,14:3,15:0.000012,16:0.000006,20:0.000006,21:0.000006,26:m/1e6,28:0.000001,30:0.000001,31:0.000003,32:0.000002,33:0.000001,35:0.000002,39:0.000002,40:0.000002}))val(A,'D'+(b+Number(k)),x)
 }
 console.log('TEST',R(V,'B6:I9').values,R(Q,'A20:E23').values,R(A,'D79:D110').values);val(C,'B5',3);console.log('UP',R(O,'B12:B15').values,R(V,'E6:E9').values);val(C,'B5',4);console.log('FAIL',R(O,'B12:B15').values);process.exit(0)
}
console.log('OBS',R(O,'A7:H7').values,R(O,'B11:B16').values,R(Q,'D6:D16').values,R(V,'E6:E9').values);
const out=await SpreadsheetFile.exportXlsx(book);await out.save(root+'/MODELS/B6_underwriting.xlsx');
for(let [sh,area] of [['Decision','A1:H27'],['Threshold','A17:H36'],['Cash','A1:J18'],['Controls','A1:H18']]){
 const pic=await book.render({sheetName:sh,range:area,scale:1,format:'png'});await fs.writeFile(sh+'.png',new Uint8Array(await pic.arrayBuffer()))
}
