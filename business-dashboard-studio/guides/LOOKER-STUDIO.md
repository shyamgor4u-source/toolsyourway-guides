# Build the native Looker Studio report

This is a guided build, not a saved report or one-click template. The package contains clean Excel/CSV inputs and calculated-field recipes. No native Looker Studio connection or formula execution passed acceptance in this release; app control failed with error 267.

## Connect the sample

1. Open Looker Studio in the account that should own the report. Google's current documentation may call it Data Studio.
2. Create > Data Source > Microsoft Excel. Choose New and upload `outputs/release-010/[role]-Import.xlsx`.
3. Choose the Facts worksheet and first row as headers. Its source range is A1:F19 for finance, A1:H10 for marketing or A1:F28 for sales. If later using a larger source, update any fixed range rather than silently omitting rows.
4. Connect. Set Date to Date, Sales CloseDate to Date, categories/IDs to Text and numeric inputs to Number with Sum aggregation.
5. Create a report on that single data source. Do not blend employee/deal/campaign fact rows merely to make a filter work.

Before real data upload, confirm the named account, source scope and intended access. Uploading Excel creates a worksheet copy; it does not configure a live connection to the local workbook.

## Define the metrics

Open `bi/looker-studio/[role]-fields.md`. Create the listed fields, use distinct display names where a raw field already has the same name, and set their stated formats. Keep ratios as ratios of summed components. Do not apply Average to a rate or sum a preaggregated ratio.

Finance Budget is allocated expense budget. Marketing Revenue is attributed revenue under the agreed definition. Sales Date means creation date, with one current record per unique deal. Read the role guide before mapping any source field differently.

## Build the approved design

1. Use a 1440 x 1000 custom canvas and the ivory/navy palette in the Excel screenshots or theme JSON. Use a readable sans-serif, consistent padding and aligned cards.
2. Add company-name text. Always offer an optional approved logo through the editor's image control. No logo is fetched automatically.
3. Add a dropdown for Department, Channel or Owner. Add a date range control; set Date as the date-range dimension for **every** visual. Sales CloseDate must not become the default date dimension.
4. Follow the role/visual binding table in POWER-BI.md: five headline scorecards, a monthly line chart, a category comparison, a detail table and remaining rate/count cards.
5. Ensure all visuals use the same Facts source and control scope. Use chronological months, proper units, clear legends and zero baselines for bars. Undefined rates remain null/blank, not zero.

## Verify the saved report

1. Compare all-department/channel/owner totals against the role guide.
2. Test Operations, Email or Team A and compare `sample/[role].json` → filterExpectations.group. Every visual must respond.
3. Filter November 2026 and compare filterExpectations.period. Clear filters and verify restoration.
4. Replace/reconnect a disposable changed import through the connector's actual controls, then prove that the +100 source change appears in the relevant metric. Restore and verify again. A browser reload is not source-refresh evidence.
5. Save and reopen the exact report. Check null rates, real zero results, labels, company/logo and sharing state. Capture actual in-app screenshots and fill in the native acceptance checklist.

Owner credentials and viewer credentials have different access effects. Choose the intended credential mode in the actual account and review report sharing separately. A title containing “draft” does not make a report private.

No template-copy URL is invented. A reliable buyer copy-link needs a real accessible native report/template and supported connector configuration, built and tested first.

References: [Excel connector](https://docs.cloud.google.com/data-studio/connect-to-microsoft-excel), [Linking API](https://developers.google.com/data-studio/integrate/linking-api). These references were checked 17 December 2026; native acceptance is still pending.
