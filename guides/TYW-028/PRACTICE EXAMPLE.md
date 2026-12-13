# Renewal opportunity queue — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional demo
Use only if the buyer chooses it.
Rules: as_of2026-11-25, horizon_days30; active_statuses Active; inactive_statuses Cancelled, Expired.
R-01 | Cedar demo | Mira | Active | 2026-12-25 | notice2026-11-24 | auto_renew true | row1
R-02 | Birch demo | TBC | Active | 2026-11-25 | no notice supplied | no auto_renew supplied | row2
R-03 | Elm demo | Jo | Cancelled | no date supplied | no notice supplied | no auto_renew supplied | row3
Expected: three occurrences retained. R-01 days30, Within window (inclusive boundary); notice days-1 flagged as a supplied past date. True auto_renew causes no inferred renewal/contact action. R-02 days0, Today, unresolved owner flagged. R-03 Inactive - excluded, null renewal count and no missing renewal-date flag. All need human review. Interpretation and draft approvals are separate, as is final approval after corrections.


Original source: guides/TYW-028/skill-source/tyw-renewal-opportunity-queue/references/demo.md. Keep the full skill folder and references together.
