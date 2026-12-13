# What Should I Do Today? — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Choose up to three priorities for 14 December 2026, Asia/Kolkata. Rule: exclude done/blocked; earliest exact deadline first, with high importance breaking ties. Tasks: T1 send mock agenda, due 14 December 2026, medium, unblocked; T2 review sample layout, due 14 December 2026, high, blocked awaiting artwork; T3 archive draft notes, due 13 December 2026, low, done; T4 prepare demo outline, due 15 December 2026, high, unblocked; T5 tidy ideas, no deadline, low, unblocked. I have not estimated durations.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
Priorities for 14 December 2026, Asia/Kolkata:

1. **T1 — Send mock agenda:** due 14 December; medium importance. Earliest eligible deadline.
2. **T4 — Prepare demo outline:** due 15 December; high importance. Next eligible deadline.
3. **T5 — Tidy ideas:** no deadline; low importance. Placed after tasks with exact deadlines.

Excluded:

- **T2 — Review sample layout:** blocked awaiting artwork; due 14 December; high importance.
- **T3 — Archive draft notes:** done; due 13 December; low importance.

Time fit is unknown because durations and available time haven’t been supplied.

This remains a draft for human review; no external system has been changed.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
