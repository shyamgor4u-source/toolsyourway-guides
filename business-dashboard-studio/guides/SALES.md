# Sales dashboard

## What it does

Show open pipeline value, won deal value, open/won/lost deal counts and the closed-deal win rate by owner. The period filter is the deal's **creation date**. This is not a close-date revenue report or a weighted forecast.

## First test

Open `outputs/release-010/sales-ivory.xlsx` or `sales-navy.xlsx`. The fictional October–December creation cohort has 27 unique deals.

| Measure | Expected |
|---|---:|
| Open pipeline value | USD 65,700 |
| Won deal value | USD 66,600 |
| Open deals | 9 |
| Won deals | 9 |
| Closed-deal win rate | 50.0% |
| Closed deals | 18 |
| Average won deal | USD 7,400 |
| Lost deals | 9 |

Select Team A in P5: open pipeline becomes 18,000, won value 18,300 and win rate remains 50%. Restore All. In a copy, increase Source!F8 (Amount on an Open deal) by 100: open pipeline becomes 65,800 while won value and win rate stay unchanged. Restore the value.

![Actual sales ivory workbook render](../outputs/release-010/sales-ivory-Dashboard.png)

![Actual sales navy workbook render](../outputs/release-010/sales-navy-Dashboard.png)

These renders come from the delivered workbook in the authoring engine. Native Excel, Power BI and Looker acceptance are separately pending.

## Required data

| Field | Rule |
|---|---|
| Date | Deal creation date, not a snapshot or close date |
| DealID | One stable, unique deal ID |
| Owner | Owner/team label |
| Stage | Exactly Open, Won or Lost after a buyer-approved mapping |
| Amount | Nonnegative deal value in one currency/scale |
| CloseDate | Expected close date for Open, actual close date for Won/Lost; no earlier than creation |

One row = one current deal. Do not append historical stage/snapshot rows and then count them as distinct deals. Unknown stage names need mapping approval; they are not automatically Open. A source without expected close dates needs an explicitly revised nullable-date contract, not invented dates. CloseDate is retained for traceability but is not used as the current dashboard's filter.

Pipeline = amount on Open deals. Won value = amount on Won deals. Win rate = number of Won / (Won + Lost). Open deals are excluded from that denominator. Average won deal = won amount / won count. Won value is not recognised accounting revenue or collected cash.

No closed deals makes win rate `n.a.`. Closed deals with no wins gives a real 0% win rate, while average won deal is unavailable. No matching creation-date records is unavailable. No probabilities, targets or forecast weights are invented.

See [REFRESH.md](REFRESH.md) and [REBUILD.md](REBUILD.md) for refresh and alternative Excel layouts.
