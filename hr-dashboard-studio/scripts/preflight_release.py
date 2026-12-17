"""Read-only preflight for this release. No claims of native app acceptance."""
import json,re,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1];repo=root.parent;tools=Path(sys.argv[1]);checks=[]
for p in [root/'skill/tyw-hr-dashboard-studio/SKILL.md',repo/'dashboard-studio/skill/tyw-excel-dashboard-studio/SKILL.md']:
    text=p.read_text(encoding='utf-8');front=re.match(r'^---\n(.*?)\n---\n',text,re.S)
    if not front:raise ValueError('Missing frontmatter '+str(p))
    name=re.search(r'^name: ([a-z0-9-]+)$',front[1],re.M);desc=re.search(r'^description: (.+)$',front[1],re.M)
    if not name or len(name[1])>=64 or name[1]!=p.parent.name or not desc:raise ValueError('Invalid required skill fields')
    checks.append({'skill':name[1],'requiredFieldsAndName':True})
ref=repo/'dashboard-studio/skill/tyw-excel-dashboard-studio/references/ROLE-ADAPTATION.md'
if not ref.is_file():raise ValueError('Missing role reference')
(root/'tests/skill-preflight.json').write_text(json.dumps({'scope':'Narrow frontmatter/name/reference preflight only. Bundled full validator blocked by missing PyYAML. Not behavioural acceptance.','checks':checks,'roleReferenceExists':True},indent=2),encoding='utf-8')
for theme in ['ivory','navy']:
    args=[sys.executable,str(tools/'check_style.py'),str(root/f'outputs/hr-release-010/HR-Dashboard-{theme}.xlsx'),'--font','Segoe UI','--middle']
    for sheet,last in [('Dashboard','Y'),('Model','H'),('Employees','L'),('Attendance','F'),('START.HERE','H')]:args+=['--gutter',sheet+'!A','--title',sheet+'!B2:'+last+'2']
    args+=['--print-output','Dashboard','--print-support','Model','--print-input','Employees','--print-input','Attendance','--print-support','START.HERE']
    r=subprocess.run(args,capture_output=True,text=True)
    (root/f'tests/{theme}-style-check.json').write_text(r.stdout,encoding='utf-8')
    if r.stderr:raise ValueError(r.stderr)
    result=json.loads(r.stdout)
    unexpected=set(result.get('violations',{}))-{'gutterWidth','tableRowHeight','decisionFontSize'}
    if unexpected:raise ValueError('Unexpected style failure: '+str(unexpected))
print('Narrow skill preflight completed; style deviations retained in reports, not relabelled as passes')
