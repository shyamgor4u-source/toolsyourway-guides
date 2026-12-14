# Inbound request triage — setup checklist

TYW-072 · v0.3.1 · **Verification — not released for sale**

Includes an optional executable helper; see the runtime requirements below. The skill also works from written rules without the helper.

## Step by step
1. Read [README.md](README.md) for purpose, inputs, output and the quick check.
2. Use [PRACTICE EXAMPLE.md](PRACTICE%20EXAMPLE.md) first, with fictional data.
3. Open [QUICK START PROMPT.txt](QUICK%20START%20PROMPT.txt), copy all of it into a fresh assistant chat and wait for the opening question. This is a manual practice route, not native installation.
4. The complete named source folder is [here](skill-source/tyw-inbound-request-triage/SKILL.md). Keep that folder’s files together. For a compatible native loader, package the named folder, not the entire repository. Follow the [current provider guide](../../docs/PLATFORM%20SETUP.md); no native pass is implied.
5. Optional helper: with Node.js 18 or later, from the skill folder run `node scripts/triage.cjs run --messages <messages.json> --playbook <playbook.json> --out queue.json --md queue.md`. To check the package run `node tests/static-checks.cjs`, `node tests/run-tests.cjs` and `node tests/mutation-check.cjs`. If the helper cannot run, the assistant applies references/triage-rules.md by hand and says so. Never claim code ran when it did not.
6. Ask to use the included fictional demo. Answer missing-input questions and approve the queue, then the drafts, separately.
7. Inspect the preview against the source and quick check. Ask for changes; then give final approval separately.
8. To pass an approved result to another skill, use the [manual handoff guide](../../docs/CONNECTING%20SKILLS.md). No mail account is connected by these files.

An [INPUT TEMPLATE.md](INPUT%20TEMPLATE.md) is included for this product.

## Current limits
Claude: Pending native test

ChatGPT / Codex: Pending; helper needs Node.js 18 or later

Gemini: Pending native test

Scope: Proposals only; no sending, assigning, live mailbox changes or attachment reading.

Remaining checks: Native/beginner/repeated/correction/file trials; real redacted batch trial; commercial review
