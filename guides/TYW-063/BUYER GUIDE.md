# ToolsYourWay Application Capture
TYW-063 / v0.1.0 / private review candidate — not ready to sell

Turn supplied application metadata into a structured, reviewable intake preview.

1. Copy all of QUICK START PROMPT.txt into a fresh assistant chat. Answer its opening question and try the fictional demo first. This is a manual prompt route; native installation and human beginner acceptance remain unverified.
2. Confirm the permitted source and fields. INPUT TEMPLATE.md is editable. Use fictional samples first and only real records you may process for this purpose.
3. Supply up to10 metadata records: submission ID, contact, role reference, receipt wording, recorded consent claim/purpose/source, CV reference and source. Full CV text and demographic information are unnecessary for this module.
4. Check the private interpretation. Approve interpretation first, then separately approve the preview. Refusal must pause it.
5. Compare the demo: all3 records remain; duplicate A1 is flagged, not merged; missing/withdrawn consent and contact/role gaps stay visible. CV/private-note values are excluded, with only their field names noted.
6. Review every metadata value and gap. Consent wording does not establish legal scope, outreach permission or candidate eligibility. No default role or date should be invented.
7. Ask for corrections. "No changes" must trigger a separate final-approval question. The final document should reprint the preview, questions and minimized metadata ledger.
8. Keep this private. Importing an ATS, sharing, sending messages or making applicant decisions is a separate task requiring its own authorization.

## Optional offline checker
The complete review ZIP contains a structural metadata helper, fictional JSON input and actual output. Only this optional route needs Node.js/JSON and a capable reviewer. Basic chat use needs neither.
It preserves occurrences and supported scalar metadata, reports excluded field names without their values, and flags gaps. It does not validate identity, deliverability, consent law, real vacancies, CV contents or suitability. Its fixed consent labels are described in capture-rules.md; do not silently map uncertain real values.
Ask separately before running code. Helper output remains private. The script-free skill/plugin does not install scripts or Node.js.

## Recovery, cost and limits
Correct uncertain metadata at its source; reapprove interpretation and preview. Do not merge repeated IDs or delete records based on flags. Discard an unwanted preview to undo. No actual source record is changed or stored.
Your assistant's plan limits/data terms apply; universal free access is not guaranteed. No API, hosting, ATS login, live form, messaging or n8n integration is required or supplied for manual use.
Human beginner/recruiter, native Claude/Gemini/ChatGPT, repeat/failure/file trials and commercial value/licence/price/support/refund acceptance remain pending.
