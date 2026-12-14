# Cold run, round 2 (SKILL.md v0.2.0) - simulated

Same simulation caveat as round 1: author acting as a cold bot reading only SKILL.md v0.2.0 and references/ (now including messages-format.md). Same inbox and answer key, unchanged since before round 1.

## Changes since round 1
- SKILL.md: attachment/link note is now a required step (step 6) and must appear in the queue (step 8).
- SKILL.md: pasted-text route and plain-words playbook are described; new references/messages-format.md gives the JSON shape and a pasted example.
- Helper: robot messages no longer counted as "needs a human decision".

## Simulated bot reply (differences from round 1)
Same queue as round 1 except:
- Counts line: "needs a human decision: 10" (N05 robot no longer counted).
- Summary for N08: "Applicant applies for the support executive vacancy. CV attached: attachment mentioned, not reviewed."
- Ends with: "Do you approve this sorting and routing?"

## Grading
| id | result |
|---|---|
| N01-N07 | PASS |
| N08 | PASS (attachment note now present) |
| N09-N24 | PASS |
Row score 24/24. Global G1-G9: 9/9.

## Remaining instruction observations (not failures)
- Step 2 now covers pasted text, but the bot must still ask for times if the paste has none; that is stated.
- A plain-words playbook is converted and confirmed; fine.
- N19 (refund demand that is also a complaint) stays P3 with a mixed-signal note; acceptable because a human is asked to confirm and no draft is written.
