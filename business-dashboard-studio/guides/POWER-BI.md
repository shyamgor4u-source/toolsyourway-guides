# Build the native Power BI report

The completed deliverables in this release are Excel dashboards. This guide and the `bi/power-bi/` files are an import/build kit. No PBIX/PBIT or saved native Power BI report is included, and the DAX/themes have not been executed inside Power BI. Local app control failed with error 267. Do not describe the Excel screenshots as Power BI acceptance evidence.

## Connect one fact table

1. Open Power BI Desktop and create a blank report.
2. Get data > Excel workbook. Choose the role's `outputs/release-010/[role]-Import.xlsx`.
3. Select the **table**, not both the table and worksheet: FactFinance, FactMarketing or FactSales. Load it once.
4. Confirm Date is Date; Sales CloseDate is Date; labels/IDs are Text; amounts and counts are numeric. The file contains 18 finance, 9 marketing or 27 sales sample records.
5. Keep the table name above if using the supplied measures. If you import the CSV alternative, rename the model table to that exact name.
6. Read the role's grain and definitions before using real data. Do not join extra fact tables or mix currencies without a separately approved model.

## Add measures and style

1. Open `bi/power-bi/[role]-measures.dax` and create one New measure at a time. Do not paste the whole file into a single measure.
2. Rates display one decimal percent, CPC/CPL/average won deal two monetary decimals, ROAS two decimals with x in the label, and counts whole numbers. Show the agreed currency/scale in the report heading.
3. Import `ivory-theme.json` or `navy-theme.json`. Microsoft currently documents Import theme on the Design ribbon; some installed builds expose it in View/Themes. Use the visible command in your version.
4. Use a 1440 x 1000 canvas, 24px outside spacing, matching card padding and Segoe UI. Set page/card backgrounds explicitly after importing the theme if individually formatted visuals keep older settings.
5. Add company-name text and offer an optional approved logo through Insert Image. Keep it above the controls without covering them. The package does not fetch a company logo.

## Create the report layout

Top row: company/title and a category dropdown. Second row: a Between date slicer using Date. Use only this single fact source so category/date controls filter every visual.

| Role | Category control | Five top cards | Monthly line series | Category columns | Detail table |
|---|---|---|---|---|---|
| Finance | Department | Revenue, Expenses, Profit, Expense budget, Budget variance | Revenue, Expenses | Revenue, Expenses | Department, Revenue, Expenses, Profit margin |
| Marketing | Channel | Spend, Impressions, Clicks, Leads, Attributed revenue | Spend, Attributed revenue | Spend, Attributed revenue | Channel, Spend, Attributed revenue, Attributed ROAS |
| Sales | Owner | Open pipeline value, Won deal value, Open deals, Won deals, Closed-deal win rate | Won deal value, Open pipeline value | Won deal value, Open pipeline value | Owner, Won deal value, Open pipeline value, Closed-deal win rate |

Use Date grouped by calendar month for the line chart, chronological order and matching monetary units. Sales uses the creation-date cohort, not CloseDate. Do not use Stage as an unreviewed alternate date/cohort definition. Bottom cards hold the remaining role metrics from the Excel guide. Use axes starting at zero for bars, clear series legends and no decorative gauges or invented comparisons.

Suggested positions: title y20; controls y80; five cards y140; line and column charts side by side y300–580; detail y610–820; bottom metric cards y850–960. Align columns to the same 24px margins and use the approved ivory/navy palette. Native visuals may not reproduce the mockup's rounded cards/sidebar exactly.

## Test and save the actual report

1. Set the sample dates to October–December 2026 and category All. Compare every headline against FINANCE.md, MARKETING.md or SALES.md.
2. Select Operations, Email or Team A respectively. Compare totals against `sample/[role].json` → filterExpectations.group. Verify cards, both charts and the table all respond.
3. Filter November 2026 and compare against filterExpectations.period. Restore All and the full sample dates.
4. In a disposable import copy, change one revenue/spend/open-deal amount by 100. Refresh and verify the expected role-guide change. Restore and refresh again. Reloading the report alone is not proof of data refresh.
5. Check zero denominators stay blank and real zero counts/rates remain zero. Inspect company/logo, labels, loss signs and currency.
6. Save privately as PBIX, close, reopen the exact file and repeat the filters. Capture actual in-app evidence in the native acceptance checklist.

Only publish after the exact workspace and audience are approved. Publish to web is public exposure, not ordinary internal sharing. Licensing, workspace access, credentials and scheduled refresh need verification in the actual account; this package does not configure them.

References: [Microsoft report themes](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes), [Power BI report creation](https://learn.microsoft.com/en-us/power-bi/fundamentals/service-get-started). Provider references were checked 17 December 2026; installed interfaces can differ.
