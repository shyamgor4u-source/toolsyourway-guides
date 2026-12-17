# Rebuild from a different Excel layout

For a developer or an assistant with local file execution. Buyers using the finished workbook do not need these developer tools.

## Review and normalize

Python with openpyxl reads typed `.xlsx` inputs. The reader does not execute formulas/macros/links. It supports the three documented role schemas and explicit aliases, headers in the first 25 rows, reordered columns, title rows and extra Notes. It does not guess ambiguous dates, numeric locales, business definitions or stage mappings. One visible source table must match; multiple matches need a source-selection decision. Hidden sheets are inventoried but not used.

From the package directory:

```text
python scripts/data_pipeline.py inspect "your-file.xlsx" --role marketing
```

Review the exact worksheet/header row, mapping, missing/ambiguous fields, data issues, grain, currency and scope. Then approve only that concrete mapping:

```text
python scripts/data_pipeline.py normalize "your-file.xlsx" --role marketing --currency USD --company "Your company" --approve-mapping --out "private-output/marketing.json"
```

The approval flag records the caller's decision; it does not ask an AI for permission. Do not use it until the mapping and definitions have actually been reviewed. Formula-containing sources need an approved values-only export or verified native recalculation. Missing/duplicate fields, mixed currencies, unsupported stages and capacity excess stop the pipeline.

## Build the actual Excel dashboard

The bundled Node builder uses the author's `@oai/artifact-tool` runtime. It is not distributed here and is not assumed available in Claude/GPT/Gemini or as a general public npm install. If your assistant has another spreadsheet authoring engine, it may implement the same approved model and verification rules. If no file-writing engine exists, use the completed template/manual route and disclose the limitation.

On a supported authoring host:

```text
node scripts/build_dashboards.mjs . custom "private-output/marketing.json" ivory "private-output/marketing-dashboard.xlsx"
```

Use `navy` for the dark version. This route derives the category list and calendar from the approved source. It checks each headline against independent Python calculations before export. It does not publish or upload data.

Apply saved-file defaults and the applicable checks before acceptance. The release's `finish_files.py` and `verify_saved.mjs` target the included test suite and the host's bundled spreadsheet checks; they are test-authoring utilities, not a blanket buyer-data certification. A buyer's own source needs its own independent expected totals, filter tests, mutation tests and native app acceptance.

## What was tested

The release includes source files with renamed sheets, aliases, reversed columns, notes above headers, ignored untrusted Notes text and changed numeric values. It also tests a 12-month finance input, 500-row/five-group marketing and sales inputs, and rejection at 501 rows. Test outputs are actual saved dashboards under `tests/outputs/`, not just mapping reports.

A separate custom rebuild uses a shuffled/renamed marketing source and a different company name. Check the current test report for exact results. No source coverage beyond these contracts, native assistant installation, or arbitrary-workbook success is claimed.
