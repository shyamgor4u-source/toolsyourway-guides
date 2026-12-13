# ToolsYourWay Pipeline Hygiene
TYW-027 / v0.1.0 / private review candidate — not ready to sell

Find missing deal details, stale activity and overdue close dates in a snapshot you supply. This package prepares a review register. It does not connect to or update a CRM, rank salespeople, contact customers or forecast revenue.

1. Start a fresh chat in your assistant. For the basic manual route, paste SKILL.md and both short reference files from the skill folder, then say "Use ToolsYourWay Pipeline Hygiene. Try the fictional demo first." This is a manual prompt fallback, not native installation. No code or JSON is required for this route.
2. Answer one question at a time. Choose the review date, exact open and closed stage names, and how many days without activity should count as stale. Start with fictional data.
3. Approve the assistant's interpretation of your data and rules. Then separately approve preparing the draft. It should wait at each step. If it skips an approval, stop and record that as a failed trial.
4. Compare the demo with its printed expected result. For your own manual review, paste at most ten deals using the editable template in references/review-rules.md. Keep source labels. Share only information you are allowed to share; account data terms apply.
5. Check all originals, missing fields, duplicate IDs and date calculations. Ask for corrections. "No changes" is followed by a separate final-approval question. Approved results still need human checking.

The Instruction-only Skill ZIP contains three Markdown files for hosts accepting that format; native installation and behavior are unverified. The Codex plugin is a separate local format. No universal "install once anywhere" claim is made.

## Optional offline checker
The complete review package also contains Optional tools/check-pipeline.cjs, run-pipeline.cjs, READ ME.md and fictional JSON input/output. Node.js is needed only for this optional route. The script-free skill installs neither these files nor Node.js. Read its schema, approve mapping and separately approve actual execution. It handles up to 1000 deals, prints JSON and makes no network request. Copy reviewed results into your own sheet if desired; there is no automatic write.

## If something goes wrong
Keep raw source data. Unknown stages, relative dates and text amounts need clarification. A future activity date is not zero-day activity. Duplicate deals remain separate rows. Closed deals do not get open-stage stale flags. Never discard a flagged row to make the report look clean.
For too much data, reduce the sample or use the optional checker with help. For a declined approval, pause until a new explicit permission is given. For a tool error, keep the error and correct the input before retrying; no background job exists.
Discard an unwanted draft to undo it. Uninstall any native package through its host controls. Nothing here creates a schedule.

## Cost and release limits
No paid API, CRM login or hosting is required for supplied-text review. Your existing assistant plan, quotas and data terms still apply; free availability is not guaranteed. Native Claude/Gemini/ChatGPT, human beginner, repeated-run and live integration acceptance remain open. Earlier native Gemini tests of other recipes failed approval behavior, so wording alone is not a reliability guarantee.
This is a bounded module, not yet a finished commercial automation. Price, licence, support/refund terms and buyer value require owner review before sale.
