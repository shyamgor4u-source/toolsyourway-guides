# ToolsYourWay Time Blocking

Version 0.1.1 - private review candidate.

## What you receive

Explain the draft blocks, unused time and tasks that do not fit. Ask about gaps and breaks before using the windows. Never claim the greedy schedule is globally optimal, that travel is included, or that calendar events were created. Present the resulting agenda sorted by start time; the helper retains priority-processing order.

The skill package includes instructions, a task-specific offline helper, the input contract and a fictional demo. The review package also includes test proof and separate install archives.

## Start a task

1. Install the supported package for your assistant on an eligible account.
2. Start a new conversation and ask: "Use ToolsYourWay Time Blocking."
3. Answer one question at a time. Paste your information or upload a table.
4. Confirm ambiguous fields and review the proposed method.
5. Approve the calculation step, inspect the result and request changes.
6. Approve the final result. Saving or acting in another app is a separate step.

You do not need to write code or JSON. The assistant must explain any unsupported tool or runtime instead of pretending to execute it.

## Input checklist

date, time_zone label; available windows with start/end HH:MM; tasks with id, title, duration_minutes, priority (1-5), status (open/blocked/done).

## Method and expected behavior

Use only the supplied free windows. Sort open tasks by priority descending then ID. Place each whole task in the earliest remaining window that fits; do not split it or move it to another day. Reject overlapping source windows.

## Demo

Ask to use the included fictional demo. See the key-field expected contract and actual result in Test proof/Evidence. Dates in the demo are fixed examples.

## Installation routes

Claude: use the skill ZIP in Customize > Skills when the account supports it. Preserve the named skill folder.
Gemini Chat: this script-containing ZIP is NOT a supported Gemini Chat package. A live test on TYW-001 accepted installation but rejected execution because scripts are unsupported. A separate instruction-only adapter and its own live test are required before a Gemini compatibility claim for this recipe.
ChatGPT/Codex: the plugin ZIP is a private authoring/test package. Public/simple buyer distribution is not yet verified; a local marketplace route is for technical testing. Do not describe a chat file upload as an installed plugin.

## Requirements, costs and privacy

Basic use needs the chosen assistant and supplied data. No n8n, API key or connected account is required for this local design. The host may have plan/usage restrictions. The optional helper requires Node.js and no third-party modules. It reads its supplied input file, prints results and performs no network operation. Assistant chat data remains subject to that provider’s terms/settings.

## Scope

One local planning day; HH:MM windows do not perform time-zone/DST conversion. The buyer must supply genuinely free windows. No calendar access or bookings.

## Troubleshooting

- Missing input: answer the clarification; do not approve guessed facts.
- Invalid result: inspect errors and input units/dates before retrying.
- Missing skill: check the account, installed format, enablement and fresh session.
- Helper unavailable: the assistant must disclose that. A small manual example can be reviewed; a large calculation needs a supported runtime.
- Reset: start a new chat and provide the confirmed input again.
- Remove: use the host’s skill/plugin controls. No background service or schedule is installed by this package.

## Proof and release status

Local test evidence and independent technical regression results are included. Codex CLI installation, nine cached file matches and the installed helper demo passed. Native assistant activation, live assistant writing/approval behavior and a human buyer trial remain unverified. No price, customer license, support or refund promise is created by this candidate.

Installation references: https://claude.com/docs/skills/how-to ; https://support.google.com/gemini/answer/17094296 ; https://developers.openai.com/plugins/build/plugins

