# Native observations · 17 December 2026

For the subsequent HR Teal Power BI build, see the [18 December observed test report](evidence/powerbi-hr-teal-2026-12-18/TEST-REPORT.md). The results below describe the earlier sessions.

## Power BI

Saved in the ToolsYourWay business account's My workspace. Each report has Ivory and Navy pages. These are native reports with table visuals and filter cards. The full approved dashboard composition and visual acceptance remain incomplete.

| Role | Saved report | Observed checks |
|---|---|---|
| Finance | [ToolsYourWay Demo Finance](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/9720dcab-cd57-4209-aeb9-fc599a945e96/81c9753a4e09034a93e4?experience=power-bi) | Revenue 261000, expense 91800, budget 127800. November 87000 / 30600 / 42600. Operations 81000 / 27600 / 39600. |
| Marketing | [ToolsYourWay Demo Marketing](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/e480d117-17c3-4ab1-af92-93ac3df20475/4d587823eaa09c53411b?experience=power-bi) | November spend 3900, revenue 15000, impressions 45000, clicks 1800, leads 90. Email 4800 / 18000 / 54000 / 2100 / 105. |
| Sales | [ToolsYourWay Demo Sales](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/77730fe6-dceb-4741-9ce1-be6ccb4b5ce5/f570ec72903d0910b93d?experience=power-bi) | November amount 66600, Open 65700, Team A all stages 54900. |

The Excel upload route reported insufficient OneDrive for Business licensing. Fictional CSV values were entered through Power Query instead. Semantic models contain DAX measures for profit and budget variance, ROAS/CTR/cost per lead, and open pipeline/won value/win rate. Their values were not independently verified in report visuals. Source refresh, a full reopen comparison, all-page filter checks, and final visual review remain open. Power BI displayed an automatically assigned trial notice. No trial was purchased or deliberately activated.

## Looker Studio

The six saved report identities and screenshots are listed in [SESSION MATRIX.json](SESSION%20MATRIX.json). Both views were created for each role. November and category checks were observed on the native reports. Changed disposable source values were observed after reconnecting the source and the baseline was restored. Scheduled or in-place refresh remains unverified. Restricted sharing was observed for the finance navy report; other reports' sharing settings were not independently confirmed. No public sharing was enabled.

## Assistant sessions

Claude and Gemini received the exact skill and fictional workbook attachments in actual sessions. Claude showed a finance workbook artifact. Independent verification of all generated files remains open. Gemini showed finance and marketing previews, with sales generation limitations. ChatGPT received the exact skill text and source cell transcriptions in one observed conversation; separate chat identities and workbook attachments were not established. The model labels are visible selectors, with underlying versions unverified. Reported calculations and tests are assistant claims unless independently checked.

Evidence is in [the native evidence folder](evidence/2026-12-17-native/). Screenshots capture the browser view and filter state. Transcript files are UI text captures with business email and local paths redacted where detected. The Claude finance XLSX was produced in a separate Claude Code execution context and is supplementary evidence only.

## Remaining acceptance

Open each report with the authorised business account, verify both views and sharing, compare every metric and category/month against the grader, test source refresh and reopen, and complete visual review. Repeat ChatGPT with actual file attachments in separate chats. Independently inspect assistant workbooks and test changed/new/empty inputs. Obtain buyer acceptance before changing release readiness. Product status remains candidate/not sale-ready.
