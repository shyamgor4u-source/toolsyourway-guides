import fs from 'node:fs/promises';import path from 'node:path';
import {Workbook,SpreadsheetFile,FileBlob} from '@oai/artifact-tool';
const root=path.resolve(process.argv[2]||path.join(import.meta.dirname,'..')),out=path.join(root,'outputs/hr-release-010');const checks=[];
function check(name,actual,expected){const passed=typeof expected==='number'?Math.abs(actual-expected)<1e-8:actual===expected;checks.push({name,actual,expected,passed});if(!passed)throw Error(name+': '+actual+' != '+expected);}
for(const theme of ['ivory','navy']){
 const wb=await SpreadsheetFile.importXlsx(await FileBlob.load(path.join(out,`HR-Dashboard-${theme}.xlsx`)));const m=wb.worksheets.getItem('Model'),d=wb.worksheets.getItem('Dashboard'),e=wb.worksheets.getItem('Employees');wb.recalculate();
 check(theme+' exported baseline',m.getRange('C11').values[0][0],126);
 check(theme+' KPI links retained',d.getRange('B8').formulas[0][0],'=Model!C11');
 d.getRange('P5').values=[['HR']];wb.recalculate();check(theme+' imported filter recalculates',m.getRange('C11').values[0][0],25);check(theme+' imported undefined training',m.getRange('C19').values[0][0],'n.a.');
 const hr=await wb.render({sheetName:'Dashboard',range:'B2:Y41',scale:1,format:'png'});await fs.writeFile(path.join(out,`${theme}-HR-filter.png`),new Uint8Array(await hr.arrayBuffer()));
 d.getRange('P5').values=[['All']];e.getRange('E9').values=[['Active']];wb.recalculate();check(theme+' imported source change',m.getRange('C12').values[0][0],119);e.getRange('E9').values=[['Leave']];
 e.getRange('G9').clear({applyTo:'contents'});wb.recalculate();check(theme+' missing required value blocks output',m.getRange('C11').values[0][0],'n.a.');e.getRange('G9').values=[[1]];
 const old=e.getRange('H8:I259').values;e.getRange('H8:I259').values=old.map(()=>[0,0]);wb.recalculate();check(theme+' no assigned training is unavailable',m.getRange('C19').values[0][0],'n.a.');e.getRange('H8:I259').values=old;
 const extra=e.getRange('B9:K9').values;extra[0][1]='EMP-999';e.getRange('B260:K260').values=extra;wb.recalculate();check(theme+' next source row included',m.getRange('C11').values[0][0],127);e.getRange('B260:K260').clear({applyTo:'contents'});
 wb.recalculate();check(theme+' baseline restored',m.getRange('C12').values[0][0],118);
 const errors=[];for(const name of ['Dashboard','Model','Employees','Attendance','START.HERE']){const s=wb.worksheets.getItem(name);for(const row of s.getUsedRange().values)for(const value of row)if(typeof value==='string'&&/^#(REF!|DIV\/0!|VALUE!|NAME\?|N\/A|NUM!|NULL!|SPILL!|CALC!)/.test(value))errors.push(value);}
 check(theme+' formula error scan',errors.length,0);
 const png=await wb.render({sheetName:'Dashboard',range:'B2:Y41',scale:1.5,format:'png'});await fs.writeFile(path.join(out,`${theme}-Dashboard.png`),new Uint8Array(await png.arrayBuffer()));
}
await fs.writeFile(path.join(root,'tests/saved-excel-results.json'),JSON.stringify({engine:'@oai/artifact-tool XLSX import/recalculation',nativeExcelTested:false,checks,passed:checks.every(x=>x.passed)},null,2));console.log(JSON.stringify({checks:checks.length,passed:checks.every(x=>x.passed)}));
