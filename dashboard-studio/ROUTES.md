# Four output routes

This release prepares the brief and design selection. No native Excel dashboard, PBIX, Looker Studio report or PowerPoint file has been generated or validated by this design pack.

| Destination | Required implementation after approval |
|---|---|
| Excel | Read the authorised workbook; preserve source and business definitions; create actual formula/chart-driven XLSX; test recalculation, filters, empty data and saved layout. |
| Power BI | Approved data import, semantic model/measures, report visuals, theme and interactions in a supported native runtime/account. A theme JSON or data specification is only a handoff. |
| Looker Studio | Approved Excel connector/upload or another supported data source, worksheet/metric mapping, controls, refresh and report/audience checks. A mockup is only a design reference. |
| PowerPoint | Actual editable PPTX generated through supported presentation tools; traceable values and charts; disclosed snapshots or live links; export/render checks. |

PowerPoint follows the approved design system; the current request asked for ten concepts for each of the other three platforms.

React/web UI and motion can help previews and galleries. Native Excel/Power BI/Looker rendering must use each platform's actual capabilities. We do not promise web components or animation inside native spreadsheet charts.

Official implementation references checked 17 December 2026:
- [Power BI: Excel data](https://learn.microsoft.com/en-us/power-bi/connect-data/service-excel-workbook-files)
- [Power BI: report themes](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-report-themes)
- [Google: Microsoft Excel connector](https://docs.cloud.google.com/data-studio/connect-to-microsoft-excel)

Check the selected account's current capabilities, permissions and costs before building or uploading data. Publishing and wider sharing require the intended audience and explicit authorization.
