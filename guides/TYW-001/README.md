# Daily priorities — TYW-001

Helps you choose up to three tasks to focus on today.

Version **0.3.0** · **Verification** · **Not ready for sale**.

[Start the skill](QUICK%20START%20PROMPT.txt) · [Step-by-step setup](SETUP%20CHECKLIST.md) · [Observed example](EXAMPLE%20WALKTHROUGH.md) · [Test report](TEST%20REPORT.md)

Provide tasks, importance, deadlines, blocked/completed status and the date. Get selected priorities, remaining tasks and unresolved gaps. Check that every input task is accounted for and that the approved ordering is followed. The new script-free route uses manual ranking on at most 20 tasks; it must disclose that the helper did not run. The original code-capable source still includes the unchanged local helper.

## What changed

- Added a complete script-free starter and named instruction-only source folder.
- Rule approval, processing permission, review and final approval are separate checkpoints.
- “No changes” answers the review question; it must trigger a fresh final-approval question, then wait.
- The final repeats all task categories and reconciliation counts.

## Evidence and limits

One actual 15-message controlled fictional workflow; 10 manual observations passed. Two separate helper CLI cases matched independently specified expected IDs/counts.

Remaining issue: None observed in the bounded case.

Native retest unavailable: desktop helper failed before UI with "The directory name is invalid. (os error 267)". No new native provider pass or screenshot obtained. Historical native failures are preserved; these controlled trials do not establish Gemini, Claude or ChatGPT installation or customer acceptance. No email, CRM, calendar or other live account is connected.

The unchanged [original buyer guide](BUYER%20GUIDE.md) describes historical v0.2.0; its version/readiness statements do not describe this revision. [Historical files](history/v0.2.0/) retain the prior source and native evidence. The Drive/master queue was not updated by this GitHub revision.

[Download the instruction-only source archive](../../packages/TYW-001-v0.3.0-instruction-only.zip). This contains the named source folder; native import remains unverified.
