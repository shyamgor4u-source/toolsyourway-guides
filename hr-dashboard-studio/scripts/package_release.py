"""Package the HR candidate, verify local files, and record honest route readiness."""
from pathlib import Path
import json,zipfile,hashlib,re,shutil
from xml.etree import ElementTree as ET
root=Path(__file__).resolve().parents[1];repo=root.parent;tests=root/'tests';out=root/'outputs/hr-release-010'
# Include the general role-aware entrypoint alongside the focused HR skill for standalone use.
shutil.copytree(repo/'dashboard-studio/skill/tyw-excel-dashboard-studio',root/'skill/tyw-excel-dashboard-studio',dirs_exist_ok=True)
def included(p):return p.is_file() and '__pycache__' not in p.parts and not p.name.endswith('.inspect.ndjson') and not p.name.endswith('.pyc')
checks=[]
def check(name,condition):
    checks.append({'name':name,'passed':bool(condition)})
    if not condition:raise ValueError(name)
for theme in ['ivory','navy']:
    themefile=root/'power-bi'/f'{theme}-theme.json';palette=['#2F7187','#568B9B','#D9B786','#A8C2C4','#D9D4C8'] if theme=='ivory' else ['#74BDCA','#568B9B','#E3BA80','#A8C2C4','#D9D4C8']
    themefile.write_text(json.dumps({'name':'ToolsYourWay HR '+theme.title(),'dataColors':palette,'background':'#F4F1EB' if theme=='ivory' else '#0C202C','foreground':'#193648' if theme=='ivory' else '#EEF3F1','tableAccent':palette[0]},indent=2),encoding='utf-8')
    check(theme+' theme has five valid colour strings',all(re.fullmatch(r'#[0-9A-Fa-f]{6}',c) for c in json.loads(themefile.read_text())['dataColors']))
    with zipfile.ZipFile(out/f'HR-Dashboard-{theme}.xlsx') as z:
        check(theme+' XLSX ZIP integrity',z.testzip() is None)
        for n in z.namelist():
            if n.endswith('.xml'):ET.fromstring(z.read(n))
        chartparts=[n for n in z.namelist() if '/charts/' in n and n.endswith('.xml')]
        check(theme+' contains two editable native chart parts',len(chartparts)==2)
        c='{http://schemas.openxmlformats.org/drawingml/2006/chart}';s='{http://schemas.openxmlformats.org/spreadsheetml/2006/main}'
        ring=next(ET.fromstring(z.read(n)) for n in chartparts if b'doughnutChart' in z.read(n))
        check(theme+' ring palette contains five points',len(ring.findall('.//'+c+'dPt'))==5)
        workbook=ET.fromstring(z.read('xl/workbook.xml'));calc=workbook.find(s+'calcPr')
        check(theme+' saved calculation defaults',calc is not None and calc.get('calcMode')=='autoNoTable' and calc.get('iterate')=='1')
        formulas=''.join(z.read(n).decode() for n in chartparts)
        check(theme+' charts remain range-backed', "'Model'!" in formulas or 'Model!' in formulas)
        check(theme+' no external source links',not any('externalLink' in n for n in z.namelist()))
with zipfile.ZipFile(out/'BI-Import.xlsx') as z:
    check('BI import ZIP integrity',z.testzip() is None)
    check('BI import contains a real Excel table',any('/tables/' in n for n in z.namelist()))
check('source data tests passed',json.loads((tests/'data-results.json').read_text())['passed'])
check('Excel build calculation tests passed',json.loads((tests/'excel-calculation-results.json').read_text())['passed'])
check('saved Excel import and recalculation tests passed',json.loads((tests/'saved-excel-results.json').read_text())['passed'])
check('role-aware workbook mapping tests passed',json.loads((tests/'mapping-results.json').read_text())['passed'])
(tests/'package-results.json').write_text(json.dumps({'scope':'Local file/contract checks, not Power BI or Looker Studio runtime validation','checks':checks,'passed':True},indent=2),encoding='utf-8')
status={'product':'HR Dashboard Studio','version':'0.1.0-candidate','date':'2026-12-17','approvedDesigns':['R2-01','R2-02'],'designApproval':'Explicit user approval in chat','saleReady':False,'excel':{'workbooksBuilt':2,'engine':'@oai/artifact-tool','localCalculationTests':'passed','nativeAcceptance':'blocked - local app control error 267; no connected document session'},'powerBI':{'aggregatedExcelImport':True,'measuresAndThemes':True,'savedNativeReport':False,'nativeAcceptance':'not run'},'lookerStudio':{'aggregatedImportAndFieldRecipes':True,'savedNativeReport':False,'nativeAcceptance':'not run'},'assistantCompatibility':{'portableInstructionFile':True,'claudeNativeTrial':False,'chatGPTNativeTrial':False,'geminiNativeTrial':False},'limits':{'sourceRowsPerExcelInput':500,'departmentsInExcelLayout':5,'refresh':'manual; BI export contains one exact snapshot'},'remaining':['Open and recalculate both workbooks in native Excel','Create, save, reopen and test Power BI report','Create, save, reopen and test Looker Studio report','Run buyer setup and acceptance in target assistants','Verify native printing and logo insertion']}
(root/'RELEASE STATUS.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
# Stable text bytes across Windows/Git/ZIP; leave binary files untouched.
for p in root.rglob('*'):
    if included(p) and p.suffix.lower() in {'.md','.txt','.json','.mjs','.py','.log','.pq','.dax','.csv','.ndjson'} or included(p) and p.name=='.gitignore':
        data=p.read_bytes();p.write_bytes(data.replace(b'\r\n',b'\n'))
files=sorted(p for p in root.rglob('*') if included(p) and p.name!='FILE MANIFEST.json')
manifest={str(p.relative_to(root)).replace('\\','/'):{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files}
(root/'FILE MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8',newline='\n')
archive=repo/'packages/ToolsYourWay-HR-Dashboard-Studio-0.1.0-candidate.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(root.rglob('*')):
        if included(p):z.write(p,'HR-Dashboard-Studio/'+p.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as z:
    check('Product ZIP integrity',z.testzip() is None)
    for p in files:check('Archive matches '+p.relative_to(root).as_posix(),z.read('HR-Dashboard-Studio/'+p.relative_to(root).as_posix())==p.read_bytes())
print(json.dumps({'archive':str(archive),'bytes':archive.stat().st_size,'checks':len(checks),'saleReady':False}))
