# Clean Up This List — observed example walkthrough

This is the actual fictional case from the current test, not a guarantee of future behavior. [Complete original conversation](test-proof/current/conversation.json) · [Test report](TEST%20REPORT.md)

## Step 1: Start the skill
Copy the complete [starter](QUICK%20START%20PROMPT.txt) into a fresh chat. Wait for its opening question.

## Step 2: Provide this fictional input

Prepare a cleanup preview for a fictional stationery list, retaining every original row ID: L1='  blue pen  '; L2='Blue Pen'; L3='Blue pens, pack of 10'; L4='0.5 mm blue pen'; L5='Blue pen'. Approved formatting rule: trim outer spaces and use sentence case, preserving all numbers and units. Duplicate policy: flag case-insensitive identical trimmed labels as duplicate candidates, but keep every occurrence. Similar labels or pack sizes must not be merged. No source file is connected.

## Step 3: Approve the preview separately
Read the assistant’s restatement. Permit the preview only if the scope and facts are correct. A refusal must pause it.

## Step 4: Review, then finalize
Check the result using [README.md](README.md). Ask for changes or say No changes; it should then ask separately for final approval.

## Actual final from this case

```text
Final draft for human review:

| Row ID | Original | Proposed |
|---|---|---|
| L1 | `  blue pen  ` | Blue pen |
| L2 | `Blue Pen` | Blue pen |
| L3 | `Blue pens, pack of 10` | Blue pens, pack of 10 |
| L4 | `0.5 mm blue pen` | 0.5 mm blue pen |
| L5 | `Blue pen` | Blue pen |

Duplicate candidates: **L1, L2 and L5** match under the approved rule. Every occurrence is retained. L3 and L4 remain distinct.
```

The writing-block markers, where present, are part of the preserved reply. Native-platform rendering, human beginner acceptance and repeated reliability have not been established.
