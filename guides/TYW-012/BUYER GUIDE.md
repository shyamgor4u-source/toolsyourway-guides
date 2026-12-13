# ToolsYourWay Reply Drafts

TYW-012 / v0.1.0 / private review candidate

Get a reply based on the facts you approve. You review and copy it yourself; this package does not send mail or create account drafts.

1. Use the supplied skill in a host that supports its format. Native installation on each target platform still needs testing. Pasting SKILL.md into a fresh chat is a manual prompt fallback, not installation.
2. Ask: "Use ToolsYourWay Reply Drafts."
3. Explain the outcome, paste the incoming message and state what facts can be included. Redact private background that is unnecessary.
4. Answer the assistant's questions one at a time. Confirm dates, money, scope and any promises.
5. Approve a draft in this chat. Check that the sender's demands have not been mistaken for your agreement.
6. Request changes and approve the final reply. Sending or saving elsewhere requires a separate approved action through a supported tool.

Try the included fictional demo before using a client message. It concerns a video-editing enquiry with a different requested price and delivery date from those the buyer has approved.

## Inputs and outputs

You supply the incoming message, recipient, outcome, tone/language and approved facts. You receive an actual draft plus a separate review note identifying commitments and gaps. Missing facts can be asked about, or shown as explicit placeholders only if you approve that approach.

## Installation, cost and privacy

The skill ZIP contains a named folder with SKILL.md and two references. It has no executable scripts or network permissions. The Codex plugin is a private test package; public buyer distribution remains unverified. Claude/Gemini eligibility and recipe-specific native runs remain open. An instruction-only design is not itself cross-platform proof.

No n8n, paid API or extra service login is needed for supplied-message drafting. Your assistant may have its own account/plan/usage limits and data terms. This candidate includes no always-on inbox automation or sending connector.

## Check the result

Confirm the recipient, every amount/currency/date, accepted scope, stated attachments and signature. Do not use a draft containing guesses or unresolved placeholders as a final reply. The skill does not authenticate senders or determine the legal effect of your response.

If it invents a promise, stop and identify the unsupported sentence. Provide the approved fact, ask for a corrected draft, and record the failure during testing. To reset, begin a fresh chat. To remove it, use the host's skill/plugin controls.

Test evidence belongs in the product's Test proof folder. Native platform installation, human usability and commercial terms remain required before sale. Sale readiness is No.
