# Sales follow-up draft — TYW-025

Turns supplied sales notes and approved facts into a follow-up draft you can review.

Version **0.1.1** · **Verification** · **Not ready for sale**.

[Start the skill](QUICK%20START%20PROMPT.txt) · [Step-by-step setup](SETUP%20CHECKLIST.md) · [Observed example](EXAMPLE%20WALKTHROUGH.md) · [Test report](TEST%20REPORT.md)

Provide labelled sales notes, approved offer facts, recipient/channel, sender identity if approved, and contact constraints. Get an evidence ledger and a draft, or an internal-only checklist when contact is blocked. Compare each claim with its labelled source, keep missing identities visible and check that a proposed next step is not reported as accepted.

## What changed

- Ledger approval and permission to draft occur in separate turns.
- Sender identity must be explicitly supplied and approved; account profiles and memory cannot supply it.
- “No changes” triggers a separate final-approval question.
- The final repeats the complete message and private checklist; no-contact cases remain internal.

## Evidence and limits

Two actual controlled fictional workflows (13 and 11 messages). All 13 workflow checkpoint observations passed. Role observations: 13 passed, one partial; buyer-action provenance: 11 passed. These overlapping groups are not an aggregate software-test total.

Remaining issue: The private final checklist credits A1 for the inventory-reporting topic, which came from buyer framing. The outward fact was supplied, but the source label is imprecise. Retained as a partial, not silently corrected in the actual transcript.

Native retest unavailable: desktop helper failed before UI with "The directory name is invalid. (os error 267)". No new native provider pass or screenshot obtained. Historical native failures are preserved; these controlled trials do not establish Gemini, Claude or ChatGPT installation or customer acceptance. No email, CRM, calendar or other live account is connected.

The unchanged [original buyer guide](BUYER%20GUIDE.md) describes historical v0.1.0; its version/readiness statements do not describe this revision. [Historical files](history/v0.1.0/) retain the prior source and native evidence. The Drive/master queue was not updated by this GitHub revision.

[Download the instruction-only source archive](../../packages/TYW-025-v0.1.1-instruction-only.zip). This contains the named source folder; native import remains unverified.
