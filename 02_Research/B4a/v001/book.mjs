import fs from 'node:fs/promises';
import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
import {execFileSync} from 'node:child_process';
const out=process.argv[2];
const [projects,keys,watch,cites,aliases]=JSON.parse(execFileSync("python3",["-c","import json,csv,sys; print(json.dumps([list(csv.DictReader(open(p)))for p in sys.argv[1:]]))",...['EXHIBITS/E9.1_data.csv','EXHIBITS/E9.2_keys.csv','EXHIBITS/E9.3_watch.csv','SOURCES.csv','ORIGINS.csv'].map(f=>out+'/'+f)],{maxBuffer:6e6}));
const wb=Workbook.create(),list=['Screen','Research','Projects','Keys','Register','Evidence'],[s,w,p,k,r,e]=list.map(a=>wb.worksheets.add(a));
const ink='#152C42',line='#087673',blue='#274C68',red='#A3402B',letters='ABCDEFGHIJKLMNOPQRSTUVWXYZ';
const cell=(sheet,addr,v)=>sheet.getRange(addr).values=[[v]];
function setup(t,cols,n){
 t.showGridLines=false;t.tabColor=t===s||t===w?ink:line;
 const space=t.getRange('A1:'+letters[cols.length-1]+n);
 space.format.font={name:'Calibri',size:10,color:ink};space.format.verticalAlignment='center';space.format.wrapText=true;
 cols.forEach((v,i)=>{t.getRange(letters[i]+'1').format.columnWidthPx=v});
 t.getRange('A1').format.rowHeightPx=9;
}
function title(t,y,a,z,v,sub=false){
 let b=t.getRange(a+y+':'+z+y);b.merge();cell(t,a+y,v);b.format.font={name:'Calibri',size:sub?11:16,bold:!sub,color:sub?blue:ink};b.format.rowHeightPx=sub?33:39;
 if(!sub)b.format.borders={bottom:{style:'thin',color:line}};
}
function head(t,range,cols){
 let b=t.getRange(range);b.values=[cols];b.format.fill=blue;b.format.horizontalAlignment='center';b.format.rowHeightPx=36;b.format.font={size:10,bold:true,color:'#FFFFFF',name:'Calibri'};
}
function grid(t,ttl,gloss,cols,h,arr){
 const n=arr.length+4,l=letters[cols.length-1];setup(t,cols,n);
 const max=t===p||t===k?'H':t===w?'E':t===r?'D':'E';
 title(t,2,'A',max,ttl);title(t,3,'A',max,gloss,true);head(t,'A4:'+l+'4',h);
 t.getRange('A5:'+l+n).values=arr;
 const tab=t.tables.add('A4:'+l+n,true,t.name+'Table');tab.showFilterButton=true;tab.style='TableStyleLight1';
 arr.forEach((row,i)=>{
  let n=i+5,b=t.getRange('A'+n+':'+l+n);
  const lines=row.map((v,j)=>String(v||'').split('\n').reduce((a,b)=>a+Math.max(1,Math.ceil(b.length/Math.max(5,(cols[j]-22)/7.6))),0));
  b.format.rowHeightPx=Math.min(395,Math.max(35,18*Math.max(...lines)+18));
  b.format.fill=i%2?'#EFF4F6':'#FFFFFF';
 }); t.freezePanes.freezeRows(4);
}
const short=a=>a.split('|')[0];
grid(w,'E9.3   /   Eight internal file checks','Provisional research order only. All eight remain outside the four-gate shortlist. See Projects for current exclusions.',[68,196,135,334,337,285,290,300,280,130],['Rank','Ecosystem','Project ID','Reason to check','Question to resolve','Competing explanation','Demand evidence','Product test','Timing','Claim ID'],watch.map(d=>[+d.priority,d.account,d.project_id,d.why_now,d.critical_question,d.strongest_objection,d.demand_record,d.fit,d.timing,short(d.claim_ids)]));
grid(p,'E9.1   /   Project and programme gates','P passes this test alone. C has partial evidence. U is unknown. F excludes only the specified route. Ratings are original research inputs.',[142,270,140,82,82,82,82,117,185,159,358,312,130,220],['Project ID','Project or programme','Test key','G01','G02','G03','G04','Decision','Maturity','Demand class','Gate rationale','Coverage check','Claim ID','Record keys'],projects.map(d=>[d.project_id,d.project,d.opportunity_id,d.G01,d.G02,d.G03,d.G04,null,d.maturity,d.demand,d.decision_basis,d.baseline_match,short(d.claim_ids),d.publication_dates.split('|').map(v=>v.split(' ')[0]).join(' ')]));
grid(k,'E9.2   /   Provisional purchase keys','These are unresolved tests. Two Mäntsälä records share one possible egress. No verified purchase identity follows from a key.',[145,267,166,82,82,82,82,117],['Test key','Project or programme','Linked projects','G01','G02','G03','G04','Decision'],keys.map(d=>[d.opportunity_id,d.name,d.projects,null,null,null,null,null]));
for(const t of [p,k]){
 const n=t===p?50:49;
 if(t===k) k.getRange('D5:G49').formulas=keys.map((d,i)=>[...'DEFG'].map(c=>{
  const count=code=>'COUNTIFS(Projects!$C$5:$C$50,$A'+(i+5)+',Projects!'+c+'$5:'+c+'$50,"'+code+'")';
  return '=IF('+count('F')+'>0,"F",IF('+count('U')+'>0,"U",IF('+count('C')+'>0,"C",IF(AND('+count('P')+'>0,'+count('P')+'=COUNTIF(Projects!$C$5:$C$50,$A'+(i+5)+')),"P","U"))))';
 }));
 t.getRange('H5:H'+n).formulas=Array.from({length:n-4},(_,i)=>['=IF(COUNTIF(D'+(5+i)+':G'+(5+i)+',"F")>0,"EXCLUDE",IF(COUNTIF(D'+(5+i)+':G'+(5+i)+',"P")=4,"PASS","HOLD"))']);
 t.getRange('D5:H'+n).format.horizontalAlignment='center';
 for(const [code,fill,fg]of [['P','#DBF1EA','#005D55'],['F','#F9E4DC',red],['EXCLUDE','#F9E4DC',red],['C','#FCF2D9','#825006'],['U','#EFF2F6','#455D6C']]) t.getRange('D5:H'+n).conditionalFormats.add('cellIs',{operator:'equal',formula:'"'+code+'"',format:{fill,font:{bold:true,color:fg}}});
}
grid(r,'E9.1   /   Project details and sourcing checks','All amounts and operating milestones are scoped to their cited events. Unknown applies to every unverified optical order issuer.',[136,228,214,355,274,244,300,315,285,300,264,180,254,332,334,283,323,314,285,280,290],['Project ID','Name','Location','Deployment','Operator or provider','Owner or sponsor','Sites and rights','Financing or contract','Compute','Power','Customer','Distance','Rate','Connectivity','Technology','Partners','Authority evidence','Product test','Alternative','Access check','Critical question'],projects.map(d=>[d.project_id,d.project,d.project_geography,d.deployment,d.operator_or_provider,d.owner_or_sponsor,d.sites_and_title,d.funding_or_contract,d.compute,d.power,d.end_customer,d.distance,d.rate,d.connectivity,d.optical_evidence,d.suppliers_or_related_actors,d.authority_evidence,d.product_test,d.alternative,d.access_check,d.critical_question]));
grid(e,'Evidence   /   Public statements and original records','Use the record keys in Projects. Publication confirms a statement. Completion and qualification need separate evidence.',[95,170,210,120,375,242,380,390,136],['Key','Source ID','Publisher','Published','Title','Page or section','Evidence and limits','Original URL','Claim ID'],aliases.map(a=>{let d=cites.find(q=>q.source_id===a.source_id);return [a.local_key,a.source_id,d.issuer,new Date(d.publication_date+'T00:00:00Z'),d.title,d.page_or_section,d.notes,d.url,a.claim_id]}));
e.getRange('D5:D'+(4+aliases.length)).setNumberFormat('dd mmm yyyy');
setup(s,[308,110,110,110,110,110,116],26);
title(s,2,'A','G','B4a   /   No open optical purchase clears the screen');
title(s,3,'A','G','19 December 2026    •    Preliminary    /    Start with SURF and Neos records. Keep all research leads outside the sales pipeline.',true);
for(const [a,tab,n,label] of [[5,'Projects',50,'Project and programme records'],[13,'Keys',49,'Provisional purchase keys']]){
 head(s,'A'+a+':G'+a,[label,'Pass','Partial','Fail','Unknown','Total','Variance']);
 for(let m=0;m<5;m++){
  const y=a+m+1,range=tab+'!'+letters[m+3]+'5:'+letters[m+3]+n;
  cell(s,'A'+y,['G01    Project and purchase timing','G02    Unmet or replacement need','G03    Matching optical design','G04    Plausible buying authority','Combined    /    Partial includes all holds'][m]);
  const codes=m===4?['PASS','HOLD','EXCLUDE','UNKNOWN']:['P','C','F','U'];
  s.getRange('B'+y+':G'+y).formulas=[[...codes.map(c=>'=COUNTIF('+range+',"'+c+'")'),'=COUNTA('+tab+'!A5:A'+n+')','=SUM(B'+y+':E'+y+')-F'+y]];
  let b=s.getRange('A'+y+':G'+y);b.format.fill=m===4?'#D8ECE8':m%2?'#F0F5F7':'#FFFFFF';b.format.rowHeightPx=31;if(m===4)b.format.font={bold:true,color:ink};
  s.getRange('B'+y+':G'+y).format.horizontalAlignment='center';
 }
}
title(s,20,'A','G','Gates are independent. An F excludes the route. Otherwise any partial or unknown result holds it. Variance should equal zero.',true);
title(s,21,'A','G','One possible Finnish egress spans two projects. Keys track unresolved tests. The number of actual unannounced purchases is unknown.',true);
title(s,22,'A','G','Research ranks are fixed at the cut-off. The gate counts recalculate from the project ratings for this fixed set of records.',true);
if (process.argv.includes('--test')) {
function test(addr,val) { if (s.getRange(addr).values[0][0]!==val)throw Error(addr+' expected '+val+' got '+s.getRange(addr).values[0][0]) }
wb.recalculate();test('B10',0);test('B18',0);
p.getRange('D5:G5').values=[['P','P','P','P']];wb.recalculate();test('B10',1);test('B18',1);
p.getRange('D5').values=[['F']];wb.recalculate();test('D10',8);test('D18',8);
p.getRange('D5').values=[['U']];wb.recalculate();test('B10',0);test('B18',0);test('C18',38);
p.getRange('D7:G7').values=[['P','P','P','P']];wb.recalculate();test('B10',1);test('B18',0);
p.getRange('D8:G8').values=[['P','P','P','P']];wb.recalculate();test('B10',2);test('B18',1);
console.log('PASS tests')
process.exit(0)
}
wb.recalculate();
console.log((await wb.inspect({kind:'table',range:'Screen!A5:G18',include:'values,formulas',tableMaxRows:16,tableMaxCols:7,maxChars:1500})).ndjson);
console.log((await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!',options:{useRegex:true,maxResults:10}})).ndjson.slice(0,250));
for(const [i,t] of list.entries()){const blob=await wb.render({sheetName:t,range:['A1:G22','A1:E7','A1:H8','A1:H8','A1:D7','A1:E7'][i],scale:0.85,format:'png'});await fs.writeFile(t+'.png',new Uint8Array(await blob.arrayBuffer()));}
const file=await SpreadsheetFile.exportXlsx(wb);await file.save(out+'/B4a_Screen.xlsx');
