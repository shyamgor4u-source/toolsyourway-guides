from pathlib import Path
import json
root=Path(__file__).resolve().parents[1];pbi=root/'bi/power-bi';looker=root/'bi/looker-studio';pbi.mkdir(parents=True,exist_ok=True);looker.mkdir(parents=True,exist_ok=True)
for theme in ['ivory','navy']:
    palette=['#2F7187','#568B9B','#D9B786','#A8C2C4','#D9D4C8'] if theme=='ivory' else ['#74BDCA','#568B9B','#E3BA80','#A8C2C4','#D9D4C8']
    (pbi/(theme+'-theme.json')).write_text(json.dumps({'name':'ToolsYourWay Business '+theme.title(),'dataColors':palette,'background':'#F4F1EB' if theme=='ivory' else '#0C202C','foreground':'#193648' if theme=='ivory' else '#EEF3F1','tableAccent':palette[0]},indent=2),encoding='utf-8')
dax={
'finance':'''// Import the FactFinance table. Create ONE measure at a time.
Revenue = SUM(FactFinance[Revenue])

Expenses = SUM(FactFinance[Expense])

Profit = [Revenue] - [Expenses]

Expense budget = SUM(FactFinance[Budget])

Budget variance = [Expense budget] - [Expenses]

Profit margin = DIVIDE([Profit], [Revenue])

Budget used = DIVIDE([Expenses], [Expense budget])

Budget variance percent = DIVIDE([Budget variance], [Expense budget])
''',
'marketing':'''// Import the FactMarketing table. Create ONE measure at a time.
Spend = SUM(FactMarketing[Spend])

Impressions = SUM(FactMarketing[Impressions])

Clicks = SUM(FactMarketing[Clicks])

Leads = SUM(FactMarketing[Leads])

Attributed revenue = SUM(FactMarketing[Revenue])

CTR = DIVIDE([Clicks], [Impressions])

CPC = DIVIDE([Spend], [Clicks])

CPL = DIVIDE([Spend], [Leads])

Attributed ROAS = DIVIDE([Attributed revenue], [Spend])
''',
'sales':'''// Import the FactSales table. Date means creation date. Create ONE measure at a time.
Matching deals = COUNTROWS(FactSales)

Open pipeline value = IF([Matching deals] > 0, COALESCE(SUMX(FILTER(FactSales, FactSales[Stage] = "Open"), FactSales[Amount]), 0))

Won deal value = IF([Matching deals] > 0, COALESCE(SUMX(FILTER(FactSales, FactSales[Stage] = "Won"), FactSales[Amount]), 0))

Open deals = IF([Matching deals] > 0, COALESCE(COUNTROWS(FILTER(FactSales, FactSales[Stage] = "Open")), 0))

Won deals = IF([Matching deals] > 0, COALESCE(COUNTROWS(FILTER(FactSales, FactSales[Stage] = "Won")), 0))

Lost deals = IF([Matching deals] > 0, COALESCE(COUNTROWS(FILTER(FactSales, FactSales[Stage] = "Lost")), 0))

Closed deals = [Won deals] + [Lost deals]

Closed-deal win rate = DIVIDE([Won deals], [Closed deals])

Average won deal = DIVIDE([Won deal value], [Won deals])
'''}
for role,text in dax.items():(pbi/(role+'-measures.dax')).write_text(text,encoding='utf-8')
fields={
'finance':[
('Revenue','SUM(Revenue)','Money'),('Expenses','SUM(Expense)','Money'),('Profit','SUM(Revenue) - SUM(Expense)','Money'),('Expense budget','SUM(Budget)','Money'),('Budget variance','SUM(Budget) - SUM(Expense)','Money'),('Profit margin','CASE WHEN SUM(Revenue) > 0 THEN (SUM(Revenue) - SUM(Expense)) / SUM(Revenue) END','Percent'),('Budget used','CASE WHEN SUM(Budget) > 0 THEN SUM(Expense) / SUM(Budget) END','Percent'),('Budget variance percent','CASE WHEN SUM(Budget) > 0 THEN (SUM(Budget) - SUM(Expense)) / SUM(Budget) END','Percent')],
'marketing':[
('CTR','CASE WHEN SUM(Impressions) > 0 THEN SUM(Clicks) / SUM(Impressions) END','Percent'),('CPC','CASE WHEN SUM(Clicks) > 0 THEN SUM(Spend) / SUM(Clicks) END','Money, 2 decimals'),('CPL','CASE WHEN SUM(Leads) > 0 THEN SUM(Spend) / SUM(Leads) END','Money, 2 decimals'),('Attributed ROAS','CASE WHEN SUM(Spend) > 0 THEN SUM(Revenue) / SUM(Spend) END','Number, 2 decimals; x in label')],
'sales':[
('Open pipeline value','SUM(CASE WHEN Stage = "Open" THEN Amount ELSE 0 END)','Money'),('Won deal value','SUM(CASE WHEN Stage = "Won" THEN Amount ELSE 0 END)','Money'),('Open deals','SUM(CASE WHEN Stage = "Open" THEN 1 ELSE 0 END)','Whole count'),('Won deals','SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END)','Whole count'),('Lost deals','SUM(CASE WHEN Stage = "Lost" THEN 1 ELSE 0 END)','Whole count'),('Closed deals','SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END)','Whole count'),('Closed-deal win rate','CASE WHEN SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END) > 0 THEN SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) / SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END) END','Percent'),('Average won deal','CASE WHEN SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) > 0 THEN SUM(CASE WHEN Stage = "Won" THEN Amount ELSE 0 END) / SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) END','Money, 2 decimals')]}
for role,rows in fields.items():
    # Avoid a calculated field with the exact same name as a raw input.
    text=f'# {role.title()} calculated fields\n\nUse the {role} import, one Facts data source. Set Date to Date, categories to Text and numeric inputs to Number/Sum. Sales CloseDate is also Date; the report uses Date (creation) as its date-range dimension.\n\nCreate the fields below using distinct names if a raw column already uses that label, for example Total Revenue and Total Spend. Do not wrap an already aggregated ratio in AVG or SUM.\n\n| Display name | Formula | Format |\n|---|---|---|\n'
    text+='\n'.join(f'| {name} | `{formula}` | {fmt} |' for name,formula,fmt in rows)
    if role=='marketing':text+='\n\nSpend, Impressions, Clicks, Leads and Revenue use Sum directly. Label Revenue as Attributed revenue only after confirming the source attribution definition.'
    text+='\n\nAn omitted ELSE in the outer CASE yields null for an undefined rate. Keep nulls blank/dash, not 0%. These are unexecuted native field recipes; local source and Excel arithmetic were tested, not Looker formula execution.\n'
    (looker/(role+'-fields.md')).write_text(text,encoding='utf-8')
print('Created Power BI themes/measures and Looker Studio field recipes; no native reports created')
