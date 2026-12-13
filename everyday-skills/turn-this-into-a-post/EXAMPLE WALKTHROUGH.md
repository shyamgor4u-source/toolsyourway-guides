# Turn This Into a Post — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Create one concise LinkedIn text post inviting freelance designers to try a fictional planning checklist. Approved facts: it is a draft checklist being tested with fictional tasks; it has sections for priorities and blockers; no public release date or price is approved. Private brainstorming claim 'saves everyone 10 hours a week' has no evidence and is not approved for public use. Tone practical and friendly. Approved CTA: ask readers which admin task they repeat each week. No testimonials, urgency or invented results.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
:::writing{variant="social_post" id="73128" title="Approved LinkedIn draft"}
Freelance designers: would you try a planning checklist with sections for priorities and blockers?

This draft checklist is being tested with fictional tasks. The idea is simple: make space to name what matters and what’s getting in the way.

Which admin task do you find yourself repeating each week?
:::
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
