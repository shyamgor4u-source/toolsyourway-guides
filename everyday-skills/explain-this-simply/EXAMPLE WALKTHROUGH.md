# Explain This Simply — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Explain this fictional community tool-library notice for someone using the service for the first time. Keep it short and easy to understand: "After an orientation, members may borrow a drill if a volunteer confirms availability. Attending orientation does not reserve a drill. The loan period can be up to 3 days, except during the annual repair week, when it is limited to 1 day. Extensions might be approved, but are not guaranteed. The committee believes the scheme reduces waste, although it has not measured that effect." Use only this supplied passage.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
After orientation, you may borrow a drill if a volunteer confirms one is available. Orientation does not reserve one. Loans can last up to 3 days, but only 1 day during annual repair week. Extensions might be approved; they are not guaranteed. The committee thinks the scheme reduces waste but has not measured the effect.

**Illustrative example — made up**

Sam finishes orientation during repair week. If a volunteer confirms a drill is available, Sam may borrow it for up to 1 day. An extension might be approved, but Sam cannot count on it.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
