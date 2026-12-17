# Business Dashboard Studio test report

Date: 17 December 2026. Version: 0.1.0 candidate. Roles: finance, marketing, sales. Designs: ivory and navy, following the approved R2 visual directions. All sources are fictional; no real buyer data was uploaded.

## Results and evidence

| Layer | Observed result | Evidence |
|---|---|---|
| Typed source normalization/domain validation | 43 Excel fixtures: 22 accepted, 21 correctly rejected. 55 source/arithmetic checks passed | `data-results.json`, `fixtures/`, `normalized/` |
| Primary Excel creation and live edits | Six primary workbooks built. 136 sample-build checks passed | `excel-samples-results.json` |
| Alternative source-to-dashboard builds | 22 accepted files produced actual XLSX dashboards | `excel-variants-results.json` plus `excel-variant-finance-single-currency.xlsx-results.json`, `outputs/` |
| Custom entrypoint/branding | Shuffled marketing source rebuilt as a navy workbook for Example Commerce (fictional) | `custom-payload.json`, `excel-custom-results.json`, `outputs/marketing-custom.xlsx` |
| Final saved-file import and recalculation | **29 dashboard files, 545 checks passed** | `saved-recalculation-results.json` |
| Independent typed saved-value reading | **29 files, 271 checks passed** | `export-values-results.json` |
| Saved formula rules, worksheet order and structure | 32 XLSX files, 90 checks passed, including three BI import workbooks | `file-checks.json` |
| BI input/ZIP integrity and contract | Checked during packaging | `package-checks.json`, `FILE MANIFEST.json` |
| Native Excel/Power BI/Looker Studio acceptance | **Not run; local app access blocked** | Runtime limitation below; remaining checklist |
| Native Claude/GPT/Gemini installation/conversations | **Not run** | Portable instruction file only |

Checks are scoped and sometimes overlap; do not add them together as a count of independent workflows. Passing these samples is not universal arbitrary-workbook acceptance or a sale-ready decision.

## Expected sample controls

| Role | Independent Python values, matched by Excel |
|---|---|
| Finance | Revenue 261,000; expenses 91,800; profit 169,200; expense budget 127,800; favourable budget variance 36,000; margin 169,200/261,000 |
| Marketing | Spend 11,700; impressions 135,000; clicks 5,400; leads 270; attributed revenue 45,000; CTR 5,400/135,000; CPC 11,700/5,400; CPL 11,700/270; ROAS 45,000/11,700 |
| Sales | Open pipeline 65,700; won value 66,600; open/won/lost counts 9 each; closed count 18; closed-deal win rate 9/18; average won deal 66,600/9 |

Finance sources are monthly actual-style totals with one allocated expense budget per Month + Account + Department. Marketing is campaign-day/channel grain under the supplied attribution definition. Sales is one current row per unique deal with a creation-date cohort. No accounting cash flow, causal attribution, recognised sales revenue or deal forecast is inferred.

## Excel files and variations actually exercised

Every role has six basic positive sources: canonical headers, renamed sheet, explicit aliases under title rows, reversed columns under a different header row, extra untrusted Notes, and changed numeric values. Finance additionally tests a 12-month source and a single-currency column. Marketing and sales each test 500 rows and five categories. Each accepted file was normalized, calculated independently, built into a real dashboard, saved, reimported and compared again. This is more than source-header recognition.

The 21 rejected files cover duplicate business keys, missing numeric values, ambiguous dates, negative inputs outside the current sign contract, formula-containing sources and mixed currencies in each role; plus 501-row inputs in marketing/sales and an unmapped sales stage. No invalid record was silently deduplicated or converted. Formula sources require an approved values export or native recalculation. Mixed currency is not solved by relabelling the report.

The 500-row/five-category cases are saved as actual test outputs. The 12-month finance case verifies the monthly chart sum across all 12 months. The custom command uses a shuffled marketing worksheet/header row and retains the new company name and currency through export/import.

## Saved-workbook behaviour

Across all six primary files, tests change the category and date filters and compare **every** headline against independent source expectations. They change one source amount by 100, add a new valid row, introduce an unknown category, try invalid dates and restore the baseline. Initial build tests also introduce duplicate/missing values and empty periods.

Finance tests a zero revenue denominator, zero expense budget and a loss case with the correct negative profit sign. Marketing tests zero impressions, clicks, leads and spend in the affected rates. Sales tests no closed deals, a real 0% win rate with lost deals but no wins, and an unavailable average won value when no wins exist. A rate with no denominator is `n.a.`, not 0%. A real zero remains zero.

Headline links remain live and all charts remain range-backed native Excel charts. Reimported model ranges are scanned for formula errors. Monthly chart inputs reconcile to the matching headline amount. Final files are not overwritten by temporary test mutations; tests restore in-memory values and only re-render views.

## Visual review and known style deviations

Actual saved-workbook renders are beside the six primary files. Reviewed the ivory/navy dashboards, model tables, source inputs and walkthrough tabs. Corrected narrow detail headers by merging their reserved presentation spans, and improved navy finance-link contrast. Charts have consistent series colours/legends, clear monetary context and no vertical gridlines. The native worksheet adapts the approved visual system; it is not a pixel-identical copy of a web mockup or a React dashboard.

The generic saved-style checker still reports reference-driven large KPI type/row spacing and an unmeasured Segoe UI gutter conversion relative to its ordinary 10pt/14pt defaults. Raw style-check JSON is retained for all six files; these deviations are not relabelled as a full style pass. Native print, installed-font appearance, logo insertion and pixel-level app review remain pending.

## Reader mismatch investigated

On reimport, the authoring engine's getter exposed some numeric monthly SUMIFS results as Date objects because they depend on date formulas. The initial reconciliation therefore failed. Independent openpyxl reading confirmed the saved F/G monthly cells are numeric with numeric number formats and correct cached values. The verifier converts Date getters back to Excel serial numbers **only in the declared numeric monthly chart range**. Renders show monetary values correctly. The independent 271 saved-value checks provide a separate type/value control. This is an authoring-reader limitation, not a native Excel pass.

## Native and assistant limitations

`cua.getState()` failed again with `failed to start helper: The directory name is invalid. (os error 267)`. No native Excel session was used and no Power BI/Looker Studio report was created or saved. DAX, Power Query/provider credentials and Looker field recipes have not been executed in those providers. The three BI imports are data files, not finished reports.

The portable instruction file asks five to seven unresolved setup questions, offers company name/logo, confirms definitions and requires preview/final acceptance. No native Claude, GPT or Gemini behavioural trial was run. A narrower local preflight checks name/frontmatter/reference presence; the bundled full validator's PyYAML dependency remains unavailable.

The Windows saved-workbook formatter needs the same child-process POSIX-fchmod compatibility shim as the HR release. It does not edit the bundled tool or change system security settings. All package dependencies and remaining native checks are disclosed in the guides.

Complete [NATIVE ACCEPTANCE CHECKLIST.md](NATIVE%20ACCEPTANCE%20CHECKLIST.md), including first-time buyer usability, before a sale-ready claim.
