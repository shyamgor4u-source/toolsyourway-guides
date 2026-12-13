# Polish My Email — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

I want a clear, polite email asking whether the revised quote is acceptable. Rough email: 'thanks for looking. quote is £480 if delivery stays 18 December 2026. if delivery moves we may need to reprice. could you say if this works? I think the sample is ready but that's unconfirmed.' Tone professional and warm. Keep the exact words 'may need to reprice'. No other fixed wording.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
:::writing{variant="email" id="27481" subject="Revised quote"}
Thank you for taking the time to review the revised quote.

The quote is £480, provided delivery remains on 18 December 2026. If the delivery date changes, we may need to reprice.

Could you please let me know whether this is acceptable?

I believe the sample is ready, although this has not yet been confirmed.
:::

The sample’s readiness remains unconfirmed. This is a draft for human review; nothing has been sent.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
