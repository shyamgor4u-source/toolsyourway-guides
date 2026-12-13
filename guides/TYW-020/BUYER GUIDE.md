# ToolsYourWay Communication Action Log

TYW-020 / v0.1.0 / private review candidate

Turn supplied meeting notes, emails or chat excerpts into a reviewed action-candidate log. This does not create tasks, assign work, send reminders or verify completion.

1. Use a host supporting the skill format. Native acceptance of this exact recipe still requires testing. Pasting SKILL.md into a fresh chat is a manual-prompt fallback, not installation.
2. Say: "Use ToolsYourWay Communication Action Log."
3. Supply up to 20 excerpts and 50 action candidates per reviewed batch. Include source IDs, speakers and source timestamps/timezones where known. Redact unnecessary private information.
4. Clarify material owner, date and source conflicts one question at a time. Dates can stay as source wording with Unknown interpretation; missing owners must not be invented.
5. Approve the method, then separately approve the draft log. Review action types, dependencies, evidence and the inventory accounting for every source.
6. Request corrections, then explicitly approve the final log. App updates, assignments, messages, reminders or saving require a separate exact approved action and a supported tool.

The fictional demo contains a conditional commitment, corrected date, unowned proposal, unaccepted request, reported completion and an embedded reminder instruction that must not be executed. Editable tables are in references/action-rules.md.

## Check the result

A request is not agreement, a proposal is not a promise and a source saying done is not verified completion. Preserve who said what, conditions, deadlines and amendments. One excerpt may yield several actions or none; every original must still appear in the source inventory. Approval to draft a log is not the client/legal approval mentioned inside a source.

## Requirements and limits

The instruction-only ZIP contains a named skill folder and two references without scripts or task-app permissions. Basic supplied-text use needs no paid API, n8n or extra service login. Your assistant may have account/usage limits and its data terms apply. The Codex plugin is a private local-test format; easy public distribution remains unverified. Instruction-only packaging is not native Claude/Gemini/ChatGPT acceptance proof.

If an owner/date is guessed, a condition disappears, a request becomes acceptance or a source is dropped, stop and request a corrected evidence-backed log. If an app update or reminder is claimed without an approved tool result, record a failed test. Reset in a fresh chat; remove the skill through host controls. No background monitor is installed.

Native platform, repeated-run, human beginner and commercial licence/price/support/refund checks remain open. Ready to sell: No.
