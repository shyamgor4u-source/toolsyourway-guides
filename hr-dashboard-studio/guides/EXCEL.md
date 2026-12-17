# Excel guide

## Open and check the sample

1. Open either completed workbook from `outputs/hr-release-010/`. Keep a separate copy before changing inputs.
2. On Dashboard, edit C5 for company name. J5 is the reporting date. P5 is the department dropdown.
3. The starting date is 17 December 2026. All departments gives headcount 126, active 118, leave 6, new hires 4, compliance 94.4%, training 72.0%, PTO 18.0 days and weekly attendance 95.2%.
4. Select HR. Headcount becomes 25, active becomes 24 and leave becomes 1.
5. Restore All. The navy and ivory files should show identical numbers.

![Actual ivory workbook render from the authoring engine](../outputs/hr-release-010/ivory-Dashboard.png)

![Actual navy workbook render from the authoring engine](../outputs/hr-release-010/navy-Dashboard.png)

These are renders of the delivered XLSX calculations and charts, not screenshots of a native Excel session. Native Excel open/recalculation and print acceptance remain pending. The native workbook follows the approved palette and information hierarchy; it does not reproduce the web mockup's sidebar or rounded cards exactly.

## Replace the sample safely

1. Use [DATA.md](DATA.md) to prepare the ten employee columns and four attendance columns. Dates must be real Excel dates when pasted into the workbook. CSV text dates do not become numeric dates merely because a date format is applied.
2. On Employees, clear **B8:K507** contents only. Keep the headers and column L formulas.
3. Paste your employee values into B8:K507, in the documented order. Maximum 500 rows including every snapshot date. Leave unused input rows empty.
4. On Attendance, clear **B8:E507** contents only. Keep column F formulas. Paste attendance in B8:E507, maximum 500 rows.
5. Leave every formula on Model untouched. Source input-issue columns flag missing or invalid values and duplicate keys. Resolve all 1 values before relying on the dashboard.
6. Keep your five department labels consistent. To replace the sample departments, update Model!E9:E13 and the Dashboard!P5 dropdown list to the exact approved labels. A larger department set needs a redesigned, retested model.
7. Set Dashboard!J5 to an existing snapshot date and P5 to All. Data status should read Data validated. Compare the first total against your source count.
8. Select one department and check it independently. Edit one source status in a copy and verify its KPI changes. Restore it.

An empty or invalid field is not a zero. Zero training assignments gives `n.a.` for the training rate. A missing exact snapshot gives `n.a.` rather than silently using an earlier date. Attendance is Monday through the selected date, weighted by eligible employee-days. A future weekday with no data must not be interpreted as 0% attendance.

## Add your logo

1. Ask the assistant to use your company name and optionally attach a PNG/JPG logo you are allowed to use.
2. In Excel, choose Insert > Pictures and insert that image.
3. Place it in the unused title area U2:Y5 without covering controls or data. Keep its proportions.
4. Save a separate company copy and inspect it at normal zoom and in print preview.

No logo fetching, macros, credentials or automatic upload are required. Changing the company name alone does not insert a logo.

## Refresh and troubleshoot

This workbook uses manual value replacement, not a live system connection. Clear old source values before replacing them so a shorter new file does not leave old employees behind. Do not paste into calculated columns. Do not append beyond row 507. Source rows beyond capacity are excluded until the model is expanded and retested.

If numbers do not refresh, check Excel's calculation setting and use Calculate Now. If Excel asks to repair the file, stop and retain the repair log; native compatibility has not passed merely because a preview rendered. Native charts may render differently across Excel versions. The package's calculation tests were performed in the authoring engine.
