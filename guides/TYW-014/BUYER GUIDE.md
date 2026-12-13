# ToolsYourWay Attachment Register

TYW-014 / v0.1.0 / private review candidate

Build a tracking table from attachment metadata you supply. This does not retrieve attachments or prove a file was saved. No mailbox, Drive or folder connection is installed.

1. Use the skill in a host supporting its format. Native installation for this recipe still needs separate testing. Pasting SKILL.md into a fresh chat is a manual-prompt fallback, not an installed automation.
2. Ask: "Use ToolsYourWay Attachment Register."
3. Paste up to 20 attachment records: unique ID, filename, sender, received date/time and folder or source reference where known. Use one record per attachment. Redact private addresses if unnecessary.
4. Confirm proposed IDs, ambiguous dates and how to retain missing information. Approve the method, then separately approve creation of the draft.
5. Review all rows and the original-record count. Matching names do not establish duplicate files. No changes to files should occur.
6. Request corrections, then explicitly approve the final register. Saving to a sheet, exporting CSV or opening attachments needs a separate approved step through a supported tool.

For a first try, ask for the six-record fictional demo. It includes same-name files from different projects, repeated metadata, missing fields, an unusual extension and a formula-like filename. No physical files or folders are included.

## What you receive

A readable metadata register, unresolved-originals list, duplicate-candidate notes and count reconciliation. The assistant must not invent a received date, storage location, file contents, MIME type or successful download. "Complete metadata" means required supplied fields are present; it does not mean the attachment was verified.

## Requirements and compatibility

The skill ZIP contains three Markdown files in the named tyw-attachment-register folder, without executable scripts. The Codex plugin is a private test format; an easy public customer installation route remains unverified. Claude/Gemini/ChatGPT native acceptance is recipe-specific and must be tested. Instruction-only packaging alone is not compatibility proof.

Basic supplied-data use needs no paid API, n8n or extra service login. Your assistant may have account, plan and usage restrictions and its data terms apply. This candidate includes no always-on inbox service or n8n integration.

## Troubleshooting and export

If a record disappears, compare all input IDs with register rows plus unresolved originals. If metadata is invented, stop and request a correction using the source record. If dates are ambiguous, confirm the intended interpretation. If the assistant opens a file without the separate permission, record that as a failed test rather than granting more access.

CSV exports require care because some spreadsheet apps interpret formula-like cells. Ask for an explanation of any text-safe transformation and preserve the original values. Do not assume displayed CSV text is a saved file. To reset, start a fresh chat; remove the skill through host controls. No background schedule is created.

Sale readiness is No until recorded checks, native platform trials, human beginner usability and commercial license/support/refund terms are complete.
