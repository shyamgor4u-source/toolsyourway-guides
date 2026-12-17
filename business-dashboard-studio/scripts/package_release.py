"""Verify, document and package the business-dashboard development candidate."""
from pathlib import Path
import sys,json,hashlib,zipfile,re,subprocess
from datetime import date,datetime
from xml.etree import ElementTree as ET
import openpyxl
root=Path(__file__).resolve().parents[1];repo=root.parent;tests=root/'tests';out=root/'outputs/release-010';tools=Path(sys.argv[1]);checks=[]
def check(name,passed,detail=None):
    checks.append({'name':name,'passed':bool(passed),'detail':detail})
    if not passed:raise ValueError(name+' '+str(detail))
for name in ['data-results.json','excel-samples-results.json','excel-variants-results.json','excel-variant-finance-single-currency.xlsx-results.json','excel-custom-results.json','file-checks.json','saved-recalculation-results.json','export-values-results.json']:
    r=json.loads((tests/name).read_text(encoding='utf-8'));check(name+' passed',r['passed'])
for role in ['finance','marketing','sales']:
    payload=json.loads((root/'sample'/(role+'.json')).read_text());wb=openpyxl.load_workbook(out/(role+'-Import.xlsx'),read_only=True,data_only=False,keep_links=False);ws=wb['Facts'];allrows=list(ws.iter_rows(values_only=True));wb.close()
    check(role+' BI column names',list(allrows[0])==payload['fields']);check(role+' BI row coverage',len(allrows)-1==len(payload['rows']))
    for i,row in enumerate(allrows[1:]):
        for j,k in enumerate(payload['fields']):
            actual=row[j];expected=payload['rows'][i][k]
            if k in ['Date','CloseDate']:actual=actual.date().isoformat() if isinstance(actual,datetime) else actual.isoformat() if isinstance(actual,date) else str(actual)
            check(role+f' BI row {i+1} {k}',actual==expected)
for p in out.glob('*.xlsx'):
    with zipfile.ZipFile(p) as z:
        check(p.name+' ZIP integrity',z.testzip() is None)
        for n in z.namelist():
            if n.endswith('.xml'):ET.fromstring(z.read(n))
        if '-Import' not in p.stem:
            chartnames=[n for n in z.namelist() if '/charts/' in n and n.endswith('.xml')];check(p.name+' two native charts',len(chartnames)==2)
            chartxml=''.join(z.read(n).decode() for n in chartnames);check(p.name+' charts reference Model cells',"'Model'!" in chartxml or 'Model!' in chartxml)
            # Run the saved-style checker, preserving deviations from ordinary table defaults.
            args=[sys.executable,str(tools/'check_style.py'),str(p),'--font','Segoe UI','--middle','--print-output','Dashboard','--print-support','Model','--print-input','Source','--print-support','START.HERE']
            for sh,last in [('Dashboard','Y'),('Model','J'),('Source','J' if p.name.startswith('marketing') else 'H'),('START.HERE','H')]:args+=['--title',f'{sh}!B2:{last}2','--gutter',f'{sh}!A']
            r=subprocess.run(args,capture_output=True,text=True);(tests/(p.stem+'-style-check.json')).write_text(r.stdout,encoding='utf-8');check(p.name+' style check produced readable result',not r.stderr)
            style=json.loads(r.stdout);unexpected=set(style.get('violations',{}))-{'gutterWidth','tableRowHeight','decisionFontSize'}
            check(p.name+' no unexpected style violations',not unexpected,style.get('violations',{}))
# Narrow structural preflight only; the full bundled validator requires missing PyYAML.
skill=root/'skill/tyw-business-dashboard-studio/SKILL.md';text=skill.read_text();front=re.match(r'^---\n(.*?)\n---\n',text,re.S);check('Skill frontmatter exists',front is not None);check('Skill name matches folder','name: '+skill.parent.name in front[1]);check('Skill description exists','description:' in front[1])
(tests/'package-checks.json').write_text(json.dumps({'scope':'Local file, input-contract and structural checks. Not native provider acceptance.','checks':checks,'passed':True},indent=2),encoding='utf-8')
cases=json.loads((tests/'fixtures/cases.json').read_text());saved=json.loads((tests/'saved-recalculation-results.json').read_text())
status={'product':'Business Dashboard Studio','version':'0.1.0-candidate','date':'2026-12-17','roles':['finance','marketing','sales'],'designs':['ivory','navy'],'excelDashboardsBuilt':6,'sourceFixtures':len(cases),'validSourceFilesBuiltIntoDashboards':sum(c['valid'] for c in cases),'customRebuilds':1,'savedDashboardFilesTested':saved['files'],'engine':'@oai/artifact-tool, independent Python/openpyxl source calculations','nativeExcelTested':False,'nativePowerBIReportCreated':False,'nativeLookerStudioReportCreated':False,'nativeAssistantTrials':{'Claude':False,'ChatGPT':False,'Gemini':False},'saleReady':False,'nativeBlocker':'cua.getState failed: directory name is invalid (os error 267)','limits':{'rows':500,'categories':5,'months':12,'categoryDisplayCharacters':24,'templateSampleCategoryCount':3,'templateSampleMonthWindow':3},'refresh':'Manual replacement; rebuild for changed layout/categories/calendar span','remaining':['Native Excel open, chart interaction, print and logo acceptance','Create/save/reopen native Power BI report and test measures/filters/refresh','Create/save/reopen native Looker report and test fields/controls/refresh','Claude/ChatGPT/Gemini conversation trials and beginner buyer acceptance']}
(root/'RELEASE STATUS.json').write_text(json.dumps(status,indent=2),encoding='utf-8')
def included(p):return p.is_file() and '__pycache__' not in p.parts and not p.name.endswith(('.pyc','.inspect.ndjson'))
for p in root.rglob('*'):
    if included(p) and (p.suffix in {'.md','.py','.mjs','.json','.log','.dax','.txt','.csv'} or p.name=='.gitignore'):p.write_bytes(p.read_bytes().replace(b'\r\n',b'\n'))
files=sorted(p for p in root.rglob('*') if included(p) and p.name!='FILE MANIFEST.json');manifest={p.relative_to(root).as_posix():{'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for p in files};(root/'FILE MANIFEST.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8',newline='\n')
archive=repo/'packages/ToolsYourWay-Business-Dashboard-Studio-0.1.0-candidate.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(root.rglob('*')):
        if included(p):z.write(p,'Business-Dashboard-Studio/'+p.relative_to(root).as_posix())
with zipfile.ZipFile(archive) as z:
    if z.testzip() is not None:raise ValueError('Product ZIP integrity failed')
    for p in files:
        if z.read('Business-Dashboard-Studio/'+p.relative_to(root).as_posix())!=p.read_bytes():raise ValueError('Archive/source mismatch')
print(json.dumps({'sourceFixtures':len(cases),'positiveDashboards':sum(c['valid'] for c in cases),'savedFilesTested':saved['files'],'savedRecalculationChecks':len(saved['checks']),'packageChecks':len(checks),'archive':str(archive),'archiveBytes':archive.stat().st_size,'saleReady':False}))
