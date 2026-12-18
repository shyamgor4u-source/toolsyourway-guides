# Build the Looker Studio HR report

This package provides an import source and guided native build. An ivory HR draft was subsequently saved in Looker Studio with initial visuals. The Teal C design and full native acceptance remain unfinished. Earlier local checks covered the import data and aggregate calculations.

## 1. Connect one worksheet

1. Open Looker Studio in the Google account that should own this report. Confirm the account before uploading. Google's current documentation may label the product Data Studio.
2. Create > Data Source, then select Microsoft Excel.
3. Choose New and upload `outputs/hr-release-010/BI-Import.xlsx`. The sample contains only fictional department aggregates.
4. Select the **DepartmentSummary worksheet**. Enable first row as headers. If the connector asks for a range, use A1:N6 for this five-row sample. Do not leave a fixed five-row range when later expanding the source.
5. Connect. Check ReportingDate as Date, Department as Text and the other twelve columns as Number with Sum aggregation.
6. Create a report using this data source. Keep every visual on this one source so the department control filters them together.

For real data, stop before upload until the buyer has approved the named account, aggregate scope and access. The Excel connector uploads a worksheet copy; editing the original local file does not establish a live refresh connection. Each Excel source connects to one worksheet. See the [official Excel connector guide](https://docs.cloud.google.com/data-studio/connect-to-microsoft-excel).

## 2. Create the calculated fields

1. Open `looker-studio/calculated-fields.md`.
2. In the data source, Add a field for each of the four formulas and use its stated display format.
3. Headcount, Active, OnLeave, Onboarding, NewHires and ContractsDue use Sum directly. Never average department percentage fields.
4. Check the overall compliance value is 119/126 = 94.4%, not the unweighted average of department rates.

## 3. Build the approved visual style

1. Set a 1440 x 1000 custom canvas and the ivory or navy palette from the Power BI guide. Use the same Segoe UI family if available, otherwise a readable sans-serif and disclose the substitution.
2. Add the company name as editable text. Always offer an optional approved logo. Upload it through the editor's image control, maintaining its proportions.
3. Add a dropdown control using Department. Set its scope to the report/page containing these visuals.
4. Add five top-row scorecards: Sum Headcount, Sum Active, Sum OnLeave, Sum NewHires and Compliance rate.
5. Add a Department donut with Sum Headcount. Add a Department bar chart with Attendance rate, axis 0–100%.
6. Add a detail table with Department, Sum Headcount, Sum Active, Sum OnLeave and Compliance rate. Keep a single totals row if desired; totals must recompute ratios rather than average displayed rates.
7. Add scorecards for ContractsDue, Onboarding, Training completion, Average PTO days and Attendance rate. Add the exact snapshot date in a clearly labelled text or date field.
8. Use the positions in the Power BI guide as a shared layout plan. Keep consistent padding, light borders, readable legends and no decorative animated elements. The connector handoff supports weekly department comparisons, not the web concept's daily attendance series.

This source contains one snapshot only. Do not append dates and sum all snapshots. A date control can be omitted for this single-date report; label the snapshot date prominently. Replacing the source is the supported path to a different snapshot in this release.

## 4. Verify the saved report

1. All departments should show 126 headcount, 118 active, 6 leave, 4 new hires, 94.4% compliance, 72.0% training, 18.0 PTO days and 95.2% attendance.
2. Select HR: 25 headcount, 24 active, 1 leave, 100.0% compliance, null training, 18.0 PTO days and 96.0% attendance. Make sure the donut, bars, scorecards and table all respond.
3. Clear the control and check restoration. Undefined rates must display a dash/blank, not a zero.
4. In a disposable source copy, change HR Active to 23. Replace/reconnect the uploaded source through the connector's available controls, then confirm the changed value actually appears. Reopening or reloading a report is not proof of source refresh. Restore and verify 24/118 again.
5. Save, reopen the exact report and retest its control. Capture actual in-app screenshots and fill in the acceptance checklist.

## Connections and sharing

The connector's credentials setting controls data access. Owner credentials can allow report viewers to see the owner's connected data; viewer credentials require their own source access. Choose the intended setting in the actual account and review report sharing separately. Do not assume a report is private because its title says draft.

No template-copy link is included. Google's [Linking API](https://developers.google.com/data-studio/integrate/linking-api) needs a real accessible report/template and a supported connector configuration; inventing a report ID would not create this HR dashboard. A one-click buyer link remains pending a built, verified native template.

Official connector and Linking API references checked 17 December 2026. No report was published or access changed by this package.
