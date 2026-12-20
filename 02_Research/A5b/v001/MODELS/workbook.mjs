import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const p=JSON.parse(await fs.readFile('input.json','utf8')), w=Workbook.create(), ink='#113247',teal='#076D70',gray='#506477',green='#00665F',bg='#E4F3F0',orange='#98421C',blue='#164DB5';
const tabs=[],letters="ABCDEFGHIJKLMNOPQRSTUVWXYZ",tab=(name,widths,n,title,desc)=>{
 const t=w.worksheets.add(name),last=letters[widths.length-1],s=t.getRange('A1:'+last+n);
 t.showGridLines=false;s.format.font={name:'Calibri',size:11,color:ink};s.format.rowHeight=22;s.format.verticalAlignment='center';
 widths.forEach((v,i)=>{t.getRange(letters[i]+'1').format.columnWidth=v});
 const section=(i,txt,c=teal,fill=bg,height=24,size=11)=>{
 let r=t.getRange('A'+i+':'+last+i);r.merge();t.getRange('A'+i).values=[[txt]];r.format.fill=fill;r.format.font={name:'Calibri',bold:true,color:c,size};r.format.rowHeight=height;r.format.wrapText=true
 };
 section(1,title,ink,'#FFFFFF',35,17);section(2,desc,gray,'#F1F5F7',34);
 const row=(i,arr,kind='data',height=23)=>{
 let r=t.getRange('A'+i+':'+letters[arr.length-1]+i);r.values=[arr];r.format.wrapText=true;r.format.rowHeight=height;
 if(kind==='head'){r.format.fill=ink;r.format.font={bold:true,color:'#FFFFFF',size:10,name:'Calibri'}}
 else if(i%2===0)r.format.fill='#F3F7F9';
 };
 const f=(adr,fx)=>t.getRange(adr).formulas=[['='+fx]];
 tabs.push([t,'A1:'+last+n]);return {t,row,f,section,g:x=>t.getRange(x)}
};
const fmt='#,##0.0000;[Red](#,##0.0000);0.0000',nu='#,##0;[Red](#,##0);0';
{
let {t,row,section,g,f}=tab('Decision',[31,13,13,14,13,14,16,24],21,'A5b    /    Keep the forward sourcing plan','PROVISIONAL     •     19 December 2026     /     No supplier has established an incremental qualified delivery. All commercial quantities remain unknown.');
row(4,['A5a group funnel','In','Pass','Conditional','Fail','Unknown','Continue','Reconciliation'],'head',30);
p.f.forEach((d,j)=>{let i=j+5;row(i,[d.stage,+d.reviewed,+d.pass,+d.conditional,+d.fail,+d.unknown,null,null],'data',32);f('G'+i,'SUM(C'+i+':D'+i+')');f('H'+i,'IF(B'+i+'=SUM(C'+i+':F'+i+'),"OK","Check")')});
g('G5:G9').format.fill=bg;g('G5:G9').format.font={size:12,bold:true,color:teal};
section(10,'The last five groups stop on missing evidence. The zero counts nominations only.',orange,'#FFF1E3',29);
section(12,'What would change the decision');
section(13,'1    Show a profitable order that existing inventory, contracted calls and credible planned approvals cannot cover.',ink,'#F2F6F8',34);
section(14,'2    Name the independent lot, last safe delivery date and shortage priority. Test whether a swap restores the same shipments.',ink,'#FFFFFF',34);
section(15,'3    Pay only below both net cash advantages. Confirm legal access and monthly liquidity before any commitment.',ink,'#F2F6F8',34);
section(17,'Scope and evidence');
section(18,'A5a submitted 8 internal checks. PMO sensitivity retains 6. The Lumentum family release restores 1 check. All three screens yield zero nominations.',gray,'#FFFFFF',36);
section(19,'Color test uses synthetic quantities. Timing uses CNY 1 of cash. Fee test accepts a single validated cash case. Blank amounts are unknown.',gray,'#FFFFFF',37);
section(20,'A5b-CLM-002, 005, 006, 021, 022    /    A5a v001 E5.2 and PMO W5-R19. The package includes supporting CSVs and full locators.',gray,'#FFFFFF',32);
section(21,'No A6 import. The formal release is outstanding.    •    Confidential working material    /    v001',teal,bg,26);
}
{
const {row,section,g,t}=tab('Structures',[16,19,17,17,32,37,42],16,'E5.4    /    What each proposed right must improve','Internal comparisons only. Each row is an alternative. Repeated paths refer to the same possible order. All proposed terms are unagreed.');
row(4,['Structure','Group','Requirement','Mechanism','Proposed test','Compare with','Reason to stop'],'head',29);
p.a.forEach((a,i)=>row(5+i,[a.structure_id,a.group,a.requirement,a.mechanism,a.proposal,a.ALT,a.failure_or_delay],'data',64));
t.freezePanes.freezeRows(4);
}
{
const {row,section,g,t,f}=tab('Color test',[21,12,12,12,12,12,13,14,15,15],21,'E5.5    /    A color swap can match a new purchase','Synthetic dual FR4 build with one accepted emitter per wavelength. Each column A–D below is a separate bin. No price or availability is assumed.');
row(4,['Starting position','Orders','A','B','C','D','Swap size','Test cap 1','Test cap 2','Test cap 3'],'head',25);
row(5,['Emitters or sets',10000,9900,10100,10000,10000,100,10000,9950,9900]);g('B5:J5').setNumberFormat(nu);
section(7,'For each test limit, compare the same inventory before and after the change. Deltas are complete module sets.');
row(8,['Action','Test cap','A','B','C','D','Total die','Sets','vs current','vs swap'],'head',27);
for(let q=0;q<3;q++)for(let j=0;j<3;j++){
let i=9+q*3+j;row(i,[['Current','Add scarce A','Swap B for A'][j]]);
f('B'+i,'$'+'HIJ'[q]+'$5');for(let c of 'CDEF')f(c+i,c+'$5'+(c==='C'&&j?'+$G$5':c==='D'&&j===2?'-$G$5':''));
f('G'+i,'SUM(C'+i+':F'+i+')');f('H'+i,'MIN($B$5,B'+i+':F'+i+')');
f('I'+i,'H'+i+'-H'+(i-j));f('J'+i,'H'+i+'-H'+(i-j+2));
if(j===1)g('A'+i+':J'+i).format.fill=bg;
}
g('B9:J17').setNumberFormat(nu);
section(19,'No extra sets over a feasible swap means no premium for delivery protection alone. Compare price, yield, risk and timing separately.',orange,'#FFF1E3',36);
section(20,'A5b-ASM-004, 016    /    A5a E5.3 T01–06 and PMO W5-R09. Fixed illustrations only. Tests with two emitters per bin need a different conversion.',gray,'#FFFFFF',36);
}
{
let {row,section,g,t,f}=tab('Timing',[28,18,18,18,18,18],20,'E5.6    /    Timing matters when sales catch up','Nominal CNY per CNY 1 of after-tax free cash flow. ACT/365 fixed from 19 December 2026. Sensitivities are illustrative. No probability or board hurdle.');
row(4,['Year-end receipt',2027,2028,2029,2030,2031],'head',26);
row(5,['Days from valuation']);for(let c of 'BCDEF')f(c+'5','DATE('+c+'4,12,31)-DATE(2026,12,19)');
section(7,'Present value if CNY 1 would otherwise be permanently lost');
for(let i=8;i<=11;i++){
row(i,[[.08,.1,.12,.15][i-8]]);for(let c of 'BCDEF')f(c+i,'1/(1+$A'+i+')^('+c+'$5/365)')}
section(13,'Present value if CNY 1 moves forward from the following year');
for(let i=14;i<=17;i++){
f('A'+i,'A'+(i-6));for(let c of 'BCDE')f(c+i,c+(i-6)+'-'+letters[letters.indexOf(c)+1]+(i-6));g('F'+i).values=[['Tail unknown']]}
for(let a of ['A8:A11','A14:A17'])g(a).setNumberFormat('0%');for(let a of ['B8:F11','B14:E17'])g(a).setNumberFormat(fmt);
section(19,'A 2031 acceleration needs a 2032 reversal. Extend all paths before testing that case. No terminal value in the illustration.',gray,'#FFFFFF',35);
section(20,'A5b-ASM-005, 006    /    Shared financial dictionary MD01, MD14, MD15. Independent unit calculation.',green,bg,28);
}
{
let {row,section,g,t,f}=tab('Fee test',[33,16,16,16,16,16,16],23,'E5.6    /    Upper bound on an upfront fee','One structure and matched scenario at a time. Blue fields require verified pre-fee group cash flows in nominal CNY millions. Blank means unknown. No transaction data provided.');
row(4,['Group FCFF, CNY m','Signing',2027,2028,2029,2030,2031],'head',27);
row(5,['Days from 19 Dec 2026',0]);for(let c of 'CDEFG')f(c+'5','Timing!'+letters[letters.indexOf(c)-1]+'5');
['Current and planned (SQ)','Best timely alternative (ALT)','New right pre-fee (INIT)'].forEach((a,i)=>row(6+i,[a]));
g('B6:G8').format.fill='#EAF3FF';g('B6:G8').format.font={size:11,color:blue};g('B6:G10').setNumberFormat(fmt);
for(let i=9;i<=10;i++){row(i,[i==9?'Increment vs SQ':'Increment vs ALT']);for(let c of 'BCDEFG')f(c+i,'IF(COUNT('+c+'8,'+c+(i-3)+')=2,'+c+'8-'+c+(i-3)+',"Unknown")')}
section(12,'Fee limit at signing on 19 Dec 2026    /    Use actual dates for an executable assessment.');
row(13,['Sensitivity','PV vs SQ','PV vs ALT','Lower PV','Test result'],'head',29);
for(let i=14;i<=17;i++){
f('A'+i,'Timing!A'+(i-6));for(let j of [9,10])f((j===9?'B':'C')+i,'IF(COUNT(B'+j+':G'+j+')=6,'+[...'BCDEFG'].map(c=>c+j+'/(1+$A'+i+')^('+c+'$5/365)').join('+')+',"Unknown")');
f('D'+i,'IF(COUNT(B'+i+':C'+i+')=2,MIN(B'+i+':C'+i+'),"Unknown")');f('E'+i,'IF(ISNUMBER(D'+i+'),IF(D'+i+'>0,"Strict cap","Reject fee"),"Hold")')}
g('B14:D17').setNumberFormat(fmt);g('A14:A17').setNumberFormat('0%');g('D14:E17').format.fill=bg;
section(19,'A positive lower PV is an exclusive ceiling. Deduct net non-refundable fees once. Test advances in operating working capital and a failed recovery only once.',orange,'#FFF1E3',37);
section(20,'Use explicit zeroes only with evidence. All 18 cells are required for both comparisons. No automatic tax shield, recovery or post-2031 extension.',gray,'#FFFFFF',37);
section(21,'Signing represents t0 cash other than the tested fee. Year-end cash includes contribution, development, tax, capital, changes in working capital and other net flows.',gray,'#FFFFFF',40);
section(22,'Sensitivity only. No value is usable without same-lot proof, the best feasible alternative, approval and a separate monthly downside test.',gray,'#FFFFFF',36);
section(23,'A5b-ASM-005, 007–014   /   MD01–18. This worksheet does not establish a feasible counterparty.',teal,bg,26);
if(process.env.TEST){g('B6:G8').values=[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,1,-1,0,0,0]];w.recalculate();console.log('VALID',g('D15').values);if(Math.abs(g('D15').values[0][0]-.0826)>.0001)throw Error('cash');g('G7').values=[[null]];w.recalculate();console.log('MISSING',g('D15').values);if(g('D15').values[0][0]!=='Unknown')throw Error('blank');process.exit(0)}
}
{
let {row,g,section,f}=tab('Benchmarks',[22,23,11,15,20,16,15,17,24],18,'E5.4    /    Issuer financial context','Consolidated group results in millions of native currency. Profit measures and periods differ. Company financials do not establish laser margins or willingness to fund a deal.');
row(4,['Issuer','Period','CCY','Sales','Profit basis','Profit','Cash from operations','Asset cash outflow','Source keys¹'],'head',38);
p.fin.forEach((a,i)=>row(i+5,[a.group,a.period,a.native_currency,+a.consolidated_revenue_m,a.profit_metric,+a.profit_m,+a.operating_cash_m,+a.investment_cash_out_m,['CN09','SHQ','JP32','US01','US05'][i]],'data',40));
g('D5:D9').setNumberFormat('#,##0.0');g('F5:H9').setNumberFormat('#,##0.0;[Red](#,##0.0);0.0');
section(11,'Shijia    /    Order book as of 30 Nov 2026     •     100 mW CW DFB chips');
row(12,['Order value (CNY m)','Annual design addition (m)','Share >','Orders > (m)','Mean CNY <','C-1 value','K value','Combined','Source keys¹'],'head',39);
row(13,[852.7471,72,.4,null,null,.4517,.4147,null,'CN17 / CN18']);f('D13','B13*C13');f('E13','A13/D13');f('H13','SUM(F13:G13)');g('C13').setNumberFormat('0%');g('F13:H13').setNumberFormat('0.00%');g('E13').setNumberFormat('0.00000');
section(14,'If the amount and unit populations match, the bound is on the order-book average only. Individual prices, tax and delivery mix are unknown. No A6 price input.',orange,'#FFF1E3',36);
section(16,'Asset outflows are cash purchases of fixed, intangible and other long-lived assets for China, tangible assets for Japan and PP&E for Lumentum.',gray,'#FFFFFF',36);
section(17,'¹ Keys refer to A5b-SRC records in SOURCES.csv. E5.4_financials.csv provides scope and capital plans. A5b-ASM-015 governs the order-book bound.',gray,'#FFFFFF',31);
}
w.recalculate();
console.log((await w.inspect({kind:'table',range:'Fee test!A13:E17',include:'values,formulas',tableMaxRows:6,tableMaxCols:6})).ndjson.slice(0,700));
console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10}})).ndjson.slice(0,400));
for(let [s,range] of tabs){let b=await w.render({sheetName:s.name,range,scale:.94,format:'png'});await fs.writeFile(s.name+'.png',new Uint8Array(await b.arrayBuffer()))}
await(await SpreadsheetFile.exportXlsx(w)).save('final/A5b_Thresholds.xlsx');
