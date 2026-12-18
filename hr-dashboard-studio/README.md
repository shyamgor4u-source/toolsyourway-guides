# HR Dashboard Studio

Turn an HR snapshot into a company-branded dashboard with numbers you can check.

**Version 0.1.0 candidate. Ivory R2-01 and navy R2-02 approved. Excel workbooks built and locally calculation-tested. A private Teal People Workspace Power BI HR report has been saved and tested with manually entered fictional data. The Power BI background revision, native Excel acceptance and Looker Studio C remain pending. Not sale-ready.**

## Start here

- [Buyer walkthrough](guides/START-HERE.md): a sample test and instructions for Claude, ChatGPT and Gemini.
- [Excel guide](guides/EXCEL.md), including actual workbook renders.
- [Power BI guide](guides/POWER-BI.md): connect the import, create measures and assemble the report.
- [Saved Power BI Teal People Workspace guide](guides/POWER-BI-TEAL-NATIVE.md) and [observed native test report](../native-acceptance/evidence/powerbi-hr-teal-2026-12-18/TEST-REPORT.md).
- [Looker Studio guide](guides/LOOKER-STUDIO.md): connect the worksheet, create fields and assemble the report.
- [Data fields and definitions](guides/DATA.md).
- [AI skill instructions](skill/tyw-hr-dashboard-studio/SKILL.md).
- [General dashboard instructions](skill/tyw-excel-dashboard-studio/SKILL.md): role-aware inspection for HR, finance, marketing and sales. See [the mapping test evidence](tests/mapping-results.json); this is not multi-role native output acceptance.
- [Test report](tests/TEST%20REPORT.md) and [remaining native acceptance checklist](tests/NATIVE%20ACCEPTANCE%20CHECKLIST.md).
- [Complete download ZIP](../packages/ToolsYourWay-HR-Dashboard-Studio-0.1.0-candidate.zip). On GitHub, choose Download raw for a ZIP/XLSX file, then extract the ZIP locally.

## Open the sample

- [Ivory Excel workbook](outputs/hr-release-010/HR-Dashboard-ivory.xlsx)
- [Navy Excel workbook](outputs/hr-release-010/HR-Dashboard-navy.xlsx)
- [Aggregated Excel source for BI imports](outputs/hr-release-010/BI-Import.xlsx)

The workbook source limit is 500 rows per input, across all snapshot dates. The approved layout supports five departments. It has no macros, account connectors or automatic HR-system refresh. Company name is editable; optional logo insertion is explained in the guide. The two themes contain the same formula model and data.

The sample has 126 fictional employees and two snapshot dates. For 17 December 2026: 118 active, 6 on leave, 2 onboarding, 4 new hires, 119 compliant, 36 of 50 courses completed, average PTO 18 days, 2 contracts due and weekly attendance 480/504 employee-days. No salary or real personal data is included.

The import/build kits remain available. A private [Power BI HR report](guides/POWER-BI-TEAL-NATIVE.md) was created with manual source entry and verified across department selections. External refresh is unverified. Looker Studio C remains unfinished. No PBIX/PBIT or one-click Looker template is included.

## Reproduce the checks

CSV validation/export and `tests/test_data.py` run with standard Python. Flat XLSX reading additionally needs openpyxl. Spreadsheet build and saved-file recalculation tests require the authoring host's `@oai/artifact-tool`; that is not a consumer dependency and is not distributed here. The completed Excel files can be used without installing Node or those developer tools.

`scripts/build_excel.mjs` builds the sample workbooks, `scripts/finish_workbooks.py` applies saved-file defaults and a restrained chart palette using the host's spreadsheet formatter, and `tests/verify_saved_excel.mjs` reimports the final files and tests changes without overwriting them. `scripts/package_release.py` verifies packaged files and records route readiness. See test report for precise coverage and limitations.
