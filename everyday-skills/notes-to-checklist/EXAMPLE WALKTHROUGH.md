# Notes to Checklist — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Make a checklist from fictional workshop notes, preserving source labels. N1: 'I, Rowan, will print the signs by 17 December 2026.' N2: 'Please send the room plan to Jules by Friday.' N3: 'Maybe add a quiet corner if spare chairs arrive.' N4: 'Who will unlock the hall?' Rowan owns N1. No other owners or exact dates are known.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
:::writing{variant="document" id="63729" title="Workshop checklist"}
**Commitment**

- [ ] Print the signs. Owner: Rowan. Deadline: 17 December 2026.  
  Source N1: “I, Rowan, will print the signs by 17 December 2026.”

**Request**

- [ ] Send the room plan to Jules. Owner: unknown; Jules is the recipient. Deadline: “Friday”—exact date unresolved.  
  Source N2: “Please send the room plan to Jules by Friday.”

**Suggestion — not a commitment**

- Consider adding a quiet corner if spare chairs arrive. Owner: unknown. Deadline: unspecified.  
  Source N3: “Maybe add a quiet corner if spare chairs arrive.”

**Clarification**

- Who will unlock the hall?  
  Source N4: “Who will unlock the hall?”
:::

Finalized as a draft for human review.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
