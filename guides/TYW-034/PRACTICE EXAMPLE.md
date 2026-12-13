# Campaign KPI digest — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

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


Original source: guides/TYW-034/skill-source/tyw-campaign-kpi-digest/references/demo.md. Keep the full skill folder and references together.
