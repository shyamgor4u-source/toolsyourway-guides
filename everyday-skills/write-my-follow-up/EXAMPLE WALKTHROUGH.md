# Write My Follow-up — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

I want a polite internal draft for review asking a fictional print shop whether they can provide a revised estimate. Previous message from me: 'Could you quote 40 A5 workshop booklets on recycled paper? A rough estimate is fine; we have not chosen a delivery date.' Recipient context: shop estimator, ordinary permitted business correspondence, no no-contact restriction. Desired next step: ask whether they need any more specifications to prepare an estimate. Tone brief and friendly. They have not promised to reply or given a deadline.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
:::writing{variant="standard" id="58126" title="Follow-up draft"}
Hi, just following up on my request for an estimate for 40 A5 workshop booklets on recycled paper. Do you need any more specifications from me to prepare a rough estimate? We haven’t chosen a delivery date yet.

Thanks!
:::
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
