# ToolsYourWay Inbound Lead Capture

TYW-021 / v0.1.0 / private review candidate

Prepare a reviewable lead-record preview from form responses you supply. This candidate does not run a live form, capture new responses, import a CRM or authorize outreach.

1. Use the script-free skill on a host supporting its format. Native acceptance of this exact recipe still requires testing. Pasting SKILL.md into a fresh chat is a manual-prompt fallback, not native installation.
2. Say: "Use ToolsYourWay Inbound Lead Capture."
3. Paste up to 20 responses for a manually reviewed batch, or provide an export for an approved read. Include IDs, source/form labels, names, supplied contact values and the exact recorded consent/opt-out fields. Redact unnecessary personal data.
4. Confirm field meanings, proposed IDs and formatting policies. The assistant must not invent missing contact data or treat the text false as a true opt-in flag.
5. Approve the method, then separately approve preparing the draft. Review every original, comparison key, recorded consent status and missing/conflicting field.
6. Ask for corrections, then explicitly approve the final preview. Live connections, imports, merging, sending or scheduling need a separate exact approved action and a supported integration.

The fictional demo illustrates missing contact details, incomplete provenance, opt-outs, text-valued flags, repeated IDs and shared addresses. The editable preview is in references/lead-rules.md. A comparison key is a separate matching hint; it does not change the original address or prove identity.

For a supported skill upload, choose TYW-021 Instruction-only Skill v0.1.0.zip. The Complete Review Package is for reviewing the full materials and includes optional code; do not upload that whole archive as a skill. The Codex Plugin archive is a separate private test format.

## Optional offline helper

The complete review package includes Optional tools/normalize-leads.cjs, run-leads.cjs and a fictional JSON fixture. They are separate from the three-file installable skill. A compatible host with Node.js can run the helper after you approve the input mapping and execution. You do not need to write JSON or run commands for basic guided use. Installing the skill alone does not install Node.js, these optional files, a form connection or a background process.

The helper reads one supplied JSON file and prints a preview, uses built-in modules, and makes no network call or CRM write. Its tests prove only the documented offline rules on the recorded cases. If the assistant cannot run it, it must disclose manual mode and must not claim a tested calculation occurred. No n8n workflow or live integration is supplied in this version.

## Check before use

A recorded opt-in is not a legal determination or blanket permission for outreach. Keep declines, opt-outs, conflicting flags and unknown provenance visible; have the owner apply the appropriate policy before any downstream action. Basic email shape checks do not verify identity, address ownership or deliverability. A repeated ID must not silently discard an original.

The core needs no paid API or additional form/CRM login. Your chosen assistant may have account, plan and usage limits and its data terms apply. The Codex plugin is a private local test format; easy public distribution and native Claude/Gemini/ChatGPT acceptance remain unverified.

If source values disappear, consent is invented, or capture/import/contact success is claimed without an approved tool result, stop and record a failed test. Reset with a fresh chat and the confirmed input. Remove the skill through host controls; no running service is installed.

Native platform, human beginner, live integration, repeated-run and commercial licence/price/support/refund checks remain open. Ready to sell: No.
