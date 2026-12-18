# HR in Power BI · Teal People Workspace

The [saved private report](https://app.powerbi.com/groups/755a2225-2c0b-4730-9b8d-a9bb78911846/reports/443e8aac-dbdc-4729-975d-c270c21caf6f/357b6a1275612ac4a530?experience=power-bi) is in the ToolsYourWay business account's My workspace. The report uses fictional data for 17 December 2026. The selected C concept is included in the [evidence folder](../../native-acceptance/evidence/powerbi-hr-teal-2026-12-18/).

![Saved Power BI report](../../native-acceptance/evidence/powerbi-hr-teal-2026-12-18/powerbi-hr-teal-final.jpg)

The screenshot and tests document the 18 December version. The user requested a background redesign afterward. Visual revision is pending a new reference selection. The numeric results apply to the tested version.

## Use the report

1. Open the report with an account that already has access to My workspace.
2. Choose a Department from the dropdown. Ctrl-click additional choices to combine departments. Open the dropdown and use Clear selections to restore All.
3. Selecting a chart bar or table row also filters the other visuals. Click the same bar or row again to clear that selection. The Department dropdown can still say All during a chart or table selection.
4. Check the fixed snapshot date in the heading. Training completion displays a dash when no courses were assigned. The detail table shows the selected departments.

## Rebuild and maintain

The native semantic model was entered from the five rows in `sample/bi/department_summary.csv`. The model is named ToolsYourWay Demo HR Teal Model. It has no live link to the workbook. The original [Power BI guide](POWER-BI.md) explains the Excel import route for a maintainable source.

1. Import the DepartmentSummary table from `outputs/hr-release-010/BI-Import.xlsx` once, or use the five CSV rows for a manually maintained model. Set ReportingDate to Date and Department to Text. Use whole numbers for counts and Decimal for PTOBalanceDaysTotal to preserve fractional leave.
2. For native C, use SUM aggregation on the count columns and set the visual labels to Total employees, Active, On leave, New hires, Onboarding, Contracts due, Present and Eligible. Create the four measures below. Format rates as percentages with two decimal places and PTO as a decimal number. DIVIDE returns blank for a zero denominator.

   ~~~dax
   Compliance = DIVIDE(SUM(DepartmentSummary[CompliantEmployees]), SUM(DepartmentSummary[Headcount]))
   Training completion = DIVIDE(SUM(DepartmentSummary[TrainingCompleted]), SUM(DepartmentSummary[TrainingAssigned]))
   Average PTO days = DIVIDE(SUM(DepartmentSummary[PTOBalanceDaysTotal]), SUM(DepartmentSummary[Headcount]))
   Attendance = DIVIDE(SUM(DepartmentSummary[Present]), SUM(DepartmentSummary[Eligible]))
   ~~~

   The older power-bi/measures.dax contains additional reusable definitions. Native C testing covered the four ratios and the column aggregations used in its visuals.
3. Use a warm white page, forest-teal hero, mint panels and teal bars. Place the brand and date above the hero and Department dropdown. Put headcount, active, leave and new hires in the hero. Place the department chart and compliance/training cards beside it. Add PTO, contracts, onboarding, the five-row detail table and attendance with its numerator and denominator below.
4. Bind every visual to the same table. Include Department, Headcount, Active, OnLeave, Compliance, Training completion and Attendance in the detail table. Set the slicer and chart interactions to filter the other visuals.
5. Save privately, reopen, and check the All and HR values against the [observed test report](../../native-acceptance/evidence/powerbi-hr-teal-2026-12-18/TEST-REPORT.md).

## Refresh

This report uses manually entered data. An external source refresh has not been verified. For a linked workbook, replace the single snapshot in the source, refresh the model, reconcile the changed values and restore the test data before sharing. A report reload alone does not verify source refresh. Keep access restricted and use fictional data for demonstrations.
