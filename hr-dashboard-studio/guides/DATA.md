# Data contract and metric definitions

## Employee source

One row is one employee on one exact snapshot date. The key is SnapshotDate + EmployeeID, compared without case differences in IDs. The source must have exactly these ten columns, in this order for Excel pasting:

| Column | Meaning | Example |
|---|---|---|
| SnapshotDate | Exact snapshot date | 2026-12-17 |
| EmployeeID | Stable fictional or authorised ID, never blank | EMP-001 |
| Department | Department label | Operations |
| WorkStatus | Active, Leave or Onboarding | Leave |
| HireDate | Original hire date, no later than snapshot | 2024-06-03 |
| Compliant | 1 compliant, 0 not compliant, never missing | 1 |
| TrainingAssigned | Nonnegative whole count of assigned courses | 1 |
| TrainingCompleted | Whole count, not greater than assigned | 1 |
| PTOBalanceDays | Nonnegative numeric days | 18 |
| ContractDueDate | Optional date; blank means no known due date | 2026-12-28 |

The same employee can occur on different snapshot dates. Duplicate rows within a snapshot are rejected, not removed. Only people included in the snapshot count toward its metrics. A blank contract date is not a promise that no contract review is due.

## Attendance source

Exactly four columns: Date, Department, Present, Eligible. One row per Date + Department. Present and Eligible are nonnegative whole employee-day counts with Present <= Eligible. Do not join these records to employee rows: doing so multiplies attendance totals.

## Definitions

| Measure | Calculation |
|---|---|
| Headcount | Number of employee rows at the exact snapshot and department filter |
| Active / Leave / Onboarding | Count with the matching WorkStatus |
| New hires | Snapshot employees whose HireDate is in that snapshot's calendar month |
| Compliance | Sum of Compliant / headcount |
| Training completion | Sum of completed courses / sum of assigned courses |
| Average PTO | Sum of PTO days / headcount |
| Contracts due | Known due date from snapshot date through snapshot date + 30 days, inclusive |
| Weekly attendance | Sum of Present / sum of Eligible, Monday through reporting date |

Undefined rates are unavailable, never invented as 0%. Overall rates use total numerators and denominators, not averages of department percentages. No trend, prior-period difference, turnover or performance score is inferred from this sample.

## Optional local export helper

For a developer or an assistant with Python execution:

```text
python scripts/hr_data.py build --employees sample/employees.csv --attendance sample/attendance.csv --as-of 2026-12-17 --out my-private-output
```

CSV processing uses Python's standard library. Reading a flat `.xlsx` requires `openpyxl`; name its exact sheet with `--employee-sheet` / `--attendance-sheet`. In this route headers must be in row 1 and match the machine field names above. Formula-containing XLSX sources are rejected. The styled delivered dashboard inputs are not this flat format. Do not install extra packages without the buyer choosing that developer route.

`--department HR` produces an HR-only BI export. Default All exports all departments. It preserves the full validated source in a local `validated.json`; keep that and the employee-level CSV private. For BI use the aggregated `department_summary.csv`, which contains one row per department and additive components. The provided sample `BI-Import.xlsx` contains the same five aggregated rows. The helper does not automatically regenerate that Excel import for custom data: load the generated CSV directly or use a supported spreadsheet engine to rebuild the import workbook.

The workbook builder is an authoring-host utility requiring `@oai/artifact-tool`, not a consumer dependency. Its bundled sample assertions and five-department layout target this release's fictional fixture. For custom builds, update independent expectations and rerun validation; do not treat the sample test suite as acceptance of a buyer's data.
