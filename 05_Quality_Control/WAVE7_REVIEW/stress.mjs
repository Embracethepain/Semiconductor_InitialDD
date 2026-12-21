// From repo root run with a writable scratch directory as argv[2]. Uses only temporary workbook copies.
import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
const dir=process.argv[2];if(!dir)throw Error('Provide an empty temporary directory');
await fs.mkdir(dir,{recursive:true});
const load=async path=>SpreadsheetFile.importXlsx(await FileBlob.load('02_Research/'+path));
const put=(sh,cell,x)=>{sh.getRange(cell).values=[[x]]};
async function save(wb,name){
  const path=dir+'/'+name+'.xlsx';
  await fs.writeFile(path,'',{flag:'wx'});
  await (await SpreadsheetFile.exportXlsx(wb)).save(path);
}
{
const wb=await load('A6/v001/A6_Economics.xlsx'),a=wb.worksheets.getItem('Access'),q=wb.worksheets.getItem('Quote');
for(let i=6;i<=17;i++) a.getRange('B'+i+':H'+i).values=[[1,'test','QA',46375,'SKU','ent','01']];
for(let i=22;i<=82;i++){
 if(i<=34)a.getRange('B'+i+':C'+i).values=[[1,'test']];
 a.getRange('F'+i+':G'+i).values=[[1,'test']];
}
for(let i=10;i<=12;i++)put(q,'B'+i,0);
for(const c of 'BCDEFG'){
 for(const base of [16,52,88])for(let i=1;i<=32;i++)if(![6,25,27,28,29,30,31].includes(i))put(q,c+(base+i),0);
 for(let i=123;i<=126;i++)put(q,c+i,0);
}
await save(wb,'A-tie');
put(q,'C98',1);put(q,'B11',0.5);await save(wb,'A-positive');
put(a,'B25',0);await save(wb,'A-floor');
put(a,'B25',-0.01);await save(wb,'A-negative');
put(a,'B25',1);put(q,'G126',null);await save(wb,'A-blank');
put(q,'G126',0);put(q,'C98',0);put(q,'C96',-1000000);
for(let i=89;i<=93;i++)put(q,'C'+i,1);
await save(wb,'A-sign');
}
{
const wb=await load('B6/v001/MODELS/B6_underwriting.xlsx'),a=wb.worksheets.getItem('Cash'),c=wb.worksheets.getItem('Controls');
for(const [m,i] of [7,66,125,184].entries()){
 a.getRange('B'+i+':D'+i).values=[[1,2,'X']];
 for(const z of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])
  a.getRange('B'+(i+z)+':I'+(i+z)).values=[Array(8).fill(0)];
 put(a,'B'+(i+37),0);
 for(const z of [1,2,3,8])put(a,'D'+(i+z),100);
 if(m){
 put(a,'D'+(i+6),1); put(a,'D'+(i+10),100);put(a,'D'+(i+11),[0,20000,16000,14000][m]);put(a,'B'+(i+25),1);
 }
}
await save(wb,'B-internal'); // M3 internal ASP must be zero. Confirm the comparator is blocked.
put(a,'D195',0);put(a,'D196',1.4);
await save(wb,'B-positive');
put(c,'B5',4);await save(wb,'B-case');put(c,'B5',2);
put(a,'D76',101);await save(wb,'B-excess');put(a,'D76',100);
put(a,'D80',null);await save(wb,'B-blank');put(a,'D80',0);
put(a,'D91',-1);await save(wb,'B-sign');put(a,'D91',0);
put(a,'I106',1.5);await save(wb,'B-tail');put(a,'I106',0);
put(a,'D72',0.29);put(a,'D76',29);await save(wb,'B-float');
}
