# Business Dashboard Studio

Create finance, marketing and sales dashboards with clear metrics and a company-branded ivory or navy design.

**Version 0.1.0 candidate. Six actual Excel dashboards, fictional test data, guides and local calculation evidence. Native Excel acceptance and saved Power BI/Looker Studio reports remain pending. Not sale-ready.**

## Open a completed dashboard

| Role | Ivory | Navy | Plain-language guide |
|---|---|---|---|
| Finance | [Workbook](outputs/release-010/finance-ivory.xlsx) | [Workbook](outputs/release-010/finance-navy.xlsx) | [Revenue, expense, profit and budget](guides/FINANCE.md) |
| Marketing | [Workbook](outputs/release-010/marketing-ivory.xlsx) | [Workbook](outputs/release-010/marketing-navy.xlsx) | [Spend, CTR, CPC, CPL and ROAS](guides/MARKETING.md) |
| Sales | [Workbook](outputs/release-010/sales-ivory.xlsx) | [Workbook](outputs/release-010/sales-navy.xlsx) | [Pipeline, won value and win rate](guides/SALES.md) |

[Download the complete product ZIP](../packages/ToolsYourWay-Business-Dashboard-Studio-0.1.0-candidate.zip). On GitHub, choose Download raw for a ZIP/XLSX file, then extract it locally.

- [First-time walkthrough and assistant setup](guides/START-HERE.md).
- [Refresh the workbook](guides/REFRESH.md), or [rebuild from a different Excel layout](guides/REBUILD.md).
- [Portable AI instructions](skill/tyw-business-dashboard-studio/SKILL.md).
- [Power BI setup](guides/POWER-BI.md) and [Looker Studio setup](guides/LOOKER-STUDIO.md).
- [Test report](tests/TEST%20REPORT.md) and [remaining native acceptance](tests/NATIVE%20ACCEPTANCE%20CHECKLIST.md).

Company name and currency label are editable; the instructions always offer an optional approved logo. No macros or account logins are needed to use the completed Excel files. Developer rebuild helpers need the stated runtime; they are not a consumer prerequisite or an automatic connector.

The source-normalization tests use renamed sheets, aliases, reversed columns, title rows, Notes and changed numeric values. Actual alternative dashboard outputs, including 12-month and 500-row/five-category cases, are in `tests/outputs/`. This tests the source-to-saved-dashboard path, not just header recognition. See the report for final counts and observed results.

Only fictional data is included. Permission to upload this product to GitHub does not authorize uploading a buyer's real workbook. The BI import files and measure/field recipes are handoffs: no saved native report, one-click Looker template or live CRM/ads/finance connection is claimed.
