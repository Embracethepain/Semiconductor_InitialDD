import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const wb=Workbook.create(), out=process.argv[2], tabs=JSON.parse(await fs.readFile('book.json','utf8'));
const navy='#11334B',green='#00685E',ink='#15374A',white='#FFFFFF',light='#EFF5F7',warm='#FFF2DA',mint='#E1F3EE',blue='#1554AA',red='#934614';
const C=i=>String.fromCharCode(i+65),R=(s,r)=>s.getRange(r);
function paint(s,r,fill,col=ink,bold=false,size=10){let a=R(s,r);a.format.fill=fill;a.format.font={name:'Calibri',size,color:col,bold};a.format.verticalAlignment='center';a.format.wrapText=true;}
function line(s,n,end,v,f=navy,col=white,sz=13,h=31){let r='A'+n+':'+end+n;R(s,r).merge();R(s,'A'+n).values=[[v]];paint(s,r,f,col,true,sz);R(s,r).format.rowHeight=h;}
function setup(name,widths,title,note){let s=wb.worksheets.add(name);s.showGridLines=false;s.tabColor=navy;let end=C(widths.length-1);widths.forEach((v,i)=>{R(s,C(i)+'1:'+C(i)+'60').format.columnWidth=v});line(s,1,end,title);line(s,2,end,note,light,ink,10,31);s.freezePanes.freezeRows(3);return s}
function fm(s,c,v){R(s,c).formulas=[['='+v]]}
function val(s,c,v){R(s,c).values=[[v]]}
function row(s,n,vs){R(s,'A'+n+':'+C(vs.length-1)+n).values=[vs]}
function header(s,n,vs){row(s,n,vs);let a='A'+n+':'+C(vs.length-1)+n;paint(s,a,green,white,true);R(s,a).format.rowHeight=34}
let u=setup('Decision',[31,18,18,18,18,18,18,18,18],'C2   /   Keep Procurement and Sales accountable for separate decisions','Zhongji InnoLight     •     Slide 14 working data     •     Evidence through 19 Dec 2026     •     Provisional v001     •     Confidential');
u.tabColor=green;
line(u,3,'I','GC1 selected existing owners. No check, access, contact, staffing, pilot, spending or appointment is authorized.',warm,red,11,30);
header(u,4,['Internal review','Owner','Proposed hours','Split total','Unassigned margin¹','Capacity','Authority','Net value','Disposition']);
for(const [n,file,owner,cap,range] of [[5,'A   /   One profitable order','Procurement',40,'D4:D13'],[6,'B   /   One SURF line','Account lead',24,'D14:D17']]){
 row(u,n,[file,owner,cap,null,null,'Unknown','Unknown','Unknown','Hold']);paint(u,'A'+n+':I'+n,n===5?light:white);R(u,'A'+n+':I'+n).format.rowHeight=32;
 fm(u,'D'+n,'SUM(Hours!'+range+')');fm(u,'E'+n,'C'+n+'-D'+n);
}
R(u,"C5:I6").format.horizontalAlignment="center";
line(u,7,'I','¹ Margin is the proposed cap less its itemized hours. A still needs access approval. B still needs Quality and sponsor time. Confirm inclusion or defer.',light,ink,10,32);
line(u,8,'I','What must a different owner change?     /     Single-effect parity tests in CNY million',navy,white,12);
for(const [n,label,x,txt] of [[9,'Extra cost PV, CNY m',1,'C2-ASM-006    Unit cost above one comparator. No salary or budget estimate.'],[10,'Annual rate',0.10,'C2-ASM-007    Nominal CNY sensitivity. No company hurdle is assumed.'],[11,'Calendar days earlier',10,'C2-ASM-008    Shift the 31 Dec 2027 receipt. Review deadlines do not enter this test.']]){
 val(u,'A'+n,label);val(u,'B'+n,x);R(u,'B'+n).format.horizontalAlignment='center';R(u,'C'+n+':I'+n).merge();val(u,'C'+n,txt);paint(u,'A'+n+':I'+n,light);paint(u,'B'+n,warm,blue,true);R(u,'A'+n+':I'+n).format.rowHeight=25;
}
R(u,'B10').setNumberFormat('0.0%');
val(u,'A12','Input check');fm(u,'B12','IF(COUNT(B9:B11)<>3,"Check",IF(AND(B9>0,B10>0,B11>=1,B11=INT(B11),B11<=365),"Ready","Check"))');paint(u,'A12:B12',mint,green,true);R(u,'C12:I12').merge();val(u,'C12','Blue inputs are editable. Use positive values and 1–365 whole days. All four scenarios are alternatives.');paint(u,'C12:I12',white);R(u,'A12:I12').format.rowHeight=24;
header(u,13,['Cash flow / date','Entry','Earlier date','2027 end','2028 end','2029 end','2030 end','2031 end','Net PV']);
fm(u,'B14','DATE(2026,12,19)');fm(u,'C14','IF(B12="Ready",D14-B11,"Check")');for(let j=0;j<5;j++)fm(u,C(j+3)+'14','DATE('+(2027+j)+',12,31)');
val(u,'A14','Cash dates');val(u,'A15','ACT/365 factor');for(let col of 'BCDEFGH')fm(u,col+'15','IF($B$12="Ready",(1+$B$10)^(-('+col+'14-$B$14)/365),"Check")');
paint(u,'A14:I15',light);R(u,'A14:I15').format.rowHeight=26;R(u,'B14:H14').setNumberFormat('dd mmm yyyy');const money='#,##0.000000;(#,##0.000000);0.000000';R(u,'B15:H15').setNumberFormat(money);
for(let [n,label,ar] of [[16,'Restore a lost receipt',['0','$B$9/D15',0,0,0,0]],[17,'Move receipt earlier',['$B$9/(C15-D15)','-C17',0,0,0,0]],[18,'Advance by one year',[0,'$B$9/(D15-E15)','-D18',0,0,0]],[19,'Earn equal annual cash',[0,'$B$9/SUM(D15:H15)','D19','D19','D19','D19']]]){
 val(u,'A'+n,label);['-$B$9',...ar].forEach((x,j)=>fm(u,C(j+1)+n,'IF($B$12="Ready",'+x+',"Check")'));fm(u,'I'+n,'IF($B$12="Ready",ROUND(SUMPRODUCT(B'+n+':H'+n+',$B$15:$H$15),9),"Check")');paint(u,'A'+n+':I'+n,n%2?mint:white,ink,n===17);R(u,'A'+n+':I'+n).format.rowHeight=26;
}
R(u,'B16:I19').setNumberFormat(money);
line(u,20,'I','Net PV at equality is zero. Actual incremental PV must exceed zero and approved materiality against both complete paths. No benefits are booked.',light,ink,10);
line(u,21,'I','Use C1-M01 v002 for independently evidenced comparisons. Both Paths H41 and Signed B38 remain on Hold. See C2-CLM-024–025.',light,ink,10);
line(u,22,'I','A7 R01–10 and B7 sequences 1–4 feed Hours. Rights uses the Roles key. Fit records missing evidence. Claims and Sources provide the audit trail.',light,ink,10);
const notes=['E14.4   /   C1 activities mapped to A7 and B7. Every owner is proposed. See E14.4_data.csv for the authority, rationale and evidence.','E14.5   /   A accountable, R responsible, C consulted, I informed within access rights. AR combines the first two. Each row has one A. See Roles.','E14.5   /   Roles describe a proposed workflow. RA is the applicable authority for that row. No individual delegation is inferred.','E14.5   /   D0 means no extra work. O5-P and O5-R test permanence and direct reporting separately.','E14.6   /   All personal evidence is unknown. A generic skill or proposal cannot establish delivery. Do not rank or appoint.','E14.4   /   R09 is included in A. The last three rows require verification within the separate caps. R10 is outside G1.','Register   /   Read the conclusion before relying on any proposition. Contradicted and insufficient propositions are excluded.','Register   /   Publication and event dates differ. See SOURCES.csv for reporting period, access, original relationships and evidence.'];
tabs.forEach(([name,heads,widths,data],i)=>{
 let s=setup(name,widths,'C2   /   '+name,notes[i]);header(s,3,heads);let end=C(widths.length-1);
 R(s,'A4:'+end+(3+data.length)).values=data;
 data.forEach((r,j)=>{let n=j+4,area='A'+n+':'+end+n;paint(s,area,j%2?light:white);let nlines=Math.max(...r.map((v,k)=>Math.ceil(String(v).length/(widths[k]*(name==='Sources'?0.55:0.80)))));R(s,area).format.rowHeight=Math.min(275,Math.max(31,16*nlines+16));});
 if(name==='Rights'){R(s,'C4:N26').format.horizontalAlignment='center';data.forEach((r,j)=>r.forEach((v,k)=>{if(v==='A'||v==='AR')paint(s,C(k)+(j+4),mint,green,true)}));}
 if(name==='Hours')paint(s,'A18:F20',warm,red);
 if(name==='Fit')paint(s,'D4:E14',warm,red);
});
wb.recalculate();
const show=await wb.inspect({kind:'table',range:'Decision!A4:I19',include:'values,formulas',tableMaxRows:16,tableMaxCols:9});console.log(show.ndjson.slice(0,520));
const errs=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:35},summary:'formula check'});console.log(errs.ndjson.slice(0,280));
const im=await wb.render({sheetName:'Decision',range:'A1:I22',scale:0.85,format:'png'});await fs.writeFile('decision.png',new Uint8Array(await im.arrayBuffer()));
await (await SpreadsheetFile.exportXlsx(wb)).save(out+'/C2_Exhibits.xlsx');
