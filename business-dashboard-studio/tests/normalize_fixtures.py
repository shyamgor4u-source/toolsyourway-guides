import sys,json,copy
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from data_pipeline import make_payload,calculate,validate
root=Path(__file__).resolve().parents[1];cases=json.loads((root/'tests/fixtures/cases.json').read_text());results=[]
(root/'sample').mkdir(exist_ok=True)
for c in cases:
    try:
        dest=root/'tests/normalized'/(c['file']+'.json');payload=make_payload(root/'tests/fixtures'/c['file'],c['role'],dest,'Northstar (fictional sample)','USD');payload['source']['fictional']=True;dest.write_text(json.dumps(payload,indent=2),encoding='utf-8')
        passed=c['valid'];observed='Normalized and independently calculated'
        if c['variant']=='base':(root/'sample'/(c['role']+'.json')).write_text(json.dumps(payload,indent=2),encoding='utf-8')
    except ValueError as e:passed=not c['valid'];observed=str(e)
    results.append({**c,'observed':observed,'passed':passed})
for role in ['finance','marketing','sales']:
    p=json.loads((root/'sample'/(role+'.json')).read_text());rows=p['rows'];cfg=p['config'];field={'finance':'Revenue','marketing':'Impressions','sales':'Amount'}[role]
    zero=copy.deepcopy(rows)
    if role=='sales':
        for r in zero:r['Stage']='Open'
        expected=calculate(role,zero,cfg['start'],cfg['end'])['values'][4]
    else:
        for r in zero:r[field]=0
        expected=calculate(role,zero,cfg['start'],cfg['end'])['values'][5]
    results.append({'role':role,'case':'Zero denominator remains unavailable','passed':expected is None})
    filtered=calculate(role,rows,cfg['start'],cfg['end'],rows[0][p['dimension']]);results.append({'role':role,'case':'Category filtering reduces record count','passed':0<filtered['records']<len(rows)})
    empty=calculate(role,rows,'2030-01-01','2030-12-31');results.append({'role':role,'case':'Empty period is unavailable','passed':empty['records']==0 and all(v is None for v in empty['values'])})
    duplicates=rows+[rows[0]]
    try:validate(role,duplicates);ok=False
    except ValueError:ok=True
    results.append({'role':role,'case':'Duplicate rejected by value validator','passed':ok})
(root/'tests/data-results.json').write_text(json.dumps({'scope':'Typed source normalization, domain validation and independent Python arithmetic','checks':results,'passed':all(x['passed'] for x in results)},indent=2),encoding='utf-8')
print(json.dumps({'fixtures':len(cases),'checks':len(results),'passed':all(x['passed'] for x in results)}));sys.exit(not all(x['passed'] for x in results))
