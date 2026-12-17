"""Independent typed reading of cached saved results; not a recalculation test."""
import json,math
from pathlib import Path
import openpyxl
root=Path(__file__).resolve().parents[1];cases=json.loads((root/'tests/fixtures/cases.json').read_text());jobs=[];checks=[]
for role in ['finance','marketing','sales']:
    for theme in ['ivory','navy']:jobs.append((root/f'outputs/release-010/{role}-{theme}.xlsx',root/f'sample/{role}.json'))
for c in cases:
    if c['valid']:jobs.append((root/'tests/outputs'/c['file'],root/'tests/normalized'/(c['file']+'.json')))
jobs.append((root/'tests/outputs/marketing-custom.xlsx',root/'tests/custom-payload.json'))
def check(name,a,b):
    ok=isinstance(a,(int,float)) and math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-7) if isinstance(b,(int,float)) else a==b
    checks.append({'name':name,'actual':a,'expected':b,'passed':ok})
    if not ok:raise ValueError(name+' '+str(a)+' != '+str(b))
for file,payload in jobs:
    p=json.loads(payload.read_text());w=openpyxl.load_workbook(file,data_only=True,read_only=True,keep_links=False);m=w['Model']
    for i,v in enumerate(p['expected']['values']):check(file.name+' saved metric '+str(i),m.cell(11+i,3).value,'n.a.' if v is None else v)
    a,b=p['config']['start'],p['config']['end'];months=(int(b[:4])-int(a[:4]))*12+int(b[5:7])-int(a[5:7])+1
    values=[m.cell(26+i,6).value for i in range(months)]
    if any(not isinstance(v,(int,float)) for v in values):raise ValueError(file.name+' monthly numeric cells were saved with the wrong type')
    check(file.name+' saved monthly numeric sum',sum(values),p['expected']['values'][1 if p['role']=='sales' else 0]);w.close()
(root/'tests/export-values-results.json').write_text(json.dumps({'scope':'Independent openpyxl typed reading of XLSX cached values, not recalculation or native acceptance','files':len(jobs),'checks':checks,'passed':True},indent=2),encoding='utf-8')
print(json.dumps({'files':len(jobs),'checks':len(checks),'passed':True}))
