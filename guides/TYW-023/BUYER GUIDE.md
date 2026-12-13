# ToolsYourWay Lead Owner Routing

TYW-023 / v0.1.0 / private review candidate

Prepare owner suggestions for supplied sales leads using your team's explicit rules. No live CRM assignment, notification, rotation or calendar lookup is installed.

1. Choose TYW-023 Instruction-only Skill v0.1.0.zip on a host supporting that format. Native acceptance of this exact recipe remains unverified. Pasting SKILL.md in a fresh chat is a manual prompt fallback, not native installation. The complete review ZIP contains optional code and is not the skill-upload file.
2. Say: "Use ToolsYourWay Lead Owner Routing." Paste up to 20 leads with source labels, your owner roster and your exact routing rules. Basic guided use needs no code or JSON. Approve the particular file read if using an uploaded export.
3. Confirm availability snapshots, exact field meanings, priorities, ties and any fallback. The assistant must not guess workload, owner territory, working hours or a rotation order. Missing evidence stays Unknown.
4. Approve the policy interpretation, then separately approve creating the draft. Review each original lead, matched and unknown rules, owner status and proposed owner. A suggestion does not assign the lead.
5. Ask for corrections. Any recalculation requires approval and should retain the old result as superseded. Answer the separate final-approval question after review. Approving the preview does not authorize a CRM change or owner message.

The editable preview and exact precedence policy are in skill/tyw-lead-owner-routing/references/routing-rules.md inside the complete review package (references/routing-rules.md inside the installed skill). Ask to use the fictional demo to see higher-priority Unknowns, unavailable owners and approved fallback handling.

## Optional offline helper

The complete review package contains Optional tools/evaluate-routing.cjs, run-routing.cjs and fictional input/output. A supported host with Node.js can run it after permission. It supports exact text/boolean conditions, all conditions within a rule, smaller-number priority, conservative ties and an explicit fallback. Other policies require a separately approved method. It reads one approved JSON file and prints a preview using built-in modules; it makes no network call or account write. Installing the script-free skill alone installs none of these optional tools or Node.js. Basic manual mode does not require them, and the assistant must disclose whether the helper actually ran.

## Troubleshooting and limits

If a lead matches two best-priority rules, has incomplete evidence that could change the winner, or points to an unavailable owner, keep it for review. Do not force a match by changing originals or silently skipping a rule. If an owner, rule or availability snapshot is missing, supply it or retain the gap. If a source disappears, a tie is silently resolved, or an assignment is claimed without a supported tool result, stop and record a failed test.

The core requires no paid API or extra CRM login. Your assistant's account, plan, limits and data terms apply; there is no universal free-tier promise. Remove the skill using host controls to uninstall it; no running service is created. Native Claude/Gemini/ChatGPT acceptance, human beginner use, repeated runs, live n8n/CRM integration and commercial licence/price/support/refund checks remain open. Ready to sell: No.
