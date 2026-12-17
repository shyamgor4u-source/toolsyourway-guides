# Marketing calculated fields

Use the marketing import, one Facts data source. Set Date to Date, categories to Text and numeric inputs to Number/Sum. Sales CloseDate is also Date; the report uses Date (creation) as its date-range dimension.

Create the fields below using distinct names if a raw column already uses that label, for example Total Revenue and Total Spend. Do not wrap an already aggregated ratio in AVG or SUM.

| Display name | Formula | Format |
|---|---|---|
| CTR | `CASE WHEN SUM(Impressions) > 0 THEN SUM(Clicks) / SUM(Impressions) END` | Percent |
| CPC | `CASE WHEN SUM(Clicks) > 0 THEN SUM(Spend) / SUM(Clicks) END` | Money, 2 decimals |
| CPL | `CASE WHEN SUM(Leads) > 0 THEN SUM(Spend) / SUM(Leads) END` | Money, 2 decimals |
| Attributed ROAS | `CASE WHEN SUM(Spend) > 0 THEN SUM(Revenue) / SUM(Spend) END` | Number, 2 decimals; x in label |

Spend, Impressions, Clicks, Leads and Revenue use Sum directly. Label Revenue as Attributed revenue only after confirming the source attribution definition.

An omitted ELSE in the outer CASE yields null for an undefined rate. Keep nulls blank/dash, not 0%. These are unexecuted native field recipes; local source and Excel arithmetic were tested, not Looker formula execution.
