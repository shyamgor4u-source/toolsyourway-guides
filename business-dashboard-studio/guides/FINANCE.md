# Finance dashboard

## What it does

Compare monthly revenue, expenses and an allocated expense budget by department. See profit, profit margin, budget used and budget variance. It does not calculate cash flow, tax, balance sheets or forecasts.

## First test

Open `outputs/release-010/finance-ivory.xlsx` or `finance-navy.xlsx`. The fictional three-month sample has 18 records, covering October–December 2026.

| Measure | Expected |
|---|---:|
| Revenue | USD 261,000 |
| Expenses | USD 91,800 |
| Profit | USD 169,200 |
| Expense budget | USD 127,800 |
| Budget variance, budget minus expenses | USD 36,000 |
| Profit margin | 64.8% |
| Budget used | 71.8% |
| Budget variance % | 28.2% |

Select Operations in P5: revenue becomes 81,000, expenses 27,600 and profit 53,400. Restore All. In a copy, increase Source!D8 (Revenue) by 100: total revenue and profit both increase by 100, while expenses and budget stay unchanged. Restore the source value.

![Actual finance ivory workbook render](../outputs/release-010/finance-ivory-Dashboard.png)

![Actual finance navy workbook render](../outputs/release-010/finance-navy-Dashboard.png)

These are renders of the delivered XLSX using the authoring engine, not native Excel screenshots. Native Excel open/print and buyer acceptance remain pending.

## Required data

| Field | Rule |
|---|---|
| Date | A real date representing the first day of the actual month |
| Account | Account/category label, such as Services |
| Revenue | Nonnegative amount in one agreed currency and scale |
| Expense | Nonnegative amount on the same basis |
| Budget | Allocated **expense** budget for this exact row, not a repeated department-wide budget |
| Department | The department/category to filter |

One row = Month + Account + Department. The three-part key must be unique. A monthly budget copied onto every transaction would overstate the budget; aggregate transactions and allocate the budget once before using this model. Budget is not a revenue target. Confirm cash versus accrual basis and inclusions before importing; the workbook does not change that basis. Refunds/negative accounting entries require a revised, tested sign policy rather than automatic absolute values.

## Definitions and checks

Profit = revenue minus expenses. Profit margin = total profit / total revenue. Budget variance = budget minus expenses, so positive means under expense budget. Budget used = expenses / budget. Variance % = budget variance / budget. These are ratios of totals, not averages of account percentages.

Losses remain negative and display in parentheses. Zero revenue makes profit margin unavailable. Zero budget makes utilisation and variance % unavailable. A legitimate zero expense/revenue remains numeric. No records in the selected period gives `n.a.`, not a fabricated zero.

Follow [REFRESH.md](REFRESH.md) for source replacement or [the developer rebuild route](REBUILD.md) for renamed/shuffled source files and changed layouts. The normalizer accepts documented header aliases but still needs your approval of field meanings and currency.
