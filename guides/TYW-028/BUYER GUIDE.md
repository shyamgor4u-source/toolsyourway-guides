# ToolsYourWay Renewal Opportunity Queue
TYW-028 / v0.1.0 / private review candidate — not ready to sell

See which supplied customer contract dates are today, inside your chosen review window, past or later, with missing details clearly shown. This is a snapshot review; it does not confirm renewals, interpret notice clauses or contact customers.

1. Start a fresh chat with your assistant. For the manual route, paste SKILL.md and its two short reference files, then say "Use ToolsYourWay Renewal Opportunity Queue. Try the fictional demo first." This is a prompt fallback, not native installation. No code or JSON is needed.
2. Answer one question at a time. Choose the review date, how many calendar days ahead to look, and the exact status labels that mean active or inactive. Start with the fictional example.
3. Approve the interpretation of the source and rules. Then separately approve preparing the draft. The assistant should wait at each step; stop and record a failure if it skips an approval.
4. Compare the demo with the printed expected result. For your own review, paste up to ten records using the editable template in references/queue-rules.md. Keep a source label for each. Only share data you are allowed to share; get file-reading approval for each upload.
5. Check every date, missing owner and duplicate. Ask for changes. "No changes" must lead to a separate final-approval question. Even an approved queue still needs human checks.

The Instruction-only Skill ZIP contains three Markdown files for hosts accepting that format; native installation and behavior are not yet verified. The separate Codex plugin is a local format. There is no universal install-once compatibility promise.

## Optional checker
The complete review bundle includes Optional tools/check-renewals.cjs, run-renewals.cjs, READ ME.md and actual fictional input/output. Node.js is needed only for that optional route. The script-free skill installs neither these scripts nor Node.js.
A capable helper can explain the JSON mapping, get separate execution approval and run up to1000 records offline. Results print as JSON; no CRM, sheet or file is automatically changed. Read Optional tools/READ ME.md. Basic manual use needs no commands.

## Troubleshooting
Keep originals. A past date is not proof of a lapsed contract. An automatic-renewal flag is not proof of renewal or consent to contact. Do not roll a past date forward a year, calculate a legal deadline from clauses or guess a relative date.
Duplicate and inactive records must stay visible. Unknown status or missing dates need clarification. If approval is refused, pause. If an optional check fails, keep its error, correct the input and approve any retry. There is no background job to stop.
Discard unwanted draft output to undo it; uninstall native packages through host controls if installed. The package creates no schedule or account connection.

## Costs and release limits
Supplied-text review requires no paid API, CRM login or hosting. Your existing assistant plan, quotas and data terms apply; universal free access is not guaranteed. Native Claude/Gemini/ChatGPT, human beginner, repeated-run, source-permission and live integration checks remain open.
Other recipes have failed native approval tests; this wording alone does not guarantee behavior. This module is not yet a finished commercial automation. Buyer value, price, licence, support/refund terms and release need owner review.
