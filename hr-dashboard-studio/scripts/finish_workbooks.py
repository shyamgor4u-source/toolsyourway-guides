"""Apply documented saved-file defaults and a restrained per-slice chart palette.
Run only on this product's new, generated workbooks, never on a buyer's original source.
"""
import sys,subprocess,zipfile,tempfile,os
from pathlib import Path
from xml.etree import ElementTree as ET
root=Path(sys.argv[1]);tools=Path(sys.argv[2]);out=root/'outputs/hr-release-010'
c='http://schemas.openxmlformats.org/drawingml/2006/chart';a='http://schemas.openxmlformats.org/drawingml/2006/main'
ET.register_namespace('c',c);ET.register_namespace('a',a)
def defaults(args):
    # The bundled formatter assumes POSIX fchmod. Windows temp files inherit their parent ACL;
    # omit only that unsupported POSIX mode-copy call in this child process. Do not edit the tool.
    wrapper='import os,runpy,sys; setattr(os,"fchmod",getattr(os,"fchmod",lambda fd,mode: None)); p=sys.argv.pop(1); runpy.run_path(p,run_name="__main__")'
    subprocess.run([sys.executable,'-c',wrapper,str(tools/'set_default_font.py'),*args],check=True)
for theme in ['ivory','navy']:
    p=out/f'HR-Dashboard-{theme}.xlsx'
    defaults([str(p),'--font','Segoe UI','--middle','--print-output','Dashboard','--print-support','Model','--print-input','Employees','--print-input','Attendance','--print-support','START.HERE'])
    colors=['2F7187','568B9B','D9B786','A8C2C4','D9D4C8'] if theme=='ivory' else ['74BDCA','568B9B','E3BA80','A8C2C4','D9D4C8']
    with zipfile.ZipFile(p) as z:entries={i.filename:(i,z.read(i)) for i in z.infolist()}
    candidates=[name for name,(_,data) in entries.items() if name.endswith('.xml') and b'doughnutChart' in data]
    if len(candidates)!=1:raise ValueError('Expected exactly one native doughnut chart')
    part=candidates[0];info,data=entries[part];xml=ET.fromstring(data);series=xml.find('.//{'+c+'}ser')
    for existing in list(series.findall('{'+c+'}dPt')):series.remove(existing)
    insert=next((i for i,n in enumerate(series) if n.tag in ['{'+c+'}dLbls','{'+c+'}cat','{'+c+'}val']),len(series))
    for idx,color in enumerate(colors):
        dp=ET.Element('{'+c+'}dPt');ET.SubElement(dp,'{'+c+'}idx',val=str(idx));sp=ET.SubElement(dp,'{'+c+'}spPr');sf=ET.SubElement(sp,'{'+a+'}solidFill');ET.SubElement(sf,'{'+a+'}srgbClr',val=color);series.insert(insert+idx,dp)
    entries[part]=(info,ET.tostring(xml,encoding='utf-8',xml_declaration=True))
    # Fixed 0–100% attendance axis avoids misleading automatic scaling after filtering.
    for chartpart,(chartinfo,chartdata) in list(entries.items()):
        if not chartpart.endswith('.xml') or b'barChart' not in chartdata:continue
        chartxml=ET.fromstring(chartdata)
        for scaling in chartxml.findall('.//{'+c+'}valAx/{'+c+'}scaling'):
            for child in list(scaling):
                if child.tag in ['{'+c+'}min','{'+c+'}max']:scaling.remove(child)
            ET.SubElement(scaling,'{'+c+'}max',val='1');ET.SubElement(scaling,'{'+c+'}min',val='0')
        entries[chartpart]=(chartinfo,ET.tostring(chartxml,encoding='utf-8',xml_declaration=True))
    with tempfile.NamedTemporaryFile(dir=p.parent,suffix='.xlsx',delete=False) as t:tmp=Path(t.name)
    with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
        for info,data in entries.values():z.writestr(info,data)
    os.replace(tmp,p)
    # Run after every final saved-file mutation.
    for script in ['check_formulas.py','check_worksheet_order.py']:
        extra=['--business-rule','Employees!L8:L507','Required typed fields, permitted statuses, unique snapshot employee key and training bounds must be valid before HR outputs are usable.','--business-rule','Attendance!F8:F507','Required typed fields, unique date department key and Present <= Eligible are source acceptance rules.'] if script=='check_formulas.py' else []
        if script=='check_formulas.py':
            for cell in ['B8','G8','L8','Q8','V8','B39','H39','O39']:extra+=['--direct-link','Dashboard!'+cell]
        r=subprocess.run([sys.executable,str(tools/script),str(p),*extra],capture_output=True,text=True)
        (root/'tests'/f'{theme}-{script}.txt').write_text(r.stdout+r.stderr,encoding='utf-8')
        if r.returncode:raise SystemExit(f'{theme}: {script} failed; see report')
bi=out/'BI-Import.xlsx'
defaults([str(bi),'--font','Segoe UI','--middle','--print-input','DepartmentSummary'])
print('Applied file defaults and chart palette; formula and worksheet-order checks passed')
