"""Read an authorised .xlsx and propose a mapping. Never executes workbook content.
File/sheet titles do not determine role. Ambiguous mappings and data need buyer review.
"""
import argparse,json,re,math
from datetime import datetime,date
from pathlib import Path
import openpyxl

def key(text):return re.sub(r'[^a-z0-9]','',str(text or '').lower())
SCHEMAS={
 'hr':{
  'SnapshotDate':('date',['snapshot date','as of date','reporting date']),
  'EmployeeID':('id',['employee id','staff id','employee code','emp id']),
  'Department':('text',['department','team','business unit']),
  'WorkStatus':('text',['work status','employment status','status']),
  'HireDate':('date',['hire date','joining date','date joined','start date']),
  'Compliant':('number',['compliant','compliance flag']),
  'TrainingAssigned':('number',['training assigned','assigned courses']),
  'TrainingCompleted':('number',['training completed','completed courses']),
  'PTOBalanceDays':('number',['pto balance days','pto days','leave balance days']),
  'ContractDueDate':('optional-date',['contract due date','contract renewal date','contract due'])},
 'finance':{
  'Date':('date',['date','transaction date','posting date']),
  'Account':('text',['account','account name','ledger account']),
  'Revenue':('number',['revenue','income','sales revenue']),
  'Expense':('number',['expense','expenses','cost','costs']),
  'Budget':('number',['budget','budget amount']),
  'Department':('text',['department','cost center','cost centre'])},
 'marketing':{
  'Date':('date',['date','report date','campaign date']),
  'Campaign':('text',['campaign','campaign name']),
  'Channel':('text',['channel','platform','marketing channel']),
  'Impressions':('number',['impressions','ad impressions']),
  'Clicks':('number',['clicks','link clicks']),
  'Spend':('number',['spend','ad spend','media cost']),
  'Leads':('number',['leads','lead count','enquiries']),
  'Revenue':('number',['revenue','attributed revenue','conversion value'])},
 'sales':{
  'Date':('date',['date','created date','opportunity created']),
  'DealID':('id',['deal id','opportunity id','opp id']),
  'Owner':('text',['owner','sales rep','deal owner']),
  'Stage':('text',['stage','deal stage','pipeline stage']),
  'Amount':('number',['amount','deal amount','deal value']),
  'CloseDate':('date',['close date','expected close date','closing date'])}}

def inspect(path,role='auto'):
    path=Path(path)
    if path.suffix.lower()!='.xlsx':raise ValueError('Use .xlsx; macros are not executed or accepted by this inspector')
    wb=openpyxl.load_workbook(path,read_only=True,data_only=False,keep_links=False)
    inventory=[];candidates=[]
    try:
        for ws in wb:
            if ws.max_row is None or ws.max_column is None:ws.calculate_dimension(force=True)
            inventory.append({'sheet':ws.title,'visibility':ws.sheet_state,'rows':ws.max_row,'columns':ws.max_column})
            if ws.sheet_state!='visible':continue
            sample=list(ws.iter_rows(min_row=1,max_row=min(ws.max_row,25),values_only=True))
            for rn,row in enumerate(sample,1):
                for domain,schema in SCHEMAS.items():
                    if role!='auto' and role!=domain:continue
                    mapping={};ambiguous={};column_indices={}
                    for canonical,(_,aliases) in schema.items():
                        allowed={key(canonical),*[key(a) for a in aliases]};hits=[i for i,h in enumerate(row) if key(h) in allowed]
                        if len(hits)>1:ambiguous[canonical]=[str(row[i]) for i in hits]
                        elif hits:mapping[canonical]=str(row[hits[0]]);column_indices[canonical]=hits[0]
                    if len(mapping)+len(ambiguous)<max(4,len(schema)-2):continue
                    missing=[k for k in schema if k not in mapping and k not in ambiguous]
                    issues=[];row_count=0;duplicate_keys=set();seen=set()
                    for rr,cells in enumerate(ws.iter_rows(min_row=rn+1),rn+1):
                        if not any(c.value is not None for c in cells):continue
                        row_count+=1;record={}
                        for canonical,col in column_indices.items():
                            value=cells[col].value if col<len(cells) else None;kind=schema[canonical][0];record[canonical]=value
                            if col<len(cells) and cells[col].data_type=='f':issues.append({'row':rr,'field':canonical,'issue':'Formula source needs values-only export or verified native recalculation'});continue
                            if kind=='optional-date' and value in ('',None):continue
                            if value in ('',None):issues.append({'row':rr,'field':canonical,'issue':'Missing required value'});continue
                            if 'date' in kind:
                                if isinstance(value,(datetime,date)):continue
                                try:date.fromisoformat(str(value))
                                except ValueError:issues.append({'row':rr,'field':canonical,'issue':'Confirm date format; numeric/text dates are not guessed'})
                            elif kind=='number' and (isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(value)):
                                issues.append({'row':rr,'field':canonical,'issue':'Confirm numeric conversion, unit and locale'})
                        if domain=='hr' and all(k in record for k in ['SnapshotDate','EmployeeID']):
                            k=(str(record['SnapshotDate']),str(record['EmployeeID']).casefold())
                            if k in seen:duplicate_keys.add(k)
                            seen.add(k)
                        if domain=='sales' and 'DealID' in record:
                            k=str(record['DealID']).casefold()
                            if k in seen:duplicate_keys.add(k)
                            seen.add(k)
                    if duplicate_keys:issues.append({'issue':'Duplicate candidate keys; confirm grain rather than deduplicate','count':len(duplicate_keys)})
                    if not row_count:issues.append({'issue':'No records below header'})
                    candidates.append({'sheet':ws.title,'role':domain,'headerRow':rn,'mapping':mapping,'unmappedColumns':[str(h) for i,h in enumerate(row) if h is not None and i not in column_indices.values()],'missingFields':missing,'ambiguousFields':ambiguous,'records':row_count,'dataIssues':issues[:30],'dataIssueCount':len(issues),'mappingReady':not missing and not ambiguous and not issues})
    finally:wb.close()
    ready=[c for c in candidates if c['mappingReady']]
    decision='Review proposed mapping and business definitions' if len(ready)==1 and len(candidates)==1 else 'Ask questions before building'
    return {'file':path.name,'coverage':'Visible sheets, all record rows under candidate headers. Hidden sheets inventoried but not used. Headers searched in first 25 rows.','inventory':inventory,'candidates':candidates,'decision':decision,'automaticBuildApproved':False,'limits':'Four documented schema families; no fuzzy guessing, multi-table sheets or automatic business-definition approval.'}

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('file');p.add_argument('--role',choices=['auto',*SCHEMAS],default='auto');p.add_argument('--out');args=p.parse_args()
    result=inspect(args.file,args.role);text=json.dumps(result,indent=2,default=str)
    if args.out:Path(args.out).write_text(text,encoding='utf-8')
    else:print(text)
