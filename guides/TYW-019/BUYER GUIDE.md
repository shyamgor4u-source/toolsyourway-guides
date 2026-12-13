# ToolsYourWay Contact Cleanup

TYW-019 / v0.1.0 / private review candidate

Get a cleanup preview and possible duplicate groups from contacts you supply. Originals stay visible. This does not merge contacts, delete records, verify identity or change an address book.

1. Use a host supporting the skill format. Native acceptance of this exact recipe still needs testing. Pasting SKILL.md into a fresh chat is a manual-prompt fallback, not installation.
2. Say: "Use ToolsYourWay Contact Cleanup."
3. Supply up to 20 records per reviewed batch with stable IDs, names, emails, company and optional phone/source fields. Start with fictional or redacted data if preferred.
4. Confirm the cleanup policy and ambiguous fields. Proposed formatting and comparison keys must stay separate from originals. Unknown country codes and conflicting identities must not be guessed.
5. Approve the method, then separately approve the draft preview. Inspect every original and candidate group. A shared address or similar name does not prove the same person.
6. Request corrections, then explicitly approve the final preview. Any export, import, live merge, deletion or message needs a separate exact approved action and supported tool.

The six-record fictional demo includes local-part case differences, plus-tag variants, a shared inbox, a leading-zero ID and a phone extension. The editable preview tables and conservative rules are included in references/cleanup-rules.md. No real contact or deliverability test is involved.

## Check the result

A comparison key is a separate text value used to spot possible matches; it does not change the original contact. In an email address, local-part means the text before @, and domain means the text after it. You can ask the assistant to explain any proposed change using your own example before approving it.

Original values should be traceable. Do not approve a proposal that silently folds email local-part case, strips alias punctuation, changes names/company identity, drops a phone extension, loses leading zeroes or merges different people. Complex email forms can remain flagged for review; a simple shape check is not a delivery verdict. Confirm any provider-specific policy before applying it.

## Requirements and limits

The instruction-only ZIP contains a named skill folder and two references without scripts or account permissions. Basic supplied-data use needs no paid API, n8n or extra contacts login. Your assistant may have account/usage limits and its data terms apply. The Codex plugin is a private local test format; easy public distribution remains unverified. Instruction-only packaging is not native Claude/Gemini/ChatGPT acceptance proof.

CSV exports need destination-specific text handling for formula-like values and documented changes. Displayed CSV is not a saved or imported file. If a source value is lost or identity is asserted without evidence, stop and request a corrected preview. Reset in a fresh chat; remove the skill through host controls. No background cleanup service is installed.

Native platform, repeated-run, human beginner, commercial licence/price/support/refund checks remain open. Ready to sell: No.
