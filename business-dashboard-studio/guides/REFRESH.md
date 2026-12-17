# Refresh the completed Excel workbooks

## Keep the existing structure

The six sample dashboards are ready to open with fictional data. Manual replacement supports the same categories, definitions and chart span. For changed category names/counts, a longer calendar or reordered/renamed input columns, use the approved mapping/rebuild route instead of pasting into the wrong columns.

1. Save a separate copy. Keep the original source file unchanged.
2. Confirm one currency and the role's row grain. Compare field meanings with the role guide.
3. On Source, clear contents only in the range below. Do not clear the formula column, headers or whole worksheet.
4. Paste typed values in the fixed header order. Do not paste CSV text dates as though formatting alone converts them to real dates.
5. Set Dashboard!C6/I6 to the inclusive reporting dates and P5 to All. Check Data validated, compare totals and test one category.
6. In a disposable copy, edit one source value and confirm its downstream metrics/charts change. Restore it. Save/reopen and check again in your own Excel version.

| Role | Editable source range | Keep this formula column | Category |
|---|---|---|---|
| Finance | B8:G507 | H8:H507 | Department |
| Marketing | B8:I507 | J8:J507 | Channel |
| Sales | B8:G507 | H8:H507 | Owner |

Clear old input values before replacing them: shorter new data must not leave stale rows behind. At most 500 records are read. Source rows beyond row 507 are not included. Each source issue column flags invalid typed inputs, duplicate keys and unrecognised categories. Invalid source rows block affected reporting instead of being silently removed.

## Date and category limits

The sample views have three categories and a three-month chart window. Dates are inclusive. The monthly chart starts from the From date's month. A wider range is blocked so the headline cannot silently include months absent from the chart. Narrower ranges may leave blank chart slots. Native chart appearance still needs app acceptance.

The builder can create up to five categories and 12 months from a newly validated source. A 12-month finance file and 500-row/five-category marketing and sales files are included in the end-to-end tests. Rebuild to change the category set or calendar span; simply changing the dropdown does not expand a model.

Do not change currency by relabelling it. No currency conversion occurs. Known mixed/missing/conflicting Currency columns are rejected by the normalizer. Currency without an explicit source column still needs buyer confirmation.

## Troubleshoot

- `Fix source inputs`: look for 1 in the issue column and correct the source under the agreed definitions.
- `Check dates / chart window`: enter real dates in order, within the view's month span, or rebuild a wider view.
- `No matching records`: confirm dates/category; an empty result is not an invented zero.
- `n.a.` on one rate: its denominator may be zero. The corresponding amount/count can still be valid.
- New category: rebuild from approved data; the current template blocks unrecognised groups.
- A formula error or Excel repair prompt: stop and record it. Do not overwrite the source or call the file accepted.

These workbooks have no macros, CRM/HR/ads connectors or scheduled refresh. Native Power BI and Looker sources need their own verified refresh process after import.
