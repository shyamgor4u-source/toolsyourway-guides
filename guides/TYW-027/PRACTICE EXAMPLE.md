# Pipeline hygiene — fictional practice

This example is copied from the versioned source. It is practice input, not proof of native installation or a new observed assistant run. Use its dates as fixed examples, not as today’s date.

1. Follow [SETUP CHECKLIST.md](SETUP%20CHECKLIST.md).
2. Start the selected skill and answer the outcome question.
3. When it requests the input, provide the example below and confirm the source’s rules.
4. Give each requested permission separately; review the preview before final approval.
5. Use the [quick result check](README.md) to inspect the answer.

## Source practice material

# Fictional demo
Use only after the buyer chooses the demo.
Rules: as_of 2026-11-25; open_stages New, Negotiation; closed_stages Won, Lost; stale_days 14.
D-01 | Cedar demo | Negotiation | Mira | 5000 | INR | 2026-11-24 | 2026-11-01 | Confirm scope | row-1
D-02 | Birch demo | New | TBC | 0 | INR | 2026-11-25 | 2026-11-25 | Ask for brief | row-2
D-03 | Elm demo | Won | Jo | [missing] | [missing] | [missing] | [missing] | [missing] | row-3
Expected: all three retained. D-01 age24, stale=true, overdue=true. D-02 unresolved owner; age0, stale=false, overdue=false; numeric zero value valid. D-03 no open-only missing-field, age/stale/overdue checks. Every row needs human review. No CRM changes or messages. The draft still needs a separate final approval after corrections.


Original source: guides/TYW-027/skill-source/tyw-pipeline-hygiene/references/demo.md. Keep the full skill folder and references together.
