"""Typed, bounded normalization and independent calculations for three dashboard models.
No macros, external links or cell instructions are executed. Work only on approved files.
"""
import sys,json,argparse,math,calendar
from pathlib import Path
from datetime import date,datetime
from schema_inspector import inspect,SCHEMAS,key
import openpyxl

ROLES=['finance','marketing','sales']
FIELDS={r:list(SCHEMAS[r]) for r in ROLES}
DIMENSION={'finance':'Department','marketing':'Channel','sales':'Owner'}
NUMBERS={'finance':['Revenue','Expense','Budget'],'marketing':['Impressions','Clicks','Spend','Leads','Revenue'],'sales':['Amount']}
INTEGER={'marketing':['Impressions','Clicks','Leads']}
DATES={'finance':['Date'],'marketing':['Date'],'sales':['Date','CloseDate']}

def parse_date(v):
    if isinstance(v,datetime):return v.date()
    if isinstance(v,date):return v
    return date.fromisoformat(str(v))

def validate(role,rows):
    if role not in ROLES:raise ValueError('Choose finance, marketing or sales')
    if not rows:raise ValueError('No source records')
    if len(rows)>500:raise ValueError('This template supports 500 input rows; expand and retest before larger use')
    result=[];seen=set()
    for i,raw in enumerate(rows,1):
        if set(raw)!=set(FIELDS[role]):raise ValueError('Unexpected source fields')
        r=dict(raw)
        for k in DATES[role]:
            try:r[k]=parse_date(r[k]).isoformat()
            except (TypeError,ValueError):raise ValueError(f'Row {i}: invalid {k}; ambiguous dates need a confirmed conversion')
        for k in NUMBERS[role]:
            v=r[k]
            if isinstance(v,bool) or not isinstance(v,(float,int)) or not math.isfinite(v) or v<0:raise ValueError(f'Row {i}: {k} must be a nonnegative typed number, not blank/text')
            if k in INTEGER.get(role,[]) and int(v)!=v:raise ValueError(f'Row {i}: {k} must be a whole count')
        for k in set(FIELDS[role])-set(NUMBERS[role])-set(DATES[role]):
            r[k]=str(r[k] or '').strip()
            if not r[k] or len(r[k])>80 or r[k][0] in '=+@':raise ValueError(f'Row {i}: missing or unsafe {k}')
        if role=='finance':
            if parse_date(r['Date']).day!=1:raise ValueError('Finance dates must be the first day of each actual month; confirm monthly grain')
            identity=(r['Date'],r['Account'].casefold(),r['Department'].casefold())
        elif role=='marketing':identity=(r['Date'],r['Campaign'].casefold(),r['Channel'].casefold())
        else:
            if r['Stage'] not in ['Open','Won','Lost']:raise ValueError('Confirm stage mapping to Open/Won/Lost; no automatic stage guesses')
            if parse_date(r['CloseDate'])<parse_date(r['Date']):raise ValueError('CloseDate precedes creation date')
            identity=r['DealID'].casefold()
        if identity in seen:raise ValueError('Duplicate business key; confirm grain instead of deduplicating')
        seen.add(identity);result.append(r)
    groups={r[DIMENSION[role]] for r in result}
    if len(groups)>5:raise ValueError('This dashboard layout supports up to five categories; expand and retest for more')
    if len({g.casefold() for g in groups})!=len(groups):raise ValueError('Conflicting category capitalisation; confirm a mapping')
    if any(g.casefold()=='all' for g in groups):raise ValueError('All is reserved for the dashboard selector')
    if any(len(g)>24 for g in groups):raise ValueError('Confirm a display label up to 24 characters for long category names before using this layout')
    first,last=min(parse_date(r['Date']) for r in result),max(parse_date(r['Date']) for r in result)
    if (last.year-first.year)*12+last.month-first.month>=12:raise ValueError('This release supports a 12-month source window; expand and retest longer periods')
    return result

def calculate(role,rows,start,end,group='All'):
    a,b=parse_date(start),parse_date(end)
    if a>b:raise ValueError('Start date is after end date')
    chosen=[r for r in rows if a<=parse_date(r['Date'])<=b and (group=='All' or r[DIMENSION[role]]==group)]
    if not chosen:return {'records':0,'values':[None]*(9 if role=='marketing' else 8)}
    total=lambda field:sum(r[field] for r in chosen)
    ratio=lambda n,d:n/d if d else None
    if role=='finance':
        revenue,expense,budget=map(total,['Revenue','Expense','Budget']);profit=revenue-expense
        values=[revenue,expense,profit,budget,budget-expense,ratio(profit,revenue),ratio(expense,budget),ratio(budget-expense,budget)]
    elif role=='marketing':
        impressions,clicks,spend,leads,revenue=map(total,['Impressions','Clicks','Spend','Leads','Revenue'])
        values=[spend,impressions,clicks,leads,revenue,ratio(clicks,impressions),ratio(spend,clicks),ratio(spend,leads),ratio(revenue,spend)]
    else:
        won=[r for r in chosen if r['Stage']=='Won'];lost=[r for r in chosen if r['Stage']=='Lost'];opened=[r for r in chosen if r['Stage']=='Open']
        won_value=sum(r['Amount'] for r in won);closed=len(won)+len(lost)
        values=[sum(r['Amount'] for r in opened),won_value,len(opened),len(won),ratio(len(won),closed),closed,ratio(won_value,len(won)),len(lost)]
    return {'records':len(chosen),'values':values}

def normalize(path,role,currency=None):
    report=inspect(path,role)
    ready=[c for c in report['candidates'] if c['mappingReady']]
    if len(ready)!=1 or len(report['candidates'])!=1:raise ValueError('Mapping needs questions: '+report['decision'])
    c=ready[0];wb=openpyxl.load_workbook(path,read_only=True,data_only=False,keep_links=False)
    try:
        ws=wb[c['sheet']];header=next(ws.iter_rows(min_row=c['headerRow'],max_row=c['headerRow'],values_only=True));indices={k:list(header).index(v) for k,v in c['mapping'].items()}
        raw_rows=[vals for vals in ws.iter_rows(min_row=c['headerRow']+1,values_only=True) if any(v is not None for v in vals)]
        currency_cols=[i for i,h in enumerate(header) if key(h) in ['currency','currencycode','ccy']]
        for col in currency_cols:
            found={str(vals[col] or '').strip().upper() for vals in raw_rows}
            if '' in found or len(found)!=1 or currency and found!={currency.strip().upper()}:raise ValueError('Confirm currency mapping; mixed, missing or conflicting source currencies are not combined')
        rows=[{k:vals[i] if i<len(vals) else None for k,i in indices.items()} for vals in raw_rows]
    finally:wb.close()
    return validate(role,rows),report

def make_payload(path,role,out,company='Your company',currency='USD'):
    rows,inspection=normalize(path,role,currency);start=min(r['Date'] for r in rows);last=parse_date(max(r['Date'] for r in rows));end=date(last.year,last.month,calendar.monthrange(last.year,last.month)[1]).isoformat()
    data={'role':role,'rows':rows,'fields':FIELDS[role],'dimension':DIMENSION[role],'config':{'company':company,'currency':currency,'start':start,'end':end,'group':'All'},'source':{'file':Path(path).name,'sheet':inspection['candidates'][0]['sheet'],'headerRow':inspection['candidates'][0]['headerRow'],'records':len(rows),'fictional':False},'expected':calculate(role,rows,start,end)}
    first=parse_date(start);month_offset=((last.year-first.year)*12+last.month-first.month)//2;month_no=first.month-1+month_offset;year=first.year+month_no//12;month=month_no%12+1;month_start=date(year,month,1).isoformat();month_end=date(year,month,calendar.monthrange(year,month)[1]).isoformat();group=sorted({r[DIMENSION[role]] for r in rows})[0]
    data['filterExpectations']={'group':{'selection':group,**calculate(role,rows,start,end,group)},'period':{'start':month_start,'end':month_end,**calculate(role,rows,month_start,month_end)}}
    Path(out).parent.mkdir(parents=True,exist_ok=True);Path(out).write_text(json.dumps(data,indent=2),encoding='utf-8',newline='\n');return data

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    i=sub.add_parser('inspect');i.add_argument('file');i.add_argument('--role',choices=ROLES,required=True)
    b=sub.add_parser('normalize');b.add_argument('file');b.add_argument('--role',choices=ROLES,required=True);b.add_argument('--out',required=True);b.add_argument('--approve-mapping',action='store_true');b.add_argument('--company',default='Your company');b.add_argument('--currency',required=True)
    args=p.parse_args()
    try:
        if args.command=='inspect':print(json.dumps(inspect(args.file,args.role),indent=2,default=str))
        else:
            if not args.approve_mapping:p.error('Review the inspection and business definitions, then pass --approve-mapping for that approved file')
            data=make_payload(args.file,args.role,args.out,args.company,args.currency);print(json.dumps({'role':args.role,'source':data['source'],'expected':data['expected']},indent=2))
    except ValueError as e:p.exit(2,str(e)+'\n')
