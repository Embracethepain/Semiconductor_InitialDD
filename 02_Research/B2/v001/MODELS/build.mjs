import {Workbook,SpreadsheetFile} from '@oai/artifact-tool'
import fs from 'node:fs/promises'
const w=Workbook.create(), data=JSON.parse(await fs.readFile('inputs.json','utf8')),dest=process.env.OUTDIR||'.'
const [heat,tco,ph,apps,gate,chain,proof]=['Segments','Buyer cost','Link cases','Applications','Gates','Procurement','Evidence'].map(x=>w.worksheets.add(x))
const navy='#102B42', teal='#046C68', pale='#E7F4F2',ink='#14384A',mut='#476174',lt='#F1F5F8',az='#164DA4',gold='#FDEDC6',orange='#874A00'
const R=(s,r)=>s.getRange(r), char=i=>String.fromCharCode(i+65), set=(s,r,x)=>R(s,r).values=[[x]],fo=(s,r,x)=>R(s,r).formulas=[['='+x]]
function band(s,ref,t,fill=navy,color='#FFFFFF',size=11,ht=29){
 let r=R(s,ref); if(ref.includes(':'))r.merge();set(s,ref.split(':')[0],t);r.format.fill=fill;r.format.font={name:'Calibri',size,color,bold:true};r.format.rowHeightPx=ht;r.format.verticalAlignment='center';r.format.horizontalAlignment='left'
}
function base(s,widths,n,title,desc,freeze=5){
 s.showGridLines=false;s.tabColor=s==heat?teal:navy;let l=char(widths.length-1)
 let b=R(s,'A1:'+l+n);b.format.font={name:'Calibri',size:11,color:ink};b.format.wrapText=true;b.format.rowHeightPx=26;b.format.verticalAlignment='center'
 widths.forEach((v,i)=>R(s,char(i)+'1').format.columnWidthPx=v)
 R(s,'A1').format.rowHeightPx=10
 band(s,'A2:'+l+2,title,'#FFFFFF',navy,17,37);band(s,'A3:'+l+3,desc,pale,teal,11,34)
 R(s,'A4').format.rowHeightPx=10;s.freezePanes.freezeRows(freeze)
}
function table(s,headers,rows,heights=56,i=5){
 let l=char(headers.length-1)
 R(s,'A'+i+':'+l+i).values=[headers];let h=R(s,'A'+i+':'+l+i);h.format.fill=navy;h.format.font={name:'Calibri',color:'#FFFFFF',bold:true,size:11};h.format.rowHeightPx=39
 R(s,'A'+(i+1)+':'+l+(i+rows.length)).values=rows
 rows.forEach((row,j)=>{let r=R(s,'A'+(i+j+1)+':'+l+(i+j+1));r.format.rowHeightPx=heights;if(j%2)r.format.fill=lt})
}
const status={A:['#C2E8DA','#005A49','Attractive'],C:[gold,orange,'Conditional'],U:['#E4EAF0','#475968','Unknown'],X:['#F9DCD6','#89291C','Unattractive']}
base(heat,[58,220,112,112,113,113,113,130,290],20,'Screen the operator and its approving OEM together','B2 v001     /     E8.5     /     19 Dec 2026     /     Provisional. No matched buyer has demonstrated both new access and a reason to switch.')
table(heat,['ID','Purchasing segment','Demand','Product fit','Buyer path','Increment','Advantage','Overall','Why the route could close'],data.seg.map(r=>[r.segment_id,r.segment,...['demand','fit','access','incremental','edge','rating'].map(k=>status[r[k]][2]),r.counterargument]),60)
data.seg.forEach((r,i)=>['demand','fit','access','incremental','edge','rating'].forEach((k,j)=>{let c=R(heat,char(j+2)+(i+6)),[bg,fg]=status[r[k]];c.format.fill=bg;c.format.font={name:'Calibri',size:10,color:fg,bold:j==5};c.format.horizontalAlignment='center'}))
band(heat,'A18:I18','Test the route only if an actual buyer, timing and compatible service can be traced. An unresolved gate stays outside modeled demand.',pale,teal,11,32)
band(heat,'A19:I19','S01 and S02 may describe one purchase. S07 and S10 exclude the direct route. Reopen at the active network operator. See E8.5_segments.csv for roles and evidence.',lt,mut,10,35)
base(ph,[81,110,110,81,92,89,80,86,87,93,109,127],22,'An aggregate 800 Gbit/s service can use two or four modules per path','E8.6     /     Bidirectional point-to-point links. One plug at each end. Two hot paths mean full duplication. Catalog ceilings exclude hosts and cooling.')
table(ph,['Case','Mode','Part','Fiber km','Gbit/s per line','Circuits / path','Hot paths','Ends','Modules','Max W each','Max W total','Fiber RTT (µs)'],data.bench.map(r=>[r.case_id,r.test,r.part,+r.route_km,+r.line_Gbps,null,+r.hot_paths,null,null,null,null,null]),34)
for(let i=6;i<=17;i++){
 fo(ph,'F'+i,'ROUNDUP($B$20/E'+i+',0)');fo(ph,'H'+i,'$D$20');fo(ph,'I'+i,'F'+i+'*G'+i+'*H'+i)
 if(i<=11)fo(ph,'J'+i,'$'+['H','J','L'][Math.floor((i-6)/2)]+'$20');else set(ph,'J'+i,'Unknown')
 fo(ph,'K'+i,'IF(ISNUMBER(J'+i+'),I'+i+'*J'+i+',"Unknown")');fo(ph,'L'+i,'D'+i+'*$F$20*2')
}
band(ph,'A19:L19','Design definitions and reference ceilings     /     B2-ASM-003 to 005 and 011',teal)
R(ph,'A20:L20').values=[['Gbit/s',800,'Ends',2,'µs/km',5,'C09 W',12,'A03 W',18,'A04 W',29.5]]
R(ph,'A20:L20').format.rowHeightPx=38
band(ph,'A21:L21','K4 and K6 are unqualified design cases. K6 requires proof that P04 can carry the agreed 800 Gbit/s service on one optical line.',lt,mut,10,32)
band(ph,'A22:L22','E8.6_benchmarks.csv holds mode-specific limits. Compare K2 with K3 only if two separate 400GE clients are acceptable. A difference between maxima cannot establish energy savings.',pale,teal,10,34)
base(tco,[286,132,132,132,132,132,132],46,'What can a buyer afford to pay for P03?','M03     /     One 100 km aggregate service, 2×400GE on two 400ZR lines versus one 800ZR line. Enter verified inputs in blue. Blank means unknown.',8)
const input=(ref)=>{let b=R(tco,ref);b.format.fill='#ECF3FF';b.format.font={name:'Calibri',size:11,bold:true,color:az};b.setNumberFormat('#,##0.00;[Red](#,##0.00);0.00')}
const group=(row,t)=>band(tco,'A'+row+':G'+row,t,teal)
const row=(i,t,u)=>{set(tco,'A'+i,t);set(tco,'B'+i,u);R(tco,'A'+i+':B'+i).format.rowHeightPx=33}
const nm='#,##0.00;[Red](#,##0.00);0.00'
group(5,'Decision bounds     /     One native currency, five nominal years, no discounting. A negative price ceiling rules out any positive unit price.')
row(6,'Max P03 price at buyer parity','per module')
row(7,'Buyer saving at quoted P03 price','per service')
row(8,'Same service and support accepted?','Enter YES')
input('C8');set(tco,'D8','Currency code');input('E8');set(tco,'F8','Hot paths');set(tco,'G8',1);input('G8');R(tco,'G8').setNumberFormat('0')
R(tco,'G8').dataValidation={rule:{type:'list',values:['1','2']}}
R(tco,'C8').dataValidation={rule:{type:'list',values:['YES','NO']}}
group(9,'Initial outlay     /     Use net prices. Count integration, capacity upgrades, switching, spares and removal once.')
R(tco,'A10:G10').values=[['Design','Modules','Unit price','Host + line','Other setup','Initial total','5-year total']]
for(let i=11;i<=12;i++){
 set(tco,'A'+i,i===11?'Incumbent pair of 400ZR lines':'Candidate P03 aggregate')
 fo(tco,'B'+i,'IF(OR(G8=1,G8=2),G8*\'Link cases\'!I'+(i===11?8:12)+',"Unknown")')
 input('C'+i+':E'+i)
 fo(tco,'F'+i,'IF(COUNT(B'+i+':E'+i+')=4,B'+i+'*C'+i+'+D'+i+'+E'+i+',"Unknown")')
 let r=i===11?23:31
 fo(tco,'G'+i,'IF(COUNT(F'+i+',C'+r+':G'+r+')=6,F'+i+'+SUM(C'+r+':G'+r+'),"Unknown")')
}
group(13,'Annual costs     /     Include fiber and SLA charges, renewal and closure net of recoveries. Use incremental facilities load on a consistent boundary.')
for(let [n,label,u] of [[14,'Year','Dec 31'],[15,'Hours if continuously energized','h/year'],[16,'Incremental facility multiplier','× IT'],[17,'Energy tariff','per kWh'],[18,'Incumbent total measured IT','W average'],[19,'Electricity with facility overhead','per year'],[20,'Fiber, line rent and licenses','per year'],[21,'Service, spares and incidents','per year'],[22,'Other cash costs less recoveries','per year'],[23,'Incumbent recurring total','per year'],[26,'P03 total measured IT','W average'],[27,'Electricity with facility overhead','per year'],[28,'Fiber, line rent and licenses','per year'],[29,'Service, spares and incidents','per year'],[30,'Other cash costs less recoveries','per year'],[31,'P03 recurring total','per year'],[32,'Recurring saving to buyer','per year'],[34,'Value of one continuous IT watt','kWh IT/year'],[35,'Energy cost per continuous IT watt','per year'],[36,'Cumulative unit energy exposure','kWh IT'],[38,'Check price ceiling against costs','gap at parity']])row(n,label,u)
group(25,'Candidate     /     Apply the same protection and traffic envelope. Do not monetize unused headroom.')
for(let i of [16,17,18,20,21,22,26,28,29,30])input('C'+i+':G'+i)
for(let i of [10,14,23,31,32,36]){let b=R(tco,'A'+i+':G'+i);b.format.fill=lt;b.format.font={bold:true,color:ink,size:11,name:'Calibri'}}
for(let r of [6,7,11,12,19,23,27,31,32,34,35,36,38])R(tco,'C'+r+':G'+r).setNumberFormat(nm)
for(let i=2;i<=6;i++){
 let a=char(i),yr=2025+i
 set(tco,a+14,yr)
 const f=(r,s)=>fo(tco,a+r,s.replaceAll('@',a))
 f(15,'(DATE(@14+1,1,1)-DATE(@14,1,1))*24')
 for(let j of [18,26]){
 f(j+1,'IF(AND(COUNT(@16,@17,@'+j+')=3,@16>=1,@17>=0,@'+j+'>=0),@'+j+'*@15*@16*@17/1000,"Unknown")')
 f(j+5,'IF(COUNT(@'+(j+1)+':@'+(j+4)+')=4,SUM(@'+(j+1)+':@'+(j+4)+'),"Unknown")')
 }
 f(32,'IF(COUNT(@23,@31)=2,@23-@31,"Unknown")')
 f(34,'@15/1000');f(35,'IF(AND(COUNT(@16:@17)=2,@16>=1,@17>=0),@34*@16*@17,"Unknown")')
 f(36,'SUM($C34:@34)')
}
R(tco,'C34:G36').setNumberFormat('0.000')
fo(tco,'C6','IF(AND(C8="YES",LEN(E8)=3,COUNT(G11,B12,D12,E12,C31:G31)=9),(G11-D12-E12-SUM(C31:G31))/B12,"Unknown")')
fo(tco,'C7','IF(COUNT(C6,G12)=2,G11-G12,"Unknown")')
fo(tco,'C38','IF(ISNUMBER(C6),ROUND(G11-C6*B12-D12-E12-SUM(C31:G31),2),"Unknown")')
band(tco,'D6:G6','Requires equivalent service, currency, baseline and all non-price inputs.',pale,teal,10,37)
band(tco,'D7:G7','Positive favors P03. Keep buyer savings separate from supplier cash.',lt,mut,10,34)
band(tco,'A40:G40','Sources     /     B1-S19 slide 9, OIF 800ZR Table 5, B2-ASM-003 to 012. Apply only to the 2×400 mapping. Both ends are modeled together.',lt,mut,10,34)
band(tco,'A41:G41','Use one or two independent full paths. Record documented zeroes explicitly. Include avoided costs only if the buyer can release them.',lt,mut,10,34)
band(tco,'A42:G42','Include nonrecoverable duties and taxes once. Exclude financing, income and recoverable tax. Convert mixed currencies separately.',lt,mut,10,35)
base(apps,[55,188,202,280,217,235,65],20,'Size the traffic that crosses the site boundary','E8.4     /     C means investigate, U means unresolved, X excludes the specific conversion. Distances describe test designs or named cases.')
table(apps,['ID','Workload','Topology','Evidence and test scope','Candidate maturity','Substitution risk','Fit'],data.apps.map(r=>[r.application_id,r.workload,r.topology,r.evidenced_constraint,r.product_maturity,r.substitution_or_blocker,r.technical_fit]),116)
base(gate,[65,82,181,300,188,204,156],15,'A missing gate keeps the case out of modeled demand','E8.6     /     B4a screens G01–04. B4b verifies G05–08. The GB2 review checks overlap and eligibility before any model entry.')
table(gate,['ID','Stage','Test','Minimum proof','If unknown','Close this route if','Owner'],data.gate.map(r=>[r.gate_id,r.stage,r.test,r.pass_evidence,r.unknown_treatment,r.exclusion_trigger,r.owner]),114)
base(chain,[60,154,182,251,181,84,163,198],20,'Who can issue an optics order?','E8.6     /     Solid means the duty or published process is documented. Dashed means inference. None means unknown. C01 and C02 are independent examples.')
table(chain,['Path','Evidence','From','Action','To','Line','Scope','Still unresolved'],data.edge.map(r=>[r.chain_id,r.kind,r.origin,r.action,r.destination,r.line,r.evidence_scope,r.unresolved]),95)
base(proof,[135,225,263,137,231,440],data.sources.length+6,'Primary documents and comparison boundaries','Match source IDs to the claim register and exhibit rows. Unknown publication dates use the dated events identified in SOURCES.csv.')
table(proof,['Source','Issuer','Title','Date or event','Locator','Original or control file'],data.sources.map(r=>[r.source_id,r.issuer,r.title,r.publication_date==='Unknown'?'Event '+r.event_date:r.publication_date,r.page_or_section,r.url||r.local_path]),158)
const roles=w.worksheets.add('Buyer roles')
base(roles,[60,170,228,198,181,214,155,223,227],17,'The specifier and the buyer can be different parties','E8.5     /     Generic roles. A separate component order, bill of materials, substitution rights and current coverage require direct evidence.')
table(roles,['ID','Segment','Demand mechanism','Product and mode','Specifies','Possible optics buyer','Actual buyer','Incumbent overlap','Eligibility and release'],data.seg.map(r=>[r.segment_id,r.segment,r.demand_mechanism,r.product_and_mode,r.specifier,r.optics_purchase_role,r.actual_buyer,r.overlap_risk,r.qualification_and_eligibility]),137)
const camp=w.worksheets.add('Campus cost')
base(camp,[305,130,130,130,130,130,130],25,'What must a second fiber pair cost to justify LR2?','M06   /   20 km, 2×400GE only. Compare one pair with two ER1 pairs at the same failure tolerance, service and term. Unverified designs stay unknown.',5)
function blue(x){let b=R(camp,x);b.format.fill='#ECF3FF';b.format.font={name:'Calibri',size:11,bold:true,color:az};b.setNumberFormat(nm)}
band(camp,'A5:G5','Inputs     /     One quote currency. Both ends. Excess fiber value must be avoidable under the incumbent contract.',teal)
R(camp,'A6:G6').values=[['One-pair design and support verified?','Enter YES',null,'Currency code',null,'Term, years',null]]
R(camp,'C6').dataValidation={rule:{type:'list',values:['YES','NO']}}
blue('C6');blue('E6')
const cRow=(i,l,u)=>{set(camp,'A'+i,l);set(camp,'B'+i,u);R(camp,'A'+i+':G'+i).format.rowHeightPx=33}
cRow(6,'Equivalent one-pair service accepted?','Enter YES')
for(const [i,n,u] of [[7,'Candidate less split setup, excluding fiber','per service'],[8,'F   /   Avoidable up-front second-pair cost','per service'],[10,'Operating year','Dec 31'],[11,'Candidate running cost excluding fiber','per year'],[12,'Split running cost excluding fiber','per year'],[13,'Avoidable second-pair rent','per year'],[14,'Nonfiber premium','per year'],[15,'Net recurring saving','per year'],[17,'K   /   Five-year nonfiber premium','per service'],[18,'Break-even flat annual pair rent','per year'],[19,'Five-year saving vs split lines','per service'],[20,'Check saving identity','zero expected']])cRow(i,n,u)
for(let r of [10,14,15,17,18,19,20]){let b=R(camp,'A'+r+':G'+r);b.format.fill=r===18?pale:lt;b.format.font={bold:true,color:ink,size:11,name:'Calibri'}}
for(let r of ['C7','C8','C11:G13'])blue(r)
for(let r of ['C14:G15','C17:C20'])R(camp,r).setNumberFormat(nm)
for(let i=2;i<=6;i++){
 const a=char(i),f=(r,s)=>fo(camp,a+r,s.replaceAll('@',a))
 set(camp,a+10,2025+i)
 f(14,'IF(COUNT(@11:@12)=2,@11-@12,"Unknown")')
 f(15,'IF(COUNT(@13:@14)=2,@13-@14,"Unknown")')
}
fo(camp,'G6','COUNT(C10:G10)')
fo(camp,'C17','IF(AND(C6="YES",LEN(E6)=3,COUNT(C7,C14:G14)=6),C7+SUM(C14:G14),"Unknown")')
fo(camp,'C18','IF(COUNT(C17,C8)=2,(C17-C8)/G6,"Unknown")')
fo(camp,'C19','IF(COUNT(C17,C8,C13:G13)=7,C8+SUM(C13:G13)-C17,"Unknown")')
fo(camp,'C20','IF(ISNUMBER(C19),ROUND(C19-(C8-C7+SUM(C15:G15)),2),"Unknown")')
band(camp,'D7:G7','Include module price, delivery, switching and nonrecoverable taxes.',lt,mut,10,35)
band(camp,'D8:G8','Keep a documented zero where a sunk charge cannot be avoided.',lt,mut,10,35)
band(camp,'D18:G18','Only a rent above this level favors the candidate at a flat tariff.',pale,teal,10,33)
band(camp,'D19:G19','Uses actual annual entries. Positive favors the one-pair design.',lt,mut,10,33)
band(camp,'A22:G22','B2-ASM-014    /    Five nominal years, no financing, income tax or discounting. Hold common fiber cost constant. Enter only nonrecoverable charges.',lt,mut,10,34)
band(camp,'A23:G23','A supported one-pair incumbent could remove the fiber advantage. Test its quote separately. No LR2 mapping, approval, rent or savings are assumed.',lt,mut,10,35)

const val=(s,a)=>R(s,a).values[0][0]
function eq(s,a,v){let x=val(s,a);if(typeof v==='number'?typeof x!=='number'||Math.abs(x-v)>1e-6:x!==v)throw Error(a+' found '+x+' expected '+v)}
w.recalculate()
eq(ph,'K6',48);eq(ph,'K8',72);eq(ph,'K10',59);eq(ph,'K11',118);eq(ph,'K12','Unknown');eq(tco,'C6','Unknown');eq(tco,'G36',43.824)
set(tco,'C8','YES');set(tco,'E8','USD');R(tco,'C11:E12').values=[[10,0,0],[18,0,0]]
const rr=[16,17,18,20,21,22,26,28,29,30]
for(let i of rr)R(tco,'C'+i+':G'+i).values=[Array(5).fill(i===16?1:0)]
w.recalculate();eq(tco,'C6',20);eq(tco,'C7',4);eq(tco,'C38',0)
set(tco,'G8',2);set(tco,'G28',4);w.recalculate();eq(tco,'C6',19);eq(tco,'C7',4)
set(tco,'C8','NO');w.recalculate();eq(tco,'C7','Unknown')
set(tco,'C8','YES');set(tco,'G28',null);w.recalculate();eq(tco,'C6','Unknown')
set(tco,'G8',1);set(tco,'C8',null);set(tco,'E8',null);R(tco,'C11:E12').clear({applyTo:'contents'})
for(let i of rr)R(tco,'C'+i+':G'+i).clear({applyTo:'contents'})
w.recalculate();eq(tco,'C6','Unknown');eq(tco,'C7','Unknown')
set(camp,'C6','YES');set(camp,'E6','USD');set(camp,'C7',60);set(camp,'C8',10)
R(camp,'C11:G13').values=[Array(5).fill(5),Array(5).fill(3),Array(5).fill(13)]
w.recalculate();eq(camp,'C17',70);eq(camp,'C18',12);eq(camp,'C19',5);eq(camp,'C20',0)
set(camp,'C6','NO');w.recalculate();eq(camp,'C18','Unknown')
for(let a of ['C6','E6','C7:C8','C11:G13'])R(camp,a).clear({applyTo:'contents'})
w.recalculate();eq(camp,'C18','Unknown');eq(camp,'C19','Unknown')
console.log((await w.inspect({kind:'table',range:"'Buyer cost'!A6:G12",include:'values,formulas',tableMaxRows:7,tableMaxCols:7})).ndjson)
console.log((await w.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:10},summary:'formula errors'})).ndjson)
for (const [sheetName,range] of [['Segments','A1:I19'],['Link cases','A1:L22'],['Buyer cost','A1:G42'],['Gates','A1:G14'],['Applications','A1:G19'],['Procurement','A1:H19'],['Evidence','A1:F10'],['Buyer roles','A1:I16'],['Campus cost','A1:G23']]) {
 let blob=await w.render({sheetName,range,scale:.82,format:'png'})
 await fs.writeFile(sheetName+'.png',new Uint8Array(await blob.arrayBuffer()))
}
await (await SpreadsheetFile.exportXlsx(w)).save(dest+'/B2_buyer_tests.xlsx')
console.log('Checks passed')
