import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=process.argv[2],data=JSON.parse(await fs.readFile('inputs.json','utf8')), w=Workbook.create();
const [dec,check,paths,sets,reg,count,defs,orig]=['Decision','Record checks','Paths','Set test','Groups','Rollup','Definitions','Evidence'].map(x=>w.worksheets.add(x));
const navy='#102B42', teal='#006B67', ink='#183A52', grey='#4D6273', white='#FFFFFF', sky='#ECF4F7', mint='#DFF3ED', amber='#8D4B0A', col=i=>String.fromCharCode(i+65);
function put(s,a,v){s.getRange(a).values=[[v]]}
function format(s,a,bg,fg=ink,size=10,bold=false){let r=s.getRange(a);r.format={fill:bg,font:{name:'Calibri',size,color:fg,bold},wrapText:true,verticalAlignment:'center'};return r}
function bar(s,i,n,t,bg=navy,fg=white,sz=13,h=36){let a='A'+i+':'+col(n-1)+i;s.mergeCells(a);let r=format(s,a,bg,fg,sz,true);put(s,'A'+i,'  '+t);r.format.rowHeight=h}
function setup(s,widths,title,note,n=widths.length){
 s.showGridLines=false; widths.forEach((v,i)=>s.getRange(col(i)+'1').format.columnWidth=v);
 bar(s,1,n,title);bar(s,2,n,note,sky,grey,10,33);s.freezePanes.freezeRows(4)
}
function header(s,row,labels){let r=format(s,'A'+row+':'+col(labels.length-1)+row,teal,white,10,true);r.values=[labels];r.format.rowHeight=29}
function block(s,row,values,ht=45){let n=values[0].length;let r=s.getRange('A'+row+':'+col(n-1)+(row+values.length-1));r.values=values;
 for(let i=0;i<values.length;i++)format(s,'A'+(row+i)+':'+col(n-1)+(row+i),i%2?sky:white,ink).format.rowHeight=Array.isArray(ht)?ht[i]:ht
}
function grid(s,widths,head,body,ht){header(s,4,head);block(s,5,body,ht)}
const compact=x=>x.replaceAll('A5a-SRC-','').replaceAll('|','  ');
setup(check,[16,23,9,13,28,49,56,48,54,30],'E5.3    Internal records to check first','Priority is within each requirement. Every row lacks proof of an incremental shipment. No A5b dossier has been released.',6);
grid(check,[],['Requirement','Group','Band','Path','Object','Why check','Proposed right and comparator','Counterargument','What could reopen it','Source keys'],data.queue.map(x=>[x.requirement_id,x.name,+x.check_band,'P'+x.path_id.slice(-2),x.object,x.comparative_reason,x.right_and_best_alternative,x.strongest_objection,x.future_A5b_test_only,compact(x.source_ids)]),108);
setup(paths,[10,26,17,11,26,28,9,9,9,10,10,38,34,41,43,35],'E5.1    Product, site and mechanism tests','G1 fit, G2 timing, G3 rights, G4 feasibility, G5 increment. P pass, C conditional, F fail, U unknown. Each row is rated at all five gates.',11);
let P=data.paths;
grid(paths,[],['Path','Parent group','Requirement','Right','Site or pool','Object','G1','G2','G3','G4','G5','Fit evidence','Time evidence','Rights evidence','Execution issue','Source keys'],P.map((x,i)=>['P'+x.path_id.slice(-2),x.name,x.requirement_id,x.mechanism_id,x.site_or_pool,x.object_tested,...x.rating_string,...data.gates.slice(i*5,i*5+4).map(t=>t.evidence_reason),compact(x.source_ids)]),92);
paths.getRange('G5:K42').format.horizontalAlignment='center';
for(let [f,bg,fg] of [['C',mint,teal],['F','#FDE8DD','#90361B'],['U','#FFF4DE',amber],['P','#D6EAFE','#165284']])paths.getRange('G5:K42').conditionalFormats.addCustom('=G5="'+f+'"',{fill:bg,font:{color:fg,bold:true}});
setup(reg,[12,25,22,45,51,48,50,45,48,44,47,49,41],'E5.1    Ownership and physical supply','Free customer-qualified quantity, delivery date and willingness are unknown for each group. See the register CSV for full joins.',5);
grid(reg,[],['Group ID','Parent group','Geography','Legal name or unit','Ownership evidence','Operating path','Capability','Capacity and period','Channel and prior claims','InnoLight link','Possible incentive','Principal obstacle','Source keys'],data.reg.map(x=>['CP'+x.counterparty_id.slice(-2),x.name,x.home,x.legal_entity,x.ownership_snapshot,x.operating_path,x.stage_and_process,x.capacity_scope_and_timing,x.channel_commitments,x.innolight_evidence,x.supplier_incentive_hypothesis,x.principal_conflict_and_reversal,compact(x.source_ids)]),112);
setup(defs,[11,28,39,47,39,40,52],'E5.2    Evidence needed at each gate','Every rating applies to a single tested object. Continuing requires P or C on the same path. F and U have different consequences.',5);
grid(defs,[],['ID','Stage','Pass','Conditional','Fail','Unknown','Reversal test'],data.defs.map(x=>Object.values(x).slice(0,7)),107);
bar(defs,11,5,'Minimum protection under A4',navy,white,11,25);
for(let [i,x] of data.rights.entries()){put(defs,'A'+(12+i),x.test);put(defs,'B'+(12+i),x.dimension);defs.mergeCells('C'+(12+i)+':E'+(12+i));put(defs,'C'+(12+i),x.minimum_effective_condition);format(defs,'A'+(12+i)+':E'+(12+i),i%2?sky:white).format.rowHeight=56}
setup(orig,[11,19,32,55,47,63,54,68],'Public evidence and internal definitions','Join using the source suffix. Short dates retain source precision. Discovery records have no decision weight. Full dates, event windows and hashes appear in SOURCES.csv.',5);
const srcbody=data.src.map(x=>[x.source_id.slice(8),x.access_status,x.issuer,x.title+'  ('+x.publication_date+')',x.page_or_section,x.supporting_record,x.notes,x.url||x.local_path]);
grid(orig,[],['Key','Use','Publisher','Title and publication','Page or section','Supporting evidence','Limit','Original URL or project path'],srcbody,srcbody.map(x=>Math.max(87,Math.ceil(Math.max(...x.map((v,i)=>v.length/[10,18,23,39,34,48,40,50][i])))*15+30)));
setup(sets,[36,12,12,12,12,14,14,14,14,14,14],'E5.3    What an exchange can deliver','Illustrative accepted emitters for one build. One per color per set, no scrap or spares. A4-ASM-008 and A5a-ASM-006/007. No actual right established.');
header(sets,4,['Starting inventory','A','B','C','D','Order cap','Units']);
block(sets,5,[['Four released colors',9900,10100,10000,10000,10000,'Sets¹']],28);
header(sets,7,['Independent test','Change A','Change B','Change C','Change D','Test cap','Total die','Before','After','Added sets','Short sets']);
block(sets,8,data.sets.map(x=>[x.test,+x.delta_A,+x.delta_B,+x.delta_C,+x.delta_D,+x.test_cap_sets]),29);
sets.getRange('G8:K13').formulas=data.sets.map((_,j)=>{let i=j+8;return ['=SUM($B$5:$E$5)+SUM(B'+i+':E'+i+')','=MIN($B$5:$F$5,F'+i+')','=MIN($F$5,F'+i+',$B$5+B'+i+',$C$5+C'+i+',$D$5+D'+i+',$E$5+E'+i+')','=I'+i+'-H'+i,'=$F$5-I'+i]});
for(let a of ['B5:F5','B8:K13'])sets.getRange(a).setNumberFormat('#,##0;[Red](#,##0);0');
format(sets,'J8:J13',mint,teal,11,true);sets.getRange('B8:F13').format.font={color:'#195DAB',size:10};sets.getRange('B5:F5').format.font={color:'#195DAB',size:10};
bar(sets,15,11,'¹ A to D are emitter counts. Order and test caps apply to accepted sets before and after each change.',sky,grey,10,29);
bar(sets,16,11,'An exchange can change which color binds. An independent test limit can absorb part of the improvement.',sky,grey,10,28);
setup(count,[16,37,22,11,11,11,11,11,36],'E5.2    Rollup by original gate sequence','A dash removes a prior stop. A group continues only with a surviving path. Within a gate the order is P, C, U, F. No scores are added.');
header(count,4,['Unit','Name','Profile or site','G1','G2','G3','G4','G5','Method']);
let blocks={};let labels=P.map(x=>['P'+x.path_id.slice(-2),x.name,x.requirement_id]);block(count,5,labels,24);blocks.Path=[5,42];count.getRange('I5:I42').values=P.map(x=>['Single path']);
count.getRange('D5:H42').formulas=P.map((_,i)=>Array.from({length:5},(_,j)=>j?'=IF(OR('+col(j+2)+(i+5)+'="P",'+col(j+2)+(i+5)+'="C"),Paths!'+col(j+6)+(i+5)+',"-")':'=Paths!G'+(i+5)));
for(let [base,k] of [[45,'Parent-profile'],[81,'Parent']]){
 let groups=new Map();
 for(let [i,x] of P.entries()){let id=x.counterparty_id+(base===45?x.requirement_id:'');if(!groups.has(id))groups.set(id,[]);groups.get(id).push(i+5)}
 let v=[...groups.values()];blocks[k]=[base,base+v.length-1];bar(count,base-1,9,k+' rollup',teal,white,11,24);
 block(count,base,v.map(g=>['CP'+P[g[0]-5].counterparty_id.slice(-2),P[g[0]-5].name,base===45?P[g[0]-5].requirement_id:'All profiles']),24);
 count.getRange('I'+base+':I'+blocks[k][1]).values=v.map(g=>[g.length+' path'+(g.length===1?'':'s')+' at entry']);
 count.getRange('D'+base+':H'+blocks[k][1]).formulas=v.map(g=>Array.from({length:5},(_,j)=>{
  let refs=g.map(i=>col(j+3)+i);let f='"-"';
  for(let z of 'FUCP')f='IF(OR('+refs.map(r=>r+'="'+z+'"').join(',')+'),"'+z+'",'+f+')';return '='+f
 }))
}
setup(dec,[34,13,13,13,15,13,13,16,13],'Zhongji InnoLight     /     Hold new laser commitments','A5a v001     •     19 December 2026     •     Eight profiles held. Verify a profitable uncovered order before committing capital.');
for(let [i,k,desc] of [[4,'Parent','Distinct parent groups'],[12,'Parent-profile','Group and requirement combinations'],[20,'Path','Product, site and mechanism tests']]){
 bar(dec,i,9,desc,navy,white,11,25);header(dec,i+1,['Gate','Entry','Reviewed','Pass','Conditional','Fail','Unknown','Continue','Check']);
 block(dec,i+2,data.funnel.filter(x=>x.basis===k).map(x=>[x.stage,'','','','','','','','']),28);
 let [lo,hi]=blocks[k];
 dec.getRange('B'+(i+2)+':I'+(i+6)).formulas=Array.from({length:5},(_,j)=>{
  let r=i+2+j, c=col(j+3),ref='Rollup!'+c+lo+':'+c+hi;
  return [j?'=H'+(r-1):'=ROWS('+ref+')','=SUM(D'+r+':G'+r+')',...[...'PCFU'].map(z=>'=COUNTIF('+ref+',"'+z+'")'),'=D'+r+'+E'+r,'=B'+r+'-C'+r]
 });
 format(dec,'H'+(i+2)+':H'+(i+6),mint,teal,11,true);
}
bar(dec,28,9,'The five groups reaching the last gate are records checks only. Zero means no formal advancement. Actual available units remain unknown.',sky,ink,10,34);
bar(dec,29,9,'Reconciliation equals entry less reviewed and should read zero. E5.2 full review includes all ratings after a path stops.',sky,grey,10,30);
w.recalculate();
for(let [s,a] of [[dec,'A4:I10'],[sets,'A8:K13']])console.log(JSON.stringify(s.getRange(a).values));
for(let [s,a] of [[dec,'A1:I29'],[sets,'A1:K16'],[paths,'A1:K10'],[check,'A1:F8'],[reg,'A1:F8'],[orig,'A1:F8'],[count,'A1:I10'],[defs,'A1:E8']]){
 let b=await w.render({sheetName:s.name,range:a,scale:.82,format:'png'});await fs.writeFile(s.name+'.png',new Uint8Array(await b.arrayBuffer()))
}
let file=await SpreadsheetFile.exportXlsx(w);await file.save(root+'/A5a_screen.xlsx');

