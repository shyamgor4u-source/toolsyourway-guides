# Register rules
Purpose: make supplied experiment notes and planning gaps easy to review. This is neither an experiment engine nor statistical analysis.

## Input
Natural-language notes are fine; JSON is not required. Useful fields: id, hypothesis, control, variant, metric_definition, baseline (value/unit/period/source), target (value/unit/window), planned_dates, owner, reported_state, result_claim, evidence and source. Unprovided fields remain unknown. Retain exact original records and extras privately.
An experiment can be incomplete and still remain in the register. A missing hypothesis or unreadable occurrence is flagged for clarification; do not invent one. If no interpretable experiment notes exist, ask for notes rather than generating a fictional real plan.
References supplied as URLs are not opened automatically. Missing sources/IDs, duplicate or padded IDs and conflicting dates/states are flagged; retain all occurrences and reference occurrence plus original ID. Duplicate IDs do not prove duplicate experiments or authorize merging.

## Meaning and fidelity
- Hypothesis: supplied proposition to test, not a known benefit.
- Baseline: supplied reference value with its unit, population and period; not assumed current, verified or comparable.
- Target: proposed desired outcome, not an observed result or guaranteed lift.
- Planned dates/owner: supplied proposals, not bookings, assignments or a run log.
- Reported state/result: source-attributed claims, not independently verified execution, completion or a winner.
- Evidence: quote/source as supplied; an owner assertion or an unread link is not independent validation.
Preserve numeric strings, ranges, dates, units, negations and conditions verbatim in the private ledger. The register may summarize without changing meaning. Leave relative dates unresolved unless the buyer explicitly confirms the calendar interpretation. Do not silently use today's date.
For each reported state/result, give the exact source text and occurrence. A checklist absence is described as "not supplied in this snapshot", not a claim that a real tracking system has no such evidence.

## Preview
1. Register: one row per supplied occurrence, with clear proposed/reported/unknown labels.
2. Draft test-plan checklist: per-experiment items marked supplied, missing or conflicting, with evidence and a question where needed. Do not mark a plan ready, assign a person or choose allocation/sample-size/duration/thresholds.
3. PRIVATE originals ledger: every input field/extra preserved, including duplicate and incomplete records.
Explicit human-review flag on every row in all three outputs; a heading/global note is insufficient. Private extras must stay out of the register and planning checklist.
Proposed next actions are questions for the buyer, not tasks created or messages sent. Final approval covers the document proposal only. Saving to a sheet, exporting a file, sharing, launching or connecting tools requires its own permission and implementation scope.
