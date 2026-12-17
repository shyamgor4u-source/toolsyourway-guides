import sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from inspect_workbook import inspect
root=Path(__file__).parent;cases=json.loads((root/'fixtures/cases.json').read_text());results=[]
for case in cases:
    actual=inspect(root/'fixtures'/case['file']);ready=actual['decision']=='Review proposed mapping and business definitions'
    role_ok=not case['ready'] or len(actual['candidates'])==1 and actual['candidates'][0]['role']==case['role']
    passed=ready==case['ready'] and role_ok and not actual['automaticBuildApproved']
    results.append({'fixture':case['file'],'expectedRole':case['role'],'expectedMappingReady':case['ready'],'observedDecision':actual['decision'],'observedRoles':[c['role'] for c in actual['candidates']],'passed':passed})
    # Keep raw inspection evidence, not just a synthetic pass label.
    (root/'fixtures'/(case['file']+'.inspection.json')).write_text(json.dumps(actual,indent=2,default=str),encoding='utf-8')
(root/'mapping-results.json').write_text(json.dumps({'scope':'Deterministic workbook inspection/mapping tests, not model training or multi-industry native dashboard acceptance','fixtures':len(results),'checks':results,'passed':all(r['passed'] for r in results)},indent=2),encoding='utf-8')
for r in results:print(('PASS ' if r['passed'] else 'FAIL ')+r['fixture']+' -> '+r['observedDecision'])
sys.exit(not all(r['passed'] for r in results))
