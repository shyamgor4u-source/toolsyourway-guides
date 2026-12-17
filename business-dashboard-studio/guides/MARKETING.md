# Marketing dashboard

## What it does

Compare spend, impressions, clicks, leads and attributed revenue across channels. Calculate CTR, CPC, CPL and attributed ROAS for the selected period. It does not infer an attribution model, unique reach, incremental lift or profit ROI.

## First test

Open `outputs/release-010/marketing-ivory.xlsx` or `marketing-navy.xlsx`. The fictional October–December sample has nine campaign-day/channel rows.

| Measure | Expected |
|---|---:|
| Spend | USD 11,700 |
| Impressions | 135,000 |
| Clicks | 5,400 |
| Leads | 270 |
| Attributed revenue | USD 45,000 |
| CTR | 4.0% |
| CPC | USD 2.17 |
| CPL | USD 43.33 |
| Attributed ROAS | 3.85x |

Select Email in P5: spend becomes 4,800, attributed revenue 18,000 and ROAS 3.75x. Restore All. In a copy, increase Source!G8 (Spend) by 100: total spend becomes 11,800, CPC/CPL increase and ROAS decreases. Clicks, leads and attributed revenue stay unchanged. Restore the source value.

![Actual marketing ivory workbook render](../outputs/release-010/marketing-ivory-Dashboard.png)

![Actual marketing navy workbook render](../outputs/release-010/marketing-navy-Dashboard.png)

These are delivered-workbook renders from the authoring engine. They do not prove native Excel/BI acceptance.

## Required data

| Field | Rule |
|---|---|
| Date | Real campaign observation date |
| Campaign | Campaign label |
| Channel | Channel/platform label |
| Impressions | Nonnegative whole count |
| Clicks | Nonnegative whole count, with a confirmed click definition |
| Spend | Nonnegative amount in one agreed currency/scale |
| Leads | Nonnegative whole count; confirm whether events or unique people |
| Revenue | Attributed revenue under the agreed attribution model/window, not total company revenue |

One row = Date + Campaign + Channel. The key must be unique. If the export has ad/account-level rows, confirm aggregation and nonoverlapping coverage before combining them. Do not silently merge different attribution windows or currencies. The workbook treats supplied lead counts as additive; it does not deduplicate people across channels.

CTR = summed clicks / summed impressions. CPC = summed spend / summed clicks. CPL = summed spend / summed leads. Attributed ROAS = summed attributed revenue / summed spend. Do not average campaign-level ratios.

Zero impressions/clicks/leads/spend makes the corresponding denominator-based rate `n.a.`. Real zero results with valid denominators stay zero. No matching records is unavailable. A rising ROAS is not proof of causality or profitability.

See [REFRESH.md](REFRESH.md) and [REBUILD.md](REBUILD.md) for manual refresh and supported alternative file layouts.
