# Explicit calculation rules
This module defines a narrow reporting convention; it does not assert that all platforms define a click or lead alike.

Required row fields:
- id, campaign, channel, definition_label, source: nonempty trimmed strings; placeholder TBC/TBD/Unknown/Not provided is unresolved. Text fields max2000 characters. Extra fields are retained privately.
- start_date and end_date: exact Gregorian YYYY-MM-DD, year0001..9999, end>=start. No clock time.
- currency: exactly3 uppercase letters, display label only; no supported-currency or exchange-rate validation.
- spend: plain nonnegative decimal STRING with1..12 whole digits and at most2 fractional digits, no sign, exponent, commas, whitespace or leading zeros except0. Examples "0","12.3","12.30". Two-decimal reporting convention must be suitable for the buyer's dataset; do not silently adapt other precision.
- impressions,clicks,leads: supplied nonnegative safe-integer NUMBERS; strings and fractional counts are invalid.

All occurrences of a duplicate trimmed id are held, including padded-ID variants; otherwise an untrimmed id is invalid. No auto-merge or deletion. Nonobjects and missing/invalid fields remain in the private ledger. One invalid required field holds the entire row. The digest does not include held rows; the private ledger explains them.

For each usable row:
- ctr_percent = clicks / impressions *100.
- lead_rate_percent = leads / clicks *100. This is the defined click-to-lead rate, not a platform's unspecified "conversion rate".
- cost_per_click = spend / clicks.
- cost_per_lead = spend / leads.
Rounding is nonnegative half-up to2 decimals. Use exact decimal arithmetic, not a rounded intermediate. Rates can exceed100%; keep the calculation and flag clicks>impressions or leads>clicks. No denominator zero is calculable, regardless of numerator. Each metric shows its formula inputs and result/null reason.
No cross-row totals or comparisons are produced because overlap, attribution, currency equivalence and period comparability are not established.

Optional helper envelope: purpose="campaign-kpi-digest",approved=true,rows=[...]. Exactly those3 keys; unknown config keys or nonarrays/>1000 rows stop the whole run. Rows may be empty. CLI input max5MB. The helper calculates per row and retains original extras; it never reads analytics, opens URLs or writes accounts. Helper outputs are proposals, with published=false,accounts_changed=false,network_operations=0 and needs_human_review=true on every digest/private row. Core skill contains no executable files. Approving text interpretation does not authorize running the helper; ask separately.
