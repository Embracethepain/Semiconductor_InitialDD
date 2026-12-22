import fs from 'node:fs/promises';
import {Presentation, PresentationFile} from '@oai/artifact-tool';
import path from 'node:path';
const base=process.argv[2],workspaceDir=process.cwd(),revision=process.argv[3]||'v002';
const slides=JSON.parse(await fs.readFile(base+'/EXHIBITS/E14.11_slides.json','utf8'));
const sk='/home/agent/.codex/skills/builtins/presentations/container_tools/';
const {finalizePresentation}=await import(sk+'artifact_tool_utils.mjs');
const presentation=Presentation.create({slideSize:{width:1280,height:720}});
const navy='#102B42', teal='#00695F',text='#19374B',gray='#506571',white='#FFFFFF',font='Liberation Sans';
function put(s,n,x,y,w,h,t,size,color,bold=false,alignment='left'){
let shape=s.shapes.add({name:n,geometry:'textbox',position:{left:x,top:y,width:w,height:h},fill:'none',line:{fill:'none',width:0}});
shape.text=t;shape.text.style={typeface:font,fontSize:size,bold,color,alignment,verticalAlignment:'middle',insets:0,autoFit:'none',wrap:'square'};
}
for(let [n,[section,title,context,head,rows,action,foot,cl,src,note]] of slides.entries()){
const s=presentation.slides.add();s.background.fill=white;
put(s,'section',60,28,750,27,section,17,teal,true);
put(s,'status',810,28,410,27,'ZHONGJI INNOLIGHT     /     C4 v002     /     DESIGN',15,gray,true,'right');
put(s,'headline',60,66,1160,57,title,38,navy,true);
put(s,'context',60,125,1160,55,context,23,gray);
const vals=[head,...rows];
const tbl=s.tables.add({rows:4,columns:3,left:60,top:199,width:1160,height:337,columnWidths:[240,473,447],values:vals});
tbl.styleOptions={headerRow:false,bandedRows:false,firstColumn:false};
tbl.borders.assign({style:'solid',width:1,fill:'#FFFFFF'});
for(let i=0;i<4;i++){
tbl.rows[i].height=i===0?43:98;
for(let j=0;j<3;j++){
const c=tbl.getCell(i,j);c.fill=i===0?navy:j===0?'#E2F0EF':i%2?'#F0F5F8':'#F9FAFC';
c.margins={left:14,right:14,top:5,bottom:5};
c.text.style={typeface:font,fontSize:i===0?18:j===0?21:19.5,bold:i===0||j===0,color:i===0?white:j===0?teal:text,verticalAlignment:'middle',alignment:'left',wrap:'square',autoFit:'none'};
}}
put(s,'implication',60,553,1160,55,action,23,teal,true);
put(s,'sources',60,621,1160,37,foot,16,gray);
put(s,'cutoff',60,667,1000,25,'Confidential     /     19 December 2026 evidence cutoff     /     Proposed measures only',15,gray);
put(s,'number',1100,667,120,25,String(n+1).padStart(2,'0')+'    /    05',15,navy,true,'right');
s.speakerNotes.text=note+'\n\n'+foot+'\n'+cl+'\n'+src+'\nFull locators in C4 v002 SOURCES.csv and EXHIBITS/. Internal governance as of 22 December 2026 is separate from the operating evidence cutoff.';
}
const dir=path.join(workspaceDir,'stage');await fs.mkdir(dir,{recursive:true});await fs.mkdir('out',{recursive:true});
const candidatePath=dir+'/candidate.pptx',finalPath=workspaceDir+'/out/C4_'+revision+'.pptx';
await(await PresentationFile.exportPptx(presentation)).save(candidatePath);
const owners=slides.map((_,j)=>j+1);
await finalizePresentation({workspaceDir,candidatePath,finalPath,pythonExecutable:process.env.RUNTIME_PYTHON,integrityValidatorPath:sk+'inspect_presentation_package_integrity.py',layoutValidatorPath:sk+'inspect_presentation_layout_geometry.py',layoutArgs:['--expected-slide-size-emu','12192000,6858000','--validate-bullet-geometry','--validate-heading-fit',...owners.flatMap(x=>['--require-native-table-slide',String(x)])],requiredNativeTableOwnerSlides:owners,fontPolicy:{basis:'design',families:[font]},verifyArtifactToolImport:true,receiptPath:dir+'/report'+revision+'.json'});
