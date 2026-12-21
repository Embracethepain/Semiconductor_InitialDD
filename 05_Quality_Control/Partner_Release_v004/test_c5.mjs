// Run from the repository root with Node. Evaluate the standalone function only.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import vm from 'node:vm';
const folder=new URL('./',import.meta.url);
const html=fs.readFileSync(new URL('C5_review_v002.html',folder),'utf8');
const release=html.slice(html.indexOf('function result(y,materialRisk=false){'),html.indexOf('function decision(){'));
const decide=vm.runInNewContext('('+release.trim()+')',Object.create(null),{timeout:1000});
const extract=s=>s.split('const data=')[1].split('\n')[0];
assert.equal(extract(html),extract(fs.readFileSync('02_Research/C5/v001/C5_review.html','utf8')));
let immediate=0,eligible=0,unknown=0;
for(let i=0;i<6561;i++){
 const y=[...i.toString(3).padStart(8,'0')].map(d=>'uyn'[d]),k=y.join(''),x=decide(y);
 assert.equal(x.urgent,k[7]==='y'&&k[5]==='y');
 assert.equal(x.alert.startsWith('Notify D1 immediately'),x.urgent);
 assert.equal(x.eligible,['yyyyyyyy','yyyyyyyn'].includes(k));
 assert.equal(x.evidence.includes('Hold'),k.includes('u'));
 assert.ok(x.limits.includes('No action authorized'));
 if(k[0]!=='y')assert.match(x.status,/File access is blocked/);
 if(k[6]==='n')assert.match(x.route,/existing owner/);
 if(k.startsWith('yyy')&&k.slice(3,6).includes('n'))assert.equal(x.status,'Reject this route');
 const risk=decide(y,true);
 assert.equal(risk.urgent,k[7]==='y');
 assert.equal(risk.eligible,x.eligible);
 assert.equal(risk.status,x.status);
 assert.equal(risk.route,x.route);
 assert.equal(risk.evidence,x.evidence);
 assert.equal(risk.limits,x.limits);
 immediate+=Number(x.urgent);eligible+=Number(x.eligible);unknown+=Number(k.includes('u'));
}
const call=k=>decide([...k]);
assert.match(call('yyyyyyny').alert,/Notify D1 immediately/);
assert.match(call('yyyuuunu').evidence,/legal right, feasible timing, value and funding, urgency/);
assert.match(call('nuuuuuuu').status,/Monitor publicly/);
assert.match(call('yyyyyyyn').alert,/scheduled/);
assert.match(call('nyyuyyyy').alert,/immediately/);
assert.match(call('nyyuyyyy').status,/blocked/);
console.log('PASS 6561 C5 cases plus 6561 independent risk checks |',immediate,'urgent material alerts |',eligible,'scope review cases |',unknown,'unknown input holds | 0 actions authorized | nine data tables unchanged');
