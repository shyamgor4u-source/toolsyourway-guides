# TYW-314 - Recruitment Coordinator Agent
Version 0.1.1 | Verification candidate | Not ready for sale

## What you get
One assistant chat guides three stages: Planner records the evidence and plan; Checker reviews supplied interview slots; Reviewer prepares an internal handover. It asks before each stage and before finalization.
These are instruction stages in one assistant, not separate running agents. No ATS, inbox or calendar connection, booking, sending, n8n execution or background monitoring is included.

## First practice
1. Open a new assistant chat. Copy the entire QUICK START PROMPT.txt into it.
2. Say "Start a fictional practice run." Answer the outcome question.
3. When asked, permit the fictional records and Planner stage. Confirm the demo rules.
4. Review the source ledger and plan, then approve only if correct.
5. Separately permit the Checker. Compare its interval arithmetic and shared-interviewer conflict with the demo.
6. Request corrections or say "No changes". Then separately permit the Reviewer when asked.
7. Read the complete package, including each case handover, held slots and conflicts.
8. Request corrections or say "No changes". Separately approve finalization only when asked.
9. Check that all five final tables are complete and no option is described as booked.
If the assistant skips a stage approval, drops evidence, misses a buffer/conflict or claims a booking, stop and retain the conversation.

## Your records
Use INPUT TEMPLATE.md with pseudonymous case/role/participant IDs. Supply proposed interview START and END times, duration, buffers, all required participants and their case-specific windows, plus role-ready and candidate scheduling-permission facts.
Use one explicit fixed UTC offset for all full date/times. Mixed/ambiguous offsets need owner clarification; this recipe does not convert time zones.
The entire buffered interval must fit each participant's window. Individually valid options may clash across cases sharing an interviewer; the handover must retain those conflicts. Nothing is reserved.
Limit: 3 cases, 6 proposals, 12 window occurrences and 40 labelled non-excluded source occurrences. Split larger input without losing records.
Do not paste contacts, bank/ID details, demographic attributes or private candidate/staff assessments. Pasted input still goes to your provider; excluding output values does not undo disclosure. File reading needs separate permission and remains unvalidated.
An authorized coordinator must check the records, permission scope and actual calendars before any live action using other tools. This product does not make hiring decisions or establish lawful consent.

## Packaging and limits
Copy/paste uses an existing assistant account. Skill ZIP and Codex plugin are alternate packages. Local Codex installation does not prove native Claude, Gemini or ChatGPT acceptance; those and human beginner trials remain pending.
Availability, quotas and costs depend on your account; no universal free-use promise. Read the report and raw proof. Repeated/correction/file/limit cases, real integrations, commercial value, licence/support/refund terms and release acceptance need further verification.
