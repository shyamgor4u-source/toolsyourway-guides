# Native acceptance still to be completed

Status: PARTIAL. The [Power BI Teal HR report](../../native-acceptance/evidence/powerbi-hr-teal-2026-12-18/TEST-REPORT.md) has observed filter and save/reopen checks. The checklist below retains the broader import, refresh, theme and platform requirements. Do not mark a box from an authoring-engine render or source-code review.

Record tester, date, app/version, source file hash, account/workspace where relevant, expected and observed values, actual output link/path and screenshots.

## Excel, both themes
- [ ] Open without repair prompts.
- [ ] All department totals match 126 / 118 / 6 / 4 and compliance 94.4%.
- [ ] HR filter returns headcount 25, active 24, leave 1 and undefined training.
- [ ] E9 Leave -> Active changes all-department Active to 119; restore to 118.
- [ ] Missing required compliance value blocks affected employee results.
- [ ] Duplicate snapshot ID is flagged and prevents a plausible headcount.
- [ ] Exact missing snapshot produces unavailable metrics, not stale data.
- [ ] Charts update with a filter and input change, and do not show missing Friday as zero attendance.
- [ ] Insert an approved logo, save, reopen and inspect it.
- [ ] Inspect print preview, chart colours, dates and freeze panes.

## Power BI
- [ ] Import the DepartmentSummary Excel table once; check field types.
- [ ] Create all supplied measures without syntax errors.
- [ ] Import each theme and build/save the native visuals.
- [ ] All-department and HR-filter values match the platform guide.
- [ ] Refresh changed source values, verify 117 all-department Active, restore 118.
- [ ] Reopen the exact saved report and verify filters, empty rates and branding.
- [ ] Record report identity, source freshness and actual sharing state.

## Looker Studio
- [ ] Connect the named workbook and DepartmentSummary worksheet in the intended account.
- [ ] Set field types and create all aggregate ratio fields without errors.
- [ ] Build/save the report and verify every visual uses the same source.
- [ ] All-department and HR-filter values match the platform guide.
- [ ] Replace/reconnect changed source, verify 117 Active, restore and verify 118.
- [ ] Reopen the saved report; confirm control scope, null rates, branding and sharing.
- [ ] Capture actual report link and in-app evidence.

## Assistant buyer experience
- [ ] Run the instruction file in Claude, ChatGPT and Gemini separately.
- [ ] It asks only unresolved setup questions, offers company name/logo and waits at approval checkpoints.
- [ ] It identifies available tools, does not claim unsupported account access, and explains missing data.
- [ ] It produces/helps use a real workbook or native report, rather than describing an image as a dashboard.
