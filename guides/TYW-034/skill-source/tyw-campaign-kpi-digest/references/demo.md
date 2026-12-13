# Fictional example
Ask to try the demo; still obtain interpretation, preview and final approvals separately.
Definitions: supplied paid-campaign reporting, no live verification, two-decimal reporting amounts, no totals.
Input:
|id|campaign|channel|start_date|end_date|currency|definition_label|spend|impressions|clicks|leads|source|
|---|---|---|---|---|---|---|---|---:|---:|---:|---|
|D1|Summer Demo|Social|2026-11-01|2026-11-07|INR|Export A, click-to-form-lead|120.00|1000|25|5|demo-export row1|
|D2|Summer Demo|Email|2026-11-01|2026-11-07|INR|Export B, click-to-form-lead|0.00|0|0|0|demo-export row2|
D1: CTR2.50%, lead rate20.00%, CPC INR4.80, CPL INR24.00.
D2: all four metrics undefined/null because denominators are0, not0.00. Every original row stays in PRIVATE REVIEW; each private and digest row explicitly needs_human_review=true. Do not add these rows or infer profit/success.
