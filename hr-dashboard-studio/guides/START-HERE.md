# Start with a fictional HR team

This package helps you turn employee data into a readable HR dashboard. Ivory R2-01 and navy R2-02 are the approved design directions. The Excel workbooks calculate and filter; the Power BI and Looker Studio routes require the guided in-app setup described below.

## The easiest first test

1. Download the product ZIP linked in the package README. Extract it.
2. Open `outputs/hr-release-010/HR-Dashboard-ivory.xlsx` in Excel. The navy file contains the same sample and calculations with a dark worksheet theme.
3. Keep the date at 17 December 2026 and Department at All. Check 126 headcount, 118 active, 6 on leave and 4 new hires.
4. Choose HR in the department control. Headcount should become 25. Choose All to restore 126.
5. To test a source change, use a copy: on Employees, change cell E9 from Leave to Active. The Active card should become 119. Restore Leave and it should return to 118.
6. Read [the Excel guide](EXCEL.md) before replacing the sample with your own data.

The two themes are separate files. There is no theme toggle or HR-system login in the workbook. Company name is an editable cell. You may insert your own approved logo using Excel's Insert Pictures command.

## Use the AI instructions in Claude, ChatGPT or Gemini

1. Open a new conversation in your chosen assistant.
2. Attach `skill/tyw-hr-dashboard-studio/SKILL.md`, this guide and the relevant workbook. If the interface does not accept a Markdown file, paste its text into the chat.
3. Paste: “Use HR Dashboard Studio. Start with the fictional sample. Ask me the unresolved setup questions one at a time. Offer company name and an optional logo. Explain which steps you can perform here before creating or uploading anything.”
4. Answer its questions. Confirm the named workbook and the intended platform. Begin with the sample rather than confidential employee data.
5. Review the proposed mapping, metric definitions, date, theme and output. Approve the concrete plan before it builds a preview.
6. Check the preview and expected totals. Ask for changes or accept the result. Uploading or publishing is a separate choice with a named destination and audience.

This is a portable instruction file, not a one-click connector or a permanently installed custom assistant. File analysis and execution depend on your assistant's available tools and account. This release has not been run in native Claude, ChatGPT or Gemini sessions. If the assistant cannot edit files, it can walk you through the supplied Excel workbook or platform guide. Do not let it claim a screenshot is a connected dashboard.

For finance, marketing or sales, use the general `skill/tyw-excel-dashboard-studio/SKILL.md` and its role-adaptation reference instead of the HR-only entrypoint. Its inspector has passed 63 workbook-variation cases covering four documented schema families. That validates source mapping only: finished finance, marketing and sales native reports are not included in this HR candidate. File names, sheet names and header positions may vary; ambiguous business meanings still need your answers.

## Choose your destination

| Destination | Included now | Still requires |
|---|---|---|
| Excel | Two formula-driven workbooks, charts, controls and fictional data | Native Excel open/recalculation acceptance |
| Power BI | Aggregated Excel import, measures, two themes, layout and test checklist | Build/save the actual report in Power BI and run native tests |
| Looker Studio | Aggregated Excel/CSV source, calculated fields, layout and test checklist | Connect the source, build/save the report and run native tests |

## What the sample contains

126 fictional employees across five departments. Two snapshots: 11 and 17 December 2026. Attendance covers 7–11 and 14–17 December. An employee can appear on both snapshot dates without being duplicated within a snapshot. All names, emails, salaries, health records and demographic fields are omitted.

The sample has no termination history. Turnover and attrition are intentionally absent. New hires counts current snapshot employees hired during that calendar month. Compliance uses the supplied binary flag; this is not a legal compliance assessment.
