import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const outputDir=process.argv[2]||process.cwd();
const book=Workbook.create(), dark='#132F48',blue='#005AB4',ink='#15293E',teal='#006859', light='#E6F3F0', mid='#DDE7F1';
const fmt='0.0000;(0.0000);"-"',pct='0.0%;(0.0%);"-"',whole='0;(0);"-"';
const rr=(s,a)=>s.getRange(a), wr=(s,a,v)=>rr(s,a).values=[[v]], ff=(s,a,v)=>rr(s,a).formulas=[['='+v]];
function band(s,addr,txt,fill=dark,size=12,col='#FFFFFF',h=27){
 s.mergeCells(addr);let r=rr(s,addr);wr(s,addr.split(':')[0],txt);r.format.fill=fill;r.format.font={name:'Calibri',size,color:col,bold:true};r.format.rowHeight=h
}
function base(n,w,h,t,u){
 const s=book.worksheets.add(n);s.showGridLines=false;
 let last=String.fromCharCode(64+w.length),r=rr(s,'A1:'+last+h);r.format.font={name:'Calibri',size:11,color:ink};r.format.verticalAlignment='center';r.format.rowHeight=22;
 w.forEach((v,i)=>{let l=String.fromCharCode(65+i);rr(s,l+'1:'+l+h).format.columnWidth=v});
 band(s,'A1:'+last+'1',t,dark,16,'#FFFFFF',34);band(s,'A2:'+last+'2',u,mid,11,dark,26);return s;
}
function header(s,row,labels){let r=rr(s,'A'+row+':'+String.fromCharCode(64+labels.length)+row);r.values=[labels];r.format.fill=teal;r.format.font={name:'Calibri',bold:true,color:'#FFFFFF',size:11};r.format.rowHeight=30;r.format.wrapText=true}
function num(s,addr,f=fmt,editable=false){let r=rr(s,addr);r.format.numberFormat=f;r.format.font={name:'Calibri',size:11,color:editable?blue:'#000000'};if(editable)r.format.fill='#FFF3D5'}
const x=base('Decision',[23,23,22,22,22,22],22,'Retain current channels until a new purchasing right is documented','B5 v001     •     Conditional analysis     •     19 December 2026     •     No account cash flow has been released');
const y=base('Recovery',[24,17,17,17,17,17,17],38,'Cash required to recover a one-time cost','Nominal CNY millions     •     Year-end cash to 2031     •     No terminal value     •     Rates are sensitivities only');
const z=base('Channel',[29,21,21,21,21,21],27,'Channel terms and the volume needed to preserve contribution','Contract windows and unit sensitivities only. The actual contract, collection history and product margin remain unknown.');
const w=base('Cases',[21,21,16,19,45,43],14,'Which purchasing right would justify reopening a case?','B4b v001 eight cases     •     Proposed GB2 dispositions     •     Every case remains on hold     •     All rankings are provisional');
band(x,'A4:F4','Minimum annual incremental free cash flow by first payment year, CNY millions',teal);
header(x,5,['Discount rate','2027','2028','2029','2030','2031']);
for(let i=0;i<4;i++){ff(x,'A'+(6+i),'Recovery!A'+(9+i));for(let j=0;j<5;j++)ff(x,'BCDEF'[j]+(i+6),'Recovery!'+'BCDEF'[j]+(15+i))}
num(x,'A6:A9',pct);num(x,'B6:F9');rr(x,'B6:C9').format.fill=light;
band(x,'A11:F11','Required annual cash flow rises as the first payment moves beyond 2027',mid,12,dark);
header(x,12,['Rate','2027 to 2028','2027 to 2029','2027 to 2030','2027 to 2031','Cost at entry (m)']);
for(let i=13;i<=16;i++){ff(x,'A'+i,'A'+(i-7));for(let j of 'BCDE')ff(x,j+i,'IF(AND(ISNUMBER(B'+(i-7)+'),B'+(i-7)+'>0),'+String.fromCharCode(j.charCodeAt(0)+1)+(i-7)+'/B'+(i-7)+'-1,"Unknown")');ff(x,'F'+i,'IF(ISNUMBER(B'+(i-7)+'),Recovery!B4,"Unknown")')}
num(x,'A13:E16',pct);num(x,'F13:F16');
band(x,'A18:F18','At equal net sales, the distribution agreement can absorb more or less cash',teal);
header(x,19,['CNY m receivables','Low vs low','High vs high','Largest decrease','Largest increase','Net billings (m)']);
wr(x,'A20','Resale less direct');for(let [col,row] of [['B',10],['C',13],['D',12],['E',11]])ff(x,col+20,'Channel!F'+row);ff(x,'F20','Channel!E10');num(x,'B20:F20');
band(x,'A22:F22','Both the current plan and the best feasible alternative must be beaten. None of the eight cases clears the purchasing tests.',light,11,teal);
wr(y,'A4','Entry outlay (CNY m)');wr(y,'B4',1);num(y,'B4',fmt,true);
band(y,'C4:G4','Unit normalization only. Enter a positive cost to rescale.',light,11,teal);
wr(y,'A5','Valuation date');wr(y,'B5',new Date('2026-12-19T00:00:00Z'));num(y,'B5','dd mmm yyyy');wr(y,'C5','Day basis');wr(y,'D5',365);num(y,'D5',whole);
header(y,7,['Payment date',...Array.from({length:5},(_,i)=>new Date(Date.UTC(2027+i,11,31))),'']);rr(y,'B7:F7').format.numberFormat='dd mmm yyyy';
wr(y,'A8','Elapsed years');for(let j of 'BCDEF')ff(y,j+8,'('+j+'7-$B$5)/$D$5');num(y,'B8:F8');
for(let i=9;i<=12;i++){wr(y,'A'+i,[.08,.1,.12,.15][i-9]);for(let j of 'BCDEF')ff(y,j+i,'1/(1+$A'+i+')^'+j+'$8')}
num(y,'A9:A12',pct);num(y,'B9:F12','0.000000');
header(y,14,['Annual recovery','From 2027','From 2028','From 2029','From 2030','From 2031','']);
for(let i=15;i<=18;i++){ff(y,'A'+i,'A'+(i-6));for(let j of 'BCDEF')ff(y,j+i,'IF(AND(ISNUMBER($B$4),$B$4>0),$B$4/SUM('+j+(i-6)+':$F'+(i-6)+'),"Unknown")')}
num(y,'A15:A18',pct);num(y,'B15:F18');rr(y,'B15:F18').format.fill=light;
header(y,20,['2028 start','Entry','2027','2028','2029','2030','2031']);
for(let i=21;i<=24;i++){ff(y,'A'+i,'A'+(i-6));ff(y,'B'+i,'IF(ISNUMBER(C'+(i-6)+'),-$B$4,"Unknown")');ff(y,'C'+i,'IF(ISNUMBER(B'+i+'),0,"Unknown")');for(let j of 'DEFG')ff(y,j+i,'$C'+(i-6))}
num(y,'A21:A24',pct);num(y,'B21:G24');
header(y,26,['PV reconciliation','Net PV','2027 PV','2028 PV','2029 PV','2030 PV','2031 PV']);
for(let i=27;i<=30;i++){ff(y,'A'+i,'A'+(i-6));for(let j of 'CDEFG')ff(y,j+i,'IF(ISNUMBER('+j+(i-6)+'),'+j+(i-6)+'*'+String.fromCharCode(j.charCodeAt(0)-1)+(i-18)+',"Unknown")');ff(y,'B'+i,'IF(COUNT(C'+i+':G'+i+')=5,ROUND(B'+(i-6)+'+SUM(C'+i+':G'+i+'),10),"Unknown")')}
num(y,'A27:A30',pct);num(y,'B27:G30');band(y,'A32:G32','Only the 2028 start is detailed above. E10.3_annual.csv contains all five start years at the issued unit scale.',light,11,teal);
band(y,'A33:G33','Source   MD01, MD14, MD15, MD18 and B5-ASM-002 to 004. Dashes denote known zero. Off-cycle cash must be dated separately.',mid,10,dark);
wr(z,'A4','Annual net billings (CNY m)');wr(z,'B4',1);num(z,'B4',fmt,true);wr(z,'C4','Days per year');wr(z,'D4',365);num(z,'D4',whole);
header(z,5,['Contractual range','Low (days)','High (days)','Starts at','Source','Scope']);
rr(z,'A6:F7').values=[['Direct',30,75,'Invoice date','H82 p181','Group'],['Distributor',30,100,'Invoice receipt','H82 p182','Group']];num(z,'B6:C7',whole);
header(z,9,['Endpoint comparison','Direct days','Resale days','Days apart','Billings (m)','Extra AR (m)']);
for(let i=10;i<=13;i++){let p=i-10;wr(z,'A'+i,['Both low','Direct low, resale high','Direct high, resale low','Both high'][p]);ff(z,'B'+i,p<2?'B6':'C6');ff(z,'C'+i,p%2?'C7':'B7');ff(z,'D'+i,'C'+i+'-B'+i);ff(z,'E'+i,'IF(AND(ISNUMBER(B4),B4>0),B4,"Unknown")');ff(z,'F'+i,'IF(ISNUMBER(E'+i+'),D'+i+'*E'+i+'/$D$4,"Unknown")')}
num(z,'B10:D13',whole);num(z,'E10:F13');rr(z,'F10:F13').format.fill=light;
band(z,'A15:F15','Immediate invoice receipt and payment when due. Actual collection, stock title and return exposure need separate evidence.',mid,11,dark);
band(z,'A17:F17','Reseller volume needed to cover a lower unit contribution',teal);
header(z,18,['Total sales / retained units','New per retained','Unit cash kept','Maximum lost','Total at parity','']);
for(let i=19;i<=23;i++){wr(z,'A'+i,i-18);ff(z,'B'+i,'A'+i+'-1');ff(z,'C'+i,'1/A'+i);ff(z,'D'+i,'1-C'+i);ff(z,'E'+i,'A'+i+'*C'+i)}
num(z,'A19:B23','0.0"x"');num(z,'C19:E23',pct);
band(z,'A25:F25','Equal timing, positive contribution and no incremental fixed costs. The percentages apply to contribution per unit.',light,11,teal);
band(z,'A26:F26','Source   B5-ASM-005 to 007 and 030. H82 is the July 2026 Global Offering. The full fixed-cost test is E10.3, T3.',mid,11,dark);
header(w,4,['Account ID','Case','G01 to G08','Next test','Reopen only with evidence','Stop condition']);
let data=JSON.parse(await fs.readFile('view.json','utf8'));
rr(w,'A5:F12').values=data.map(r=>[r.account_id,r.name,r.gate_vector,r.next_test,r.reverse_only_if,r.stop]);rr(w,'A5:F12').format.wrapText=true;rr(w,'A5:F12').format.rowHeight=62;rr(w,'C5:D12').format.fill=light;
band(w,'A14:F14','P = passed for that role only. C = conditional. U = unknown. See E10.2_accounts and E10.2_gates.',mid,11,dark);
w.freezePanes.freezeRows(4);
const test=()=>[rr(x,'B6').values[0][0],rr(x,'C20').values[0][0],rr(y,'B27').values[0][0],rr(x,'B13').values[0][0],rr(x,'F20').values[0][0]];
book.recalculate();console.log('normal',test());wr(y,'B4',2);wr(z,'B4',2);book.recalculate();console.log('scaled',test());wr(y,'B4',0);wr(z,'B4',null);book.recalculate();console.log('unavailable',test());wr(y,'B4',1);wr(z,'B4',1);book.recalculate();
console.log((await book.inspect({kind:'table',range:'Decision!A5:F9',include:'values,formulas',tableMaxRows:5,tableMaxCols:6})).ndjson);
console.log((await book.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10},summary:'formula scan'})).ndjson);
for(let [s,r] of [['Decision','A1:F22'],['Recovery','A1:G33'],['Channel','A1:F26'],['Cases','A1:F14']]){
 const pic=await book.render({sheetName:s,range:r,scale:1.0});await fs.writeFile(s+'.png',new Uint8Array(await pic.arrayBuffer()));
}
await (await SpreadsheetFile.exportXlsx(book)).save(outputDir+'/B5_thresholds.xlsx');
