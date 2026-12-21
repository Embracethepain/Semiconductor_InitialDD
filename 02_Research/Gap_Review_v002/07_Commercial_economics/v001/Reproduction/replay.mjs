import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const load=async file=>SpreadsheetFile.importXlsx(await FileBlob.load('repo/02_Research/'+file));
let w=await load('B6/v002/MODELS/B6_underwriting_v002.xlsx'), t=await load('B7/v001/MODELS/B7_decision.xlsx');
let get=(wb,s)=>wb.worksheets.getItem(s),a=get(w,'Cash'), c=get(w,'Controls'), p=get(t,'Pilot'), ck=get(w,'Checks'),cp=get(w,'Comparison');
let set=(s,k,v)=>s.getRange(k).values=[[v]], row=(s,k)=>s.getRange('B'+k+':I'+k).values[0], records=[];
function record(test){
 w.recalculate();let r={test,stamps:[7,66,125,184].map(i=>row(a,i).slice(0,3)),checks:ck.getRange("E20:E23").values.flat(),rates:[row(c,6)[0],row(get(t,"Recovery"),5)[0]],DF:row(a,51),flags:[62,121,180,239].map(i=>row(a,i)),fcff:[50,109,168,227].map(i=>row(a,i)),trial:row(a,91),comp:cp.getRange("E6:H9").values};
 records.push(r);console.log(test,r.checks,r.comp[1])
}
record("as supplied");
for(let i of [51,110,169,228]){let rg=a.getRange("C"+i+":I"+i),forms=rg.formulas;rg.format.numberFormat="0.000000000000000";rg.formulas=forms;}
for (let [m,i] of [7,66,125,184].entries()){
 a.getRange('B'+i+':D'+i).values=[[1,2,"X"]];
 for(let add of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])
 a.getRange('B'+(i+add)+':I'+(i+add)).values=[Array(8).fill(0)];
 set(a,'B'+(i+37),0);
 for(let add of [1,2,3,8])set(a,'D'+(i+add),100);
 if(m){set(a,'D'+(i+6),1);set(a,'D'+(i+10),100);set(a,'D'+(i+11),[0,20000,16000,0][m]);set(a,'B'+(i+25),1)}
}
set(a,"D196",1.4);record("positive");
for(let [s,k,v,old,id] of [[a,"I106",1.5,0,"tail"],[a,"D91",-1,0,"negative trial"],[c,"B5",4,2,"stale case"],[a,"D76",101,100,"excess"],[a,"I91",null,0,"missing expense"],[a,"D66","Y","X","product mismatch"]]){set(s,k,v);record(id);set(s,k,old)}
set(a,"D72",0.29);set(a,"D76",29);record("29%");set(a,"D72",0.289999999);record("below");
let results=[];
function test(id,r,arr){
 p.getRange("B7:I10").values=arr;
 t.recalculate();
 let out={id,dates:row(p,5),df:row(p,6),inputs:arr,net:row(p,11),sq:row(p,19)[0],alt:row(p,20)[0],b25:row(p,25)[0]};
 results.push(out);console.log(id,out.sq,out.alt,out.b25)
}
p.getRange("B22:B24").values=[[50000],[50000],[50000]];
for (let r of records.slice(1,3)){
 let scaled=ar=> ar.map(v=>v*0.01*1e6),[m0,m1,m2,m3]=r.fcff.map(scaled),fee=scaled(r.trial),pre=m1.map((v,i)=>v+fee[i]);
 test(r.test,r,[m0,m2,pre,fee]);
 if(r.test=="positive"){
 test("double",r,[m0,m2,m1,fee]);test("tie",r,[m0,m1,pre,fee]);test("missing last",r,[m0,m2,[...pre.slice(0,7),null],fee]);test("manual unsupported",r,[m0,m0,pre,fee]);test("negative",r,[m0,m2,pre,fee.map((v,i)=>i==2?-1:v)]);
 }
}
await fs.writeFile("replay.json",JSON.stringify({records,results},null,2));
