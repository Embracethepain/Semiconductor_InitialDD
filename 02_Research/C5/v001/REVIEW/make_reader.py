"""Build the offline decision reader from the CSV handover. No network calls."""
import os,csv,json
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
files={'map':'EXHIBITS/E13.1_data','opt':'EXHIBITS/E13.2_data','questions':'EXHIBITS/E13.3_data','gates':'EXHIBITS/E13.2_gates','claims':'CLAIMS','sources':'SOURCES','timeline':'EXHIBITS/E13.3_timeline','overlap':'EXHIBITS/E13.1_overlap','ass':'ASSUMPTIONS'}
data={n:list(csv.DictReader(open(p+'.csv',encoding='utf-8-sig'))) for n,p in files.items()}
html="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>C5 • Partnership decision</title>
<style>
*{box-sizing:border-box}body{margin:0 auto;max-width:1220px;padding:26px 4vw 50px;color:#173548;background:#fff;font:16px/1.48 system-ui,sans-serif}
h1{font-size:clamp(28px,3vw,42px);line-height:1.13;letter-spacing:-.03em;margin:21px 0 15px}p{margin:7px 0 13px}small,.top{font-size:12px;color:#466473;letter-spacing:.025em} .top{font-weight:750;color:#006962;display:flex;justify-content:space-between;gap:12px;border-bottom:1px solid #244c5c;padding-bottom:13px}
button,input,select{font:inherit;background:white;color:#163447;border:1px solid #91a6b0;padding:8px 12px;border-radius:4px}button,select{cursor:pointer}button:hover,summary:hover{color:#006861;background:#e8f4f0} nav{display:flex;flex-wrap:wrap;gap:6px;padding:12px 0 18px;border-bottom:1px solid #ccd9db} nav button{border:0;font-size:15px;font-weight:650}button[aria-pressed=true]{background:#075e5a;color:white}h2{font-size:24px;color:#0c4f54;margin:22px 0 6px}a{color:#006760;text-underline-offset:3px}
summary{cursor:pointer;padding:15px 3px;color:#12364b;font-weight:650}details{border-bottom:1px solid #d5dfe2}details details{margin-left:18px}article{padding:0 12px 15px}dl{display:grid;grid-template-columns:24% 1fr;gap:8px 16px}dt{font-weight:600;color:#426070}dd{margin:0;overflow-wrap:anywhere}
label{font-weight:600} .line{display:grid;grid-template-columns:1fr 240px;gap:16px;padding:12px 0;border-bottom:1px solid #cfdcdb;align-items:center} .line small{display:block;font-size:14px;letter-spacing:0;font-weight:400}.line select{width:100%} .rule{padding:15px 20px;background:#edf6f3;border-left:4px solid #007167;margin:18px 0}.rule strong{color:#005a55;font-size:18px}.tag{font-weight:700;color:#975320}.row{display:flex;flex-wrap:wrap;gap:10px;align-items:center}#filter{width:min(100%,520px);margin:12px 0}footer{margin-top:24px;border-top:1px solid #234353;padding-top:10px}#count{margin-left:8px}
@media(max-width:680px){.line,dl{grid-template-columns:1fr;gap:5px}.line select{margin-top:6px}dd{margin-bottom:6px}.top{flex-direction:column}.row button{font-size:14px}body{font-size:15px}.line small{font-size:13px}}
</style>
<div class="top"><span>ZHONGJI INNOLIGHT　 /　 C5　 /　 SLIDE 13</span><span>PROVISIONAL　 •　 19 DEC 2026 CUTOFF</span></div>
<h1>Check one NPO customer deadline before adding a partner</h1>
<p>Keep the current team in charge. Tower reports early device production, and OIF documents a host test setup. The customer release, enforceable access and incremental value still need evidence.</p>
<nav id="tabs"></nav><main id="main"></main>
<footer><small>Confidential working material　 •　 C5 v001　 •　 Prepared 21 December 2026　 •　 No release, funding, outreach or hiring authority</small></footer>
<script>
const data=DATAHERE;
const D=document, by=id=>D.getElementById(id), main=by('main');
const esc=x=>String(x).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const labels={check:'Decision check',map:'E13.1 Capability map',opt:'E13.2 Options',questions:'E13.3 Questions',timeline:'Milestones',overlap:'Overlap',claims:'Claims',sources:'Sources',ass:'Rules'};
const heading={map:'Existing capabilities and possible gaps',opt:'Compare remedies with existing programs',questions:'Internal questions and counterarguments',timeline:'Separate each stage of progress',overlap:'Assign each economic effect once',claims:'Claim register',sources:'Sources and exact locators',ass:'Decision rules and unknown inputs'};
const cols={map:['map_id','platform','control_point'],opt:['option_id','requirement','current_disposition'],questions:['question_id','priority','internal_question'],timeline:['event_or_reference_date_and_posting','subject','evidence_stage'],overlap:['shared_id','route_or_control'],claims:['claim_id','inference_status','claim'],sources:['source_id','title'],ass:['assumption_id','input_name']};
const names={map:'E13.1_data',opt:'E13.2_data',questions:'E13.3_data',timeline:'E13.3_timeline',overlap:'E13.1_overlap',claims:'CLAIMS',sources:'SOURCES',ass:'ASSUMPTIONS'};
function emitCSV(t,rows){const q=s=>'"'+String(s).replaceAll('"','""')+'"';const lines=[Object.keys(data[t][0]),...rows.map(r=>Object.values(r))].map(l=>l.map(q).join(',')).join('\\r\\n');const a=D.createElement('a');a.href=URL.createObjectURL(new Blob(['\\uFEFF',lines],{type:'text/csv;charset=utf-8'}));a.download=names[t]+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
function sourceLink(k){const s=data.sources.find(r=>r.source_id===k);return s&&s.url?'<a target="_blank" rel="noreferrer noopener" title="'+esc(s.title)+'" href="'+esc(s.url)+'">'+esc(k)+'</a>':esc(k)}
function datum(k,v){
 if(k==='url'&&v)return '<a href="'+esc(v)+'" target="_blank" rel="noreferrer noopener">Open public original</a>';
 if(k==='source_ids')return v.split('|').map(sourceLink).join(' · ');
 if(k==='claim_ids')return v.split('|').map(id=>{const c=data.claims.find(r=>r.claim_id===id);return '<details><summary>'+esc(id)+' · '+esc(c.inference_status)+'　'+esc(c.claim)+'</summary>'+esc(c.source_locator)+'<p>'+esc(c.limitations)+'</p>'+datum('source_ids',c.source_ids)+'</details>'}).join('');
 return esc(v||'—').replaceAll('|',' · ')
}
function records(t){
 main.innerHTML='<h2>'+heading[t]+'</h2><div class="row"><input id="filter" type="search" aria-label="Filter records" placeholder="Search any field or ID"><button id="export">Export visible CSV</button><small id="count"></small></div><div id="rows"></div>';
 let found=[];
 function display(){
 const term=by('filter').value.toLowerCase();found=data[t].filter(r=>Object.values(r).join(' ').toLowerCase().includes(term));
 by('count').textContent=found.length+' of '+data[t].length+' records';
 by('rows').innerHTML=found.map(r=>'<details><summary>'+cols[t].map(k=>esc(r[k])).join('　·　')+'</summary><article><dl>'+Object.entries(r).filter(([k,v])=>v&&!cols[t].includes(k)).map(([k,v])=>'<dt>'+esc(k.replaceAll('_',' '))+'</dt><dd>'+datum(k,v)+'</dd>').join('')+'</dl></article></details>').join('')||'<p>No matching records.</p>'}
 by('filter').oninput=display;by('export').onclick=()=>emitCSV(t,found);display()
}
const demo=['n','u','u','u','u','u','u','u'];
const fields=['Release and internal file access approved','Dated customer mandate','Uncovered cause after existing plans','Usable right and feasible legal route','Enough time to act','Material value and affordable downside','Need for separate execution','Would waiting lose the right?'];
function result(y){
 const [p,c,g,r,t,v,s,u]=y;
 if(p!=='y')return ['Monitor publicly','Internal access and C5 release remain unconfirmed. The proposed next step is a single host qualification record check after permission.'];
 if(c==='n')return ['Monitor','Reopen at a dated platform decision. No customer mandate supports a new workstream.'];
 if(g==='n')return ['Close the additional option','Current programs cover the requirement. Keep the existing owner.'];
 if(r==='n'||t==='n'||v==='n')return ['Reject this route','The proposed right is unusable, late or economically insufficient. Reconsider only a changed route or new evidence.'];
 if(c==='u')return ['Check one customer file','Confirm the host, named buyer, test limits, and decision date. Stop at the next authorized review.'];
 if(g==='u')return ['Isolate the cause','Test against existing rights, measured results and the earliest internal pass date. Route source-only problems to A.'];
 if(s==='n')return ['Use the current program','No distinct mandate is needed. A purchase or transfer would still require its own approval.'];
 if([r,t,v,s,u].includes('u'))return [u==='y'?'Flag a time-sensitive evidence gap':'Hold for evidence','Resolve every missing legal, timing, economic and ownership test. No activation follows from a deadline alone.'];
 return [u==='y'?'Request immediate D1 review':'Request scheduled D1 review','The hypothetical evidence supports a scope decision. Require D2 challenge and explicit sponsor authorization before launching a separate effort.'];
}
function decision(){
 main.innerHTML='<h2>When would the recommendation change?</h2><p>Change the evidence assumptions below. Examples are hypothetical and stay in this browser session. They cannot change the project’s release status.</p><div class="row"><button id="base">Current record</button><button id="covered">Example · covered</button><button id="urgent">Example · urgent</button><button id="late">Example · too late</button></div><div class="rule" id="answer" aria-live="polite"></div><div id="picks"></div><p><small>G0–G6 are proposed C5 review steps. Urgency requires an actionable deadline before the next routine review. Alert D1 promptly to a documented urgent, material exposure even if action is still on hold. See Rules for the timing and value tests.</small></p>';
 by('picks').innerHTML=fields.map((f,i)=>'<div class="line"><label for="g'+i+'">'+(i===7?'Timing':'G'+i)+' · '+f+'<small>'+esc(i===7?data.ass[3].definition:data.gates[i].pass_threshold)+'</small></label><select id="g'+i+'"><option value="u">Unknown</option><option value="y">Yes</option><option value="n">No</option></select></div>').join('');
 const outcome=()=>{let x=fields.map((f,i)=>by('g'+i).value);let a=result(x);by('answer').innerHTML='<strong>'+esc(a[0])+'</strong><div>'+esc(a[1])+'</div><small class="tag">'+(x.join('')===demo.join('')?'CURRENT RECORD · C5 BLOCKED':'HYPOTHETICAL ONLY · NO AUTHORIZATION')+'</small>'};
 const set=a=>{fields.forEach((f,i)=>by('g'+i).value=a[i]);outcome()};
 by('base').onclick=()=>set(demo);by('covered').onclick=()=>set('yynuuuuu');by('urgent').onclick=()=>set('yyyyyyyy');by('late').onclick=()=>set('yyyynyyy');by('picks').onchange=outcome;set(demo)
}
function tab(t){by('tabs').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',String(b.id===t)));if(t==='check')decision();else records(t)}
Object.entries(labels).forEach(([t,l])=>{let b=D.createElement('button');b.id=t;b.textContent=l;b.onclick=()=>tab(t);by('tabs').appendChild(b)});tab('check')
</script></html>"""
Path('C5_review.html').write_text(html.replace('DATAHERE',json.dumps(data,ensure_ascii=False).replace('</','<\\/')))

