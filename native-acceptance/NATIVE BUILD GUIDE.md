> Updated native observations are in [NATIVE OBSERVATIONS 2026-12-17.md](NATIVE%20OBSERVATIONS%202026-12-17.md). Earlier access instructions below are historical.

# Resume the six native report builds

## Restore access first

Start a new Codex chat with the valid C: checkout as its actual working folder; use RESUME PROMPT.txt. Confirm the task default directory is valid before running a fresh supported local browser/app inventory. Attaching a worktree did not change the old chat execution directory. If helper startup still fails before inventory, stop native actions and record the exact error. Do not substitute a cloud browser, extract sessions/credentials, or represent offline files as saved native reports.

## Observe the destination

When access works, read the visible account, tenant and authoring destination. Reuse the ToolsYourWay account preference where the observed account matches; do not invent a Microsoft account. Prefer a restricted/personal destination and inspect its actual access. If only a shared workspace is available, ask for the destination/audience decision before creating shared content. Use the provider's own manual sign-in flow if needed; never ask for passwords or tokens.

## Build one report per role in each platform

Use finance-BI-Import.xlsx, marketing-BI-Import.xlsx and sales-BI-Import.xlsx from inputs/. Source sheets are Facts. The Power BI table names are FactFinance, FactMarketing and FactSales. Existing role-specific measures, themes and field recipes are in the repository's business-dashboard-studio/bi folder; setup guides are under business-dashboard-studio/guides/.

Create six private native reports: Finance, Marketing and Sales in Power BI, and the same three in Looker Studio. Ivory and navy can be separate pages in each report, keeping consistent measures, dates and filter definitions. Do not create public sharing links or publish an app without the exact audience approval.

Confirm source types, grain, currency and role definitions before building. Finance Budget is allocated expense budget. Marketing Revenue is attributed revenue. Sales Date is the creation date, with one current row per deal. No targets, FX conversion, probabilities or live connections are invented.

## Test the actual saved objects

1. Compare every headline against grader/[role]-expected.json, with the full sample date range.
2. Select Operations, Email or Team A respectively, and compare all filtered metrics.
3. Select November 2026 and compare every period-filter metric.
4. In a disposable source copy, change the first revenue/spend/open-deal amount by 100. Prove actual source refresh in the report; restore and verify again. A page reload is not proof of refresh.
5. Check empty results, zero denominators, legitimate zeros, date semantics, company name/logo and clipping.
6. Save, close and reopen the exact report. Repeat representative filters and verify the saved identity.
7. Record actual app/version, account/workspace, report identity/URL, source hash, observed values and screenshots. Update the matrix only from this evidence.

A saved report without tested definitions/filters is not accepted. A theme/DAX file, import workbook, external preview or local Excel image is not a saved native report. Keep failures/partial results visible rather than replacing them with a pass.
