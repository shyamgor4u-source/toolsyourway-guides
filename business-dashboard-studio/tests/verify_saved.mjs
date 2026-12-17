import fs from 'node:fs/promises';import path from 'node:path';import {SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
const root=path.resolve(process.argv[2]),checks=[];function eq(name,a,b){const ok=b===null?a==='n.a.':typeof b==='number'?Math.abs(a-b)<1e-7:a===b;checks.push({name,actual:a,expected:b,passed:ok});if(!ok)throw Error(name+': '+a+' != '+b);}
const cases=JSON.parse(await fs.readFile(path.join(root,'tests/fixtures/cases.json'),'utf8')).filter(c=>c.valid);
const jobs=[];for(const role of ['finance','marketing','sales'])for(const theme of ['ivory','navy'])jobs.push({role,theme,payload:path.join(root,'sample',role+'.json'),file:path.join(root,'outputs/release-010',role+'-'+theme+'.xlsx')});
for(const c of cases)jobs.push({role:c.role,variant:c.variant,payload:path.join(root,'tests/normalized',c.file+'.json'),file:path.join(root,'tests/outputs',c.file)});
jobs.push({role:'marketing',variant:'custom',payload:path.join(root,'tests/custom-payload.json'),file:path.join(root,'tests/outputs/marketing-custom.xlsx')});
for(const job of jobs){
 const payload=JSON.parse(await fs.readFile(job.payload,'utf8')),wb=await SpreadsheetFile.importXlsx(await FileBlob.load(job.file));const m=wb.worksheets.getItem('Model'),d=wb.worksheets.getItem('Dashboard'),s=wb.worksheets.getItem('Source');wb.recalculate();const tag=path.basename(job.file);
 for(let i=0;i<payload.expected.values.length;i++)eq(tag+' metric '+i,m.getRange('C'+(11+i)).values[0][0],payload.expected.values[i]);
 eq(tag+' dashboard link',d.getRange('B9').formulas[0][0],'=Model!C11');
 eq(tag+' company name retained',d.getRange('C5').values[0][0],payload.config.company);eq(tag+' currency label retained',d.getRange('K5').values[0][0],payload.config.currency);
 const startDate=new Date(payload.config.start),endDate=new Date(payload.config.end),months=(endDate.getUTCFullYear()-startDate.getUTCFullYear())*12+endDate.getUTCMonth()-startDate.getUTCMonth()+1;
 // The authoring importer can expose a date-derived SUMIFS result as a Date getter.
 // Convert only this declared numeric chart range back to Excel serial numbers.
 // The separate openpyxl saved-file check verifies these cells are numeric in the XLSX.
 const numericGetter=v=>v instanceof Date?(v.getTime()-Date.UTC(1899,11,30))/86400000:typeof v==='number'?v:0;
 eq(tag+' monthly chart first measure reconciles',m.getRange('F26:F'+(25+months)).values.reduce((sum,r)=>sum+numericGetter(r[0]),0),job.role==='sales'?payload.expected.values[1]:payload.expected.values[0]);
 const errors=[];for(const name of ['Dashboard','Model','Source','START.HERE'])for(const row of wb.worksheets.getItem(name).getUsedRange().values)for(const v of row)if(typeof v==='string'&&/^#(REF!|DIV\/0!|VALUE!|NAME\?|N\/A|NUM!|NULL!|SPILL!|CALC!)/.test(v))errors.push(v);eq(tag+' final formula error scan',errors.length,0);
 if(job.theme){
  const groups=[...new Set(payload.rows.map(r=>r[payload.dimension]))].sort();d.getRange('P5').values=[[groups[0]]];wb.recalculate();eq(tag+' saved filter recalculates',m.getRange('C9').values[0][0],payload.rows.filter(r=>r[payload.dimension]===groups[0]).length);
  payload.filterExpectations.group.values.forEach((v,i)=>eq(tag+' filtered metric '+i,m.getRange('C'+(11+i)).values[0][0],v));d.getRange('P5').values=[['All']];
  const dateSerial=x=>Math.round((Date.parse(x+'T00:00:00Z')-Date.UTC(1899,11,30))/86400000),period=payload.filterExpectations.period;
  d.getRange('C6').values=[[dateSerial(period.start)]];d.getRange('I6').values=[[dateSerial(period.end)]];wb.recalculate();period.values.forEach((v,i)=>eq(tag+' period-filter metric '+i,m.getRange('C'+(11+i)).values[0][0],v));d.getRange('C6').values=[[dateSerial(payload.config.start)]];d.getRange('I6').values=[[dateSerial(payload.config.end)]];
  const col=job.role==='finance'?'D':job.role==='marketing'?'G':'F';const old=s.getRange(col+'8').values;s.getRange(col+'8').values=[[old[0][0]+100]];wb.recalculate();eq(tag+' saved input change recalculates',m.getRange('C11').values[0][0],payload.expected.values[0]+100);s.getRange(col+'8').values=old;
  const groupCol=job.role==='finance'?'G':'D';const groupOld=s.getRange(groupCol+'8').values;s.getRange(groupCol+'8').values=[['Unknown category']];wb.recalculate();eq(tag+' unknown group blocks output',m.getRange('C11').values[0][0],'n.a.');s.getRange(groupCol+'8').values=groupOld;
  const from=d.getRange('C6').values;d.getRange('C6').values=[['not a date']];wb.recalculate();eq(tag+' invalid date input blocks output',m.getRange('C11').values[0][0],'n.a.');d.getRange('C6').values=from;
  const next=payload.rows.length+8,lastInput=job.role==='marketing'?'I':'G',extra=s.getRange('B8:'+lastInput+'8').values;extra[0][1]='NEW-RECORD';s.getRange('B'+next+':'+lastInput+next).values=extra;wb.recalculate();eq(tag+' appended row counted',m.getRange('C9').values[0][0],payload.rows.length+1);eq(tag+' appended row changes primary',m.getRange('C11').values[0][0],payload.expected.values[0]+payload.rows[0][job.role==='finance'?'Revenue':job.role==='marketing'?'Spend':'Amount']);s.getRange('B'+next+':'+lastInput+next).clear({applyTo:'contents'});
  if(job.role==='finance'){
   const budget=s.getRange('F8:F'+(payload.rows.length+7)),saved=budget.values;budget.values=saved.map(()=>[0]);wb.recalculate();eq(tag+' zero budget utilisation unavailable',m.getRange('C17').values[0][0],'n.a.');budget.values=saved;
   const expense=s.getRange('E8:E'+(payload.rows.length+7)),oldExpense=expense.values;expense.values=oldExpense.map(()=>[20000]);wb.recalculate();eq(tag+' loss retained with correct sign',m.getRange('C13').values[0][0],payload.expected.values[0]-20000*payload.rows.length);expense.values=oldExpense;
  }else if(job.role==='marketing'){
   for(const [col,result]of [['F',17],['H',18],['G',19]]){const range=s.getRange(col+'8:'+col+(payload.rows.length+7)),old=range.values;range.values=old.map(()=>[0]);wb.recalculate();eq(tag+' zero denominator '+result,m.getRange('C'+result).values[0][0],'n.a.');range.values=old;}
  }else{
   const stage=s.getRange('E8:E'+(payload.rows.length+7)),old=stage.values;stage.values=old.map(()=>['Lost']);wb.recalculate();eq(tag+' real zero won deals',m.getRange('C14').values[0][0],0);eq(tag+' real zero win rate',m.getRange('C15').values[0][0],0);eq(tag+' no won deals average unavailable',m.getRange('C17').values[0][0],'n.a.');stage.values=old;
  }
  wb.recalculate();eq(tag+' saved baseline restored',m.getRange('C11').values[0][0],payload.expected.values[0]);
  for(const [sheet,range]of [['Dashboard','B2:Y48'],['Model','B2:J38'],['Source',`B2:${job.role==='marketing'?'J':'H'}17`],['START.HERE','B2:H36']]){const png=await wb.render({sheetName:sheet,range,scale:1,format:'png'});await fs.writeFile(job.file.replace('.xlsx','-'+sheet.replace('.','-')+'.png'),new Uint8Array(await png.arrayBuffer()));}
 }
}
await fs.writeFile(path.join(root,'tests/saved-recalculation-results.json'),JSON.stringify({scope:'Import and recalculate saved XLSX files in @oai/artifact-tool, not native Excel',files:jobs.length,checks,passed:checks.every(c=>c.passed)},null,2));console.log(JSON.stringify({files:jobs.length,checks:checks.length,passed:true}));
