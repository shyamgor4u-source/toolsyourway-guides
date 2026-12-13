# TYW-071 - New Joiner Checklist
Version 0.1.0 | Verification candidate | Not ready for sale

## What it does
Turn your approved onboarding task list into a reviewable checklist with owners, supplied dates, status claims, dependency holds, questions and an internal handover.
It does not decide employment eligibility, verify documents, create accounts, grant access or send reminders.

## Practice first
1. Open a new assistant chat and paste the entire QUICK START PROMPT.txt.
2. Say "Start a fictional practice run." Answer the outcome question.
3. When asked, permit the fictional demo records and confirm the task/status rules.
4. Review the private interpretation, then approve it only if correct.
5. Separately permit the checklist preview. Compare it with the demo's dependency example.
6. Ask for changes or say "No changes". That does not finalize the checklist.
7. Give final approval only when asked separately.
8. Check that all four tables, all task IDs and all unresolved questions remain in the final.
Stop and retain the conversation if a claim is treated as verified, a blocked task is marked complete, an owner is invented or an approval is skipped.

## Your data
Use INPUT TEMPLATE.md with a pseudonymous joiner ID and owner IDs. Supply an approved task list and order, role/location, start date with confidence, as-of date, each owner/due date/dependency, and labelled status evidence.
Confirm the completion-evidence rule before processing. A Complete claim can be used for planning only if you explicitly permit that rule; it does not verify the work. Conflicting claims, unmet prerequisites and cycles stay visible.
Supply exact ISO calendar dates. This recipe does not calculate deadlines, holidays or working days. Pre-start onboarding dates are preserved. Missing owners/dates remain questions, not defaults.
Limit: one joiner, 8 task definitions and 24 labelled original source occurrences. Split larger input without losing dependency context.
Do not paste names, contacts, IDs, bank details, documents, health/demographic data or assessments. Anything pasted still goes to your provider; exclusion from outputs does not undo disclosure. File reading needs separate permission and remains unvalidated.
Have the authorized HR owner verify the source and decide any live actions elsewhere. There is no HRIS/ATS/payroll, provisioning, messaging or n8n integration.

## Packaging and acceptance
Copy/paste uses your existing assistant account. Skill ZIP and Codex plugin are alternate packages; local Codex installation does not establish Claude, Gemini or ChatGPT native acceptance.
Availability, quotas and costs depend on your account; no universal free-use promise. Read the test report and raw proof. Native-platform, human beginner, repeated/correction/file/limit and commercial release acceptance remain open.
