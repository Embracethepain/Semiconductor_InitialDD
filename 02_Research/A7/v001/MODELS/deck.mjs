import fs from 'node:fs/promises';
import {Presentation,PresentationFile} from '@oai/artifact-tool';
const d=JSON.parse(await fs.readFile('build.json','utf8')),p=Presentation.create({slideSize:{width:1440,height:810}});
const navy='#102D45',ink='#153449',teal='#006F67',grey='#465E70',aqua='#8BE3CC',white='#FFFFFF',light='#E5F4F1',pale='#F0F4F7';
function tx(s,name,v,x,y,w,h,size,color=ink,bold=false,alignment='left'){
 const z=s.shapes.add({name,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{style:'solid',fill:'none',width:0}});
 z.text=v;z.text.style={typeface:'Arial',color,fontSize:size,bold,alignment,wrap:'square',autoFit:'none',verticalAlignment:'middle',insets:{left:0,top:0,right:0,bottom:0}};
}
function page(issue,foot,keys,notes,dark=false){
 let s=p.slides.add();s.background.fill=dark?navy:white;
 tx(s,'Section','ZHONGJI INNOLIGHT     /     LASER SUPPLY                                     '+issue,60,26,1160,32,17,dark?aqua:teal,true);
 tx(s,'Folio','A7     /     0'+p.slides.items.length,1230,26,150,32,17,dark?aqua:teal,true,'right');
 tx(s,'Evidence',foot,60,725,1320,32,16,dark?'#C9DEE7':grey);
 tx(s,'Use restriction','Confidential     /     Preliminary assessment     /     Evidence through 19 December 2026     /     No authorization granted',60,760,1320,26,16,dark?'#C9DEE7':grey);
 s.speakerNotes.text=notes+'\n\n'+keys.split(' ').map(k=>'A7-SRC-'+k+'   '+d.sources[k]).join('\n');return s;
}
function title(s,line,sub,size=45){tx(s,'Conclusion',line,60,76,1330,65,size,navy,true);tx(s,'Implication',sub,60,151,1318,56,24,grey)}
function tbl(s,values,widths,y,heights,num=[],focus=[],sz=21){
 const table=s.tables.add({rows:values.length,columns:widths.length,left:60,top:y,width:1320,height:heights.reduce((u,v)=>u+v),columnWidths:widths,values});
 table.styleOptions={headerRow:false,bandedRows:false,firstColumn:false};table.borders.assign({style:'solid',fill:white,width:1});
 for(let [i,row] of values.entries()){
 table.rows[i].height=heights[i];
 for(let j=0;j<row.length;j++){
 const c=table.getCell(i,j),marked=focus.includes(i);
 table.cells.block({row:i,column:j,rowCount:1,columnCount:1}).assign({margins:{left:12,right:12,top:4,bottom:4},anchor:'center'});
 c.fill=!i?navy:marked?light:i%2?pale:'#F8FAFB';
 c.text.style={typeface:'Arial',fontSize:i?sz:sz-1,color:!i?white:marked?teal:ink,bold:!i||!j||marked,alignment:num.includes(j)?'right':'left'};}}
}
{
let s=page('MEETING DECISION','Basis   A3 residual register, A5b eligibility file, A6 structures and A7 proposed limits. See E7.3 decisions and E7.2 resources.','I1 I2 I4 I6 I9 I10 01 04 05 A7','Proposed only. The project still requires reconciliation and research release. The executive sponsor and functional owners must confirm records access, available hours and authority. The time limit comes from W3-03. Forty hours is an A7 proposal. All 22 residuals remain unknown across overlapping controls. Twelve comparisons are not twelve independent suppliers. A7-D01 and A7-CLM-001 to 004, 024 to 025.',true);
tx(s,'Motion','Laser investment should wait for\na check of one customer order.',60,100,1300,166,68,white,true);
tx(s,'Evidence summary','InnoLight reports multiple sources and existing supply protections. None of the 12 options reviewed has the evidence needed for an investment decision.',62,286,1270,85,29,'#D6E4EB');
let x=[62,506,950],metrics=['1 order','40 hours','CNY 0'],desc=['Procurement checks the first profitable order facing a deadline in the next two quarters.','Existing staff only. Stop after ten working days or sooner if the decision window closes.','No new spending or obligations. Supplier contact, samples and signing require separate approval.'];
for(let i=0;i<3;i++){tx(s,'Limit '+i,metrics[i],x[i],424,418,80,54,aqua,true);tx(s,'Scope '+i,desc[i],x[i],514,411,123,24,white)}
tx(s,'Decision owner','The Chairman is asked to sponsor this internal review, subject to the relevant managers’ approval.',62,654,1310,48,23,aqua,true);
}
{
let s=page('PROPOSED SLIDE 7     /     DECISION GATES','Basis   E7.1 roadmap and tests T01–T10. Limits are proposed in nominal CNY. Later amounts and durations remain unknown.','I4 I6 I7 I9 I11 I17 I20 A7','At G1, defer if the lower gap is zero and the upper bound is positive. Close the volume case if the upper bound is zero. G2 needs separate named authority and Legal review. A short callable reservation or bridge is only a comparison if an amendment and a timely independent source fall short. Each later category is incremental. Count every unavoidable future obligation at signature. No double counting at release. G4 requires positive net present value against each comparator and a funded worst case. G5 needs the competent body and authorized signatory. E7.1_roadmap records authority, timing and vetoes.');
title(s,'Only a verified shortfall warrants supplier talks','First test whether the current supplier can change the mix or delivery date. Compare that change with a qualified independent source that can deliver in time.');
tbl(s,[['Decision point','Lead function','Evidence required to advance','Total at risk'],
['1   By workday 10','Procurement','Proven gap, cash at risk and time to act.','CNY 0 requested'],
['2   Before inquiry','Procurement','Clearance to ask about lots and price.','CNY 0 proposed'],
['3   Before tests','Engineering, QA','Test plan, sample rights and loss limit.','Test cap'],
['4   While quote holds','Finance, Legal','Both value tests pass. Failure is funded.','Prior + diligence'],
['5   Before signature','Approving body','Signed limits, safeguards and exit rights.','Prior + liabilities'],
['6   Before delivery','Quality, Ops','Approvals, yield and weekly supply pass.','Prior + new releases'],
['7   Each lot or renewal','Operations','Delivery, collections and exit dates checked.','Prior + new risks']],[267,232,561,260],234,[45,55,55,55,55,55,55,55],[],[1],20);
tx(s,'Decision boundary','A missed deadline ends the case for that order. Each later step requires fresh authority.',60,673,1320,43,24,teal,true);
}
{
let s=page('CONTRACT TERMS','Source   CIG Shanghai (603083), filing 2026-057, pp. 1, 10–11 and 15. Exchange inquiry 058 and extension 062.','29 30 31 32 I7 08','Peer disclosure only. On 3 December the issuer signed agreements for a proposed 20% acquisition and a separate supply amendment. The overseas cover was dated 3 December and the attached board notice 4 December. Weights for 70, 100, 200 and 400 mW are 1, 1, 3 and 5. The 100 mW requirement is illustrative only. The third tranche requires both adjusted audited consolidated 2027 revenue exceeding CNY 1.2 billion and supply priority. Refer to the documents for conditions and waiver provisions. No inference on closing, supplier interest or eligibility. A7-CLM-009 to 011.');
title(s,'An annual chip commitment can miss the required grade','In a peer’s 2027 supply agreement, 80 million chips can satisfy a 100 million unit commitment. The disclosed example includes zero 100 mW chips.');
tbl(s,[['Peer example','Physical chips, millions','Weight per chip','Credited units, millions'],['70 mW','70','1','70'],['100 mW','0','1','0'],['200 mW','10','3','30'],['400 mW','0','5','0'],['Total','80','','100']],[300,360,280,380],238,[49,48,48,48,48,50],[1,2,3],[2,5],22);
tx(s,'Term','Proposed protection for InnoLight',60,551,652,42,26,teal,true);
tx(s,'Physical protection','Specify good chips by grade, site and week. Require shortage priority and replacement before the order deadline.',60,599,635,108,23);
tx(s,'Cash','What the equity terms covered',750,551,630,42,26,teal,true);
tx(s,'Cash protection','Only the final CNY 220 million of CNY 1.52 billion depended on both 2027 sales and supply priority. The proposal does not establish delivery.',750,599,630,108,23);
}
{
let s=page('FINANCIAL TEST','Basis   A6 v001 and A7 independent recalculation, E7.3 annual cash and values. The actual hurdle rate, price and order economics remain unknown.','I5 I12 I17 I18 A7','Synthetic matched paths only. One unit is net after-tax cash from 100 additional sets per exposed year. Current plan is zero incremental cash. The new right costs one unit upfront. The exchange is costless in this illustration. Annual year-end cash flows discounted from 19 December 2026 on ACT/365. UP-X assumes the swap expires after one year. DN-D misses two years. DN-N charges two unused minimums. A tie fails. The minimum gross threshold of 51 out of 100 only holds in UP-X at 10% under linear scaling. No haircut to the physical delivery obligation follows. A7-CLM-014 to 019.');
title(s,'A renewable mix change can beat a paid right','Illustrative 2027–31 present values at 10% versus the current plan. One cash unit represents the proceeds after tax from 100 additional complete modules. The new right costs one unit upfront.',43);
const pick=(code)=>d.summary.find(x=>x[0]===code),fmt=n=>n.toFixed(3).replace('-','−');
tbl(s,[['Illustrative outcome','Mix change','Paid right','Gain over best¹'],...[['REF','Both bring receipts forward one year'],['UP-M','Both protect five years of sales'],['UP-X','Mix change expires after year one'],['DN-D','Paid right starts two years late'],['DN-N','Supply normalizes with two unused minimums']].map(([k,t])=>[t,...[4,5,7].map(i=>fmt(pick(k)[i]))])],[594,224,216,286],233,[50,56,56,56,56,56],[1,2,3],[3],22);
tx(s,'Comparison','¹ Paid right less the better of the mix change and the current plan. A tie fails. The current plan is zero on this incremental basis.',60,573,1320,46,19,grey);
tx(s,'Policy','Timing can still veto a positive result. The delayed right misses the first order and its advantage turns negative at a 15% discount rate.',60,633,1310,73,25,teal,true);
}
{
let s=page('NEXT DECISION','Basis   E7.1 decision tests, E7.2 qualification and risk register, E7.3 decision record. Functional responsibilities are proposed.','I4 I7 I14 I16 I17 I20 02 A7','G1 starts with the earliest expiry, customer freeze or latest safe start. Use jointly eligible lots and matched weekly capacity. Missing proof means hold. G2 is a separate time-limited permission for one named nonbinding request. An NDA, sample order and disclosure each require their own authority. G3 failure may consume only an expressly funded test fee. No assumption of available staff, legal clearance, customer consent or an investment mandate. A7-D01 to D04.');
title(s,'The next decision is whether to seek a specific quote','Procurement should return with one signed order file or a reason to close it. A coordinator may track the deadline. The relevant managers retain approval rights.');
let rows=[['01','Can current rights cover the order?','Planning and Quality match approved lots to the delivery week after other claims. Close the volume case if current supply covers even the highest credible need.'],['02','Would more lasers change cash flow?','Engineering checks whether extra lasers yield more finished modules. Finance deducts displaced orders and distinguishes a lost sale from a late receipt.'],['03','Can a remedy still arrive in time?','Legal and Procurement verify a lawful route and the last usable date. Seek permission for one nonbinding request only if a shortfall remains even on the low estimate.']];
for(let i=0;i<3;i++){let [n,t,b]=rows[i],y=245+i*130;tx(s,'Index '+i,n,60,y,98,93,44,teal,true);tx(s,'Question '+i,t,171,y,419,93,28,navy,true);tx(s,'Answer '+i,b,618,y-6,762,110,23)}
tx(s,'Fallback','If evidence is missing, defer. If the deadline passes, preserve existing supply and close this order’s case.',60,631,1310,76,25,teal,true);
}
for (const [i,slide] of p.slides.items.entries()) await fs.writeFile('S'+i+'.png',new Uint8Array(await(await p.export({slide,format:'png',scale:1})).arrayBuffer()));
await(await PresentationFile.exportPptx(p)).save('draft.pptx');
if(process.argv.includes('--final')){
const skill='/home/agent/.codex/skills/builtins/presentations',workspaceDir=process.cwd(),owners=[2,3,4];
const {finalizePresentation}=await import(skill+'/container_tools/artifact_tool_utils.mjs');
await fs.mkdir('out',{recursive:true});
await finalizePresentation({workspaceDir,candidatePath:workspaceDir+'/draft.pptx',finalPath:workspaceDir+'/out/A7_Chairman_v001.pptx',pythonExecutable:process.env.CODEX_PRIMARY_RUNTIME_PYTHON,integrityValidatorPath:skill+'/container_tools/inspect_presentation_package_integrity.py',layoutValidatorPath:skill+'/container_tools/inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','13716000,7715250','--validate-bullet-geometry','--validate-heading-fit',...owners.flatMap(n=>['--require-native-table-slide',String(n)])],requiredNativeTableOwnerSlides:owners,requiredNativeChartOwnerSlides:[],fontPolicy:{basis:'design',families:['Arial']},verifyArtifactToolImport:true,receiptPath:workspaceDir+'/receipt_v001.json'});
}
