# ToolsYourWay Lost Deal Themes
TYW-029 / v0.1.0 / private review candidate — not ready to sell

Review loss notes without turning guesses into facts. This module links approved themes to exact excerpts, keeps unclear records visible and separates customer reports from seller opinions.

1. Start a fresh assistant chat. For manual use, paste SKILL.md and its two reference files, then say "Use ToolsYourWay Lost Deal Themes. Try the fictional demo first." This is a prompt fallback, not native installation. No code or JSON is needed for basic review.
2. Answer one question at a time. Choose the exact labels that mean lost and the theme names to review. Start with fictional data; share only records you are allowed to share. Approve reading each specific uploaded file.
3. Review the source mapping and every proposed theme/excerpt/attribution. A matching quote can still be misinterpreted: check negation and seller guesses carefully. Approve the whole assignment table first; then separately approve preparing the draft.
4. Compare the demo to its expected result. Review at most ten of your own records manually using the editable template in references/theme-rules.md. Every duplicate must stay visible and uncounted until you resolve it. Unclassified is a useful finding.
5. Review counts, source links and exclusions. Ask for corrections. "No changes" must lead to a separate final-approval question; even an approved result still needs human checks.

The Instruction-only Skill ZIP contains three Markdown files for hosts accepting that format; native installation and behavior are unverified. The separate Codex plugin is a local format. There is no universal install-once claim.

## Optional checker
The complete review package includes Optional tools/check-themes.cjs, run-themes.cjs, READ ME.md and fictional actual input/output. Node.js is needed only for this optional route. The script-free skill installs neither scripts nor Node.js.
A capable helper can map approved assignments to JSON, request separate execution approval and run up to 1000 records with at most 20 reasons per record. It checks exact textual links and counts labels; it does not understand meaning or verify authorship. Results print as JSON; no sheet/CRM is automatically updated. Basic manual use needs no commands.

## Troubleshooting
Keep original notes and sources. Do not turn "not price" into a Price reason, convert a seller guess into customer evidence or merge duplicate IDs. An unread/missing source remains unverified. Theme counts overlap; adding them does not give a total number of lost deals. No percentages or market-wide conclusions are supplied.
If consent is refused, pause. If an optional checker stops, keep the error, correct the input and approve any retry. Discard an unwanted draft to undo it; uninstall native packages through host controls. Nothing creates a schedule.

## Costs and release limits
Supplied-text review requires no paid API, CRM login or hosting. Your assistant plan, usage limits and data terms apply; universal free availability is not guaranteed.
Native Claude/Gemini/ChatGPT, human beginner, repeated-run, uploaded-file permission and live integration checks remain open. Other modules have failed native approval tests, so prompt wording alone is not a guarantee. Buyer value, licence, price, support/refund terms and release require owner review.
