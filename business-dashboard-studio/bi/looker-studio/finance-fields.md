# Finance calculated fields

Use the finance import, one Facts data source. Set Date to Date, categories to Text and numeric inputs to Number/Sum. Sales CloseDate is also Date; the report uses Date (creation) as its date-range dimension.

Create the fields below using distinct names if a raw column already uses that label, for example Total Revenue and Total Spend. Do not wrap an already aggregated ratio in AVG or SUM.

| Display name | Formula | Format |
|---|---|---|
| Revenue | `SUM(Revenue)` | Money |
| Expenses | `SUM(Expense)` | Money |
| Profit | `SUM(Revenue) - SUM(Expense)` | Money |
| Expense budget | `SUM(Budget)` | Money |
| Budget variance | `SUM(Budget) - SUM(Expense)` | Money |
| Profit margin | `CASE WHEN SUM(Revenue) > 0 THEN (SUM(Revenue) - SUM(Expense)) / SUM(Revenue) END` | Percent |
| Budget used | `CASE WHEN SUM(Budget) > 0 THEN SUM(Expense) / SUM(Budget) END` | Percent |
| Budget variance percent | `CASE WHEN SUM(Budget) > 0 THEN (SUM(Budget) - SUM(Expense)) / SUM(Budget) END` | Percent |

An omitted ELSE in the outer CASE yields null for an undefined rate. Keep nulls blank/dash, not 0%. These are unexecuted native field recipes; local source and Excel arithmetic were tested, not Looker formula execution.
