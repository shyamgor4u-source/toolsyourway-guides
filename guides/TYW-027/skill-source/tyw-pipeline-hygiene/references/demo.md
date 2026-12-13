# Fictional demo
Use only after the buyer chooses the demo.
Rules: as_of 2026-11-25; open_stages New, Negotiation; closed_stages Won, Lost; stale_days 14.
D-01 | Cedar demo | Negotiation | Mira | 5000 | INR | 2026-11-24 | 2026-11-01 | Confirm scope | row-1
D-02 | Birch demo | New | TBC | 0 | INR | 2026-11-25 | 2026-11-25 | Ask for brief | row-2
D-03 | Elm demo | Won | Jo | [missing] | [missing] | [missing] | [missing] | [missing] | row-3
Expected: all three retained. D-01 age24, stale=true, overdue=true. D-02 unresolved owner; age0, stale=false, overdue=false; numeric zero value valid. D-03 no open-only missing-field, age/stale/overdue checks. Every row needs human review. No CRM changes or messages. The draft still needs a separate final approval after corrections.
