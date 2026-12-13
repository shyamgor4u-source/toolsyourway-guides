# Write My Work Update — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Write a concise internal weekly update for a project lead, period 7–11 December 2026. Fictional bullets: U1: Draft guide completed on 9 December. U2: Customer review still pending; no reply received. U3: Sample shipment blocked because the supplier has not confirmed a date. U4: We might ask for an estimate next week; this is a proposal, not a commitment. No completion percentages, new dates or impact metrics are available. Tone calm and factual.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
:::writing{variant="standard" id="48317" title="Weekly project update"}
Weekly update: 7–11 December 2026

- **Completed:** Draft guide completed on 9 December.
- **Pending:** Customer review remains pending; no reply received.
- **Blocked:** Sample shipment is blocked because the supplier has not confirmed a date.
- **Proposed next step:** Consider asking for an estimate next week. This is a proposal, not a commitment.
:::

Draft for human review.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
