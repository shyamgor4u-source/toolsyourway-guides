# HR Dashboard Studio test report

17 December 2026. Version 0.1.0 candidate. R2-01 ivory and R2-02 navy approved by Shyam. Only fictional sample data was used. No real employee data was uploaded, and no BI report was published.

## Observed results

| Layer | Result | Evidence |
|---|---|---|
| Typed HR source validation and aggregation | 19 Python tests passed | `test_data.py`, `data-results.json` |
| Workbook title/header/column variations | 63 actual XLSX fixtures passed: 52 valid mapping proposals and 11 cases requiring questions | `fixtures/`, `mapping-results.json`, per-file inspection JSON |
| Excel workbook creation and live calculations | 32 checks passed across ivory/navy | `excel-calculation-results.json` |
| Final saved XLSX import, edits and recalculation | 20 checks passed across ivory/navy | `saved-excel-results.json` |
| Saved formulas and worksheet XML ordering | Passed for both themes | `ivory-check_formulas.py.txt`, `navy-check_formulas.py.txt`, matching order reports |
| Workbook/theme/ZIP structure | Recorded by packaging checks | `package-results.json`, `FILE MANIFEST.json` |
| Native Excel open/recalculation/printing | BLOCKED, not run | See runtime failures below |
| Native Power BI import/DAX/report creation | NOT RUN | Build/import kit only |
| Native Looker Studio import/fields/report creation | NOT RUN | Build/import kit only |
| Native Claude, ChatGPT and Gemini skill conversations | NOT RUN | Portable instructions, not installation/behaviour evidence |

## Source and expected values

Employees: 252 rows, two snapshots, 126 employees per exact snapshot. Attendance: 45 department-day rows. As of 17 December 2026, All departments:

| Measure | Expected and observed locally |
|---|---|
| Headcount | 126 |
| Active / Leave / Onboarding | 118 / 6 / 2 |
| New hires | 4 |
| Compliance | 119/126 = 94.4444% |
| Training completion | 36/50 = 72% |
| Average PTO | 2268/126 = 18 days |
| Contracts due in inclusive next 30 days | 2 |
| Week-to-date attendance | 480/504 = 95.2381%, four reported days |

Independent Python calculations were compared with Excel formulas, not merely with prefilled dashboard text. The BI department-summary export reconciles the same additive components. DAX/M and Looker formulas have not been executed in their native engines.

## Changes actually exercised

Department All -> HR changes headcount to 25 and active to 24. A selected-snapshot employee status Leave -> Active changes Active to 119, then restores 118. A missing exact snapshot is unavailable. A duplicate key blocks employee results. A missing required compliance value blocks the affected totals. Zero assigned training yields an unavailable training rate. A new unique employee row is included at 127 headcount. Baseline values are restored in the delivered files.

Source tests additionally reject invalid attendance, duplicate attendance keys, future hires, numeric NaN and formula-style identifiers. The validator also enforces whole, nonnegative count inputs. Department-scoped exports exclude other departments. Contract boundary tests include day +30. Overall compliance is verified as a ratio of sums rather than an average of department rates.

## Workbook variation coverage

Four documented schemas: HR, finance, marketing and sales. Three base positive cases each plus ten seeded column/header permutations per role. Changes include unrelated or misleading filenames/sheet names, headers below title rows, upper-case/space variations, explicit aliases, reordered columns and extra untrusted Notes text. Negative cases include missing fields in each role, duplicate headers, ambiguous day/month text, numeric text, formula inputs, two valid sources, duplicate deal IDs and an unknown Value field.

The inspector proposes mappings only. It never approves a build. Business meanings, grain, currency, attribution, budget repetition and stage definitions remain buyer questions. These tests are neither model fine-tuning nor native assistant behavioural tests. Finance/marketing/sales dashboards and their metric engines have not passed acceptance.

## Visual and file review

Actual workbook renders are in `outputs/hr-release-010/`, including HR-filter views. Reviewed titles, visible metrics, dates, source headers, tables and chart labels in both themes. Replaced date serial labels with weekday labels, improved navy input contrast and BI header contrast, applied the approved restrained chart palette, and fixed the attendance axis to 0–100%. No HTML file is presented as an XLSX.

The generic saved-style checker does not fully pass: it flags the reference-inspired 22/18pt KPI values, the 22pt detail-row spacing and an unmeasured Segoe UI gutter conversion against its ordinary 10pt/14pt defaults. These have not been hidden as a style pass. Typography family, title rules and print-layout settings are checked separately; native gutter measurement/print review remains pending. Larger dashboard KPIs deliberately follow the approved visual direction.

Final XLSX files retain real charts, formula references, calculation settings and source controls. Renders are from the authoring engine and do not prove Excel-version compatibility. The BI import has a genuine DepartmentSummary table with five typed aggregate rows. The importer workbook is a source file, not a report.

## Runtime limitations and reproducibility

`cua.getState()` and the separate `@oai/sky` initialization both failed with `failed to start helper: The directory name is invalid. (os error 267)`. Document-session discovery returned no connected Excel sessions. At that time these helpers could not open native sessions. Subsequent browser access enabled a saved Power BI HR Teal report and an unfinished Looker Studio ivory draft. Native Excel acceptance has not been retested.

The bundled saved-workbook formatter initially failed because Windows Python lacks POSIX `os.fchmod`. The reproducible wrapper omits only that unsupported mode-copy call in its child process; it does not edit the installed tool or change system security settings. Generated files retain inherited workspace permissions. Native row/column and print checks remain listed separately.

The bundled skill frontmatter validator could not run because its PyYAML dependency is missing. A narrower local preflight checked required frontmatter fields, names and the referenced role-adaptation file. This does not establish native assistant behaviour or substitute for the unavailable full validator.

Run the remaining [native acceptance checklist](NATIVE%20ACCEPTANCE%20CHECKLIST.md) before calling this accepted or sale-ready. No claims of perfect layouts, universal source handling, one-click BI installation or all-platform testing are supported by this report.
