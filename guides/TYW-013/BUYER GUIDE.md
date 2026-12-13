# ToolsYourWay Follow-up Queue

TYW-013 / v0.1.0 / private review candidate

Review supplied conversations and see which may need attention. This product prepares a queue; it does not monitor email, notify people or send follow-ups.

1. Use the skill in a host supporting its format, or paste SKILL.md into a fresh chat as a labelled manual prompt fallback. Native installation needs its own test.
2. Ask: "Use ToolsYourWay Follow-up Queue."
3. Give a snapshot date/timezone and up to 20 threads. Include IDs, owners, next actor, status, dates and source references where known.
4. Confirm the rule. Use explicit follow-up dates, or choose a calendar-day threshold for threads without one. The assistant should not choose a business policy for you.
5. Approve creating a draft. Review due, later, buyer-action, paused, closed and unresolved threads.
6. Correct gaps and approve the final queue. Any saving, reminder or message requires a separate approved step through a supported tool.

Try the included six-thread fictional demo first. It distinguishes awaiting-client threads from your own action, resolved threads and paused work. Missing facts must stay visible.

## Date checks

Calendar days and business days differ. Friday to Monday crosses three calendar dates. A business-day rule requires your working week and holiday calendar; none is supplied. A snapshot is not a live inbox: a later reply may change the queue. Check it before acting.

## Requirements and compatibility

No paid API, code or additional login is needed for the supplied-data instructions. Your assistant may have its own account, plan, usage limits and data terms. The ZIP contains the named skill folder and two references, without scripts or mailbox permissions. The Codex plugin is a private test package; easy public distribution is unverified. Claude/Gemini/ChatGPT native trials are recipe-specific and remain open.

No n8n workflow, always-on monitoring, free hosting promise or connected-mail integration is included. This candidate's test reports must not be described as proof of those capabilities.

If an owner or date is invented, stop and ask for a source-backed correction. If records disappear, compare input IDs with all output dispositions and conflict rows. Reset by starting a new chat; remove the skill through the host's controls. No background schedule is created.

Independent human usability and commercial license/support/refund terms remain required before sale. Sale readiness is No.
