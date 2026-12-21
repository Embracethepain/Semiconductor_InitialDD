import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
import fs from 'node:fs/promises';
import {resolve,join} from 'node:path';
import assert from 'node:assert/strict';
const [repo,outputDir,mode,which] = process.argv.slice(2);
const work=process.cwd();
const inputs={A:'A6/v001/A6_Economics.xlsx',B:'B6/v001/MODELS/B6_underwriting.xlsx'};
const final={A:'A6_Economics_v002.xlsx',B:'B6_underwriting_v002.xlsx'};
const views={A:{Access:'A16:H25',Quote:'A2:H13',Audit:'A17:G24'},B:{Cash:'A1:J9',Checks:'A18:G25',Comparison:'A1:J10'}};
const get=(sheet,key)=>sheet.getRange(key);
const val=(sheet,key,x)=>{get(sheet,key).values=[[x]]};
const setf=(sheet,key,x)=>{get(sheet,key).formulas=[['='+x]]};
const form=(sheet,key)=>get(sheet,key).formulas[0][0].slice(1);
async function preview(wb,id,dir){
  await fs.mkdir(dir,{recursive:true});
  console.log((await wb.inspect({kind:'sheet',include:'id,name',maxChars:580})).ndjson);
  for(const [sheetName,range] of Object.entries(views[id])){
    const pic=await wb.render({sheetName,range,scale:1,format:'png'});
    await fs.writeFile(join(dir,id+sheetName+'.png'),new Uint8Array(await pic.arrayBuffer()));
    const info=await wb.inspect({kind:'table',range:sheetName+'!'+range,include:'values,formulas',tableMaxRows:12,tableMaxCols:12,maxChars:7500});
    await fs.writeFile(join(dir,id+sheetName+'.txt'),info.ndjson);
  }
}
const warning={fill:'#FDE5E1',font:{bold:true,color:'#94291B'}};
function control(sheet,address,kind='cost'){
  const week=kind==='week';
  const scope=get(sheet,address);
  const a=address.split(':')[0];
  const msg=week?'Weekly surplus must exceed zero after the local floor.':
    kind==='month'?'Monthly surplus cannot be negative.':'Enter a cost of zero or more. Record any supported credit separately.';
  scope.dataValidation={allowBlank:true,
    rule:{type:'decimal',operator:week?'greaterThan':'greaterThanOrEqual',formula1:0},
    errorAlert:{style:'stop',title:week?'Weekly surplus required':kind==='month'?'Monthly deficit':'Invalid cost',message:msg}};
  scope.conditionalFormats.addCustom('AND(NOT(ISBLANK('+a+')),OR(NOT(ISNUMBER('+a+')),'+a+(week?'<=0':'<0')+'))',warning);
}
// Retain each amount, unit conversion and completeness test. Add only the input sign condition.
function requireCosts(sheet,cell,test){
  const before=form(sheet,cell);
  const match=before.match(/^IF\((COUNT\([A-Z0-9,:]+\)=\d+),(.+)\)$/);
  assert(match,'Unexpected calculation at '+cell+' '+before);
  setf(sheet,cell,'IF(AND('+match[1]+','+test+'),'+match[2]+')');
}
function correctLaser(wb){
  const access=wb.worksheets.getItem('Access'),quote=wb.worksheets.getItem('Quote');
  val(wb.worksheets.getItem('Decision'),'A3','A6 model v002    /    19 December 2026    /    No structure released. Actual S1 and S2 NPVs, capital and liquidity remain unknown. The table shows conditional arithmetic only.');
  assert(form(access,'B19').includes('MIN(B22:B34)>=0'));
  setf(access,'B19','IF(AND(COUNT(B6:B17)=12,COUNTIFS(B6:B17,1)=12,COUNTBLANK(C6:H17)=0,COUNT(B22:B34)=13,MIN(B22:B34)>0,COUNTBLANK(C22:C34)=0,COUNT(F22:F82)=61,MIN(F22:F82)>=0,COUNTBLANK(G22:G82)=0),"Complete","Hold")');
  val(access,'B21','Surplus > 0¹');
  val(access,'F21','Surplus ≥ 0¹');
  val(access,'A84','¹ Minimum CNY m after lawful transfers, committed payments, stressed cash flows and the local floor. Include inception in week one. Verify each period against the ledger.');
  val(access,'A85','All 13 weeks must be positive. Each of the 61 months must be zero or higher. Extend all paths for later obligations. Review the lowest balance within each period.');
  control(access,'B22:B34','week');control(access,'F22:F82','month');
  get(access,'B22:B34').setNumberFormat('#,##0.000000;(#,##0.000000);0.000000');
  val(quote,'A3','One cohort per copy. Enter supported amounts in CNY m unless labeled otherwise. Enter costs as zero or positive. Review highlighted inputs and the weekly surplus on Access.');
  for(const start of [16,52,88]){
    val(quote,'H'+(start+8),'Zero or higher. Include the laser once.');
    val(quote,'H'+(start+9),'Deduct once. Exclude allocated overhead.');
    val(quote,'H'+(start+29),'1 requires complete inputs and valid costs.');
    for(const [first,last] of [[8,9],[13,20],[22,23],[32,32]])control(quote,'B'+(start+first)+':G'+(start+last));
    for(const c of 'BCDEFG'){
      const u=i=>c+(start+i);
      requireCosts(quote,u(27),'MIN('+u(8)+':'+u(9)+')>=0');
    }
  }
}
function correctCommercial(wb){
  const cash=wb.worksheets.getItem('Cash'),checks=wb.worksheets.getItem('Checks');
  val(wb.worksheets.getItem('Decision'),'A2','B6 model v002    /    Provisional as of 19 Dec 2026. No G09 approvals. Customer economics remain unknown.');
  val(cash,'A4','Nominal CNY m unless labeled. Enter nonnegative costs. Document signed tax and changes in working capital separately. Highlighted inputs block valuation. Blue cells require evidence, including zeros.');
  // Offset of the calculation, first deduction and last deduction. Excludes signed tax and changes in working capital.
  const groups=[[18,14,17],[22,20,21],[24,23,23],[29,25,28],[43,39,41]];
  for(const [m,base] of [7,66,125,184].entries()){
    val(cash,'J'+(base+25),'Lab, samples and qualification. Enter zero or more.');
    val(cash,'J'+(base+55),'Check cost means a negative deduction. Review highlighted inputs.');
    for(const [,lo,hi] of groups)control(cash,'B'+(base+lo)+':I'+(base+hi));
    for(const c of 'BCDEFGHI'){
      const u=i=>c+(base+i);
      // Normalize binary noise before flooring the won pool. All other limits remain in force.
      const raw='ROUNDDOWN('+u(5)+'*'+u(6)+',0)';
      const pool=form(cash,u(9));
      assert(pool.includes(raw),pool);
      setf(cash,u(9),pool.replace(raw,'ROUNDDOWN(ROUND('+u(5)+'*'+u(6)+',12),0)'));
      const addresses=groups.map(([target,lo,hi])=>{
        const area=lo===hi?u(lo):u(lo)+':'+u(hi);
        requireCosts(cash,u(target),(lo===hi?area:'MIN('+area+')')+'>=0');
        return area;
      });
      setf(cash,u(55),'IF(MIN('+addresses.join(',')+')<0,"Check cost",'+form(cash,u(55))+')');
    }
    const row=base+55,cell='E'+(20+m);
    setf(checks,cell,'IF(COUNTIF(Cash!B'+row+':I'+row+',"Check cost")>0,"Check cost",'+form(checks,cell)+')');
  }
  get(checks,'E20:E23').conditionalFormats.addCustom('LEFT(E20,5)="Check"',warning);
  // A zero-value denominator has no meaningful tail share. Preserve the existing 1e-12 cutoff.
  const comparison=wb.worksheets.getItem('Comparison');
  for(const row of [43,44,45,46])for(const [col,ref] of [['E','D'],['H','F']]){
    const cell=col+row, denom=ref+row, source=form(comparison,cell);
    const old='ABS('+denom+')<0.000000000001';
    assert(source.includes(old));
    setf(comparison,cell,source.replace(old,'OR('+denom+'=0,ABS('+denom+')<1/1000000000000)'));
  }
}
async function run(id){
  const source=join(repo,'02_Research',inputs[id]);
  const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(source));
  if(mode==='before')return preview(wb,id,join(work,mode));
  if(mode==='test')return runChecks(id);
  assert.equal(mode,'build');
  if(id==='A')correctLaser(wb);else correctCommercial(wb);
  wb.recalculate();
  await preview(wb,id,join(work,'after'));
  const errors=await wb.inspect({kind:'match',searchTerm:'#REF!|#DIV/0!|#VALUE!|#NAME\\?|#N/A|#NUM!|#NULL!|#SPILL!|#CALC!',options:{useRegex:true,maxResults:30},summary:'final formula scan'});
  console.log(errors.ndjson.slice(0,450));
  await fs.mkdir(outputDir,{recursive:true});
  await (await SpreadsheetFile.exportXlsx(wb)).save(join(outputDir,final[id]));
  console.log('Saved',final[id]);
}
// Test only on reimported copies. No synthetic data enter the two delivered models.
async function runChecks(id){
  const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(join(outputDir,final[id])));
  const dir=join(work,'tests');
  await fs.mkdir(dir,{recursive:true});
  const sheet=n=>wb.worksheets.getItem(n);
  const read=(n,c)=>get(sheet(n),c).values[0][0];
  const dump=async (name,exportFile=false)=>{
    wb.recalculate();
    const keys=id==='A'?{Access:['B19'],Quote:['B6','F8','G8','C43','C79','C115','C118']}:{
      Cash:['D109','D121','D75'],Comparison:['E6','E7','E8','E9','G7','H7','E43','H43','E44','H44'],Checks:['E20','E21','E22','E23']};
    const row={};
    for(const [n,arr] of Object.entries(keys))for(const c of arr)row[n+'.'+c]=read(n,c);
    const key=id+'-'+name;
    console.log(key,JSON.stringify(row));
    await fs.writeFile(join(dir,key+'.json'),JSON.stringify(row));
    if(exportFile && mode==='test')await (await SpreadsheetFile.exportXlsx(wb)).save(join(dir,key+'.xlsx'));
  };
  if(id==='A'){
    const a=sheet('Access'),q=sheet('Quote');
    for(let i=6;i<=17;i++) get(a,'B'+i+':H'+i).values=[[1,'test','QA',46375,'SKU','ent','01']];
    for(let i=22;i<=82;i++){
      if(i<=34)get(a,'B'+i+':C'+i).values=[[1,'test']];
      get(a,'F'+i+':G'+i).values=[[1,'test']];
    }
    for(let i=10;i<=12;i++)val(q,'B'+i,0);
    for(const c of 'BCDEFG'){
      for(const base of [16,52,88])for(let i=1;i<=32;i++)if(![6,25,27,28,29,30,31].includes(i))val(q,c+(base+i),0);
      for(let i=123;i<=126;i++)val(q,c+i,0);
    }
    await dump('tie',true);
    val(q,'C98',1);val(q,'B11',0.5);await dump('positive',true);
    for(const [test,cell,amount] of [['floor','B25',0],['negative','B25',-0.01],['week-start','B22',0],
        ['week-end','B34',0],['one-yuan','B25',0.000001],['minus-yuan','B25',-0.000001],['week-null','B27',null],['month-floor','F82',0],
        ['month-negative','F82',-0.01],['month-null','F60',null],['loss-flag','B15',0],['tail-flag','B14',0],['authority','B11',0]]){
       val(a,cell,amount);await dump(test,['floor','negative','one-yuan','month-floor'].includes(test));val(a,cell,1);
    }
    val(a,'G82',null);await dump('missing-proof');val(a,'G82','test');
    val(q,'G126',null);await dump('blank',true);val(q,'G126',0);
    val(q,'C98',0);for(let i=89;i<=93;i++)val(q,'C'+i,1);
    val(q,'C96',-1000000);await dump('sign',true);
    val(q,'C96',1000000);await dump('loss');val(q,'C96',0);
    val(q,'C98',1);
    for(const cell of ['B24','D60','G96','E97','F30','D74','C111','G120']){
      val(q,cell,-1);await dump('reject-'+cell);val(q,cell,0);
    }
    val(q,'C109',-0.2);await dump('signed-tax');val(q,'C109',0);
    val(q,'C112',-0.5);await dump('signed-wc');val(q,'C112',0);
    val(q,'C96',null);await dump('missing-cost');val(q,'C96',0);
    await dump('restored');
  }else{
    const a=sheet('Cash'),c=sheet('Controls');
    for(const [m,i] of [7,66,125,184].entries()){
      get(a,'B'+i+':D'+i).values=[[1,2,'X']];
      for(const z of [1,2,3,4,6,7,8,10,11,12,14,15,16,17,20,21,23,25,26,27,28,30,31,32,33,34,35,39,40,41,42])
        get(a,'B'+(i+z)+':I'+(i+z)).values=[Array(8).fill(0)];
      val(a,'B'+(i+37),0);
      for(const z of [1,2,3,8])val(a,'D'+(i+z),100);
      if(m){
        val(a,'D'+(i+6),1);val(a,'D'+(i+10),100);val(a,'D'+(i+11),[0,20000,16000,14000][m]);val(a,'B'+(i+25),1);
      }
    }
    await dump('internal',true);
    val(a,'D195',0);val(a,'D196',1.4);
    await dump('positive',true);
    val(a,'D91',-1);await dump('sign',true);val(a,'D91',0);
    val(c,'B5',4);await dump('case',true);val(c,'B5',2);
    val(a,'D76',101);await dump('excess',true);val(a,'D76',100);
    val(a,'D80',null);await dump('blank',true);val(a,'D80',0);
    val(a,'I106',1.5);await dump('tail',true);val(a,'I106',0);
    val(a,'D72',0.29);val(a,'D76',29);await dump('float',true);
    val(a,'D72',0.289999999);await dump('below',true);
    val(a,'D72',1);val(a,'D76',100);
    for(const [m,base] of [7,66,125,184].entries()){
      for(const [i,x] of [14,15,16,17,20,21,23,25,26,27,28,39,40,41].entries()){
        const cell='BDGI'[(m+i)%4]+(base+x);
        const old=read('Cash',cell);
        val(a,cell,-1);await dump('reject-'+m+'-'+cell);val(a,cell,old);
      }
    }
    val(a,'D91',1);await dump('loss');val(a,'D91',0);
    val(a,'D96',-0.2);await dump('signed-tax');val(a,'D96',0);
    val(a,'D101',0.5);await dump('signed-wc');val(a,'D101',0);
    val(a,'D91',null);await dump('missing-cost');val(a,'D91',0);
    await dump('restored');
  }
}
for(const id of which || 'AB')await run(id);
