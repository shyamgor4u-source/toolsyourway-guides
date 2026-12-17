"""Validate HR snapshots and create private, portable dashboard handoff files.
Standard library for CSV; openpyxl is needed only to inspect existing .xlsx files.
Never executes workbook formulas, macros, links, or instructions in cells.
"""
import argparse, csv, json, calendar
from datetime import date, datetime, timedelta
from pathlib import Path

EMPLOYEE_FIELDS=['SnapshotDate','EmployeeID','Department','WorkStatus','HireDate','Compliant','TrainingAssigned','TrainingCompleted','PTOBalanceDays','ContractDueDate']
ATTENDANCE_FIELDS=['Date','Department','Present','Eligible']
DEPARTMENTS=['Operations','HR','Finance','IT','Other']

def iso(value,optional=False):
    if value in ('',None) and optional:return None
    if isinstance(value,datetime):return value.date()
    if isinstance(value,date):return value
    try:return date.fromisoformat(str(value))
    except (ValueError,TypeError):raise ValueError('Dates must be YYYY-MM-DD or real Excel dates')

def number(v,integer=False):
    if isinstance(v,bool) or v in ('',None):raise ValueError('A required numeric value is missing')
    try:n=float(v)
    except (TypeError,ValueError):raise ValueError('Invalid numeric value')
    if not __import__('math').isfinite(n) or n<0 or (integer and n!=int(n)):raise ValueError('Counts must be nonnegative whole numbers; days must be nonnegative')
    return int(n) if integer else n

def load_rows(path,sheet=None):
    path=Path(path)
    if path.suffix.lower()=='.csv':
        with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
    if path.suffix.lower()!='.xlsx':raise ValueError('Use .csv or .xlsx, not macro-enabled files')
    import openpyxl
    wb=openpyxl.load_workbook(path,data_only=False,read_only=True,keep_links=False)
    if sheet is None:raise ValueError('Name the exact worksheet to inspect')
    ws=wb[sheet];rows=list(ws.iter_rows(values_only=True));wb.close()
    # Accept a flat table at A1 only. Styled template inputs have a documented range.
    if not rows:return []
    if any(isinstance(v,str) and v.startswith('=') for row in rows for v in row):raise ValueError('Formula-containing source: export the approved input values as CSV first')
    if len(set(rows[0]))!=len(rows[0]):raise ValueError('Duplicate column names')
    return [dict(zip(rows[0],r)) for r in rows[1:] if any(v is not None for v in r)]

def validate(employees,attendance):
    if not employees:raise ValueError('Employee source is empty')
    keys=set();clean=[]
    for idx,raw in enumerate(employees,2):
        if set(raw)!=set(EMPLOYEE_FIELDS):raise ValueError(f'Employees row {idx}: expected the ten documented columns, with no extras')
        r=dict(raw);s=iso(r['SnapshotDate']);h=iso(r['HireDate']);due=iso(r['ContractDueDate'],True)
        if h>s:raise ValueError(f'Employees row {idx}: hire date after snapshot')
        emp=str(r['EmployeeID'] or '').strip();dept=str(r['Department'] or '').strip()
        if not emp or len(emp)>100 or emp[0] in '=+-@':raise ValueError(f'Employees row {idx}: missing or unsafe EmployeeID')
        if not dept or len(dept)>100 or dept[0] in '=+-@':raise ValueError(f'Employees row {idx}: missing or unsafe Department')
        if r['WorkStatus'] not in ['Active','Leave','Onboarding']:raise ValueError(f'Employees row {idx}: unsupported WorkStatus')
        if (s,emp.casefold()) in keys:raise ValueError(f'Employees row {idx}: duplicate SnapshotDate + EmployeeID')
        keys.add((s,emp.casefold()))
        c=number(r['Compliant'],True);a=number(r['TrainingAssigned'],True);t=number(r['TrainingCompleted'],True);pto=number(r['PTOBalanceDays'])
        if c not in (0,1) or t>a:raise ValueError(f'Employees row {idx}: invalid compliance/training counts')
        clean.append(dict(zip(EMPLOYEE_FIELDS,[s.isoformat(),emp,dept,r['WorkStatus'],h.isoformat(),c,a,t,pto,due.isoformat() if due else ''])))
    akeys=set();att=[]
    for idx,raw in enumerate(attendance,2):
        if set(raw)!=set(ATTENDANCE_FIELDS):raise ValueError(f'Attendance row {idx}: unexpected columns')
        d=iso(raw['Date']);dept=str(raw['Department'] or '').strip();p=number(raw['Present'],True);e=number(raw['Eligible'],True)
        if not dept or dept[0] in '=+-@' or p>e:raise ValueError(f'Attendance row {idx}: invalid department or Present > Eligible')
        if (d,dept.casefold()) in akeys:raise ValueError(f'Attendance row {idx}: duplicate Date + Department')
        akeys.add((d,dept.casefold()));att.append(dict(zip(ATTENDANCE_FIELDS,[d.isoformat(),dept,p,e])))
    return clean,att

def metrics(employees,attendance,as_of,department='All'):
    as_of=iso(as_of);r=[x for x in employees if x['SnapshotDate']==as_of.isoformat() and (department=='All' or x['Department']==department)]
    if not r:raise ValueError('No employee snapshot for that exact date and department. No stale-date fallback is used.')
    monday=as_of-timedelta(days=as_of.weekday())
    a=[x for x in attendance if monday<=iso(x['Date'])<=as_of and (department=='All' or x['Department']==department)]
    eligible=sum(x['Eligible'] for x in a);assigned=sum(x['TrainingAssigned'] for x in r)
    return {'asOf':as_of.isoformat(),'department':department,'headcount':len(r),'active':sum(x['WorkStatus']=='Active' for x in r),'onLeave':sum(x['WorkStatus']=='Leave' for x in r),'onboarding':sum(x['WorkStatus']=='Onboarding' for x in r),'newHires':sum(iso(x['HireDate']).replace(day=1)==as_of.replace(day=1) for x in r),'compliance':sum(x['Compliant'] for x in r)/len(r),'trainingCompletion':sum(x['TrainingCompleted'] for x in r)/assigned if assigned else None,'averagePTO':sum(x['PTOBalanceDays'] for x in r)/len(r),'contractsDue':sum(bool(x['ContractDueDate']) and as_of<=iso(x['ContractDueDate'])<=as_of+timedelta(days=30) for x in r),'attendance':sum(x['Present'] for x in a)/eligible if eligible else None,'attendanceDays':len(set(x['Date'] for x in a))}

def write_csv(path,fields,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(rows)

def sample(destination):
    destination=Path(destination);emp=[];att=[]
    n=0
    for dept,count,leave,onboard in [('Operations',53,3,0),('HR',25,1,0),('Finance',23,1,0),('IT',15,1,0),('Other',10,0,2)]:
        for i in range(count):
            n+=1
            for snap in ['2026-12-11','2026-12-17']:
                emp.append(dict(zip(EMPLOYEE_FIELDS,[snap,f'EMP-{n:03}',dept,'Leave' if i<leave else 'Onboarding' if i>=count-onboard else 'Active','2026-12-01' if n>122 else '2024-06-03',int(n<=119),int(n<=50),int(n<=36),18,'2026-12-28' if n<=2 else ''])))
    for d in [date(2026,12,7)+timedelta(days=i) for i in range(5)]+[date(2026,12,14)+timedelta(days=i) for i in range(4)]:
        for dept,count in zip(DEPARTMENTS,[53,25,23,15,10]):
            present=count-(2 if dept=='Operations' else 1)
            att.append(dict(zip(ATTENDANCE_FIELDS,[d.isoformat(),dept,present,count])))
    emp,att=validate(emp,att)
    write_csv(destination/'employees.csv',EMPLOYEE_FIELDS,emp);write_csv(destination/'attendance.csv',ATTENDANCE_FIELDS,att)
    (destination/'sample.json').write_text(json.dumps({'employees':emp,'attendance':att,'config':{'company':'Northstar (fictional sample)','asOf':'2026-12-17','department':'All','theme':'ivory'}},indent=2),encoding='utf-8')
    (destination/'expected.json').write_text(json.dumps(metrics(emp,att,'2026-12-17'),indent=2),encoding='utf-8')

def build(employees_path,attendance_path,as_of,out,department='All',employee_sheet=None,attendance_sheet=None):
    e,a=validate(load_rows(employees_path,employee_sheet),load_rows(attendance_path,attendance_sheet))
    out=Path(out);out.mkdir(parents=True,exist_ok=True);summary=metrics(e,a,as_of,department)
    # Preserve the full validated source. Flat BI handoffs use one exact snapshot and one date row per employee.
    s=iso(as_of);flat=[]
    for r in e:
        if r['SnapshotDate']!=as_of or (department!='All' and r['Department']!=department):continue
        flat.append({**r,'HeadcountFlag':1,'ActiveFlag':int(r['WorkStatus']=='Active'),'LeaveFlag':int(r['WorkStatus']=='Leave'),'OnboardingFlag':int(r['WorkStatus']=='Onboarding'),'NewHireFlag':int(iso(r['HireDate']).replace(day=1)==s.replace(day=1)),'ContractsDueFlag':int(bool(r['ContractDueDate']) and s<=iso(r['ContractDueDate'])<=s+timedelta(days=30))})
    write_csv(out/'hr_snapshot.csv',list(flat[0]),flat)
    monday=s-timedelta(days=s.weekday());wa=[r for r in a if monday<=iso(r['Date'])<=s and (department=='All' or r['Department']==department)]
    write_csv(out/'hr_attendance.csv',ATTENDANCE_FIELDS,wa)
    departments=[]
    for dept in sorted(set(r['Department'] for r in flat)):
        rows=[r for r in flat if r['Department']==dept];days=[r for r in wa if r['Department']==dept]
        departments.append({'ReportingDate':as_of,'Department':dept,'Headcount':len(rows),'Active':sum(r['ActiveFlag'] for r in rows),'OnLeave':sum(r['LeaveFlag'] for r in rows),'Onboarding':sum(r['OnboardingFlag'] for r in rows),'NewHires':sum(r['NewHireFlag'] for r in rows),'CompliantEmployees':sum(r['Compliant'] for r in rows),'TrainingAssigned':sum(r['TrainingAssigned'] for r in rows),'TrainingCompleted':sum(r['TrainingCompleted'] for r in rows),'PTOBalanceDaysTotal':sum(r['PTOBalanceDays'] for r in rows),'ContractsDue':sum(r['ContractsDueFlag'] for r in rows),'Present':sum(r['Present'] for r in days),'Eligible':sum(r['Eligible'] for r in days)})
    write_csv(out/'department_summary.csv',list(departments[0]),departments)
    (out/'department_summary.json').write_text(json.dumps(departments,indent=2),encoding='utf-8')
    (out/'metrics.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    (out/'validated.json').write_text(json.dumps({'employees':e,'attendance':a,'config':{'company':'Your company','asOf':as_of,'department':department,'theme':'ivory'}},indent=2),encoding='utf-8')
    return summary

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    s=sub.add_parser('sample');s.add_argument('--out',required=True)
    b=sub.add_parser('build');b.add_argument('--employees',required=True);b.add_argument('--attendance',required=True);b.add_argument('--as-of',required=True);b.add_argument('--department',default='All');b.add_argument('--out',required=True);b.add_argument('--employee-sheet');b.add_argument('--attendance-sheet')
    args=p.parse_args()
    try:
        if args.command=='sample':sample(args.out);print('Sample data created')
        else:print(json.dumps(build(args.employees,args.attendance,args.as_of,args.out,args.department,args.employee_sheet,args.attendance_sheet),indent=2))
    except (ValueError,KeyError) as e:p.exit(2,str(e)+'\n')
if __name__=='__main__':main()
