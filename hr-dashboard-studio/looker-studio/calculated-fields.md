# Create these fields in the DepartmentSummary data source

Set ReportingDate to Date, Department to Text, and the twelve numeric columns to Number with Sum aggregation. Do not average the count columns. Each row represents one department in one exact snapshot.

| Field name | Formula | Display |
|---|---|---|
| Compliance rate | `CASE WHEN SUM(Headcount) > 0 THEN SUM(CompliantEmployees) / SUM(Headcount) END` | Percent, 1 decimal |
| Training completion | `CASE WHEN SUM(TrainingAssigned) > 0 THEN SUM(TrainingCompleted) / SUM(TrainingAssigned) END` | Percent, 1 decimal |
| Average PTO days | `CASE WHEN SUM(Headcount) > 0 THEN SUM(PTOBalanceDaysTotal) / SUM(Headcount) END` | Number, 1 decimal |
| Attendance rate | `CASE WHEN SUM(Eligible) > 0 THEN SUM(Present) / SUM(Eligible) END` | Percent, 1 decimal |

Headcount, Active, OnLeave, Onboarding, NewHires and ContractsDue use Sum directly. An undefined denominator yields null, not 0%. Configure null values to display a dash. Do not replace missing attendance with zero.

These are authoring recipes. The formulas have not been executed inside Looker Studio in this release. The common numerators and denominators were reconciled with independent calculations in `tests/`.
