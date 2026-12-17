import fs from 'node:fs/promises';import path from 'node:path';import {Workbook,SpreadsheetFile} from '@oai/artifact-tool';
const root=path.resolve(process.argv[2]),out=path.join(root,'outputs/release-010');await fs.mkdir(out,{recursive:true});const results=[];
for(const role of ['finance','marketing','sales']){
 const payload=JSON.parse(await fs.readFile(path.join(root,'sample',role+'.json'),'utf8')),wb=Workbook.create(),s=wb.worksheets.add('Facts'),fields=payload.fields,last=String.fromCharCode(64+fields.length),end=payload.rows.length+1;
 s.getRange(`A1:${last}${end}`).values=[fields,...payload.rows.map(r=>fields.map(k=>k==='Date'||k==='CloseDate'?new Date(r[k]+'T00:00:00Z'):r[k]))];s.tables.add(`A1:${last}${end}`,true,'Fact'+role[0].toUpperCase()+role.slice(1));s.showGridLines=false;s.getRange(`A1:${last}${end}`).format={font:{name:'Segoe UI',size:10,color:'#193648'},rowHeight:20,columnWidth:22,verticalAlignment:'center'};s.getRange(`A1:${last}1`).format={fill:'#193648',font:{bold:true,color:'#FFFFFF'},rowHeight:28,wrapText:true};s.getRange(`A2:A${end}`).setNumberFormat('yyyy-mm-dd');if(role==='sales')s.getRange('F2:F'+end).setNumberFormat('yyyy-mm-dd');s.freezePanes.freezeRows(1);wb.recalculate();
 const file=path.join(out,role+'-Import.xlsx'),x=await SpreadsheetFile.exportXlsx(wb);await x.save(file);
 const image=await wb.render({sheetName:'Facts',range:`A1:${last}${Math.min(end,8)}`,scale:1,format:'png'});await fs.writeFile(file.replace('.xlsx','.png'),new Uint8Array(await image.arrayBuffer()));
 const csv=[fields.join(','),...payload.rows.map(r=>fields.map(k=>{const v=String(r[k]);return /[",\n]/.test(v)?'"'+v.replaceAll('"','""')+'"':v;}).join(','))].join('\n')+'\n';await fs.writeFile(path.join(out,role+'-Import.csv'),csv);
 results.push({role,file:path.basename(file),rows:payload.rows.length,columns:fields.length,nativeReportCreated:false});
}
await fs.writeFile(path.join(root,'tests/bi-import-results.json'),JSON.stringify({scope:'Typed input workbook/CSV creation, not provider execution',files:results},null,2));console.log(JSON.stringify(results));
