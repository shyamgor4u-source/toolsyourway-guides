# Input and interpretation

today, window_days; subscriptions with id, service, renewal, amount, currency, status active/cancelled

# Rules

List active renewals from today through the inclusive window end. Report already-overdue records separately. Sum only upcoming valid amounts, separately by currency; never convert currencies or send reminders. Normalize surrounding status whitespace. Return exact decimal totals as strings, preserving supplied precision instead of assuming every currency has two decimal places.

# Writing and review

Explain what renews soon, the amounts by currency and records needing confirmation. Draft reminder wording only when requested, then ask before saving/sending. Do not claim a subscription has been cancelled or a payment made.

# Scope

This is a renewal review and draft-reminder queue. Account charges, cancellation policies, actual renewal state and notifications require separate verification.

The helper validates top-level structure and flags invalid rows as defined by its result. Do not interpret an invalid record as a valid zero or silently drop it from the explanation. Keep all user-supplied facts distinct from suggestions.
To run the helper in a compatible host: node scripts/run.cjs INPUT.json. The assistant should prepare normalized JSON only after the buyer confirms the input mapping; customers can supply plain language or a table.
