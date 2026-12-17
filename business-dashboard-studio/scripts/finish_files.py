"""Saved-file defaults/checks for newly generated business dashboards only."""
import subprocess,sys,json,zipfile
from pathlib import Path
root=Path(sys.argv[1]);tools=Path(sys.argv[2]);tests=root/'tests';results=[]
wrapper='import os,runpy,sys; setattr(os,"fchmod",getattr(os,"fchmod",lambda fd,mode: None)); p=sys.argv.pop(1); runpy.run_path(p,run_name="__main__")'
files=list((root/'outputs/release-010').glob('*.xlsx'))+list((root/'tests/outputs').glob('*.xlsx'))
for p in files:
    is_dashboard='-Import' not in p.stem
    roles=['--print-output','Dashboard','--print-support','Model','--print-input','Source','--print-support','START.HERE'] if is_dashboard else ['--print-input','Facts']
    r=subprocess.run([sys.executable,'-c',wrapper,str(tools/'set_default_font.py'),str(p),'--font','Segoe UI','--middle',*roles],capture_output=True,text=True)
    if r.returncode:raise ValueError(r.stderr)
    if is_dashboard:
        role=p.name.split('-')[0];issue='J' if role=='marketing' else 'H'
        extra=['--business-rule',f'Source!{issue}8:{issue}507','Required typed source fields, unique business keys, known categories and permitted stage/month definitions must be valid before reporting.','--business-rule','Model!C6','The requested date range must be valid and fit the visible calendar window.']
        for cell in ['B9','G9','L9','Q9','V9','B44','H44','N44']:extra+=['--direct-link','Dashboard!'+cell]
        if role=='marketing':extra+=['--direct-link','Dashboard!T44']
        for check in ['check_formulas.py','check_worksheet_order.py']:
            r=subprocess.run([sys.executable,str(tools/check),str(p),*(extra if check=='check_formulas.py' else [])],capture_output=True,text=True)
            results.append({'file':p.name,'check':check,'passed':r.returncode==0,'output':r.stdout+r.stderr})
            if r.returncode:
                (tests/'file-checks.json').write_text(json.dumps(results,indent=2),encoding='utf-8');raise ValueError(p.name+' '+check+' '+r.stdout+r.stderr)
    with zipfile.ZipFile(p) as z:
        if z.testzip() is not None:raise ValueError('Damaged ZIP '+p.name)
        charts=[n for n in z.namelist() if '/charts/' in n and n.endswith('.xml')]
        if is_dashboard and len(charts)!=2:raise ValueError('Missing native editable charts '+p.name)
        if any('externalLinks/' in n for n in z.namelist()):raise ValueError('Unexpected external links')
    results.append({'file':p.name,'check':'ZIP, chart count and no external links','passed':True})
(tests/'file-checks.json').write_text(json.dumps({'checks':results,'passed':all(r['passed'] for r in results),'nativeAppsTested':False},indent=2),encoding='utf-8')
print(json.dumps({'files':len(files),'checks':len(results),'passed':True}))
