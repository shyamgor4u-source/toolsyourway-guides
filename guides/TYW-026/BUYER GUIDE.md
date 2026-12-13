# ToolsYourWay Quote Request Intake

TYW-026 / v0.1.0 / private review candidate

Prepare an unpriced checklist from requests you supply. This module checks intake details; it does not create a priced quotation, accept an order, promise delivery or contact anyone.

1. Use TYW-026 Instruction-only Skill v0.1.0.zip on a host supporting its format. Native acceptance and approval behavior require testing. Pasting SKILL.md in a fresh chat is a manual prompt fallback, not native installation. The Codex plugin is a separate private local format.
2. Say: "Use ToolsYourWay Quote Request Intake." Paste up to five requests and twenty total items for basic manual review. Include request/customer details, item IDs/descriptions, quantities/units, requested delivery and source labels. No code or JSON is required.
3. Answer questions about missing or conflicting details. Approve reading any particular uploaded file if needed. A requested date is not a delivery promise, and a contact field is not permission to send.
4. Approve the source interpretation first, then separately approve preparing the draft. Review every original, unit, requested date, duplicate and missing field. Required-field completeness still needs human review before quoting.
5. Request corrections, then answer the separate final-approval question. Material changes require approval before redrafting; prior records remain traceable. No changes does not approve the final preview.

The editable checklist is in skill/tyw-quote-request-intake/references/intake-rules.md in the complete review bundle (references/intake-rules.md inside the installed skill). Ask to use the fictional demo first.

## Optional offline checker

The complete review package includes Optional tools/check-intake.cjs, run-intake.cjs and fictional input/output. A supported host with Node.js can run it after approved mapping and execution. Installing the script-free skill alone installs neither these files nor Node.js. Basic guided use needs no commands. The assistant must disclose whether checks were manual or actually executed.

The checker reads one approved JSON file and prints a preview using built-in modules. It supports at most 1000 requests with at most 50 items each, preserves raw values and never calculates prices or makes network/account actions. Read Optional tools/READ ME.md for schema, errors and replay limits.

## Troubleshooting and limits

If a quantity is text, units are absent or a date is relative/invalid, retain it for clarification. Do not change originals to force completeness. Stop and record a failed test if items disappear, alternatives are merged, prices/deadlines are invented, profile identities are inserted or approval steps are skipped.

Earlier native Gemini trials of other ToolsYourWay modules failed approval requirements; do not assume this prompt enforces them reliably. This recipe needs its own recorded native test. The core needs no paid API or extra CRM login; your assistant's account, plan, usage limits and data terms apply. No universal free-tier promise is made. Uninstall through host controls; no service is created. Native cross-platform, human beginner, repeated-run, live integration and commercial licence/price/support/refund checks remain open. Ready to sell: No.
