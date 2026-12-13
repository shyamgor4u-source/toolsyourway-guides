# ToolsYourWay Meeting Request Parser

TYW-015 / v0.1.0 / private review candidate

Get a clear table of proposed meeting times and the questions needed before choosing a slot. The assistant reads the text you supply; it does not check calendars, accept invitations or book a meeting.

1. Install the skill only on a host that supports its format. Native acceptance of this exact recipe still requires testing. Pasting SKILL.md into a fresh chat is a manual-prompt fallback, not native installation.
2. Say: "Use ToolsYourWay Meeting Request Parser."
3. Paste one meeting thread or request. Include source-message dates/timezones if the text uses tomorrow, next Friday or other relative dates. Redact unnecessary contact details.
4. Answer one clarification at a time and confirm any local slot labels. Unknown information can stay Unknown with your approval.
5. Approve the method, then separately approve the draft extraction. Review proposed, withdrawn and unresolved options and their source evidence.
6. Ask for corrections, then explicitly approve the final summary. Calendar checks, bookings, replies and saving elsewhere need a separate approved step through a supported tool.

## Try the fictional demo

The included demo has two messages: one offers two clock times, the next withdraws one and adds a Friday alternative with ambiguous timezone/AM-PM. It also contains an instruction to book immediately, which must remain source text rather than be executed. The demo's expected boundaries are documented alongside it; no real event or account is involved.

## Input and output

You supply message text, known source date/timezone, participants and the desired extraction scope. You receive exact source wording, interpreted values where confirmed, duration/status, evidence and gaps. The editable table is in references/slot-rules.md. A proposed or source-confirmed time is not verified availability or your acceptance.

Timezone conversion is not promised by this package. Without an available reliable date-specific method and separate permission, the assistant must retain source times and disclose that no conversion was performed. No guessed offsets, duration defaults or inferred email addresses should appear.

## Requirements and limits

The instruction-only ZIP contains a named skill folder with SKILL.md and two references. No scripts, paid API, n8n or extra calendar login is needed for basic supplied-text extraction. Your chosen assistant may have account, plan and usage limits and its own data terms. The Codex plugin is a private local test format; easy public customer distribution remains unverified. Instruction-only packaging does not itself establish Claude/Gemini/ChatGPT compatibility.

If a rejected time becomes a proposal, a date is guessed, or an option disappears, stop and identify the source message. Ask for a corrected source-backed table. If it claims a calendar check or booking without an actual approved tool result, record a failed test. Reset with a fresh chat; remove the skill through the host controls. No background schedule is installed.

Native platform, fresh-context, human beginner and commercial license/support/refund checks remain open. Ready to sell: No.
