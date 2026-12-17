# Sales calculated fields

Use the sales import, one Facts data source. Set Date to Date, categories to Text and numeric inputs to Number/Sum. Sales CloseDate is also Date; the report uses Date (creation) as its date-range dimension.

Create the fields below using distinct names if a raw column already uses that label, for example Total Revenue and Total Spend. Do not wrap an already aggregated ratio in AVG or SUM.

| Display name | Formula | Format |
|---|---|---|
| Open pipeline value | `SUM(CASE WHEN Stage = "Open" THEN Amount ELSE 0 END)` | Money |
| Won deal value | `SUM(CASE WHEN Stage = "Won" THEN Amount ELSE 0 END)` | Money |
| Open deals | `SUM(CASE WHEN Stage = "Open" THEN 1 ELSE 0 END)` | Whole count |
| Won deals | `SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END)` | Whole count |
| Lost deals | `SUM(CASE WHEN Stage = "Lost" THEN 1 ELSE 0 END)` | Whole count |
| Closed deals | `SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END)` | Whole count |
| Closed-deal win rate | `CASE WHEN SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END) > 0 THEN SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) / SUM(CASE WHEN Stage = "Won" OR Stage = "Lost" THEN 1 ELSE 0 END) END` | Percent |
| Average won deal | `CASE WHEN SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) > 0 THEN SUM(CASE WHEN Stage = "Won" THEN Amount ELSE 0 END) / SUM(CASE WHEN Stage = "Won" THEN 1 ELSE 0 END) END` | Money, 2 decimals |

An omitted ELSE in the outer CASE yields null for an undefined rate. Keep nulls blank/dash, not 0%. These are unexecuted native field recipes; local source and Excel arithmetic were tested, not Looker formula execution.
