# Planning rules
## Confirm scope
Require as-of/time zone and explicit planning-period boundaries, net available whole minutes per roster ID for that SAME period, task ID/current owner/estimated whole minutes for that period, and a completeness statement. Available minutes are supplied net of other work/leave; do not calculate them from shifts or personal information. A task is one indivisible administrative item; do not estimate effort from requisition count, seniority, role, candidates or activity volume.
Require an approved duplicate/conflict rule; absent precedence is valid if explicitly confirmed. Preserve exact repeats as separate evidence but count one task only when the approved rule identifies the same task ID and identical fields. Conflicting IDs/owners/minutes remain unresolved without approved precedence; never select the newer-looking value.
If task owner or estimate is unresolved, show known subtotal separately and mark affected owners' workload/remaining unavailable. If the owner cannot be bounded to named IDs, all roster totals are incomplete. If snapshot completeness is unconfirmed or explicitly incomplete, all totals are provisional; remaining capacity and transfer feasibility are unavailable. An explicitly complete snapshot allows zero tasks for an unlisted roster member; otherwise absence is not zero.
Missing capacity is unknown, not zero. Invalid negative/fractional minutes remain invalid; do not coerce. A real zero capacity or estimate is valid and displayed as zero. Out-of-period records are excluded only under an explicitly approved scope rule, and retained in the ledger. Do not silently normalize units, merge owners or replace missing facts.

## Baseline calculations
For each roster ID in approved order:
known workload = sum of resolved unique in-scope task estimates owned by that ID.
When complete for that owner, baseline workload equals that subtotal; otherwise workload is unavailable and the known subtotal is labelled partial.
remaining = supplied net available minutes - complete baseline workload.
Show the arithmetic and units. Negative remaining means only estimated minutes above supplied capacity; no inference about productivity or working conditions. Missing/invalid capacity or incomplete workload makes remaining unavailable. Do not show utilization percentages, staff rankings, task-count proxies or team totals by default.

## Proposed transfers
Only inspect explicit owner-proposed transfers. Do not invent allocations or optimize. If none requested, state "No transfers requested" outside table 2 and leave it with headers only; table 4 still reproduces baseline.
Use the exact approved proposal order, carrying a projected task-owner map and projected workload after each proposable transfer; held requests do not change anything.
A proposal is "Proposable for human review" only when the task has a resolved unique current projected owner equal to proposed donor, whole-minute estimate, confirmed same-period scope, recipient on roster, recipient explicitly eligible and available for that task/period, complete donor/recipient workload and valid recipient capacity, donor != recipient, and recipient projected remaining >= task minutes.
Do not require a donor's baseline remaining to be positive: a transfer may reduce estimated excess. Still require complete donor workload and known task ownership. A task already moved is evaluated against its NEW projected owner. Do not move it twice from the old donor. No task splitting, new task creation, identity guess or inference of eligibility from free minutes.
Missing/contradictory information, zero-capacity recipient without room, insufficient projected room, conflicting task or stale donor means "Held for clarification" with specific reason; no projected changes. A zero-minute task still needs all ownership, scope and eligibility confirmations.
For a proposable transfer of m minutes D -> R:
D projected workload = D previous projected workload - m.
R projected workload = R previous projected workload + m.
Update projected owner and show recipient room before/after. Do not duplicate task minutes. State each proposed change is a draft, not an assignment or permission to notify anyone. Owner finalization approves the document only; actual assignment is outside scope.

## Five tables for preview AND final
Lead with approved period/as-of, units, completeness, processing order, repeat/conflict rules and "Internal planning draft; supplied estimates, eligibility and availability are not independently verified."
1. Baseline capacity: roster ID, supplied available minutes, known subtotal + included task IDs, complete workload or unavailable, remaining + arithmetic or unavailable reason, source locators, needs_human_review.
2. Ordered transfer review: proposal/order, task, projected donor/recipient, task minutes, eligibility/source, recipient room before/after (or unavailable), status/reason, source locators, needs_human_review. Retain every proposal including held ones.
3. Gaps/questions: gap ID, affected records/roster/proposal, source locators, missing/conflicting condition, owner question, needs_human_review. Include data gaps and held-proposal reasons; do not invent owners or fixes.
4. Projected capacity: roster ID, starting workload, accepted-for-preview incoming/outgoing minutes + task IDs, projected workload/remaining + arithmetic or unavailable, source locators, needs_human_review. Label "accepted-for-preview" as document arithmetic only. Preserve incomplete rows as unavailable. Explain if no proposed moves were applied.
5. Private source ledger: one row per source occurrence plus excluded-name/locator-only rows; locator, exact relevant excerpt (except excluded values), treatment/use, needs_human_review. Include scope and rule occurrences, repeated/conflicting input and proposed transfers.
Every data row has needs_human_review=true. Keep all five tables complete at finalization. Findings can describe only estimates relative to supplied capacity; do not say transfers are executed, workloads are fair/optimal or recruiters are good/bad.

## When blocked
Ask for essential scope/rules before interpretation. After rules are confirmed, missing record values may remain gaps and block only affected calculations/transfers as above. Pause on refusal. Explain unsupported live operations and offer this supplied-data planning draft.
