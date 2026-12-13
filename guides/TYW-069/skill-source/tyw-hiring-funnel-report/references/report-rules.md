# Report rules
## Scope and source handling
Require an explicit report-as-of/timezone, cohort inclusion window, population/unit (e.g. unique applications, NOT interchangeable with people), ordered stage meanings, count basis, permitted adjacent rates, rounding and duplicate/precedence rule. Each cohort must have compatible scope for its own calculations. Do not combine cohorts or sum totals unless separately requested and approved with verified non-overlap; this recipe's normal output keeps cohorts separate.
Cumulative means distinct cohort units ever reaching each stage by the common as-of. Adjacent conversion is meaningful only when the buyer explicitly confirms nested stages, same cohort/unit/window/as-of and comparable stage definitions; cumulative label alone is insufficient. Current-stage snapshots get reported counts only, with ALL transition rates withheld.
Keep every labelled source occurrence in the private ledger. Never silently deduplicate counts, add repeated snapshots, pick newer-looking records, infer order or change cohort/stage membership. An explicit duplicate rule may mark an exact repeated occurrence as repeat/reference; retain both locators while counting one resolved value. Conflicting counts remain unresolved unless explicit source precedence is approved. Missing/ambiguous metadata blocks only affected rates; preserve unaffected valid rows and explain the boundary.
Exclude names, contacts, bank/ID details, demographic attributes and private assessment content. List excluded field names/locators only, not values. Reports do not verify truth, completeness or authority of supplied records.

## Calculations and edge cases
Counts must be nonnegative whole numbers; blank, unknown, negative or fractional entries remain invalid/missing, never coerced. Report raw invalid text in the private ledger unless excluded personal data.
For each explicitly permitted adjacent transition A -> B within a compatible nested cumulative cohort:
rate = resolved B / resolved A * 100.
Display numerator, denominator, exact arithmetic expression, and percentage rounded to the approved decimals. Retain unrounded fraction; round only the display. Do not compute totals, non-adjacent rates, time-to-fill, period comparisons or causal findings by default.
Denominator 0: N/A (zero denominator), including 0/0; never 0%. Downstream greater than upstream: flag inconsistent/non-nested counts and withhold that affected transition, never display >100% conversion or cap it. Zero numerator with positive valid denominator yields 0%. Missing or conflicting endpoint: withhold the affected transition(s), not the whole report. Do not bridge a missing stage. Repeated applications are not unique people. No inferred applicant identities.
For a snapshot, 2 at interview and 8 at applied do NOT imply 25% conversion. Keep each stage count and withhold each rate.

## Four output tables
Precede preview/final with the approved report scope and statement "Source-based internal draft; supplied counts are not independently verified."
1. Stage counts: cohort, stage, supplied/resolved count or unresolved, count basis, source locator(s), count status, needs_human_review.
2. Adjacent rates: cohort, transition, numerator, denominator, formula/fraction or withheld, displayed rate or N/A, reason, source locator(s), needs_human_review. Include ALL approved adjacent transitions, including withheld rows.
3. Gaps and questions: gap ID, affected cohort/stage/rate, evidence locator(s), missing/conflicting condition, question for owner, needs_human_review. State gaps explicitly rather than guessing fixes.
4. Private source ledger: one row per source occurrence plus one name/locator-only row per excluded field; occurrence locator, exact relevant source excerpt (except excluded values), treatment/use, needs_human_review. Include scope/rule occurrences and repeat/conflict records. Do not expose excluded values in any table.
Concise observations may describe supported numeric facts only, never infer causes, recruiter/candidate quality, hiring success or required actions. Ask before adding a new analysis. All four tables must be reproduced completely at final approval.

## When blocked
Ask about absent rules or required context before interpretation. Once rules are approved, incomplete/conflicting input may be reported as gaps with affected rates withheld. Pause on refusal. Explain unsupported operations plainly and offer to prepare this supplied-data report.
