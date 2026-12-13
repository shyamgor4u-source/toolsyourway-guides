# Summarize This — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Give me three short bullets for an internal recap of this fictional memo. Retain the date, number, disagreement and uncertainty: 'On 10 December 2026 the pilot team reported that 12 volunteers tried the draft booking page. Tess said the page felt faster, but Oren said the labels were confusing. No timing measurements were collected. The team proposed another trial, subject to room availability. Results from the later questionnaire are [text cuts off here].' Only this pasted text is available.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
- On 10 December 2026, the pilot team reported that 12 volunteers tried the draft booking page.
- Tess felt the page was faster; Oren found the labels confusing. No timing measurements were collected.
- The team proposed another trial, subject to room availability. Questionnaire results are unavailable because the text cuts off.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
