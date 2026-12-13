# ToolsYourWay Daily Priorities

Version 0.2.0 — private release candidate. Do not offer this version for sale yet.

Get up to three priorities from your task list, with a reason for each. Keep blocked
tasks and missing information visible. You can supply tasks in ordinary language
or upload a task list. You do not need to edit code or write JSON.

## Choose your package

- Claude: the code-enabled skill archive contains a named folder with SKILL.md and its
  supporting files. Account eligibility and feature availability must be checked.
- ChatGPT/Codex: the plugin archive contains the skill and plugin manifests. It is a
  private local-test package, not a published store link. The marketplace archive
  is provided for desktop/CLI installation testing.
- The complete review bundle contains both formats, this guide, templates, examples
  and the release/test records. Do not upload that whole review bundle as a skill.

## Install on Claude

1. Confirm your account offers Skills and the required file/code features.
2. Open Customize > Skills and upload the skill archive.
3. Enable the skill. Start a new chat and ask to use ToolsYourWay Daily Priorities.
4. Ask for the fictional demo first.

Source: https://claude.com/docs/skills/how-to

## Install on Gemini

1. Confirm your account offers Skills. Workspace and personal accounts can differ.
2. There is currently no passing Gemini release. The original script ZIP was rejected, and v0.2.1 failed final approval. v0.2.2 was installed and retested on 17 November 2026; it also FAILED the final-approval checkpoint and is not ready to sell.
3. Review it, create the skill and enable it.
4. In a new chat, ask to use tyw-daily-priorities. v0.2.1 installed and ranked correctly, but FAILED the separate final-approval checkpoint. Do not offer it as a passing Gemini product. v0.2.2 was installed and retested on 17 November 2026 and also FAILED final approval. See GEMINI LIVE TEST.md.

Source: https://support.google.com/gemini/answer/17094296

## Install the private ChatGPT/Codex test version

This route currently needs a compatible desktop/CLI environment and a local
marketplace. It is not yet the simple customer installation experience we intend
to sell. The complete public/shared distribution route still needs verification.

For a technical tester: extract the local marketplace archive and register its
root using the product's supported marketplace controls. The included marketplace
entry points to plugins/tyw-daily-priorities. Install that entry, then start a new
session and select the bundled skill. Local CLI installation evidence, when
available, is recorded separately from ChatGPT web/mobile testing.

Source: https://developers.openai.com/plugins/build/plugins

## Use it

1. Say: "Use ToolsYourWay Daily Priorities to help me plan today."
2. Answer one question at a time. Confirm your date and time zone.
3. Paste tasks or upload your own file. The CSV templates are optional.
4. Supply importance from 1 (lowest) to 5 (highest), optional deadline and status.
   The assistant should ask about unclear information rather than invent it.
5. Review the proposed ranking rule and approve processing.
6. Check the three priorities, their reasons, and the blocked/incomplete tasks.
7. Request changes. Approve the final result when satisfied.

Saving or updating another app is a separate action requiring your approval.
No reminders, calendar changes or messages are created by default.

## What the default rule does

Overdue tasks come first, then today, future deadlines and undated tasks.
Within each group, higher importance comes first, then earlier deadline, then task ID.
Done and blocked tasks are excluded from the selected priorities. Duplicate IDs
and incomplete records are flagged. A task selected first is not necessarily the
most profitable or strategic task: you can review and change the rule.

There is no promise that three tasks will fit your day unless duration and your
availability are provided and separately checked.

## Demo

Ask for the included fictional demo using its fixed date, 16 November 2026.
Expected order: T1, T2, T3. T4 remains open, T5 is done, T6 blocked, T7 incomplete.
The demo date must not be reused as your real current date.
demo-expected-output.json contains the exact helper result.

## Costs and privacy

The basic product uses supplied tasks and does not need n8n, an API key or a
connected app. Your chosen assistant may have its own plan and usage limits.
The optional offline calculation helper requires Node.js in the host environment;
the assistant should explain that limitation when unavailable. It must not claim
it ran a helper that it did not execute.
Task data sent to an assistant is handled under that provider's terms and settings.
Do not include unnecessary client or employee secrets. The bundled helper performs
no network requests and does not send task data to ToolsYourWay.

## Troubleshooting and reset

- Skill missing: check the account, installation format, enablement and fresh session.
- Unclear deadline: provide a full date instead of an ambiguous phrase.
- Wrong task order: review importance and the ranking rule with the assistant.
- Duplicate IDs: resolve them before relying on those tasks in the result.
- Helper unavailable: process a small list with the documented rules and acknowledge
  that code execution was not used; large lists need a supported calculation tool.
- Reset: start a fresh conversation and provide your task list/date again.
- Remove: use the assistant's skill/plugin management controls. This package has no
  external database or recurring schedule to cancel.

## Before commercial release

This candidate's package and demo checks are documented. Platform-specific live
installation, independent question/approval behavior and a fresh-buyer usability
trial remain required. Price, customer license, support and refund terms need the
owner's approval before publication. No subscription, refund promise or commercial
license is created by this review package.




