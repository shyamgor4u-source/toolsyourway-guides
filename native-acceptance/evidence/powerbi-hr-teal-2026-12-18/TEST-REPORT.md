# Power BI HR · Teal People Workspace

Observed 18 December 2026 in Power BI Service, ToolsYourWay business account, My workspace. The report uses fictional data. No public sharing was enabled.

## Identity and design

- [Saved report](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/443e8aac-dbdc-4729-975d-c270c21caf6f/357b6a1275612ac4a530?experience=power-bi) · report ID `443e8aac-dbdc-4729-975d-c270c21caf6f`
- Semantic model `0816bccf-f1f8-4d3d-a6fb-6cce358605c6`
- Selected reference C, Teal People Workspace. [Concept image](CONCEPT-TEAL-PEOPLE-WORKSPACE.png) is a design reference. [Native saved view](powerbi-hr-teal-final.jpg) shows the actual implementation.
- Visual review confirmed the forest-teal hero, mint panels, compact header, department chart, five-row detail and attendance summary. Native visuals use rectangular geometry and omit the concept's decorative icons. The date is fixed to the source snapshot. Labels were enlarged and table placement adjusted before the final save.

The user requested a different background after this version was tested. Visual revision is pending reference selection. The screenshots and numeric checks below describe the preserved 18 December version.

## Observed checks

| Check | Result | Evidence |
| --- | --- | --- |
| All departments | PASS | 126 total, 118 active, 6 on leave, 4 new, 2 onboarding, 2 contracts due, 94.44% compliance, 72.00% training, 18.00 PTO days, 95.24% attendance, 480/504 present/eligible |
| HR | PASS | 25 total, 24 active, 1 leave, 0 new, 100% compliance, training unavailable, 18 PTO days, 96% attendance |
| Department selection | PASS | All 31 nonempty combinations of the five departments, including multi-select. 372 card observations and 31 table states reconciled against the source arithmetic. |
| Clear selection | PASS | All restored to 126; five detail rows visible. |
| Chart and table selection | PASS | Chart selection filtered the cards and detail. IT table selection showed 15/14/1, 100% compliance, unavailable training and 56/60 attendance. Clicking the same row again restored All. The slicer can still show All while another visual is selected. |
| Save and reopen | PASS | Save confirmation observed. Reloaded the saved report and verified baseline, HR and reset. |
| External source refresh | NOT VERIFIED | Five source rows were entered manually. The editor refresh command was invoked, but no linked workbook change/restore was tested. |
| Date filter | FIXED SNAPSHOT | Only 17 December 2026 is in the model. No date selector is exposed. |

## Evidence and limits

- [HR filtered view](powerbi-hr-teal-final-hr.jpg) and [multi-select view](powerbi-hr-teal-multiselect.jpg) are native screenshots.
- [Observed cards and table states](powerbi-hr-teal-observations.json) preserves the original captures and transient retry notes. [Final follow-up](powerbi-hr-teal-final-checks.json) records checks after layout changes.
- [Source arithmetic oracle](hr-c-filter-oracle.json) contains expected values, including a no-match case that the native selector does not expose. [Independent reconciliation](hr-c-native-evidence-review.json) checks the preserved observation file and source hash. It does not repeat the UI interactions.
- The source is `hr-dashboard-studio/sample/bi/department_summary.csv`. Training is unavailable when the selected departments have no assignments. No live HR connection or automatic refresh was established.
- This scoped Power BI result does not establish Looker Studio C completion, native assistant compatibility, or sale readiness. Those checks remain open.
