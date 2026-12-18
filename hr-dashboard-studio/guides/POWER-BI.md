# Build the Power BI HR report

This is a guided native report build, not a preinstalled PBIX/PBIT. A private [Teal People Workspace report](POWER-BI-TEAL-NATIVE.md) was created and tested in Power BI Service using manual source entry. External refresh remains unverified. The common sample data, Excel import and arithmetic are tested locally. Use a copy/private destination and do not publish until the report has passed the acceptance steps.

## 1. Connect the sample Excel source

1. Open Power BI Desktop and create a blank report.
2. Choose Get data > Excel workbook and select `outputs/hr-release-010/BI-Import.xlsx`.
3. In Navigator, choose the **DepartmentSummary table**. Do not select both the table and sheet. Load it.
4. Confirm the model table is named DepartmentSummary. ReportingDate must be Date, Department Text, and the other fields numeric. Do not turn IDs or dates into measures.
5. In Data view, confirm five rows and headcounts 23, 25, 15, 10 and 53 for Finance, HR, IT, Other and Operations.
6. This is one exact snapshot dated 17 December 2026. Do not append snapshots to this table: a multi-date sum would double-count people. For another date, regenerate and replace the export before Refresh.

An optional Power Query example is supplied as `power-bi/DepartmentSummary.pq`. Its file path must be changed to your approved local file. The ordinary Get data workflow above does not require editing that code.

## 2. Create the measures

1. Open `power-bi/measures.dax`.
2. Select the DepartmentSummary table and choose New measure.
3. Paste one measure definition at a time, excluding comments and the next definition. Repeat for all eleven measures.
4. Format Compliance rate, Training completion and Attendance rate as percentages with one decimal. Average PTO days uses one decimal. Counts use whole numbers. Reporting date uses a short date.
5. Use these explicit measures rather than an average of row percentages. There are no joins or relationships needed: every report visual uses the same aggregated table.

## 3. Apply the approved look

1. Import `power-bi/ivory-theme.json` or `navy-theme.json`. Current Microsoft guidance places Import theme on the Design ribbon in Desktop; some builds expose it in the View/Themes menu. Use the command visible in your installed build.
2. Set a custom canvas to 1440 x 1000 and a 24px outer margin. Use Segoe UI. Keep titles around 14–16px, KPI values 28–32px and detail text at least 11–12px.
3. Apply the palette below to the page and each visual background. A theme provides defaults; individually formatted visuals may require a reset or explicit formatting. Inspect contrast after import.
4. Add a company-name text box at the top. Offer an optional approved company logo through Insert > Image. Keep it away from filters.
5. Create this layout, using native visuals and the fields listed. Coordinates are a starting guide rather than a pixel-for-pixel guarantee across Power BI builds.

| Area | x, y, width, height | Visual and binding |
|---|---|---|
| Heading | 24, 20, 850, 65 | Company name and People operations text |
| Department control | 1080, 20, 330, 65 | Dropdown slicer: Department |
| KPI row | x = 24, 306, 588, 870, 1152; y = 110; 260 x 125 | Five cards: Headcount, Active employees, On leave, New hires this month, Compliance rate |
| Team mix | 24, 260, 440, 290 | Donut: Department, Headcount |
| Department attendance | 488, 260, 600, 290 | Column chart: Department, Attendance rate; y-axis 0–100% |
| Actions | 1112, 260, 300, 290 | Two cards: Contracts due in 30 days, Onboarding employees |
| Detail | 24, 575, 1064, 260 | Table: Department, Headcount, Active employees, On leave, Compliance rate |
| Summary | 1112, 575, 300, 260 | Cards: Training completion, Average PTO days |
| Reporting date | 24, 860, 450, 50 | Reporting date card, labelled Snapshot date |
| Attendance summary | 488, 860, 600, 90 | Attendance rate card, labelled Monday through reporting date |

The BI handoff contains department-level weekly attendance totals, so the attendance chart compares departments. The original web concept's daily chart needs the separate daily attendance source and additional modelling; it is not included in this single-source native setup. Use clear department labels rather than presenting a weekly value as a daily series.

| Theme | Page | Cards | Text | Accent | Secondary |
|---|---|---|---|---|---|
| Ivory | #F4F1EB | #FFFDF9 | #193648 | #2F7187 | #D9B786 |
| Navy | #0C202C | #132D3B | #EEF3F1 | #74BDCA | #E3BA80 |

## 4. Check the actual report

1. All departments: expect 126 headcount, 118 active, 6 on leave, 4 new hires, 94.4% compliance, 72.0% training, 18.0 PTO days, 2 contracts due, 2 onboarding and 95.2% attendance.
2. Select HR: expect 25 headcount, 24 active, 1 on leave, 100.0% compliance, unavailable training (no assignments), 18.0 PTO days and 96.0% attendance. All visuals must respond to the slicer.
3. Clear the slicer and verify restoration. Blank rate cards must remain blank or display a dash, not 0%.
4. In a separate source copy, change HR Active from 24 to 23, preserving a documented test note. Refresh the report. The all-department Active card must become 117 and HR Active 23. Restore the source and refresh again.
5. Save a private `.pbix`, close it, reopen it and retest the slicer and measures. Inspect labels, colours, logo and empty states.
6. Capture real in-app screenshots and record expected/observed values in the acceptance checklist. A locally generated theme or Excel image is not evidence that these native steps passed.

## Refresh and share

For new real data, use the validation/export helper and load its department_summary.csv (or a rebuilt typed Excel import). Replace the prior snapshot, preserve field names, Refresh, verify ReportingDate and reconcile totals. CSV imported through Text/CSV must have the same model table name for the supplied measures. The source is not an automatic HR-system connection.

Only publish to an explicitly chosen workspace and audience after review. Publish to web is public exposure and is not ordinary internal sharing. Tenant access and licences must be checked in the actual account; the package does not configure them.

Official references, checked 17 December 2026: [Power BI themes](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes), [Create reports in the service](https://learn.microsoft.com/en-us/power-bi/fundamentals/service-get-started).
