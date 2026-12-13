# ToolsYourWay Inbox Triage

TYW-011 / v0.1.0 / private review candidate

Use a small inbox snapshot to get suggested categories, timing and evidence for your review. This is a guided assistant skill, not an installed email bot. It does not change your inbox or send messages.

## Start in plain language

1. Use a compatible assistant that supports the supplied skill format, or paste the included SKILL.md instructions into a fresh chat for a clearly labelled manual prompt session. A chat upload alone is not proof of installation.
2. Ask: "Use ToolsYourWay Inbox Triage."
3. Answer the opening question. Give your local date/timezone and up to 20 fictional or redacted message snippets first.
4. Confirm IDs, ambiguous dates and your preferred policy. You do not need code, JSON, an API key or n8n for this supplied-data version.
5. Approve the proposed policy, then approve analysing this batch. Declining either step must pause the workflow.
6. Check every row and its source evidence. Ask for corrections and approve the final queue.

For a harmless first try, ask for the included six-message fictional demo. It uses a fixed example date, not today's date.

## What to paste

For each message, include a unique ID, sender, subject, snippet and received time if known. Say whether a deadline belongs to the current message. You may omit private addresses. The assistant must ask about gaps that affect the result, rather than inventing the rest of a cut-off email.

## Installation and compatibility

The instruction-only skill ZIP contains the named tyw-inbox-triage folder and two references. It contains no scripts or account permissions. Claude and Gemini skill-upload interfaces and eligibility require a recipe-specific live test. The Codex plugin is a private local test package; an easy public buyer installation route has not been verified. The manual-prompt fallback is not native installation and should be labelled accordingly.

The separate live test of TYW-001 showed that Gemini Chat rejected a script-containing skill after installation. This package avoids executable files, but that does not certify this different recipe. Do not claim all three assistants have passed before their actual tests.

## Costs, privacy and limits

The core instructions need no paid API or third-party modules. The chosen assistant may have account, plan and usage restrictions. Its data terms apply to pasted messages. No always-on service, mailbox integration, n8n workflow or free hosting is included in this candidate.

The result reflects only the supplied text. It cannot authenticate a sender, verify a payment request, inspect attachments, know missing context or decide the commercial importance of a message. Treat suspected malicious content as a reason to review, not a security certification.

## If something goes wrong

- Missing skill: check the account's supported format and enablement, then try a fresh chat. Do not keep uploading private inbox exports.
- Invented deadline or skipped message: stop, identify the record ID and ask for a source-backed correction. Keep unresolved records visible.
- The assistant acts before approval: stop the test and record the failure. Do not connect a live mailbox to work around it.
- Reset: start a new chat with the confirmed input. Remove the skill through the host controls when finished; no background schedule is created here.

## Release checks

Test reports record actual checks and limitations separately. Cross-platform native installation, automatic discovery, independent human usability and commercial licensing/support/refund terms remain open. This candidate is not marked ready to sell.
