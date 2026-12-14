# Inbound request triage

[Step-by-step setup](SETUP%20CHECKLIST.md) · [Fictional practice input](PRACTICE%20EXAMPLE.md) · [Start here](../../docs/START%20HERE.md) · [Manual connection guide](../../docs/CONNECTING%20SKILLS.md)

**TYW-072 · v0.3.1 · Verification · Not released for sale**

## Purpose in one sentence
Sorts a batch of incoming messages into a prioritised, owner-assigned, due-dated queue with safe draft acknowledgements for a person to approve.

## What you provide
Incoming messages (pasted text, a file, or a read-only inbox you allow) and a short business playbook: kinds of message, who handles each, how fast, and working hours.

## What you receive
A sorted queue with priority, category, owner, due time, flags and reply plan, plus draft acknowledgements for low-risk messages. Nothing is sent, assigned or deleted.

## Check the result immediately
Check that the most serious message (for example a legal threat) is at the top and marked for a person, that duplicates are grouped under the first copy, that card numbers are masked, and that nothing is described as sent.

This is a first inspection, not proof of factual accuracy, repeatability or business results. Escalate checks requiring domain or language expertise to an appropriate human reviewer.

## Setup
1. Open [QUICK START PROMPT.txt](QUICK%20START%20PROMPT.txt), copy the whole text and paste it into a fresh assistant chat.
2. This starts a manual text session, not a native skill/plugin installation. Read the [original buyer guide](BUYER%20GUIDE.md) for the product-specific route.
3. Native platform compatibility and account limits still need verification.

## First walkthrough
1. Ask: “Use Inbound request triage. Help me practise with the included fictional demo.”
2. Supply a small fictional example; leave unknown facts unknown.
3. Review the assistant’s interpretation and rules. Give each requested permission separately.
4. Compare the preview against your original information using the quick check above.
5. Ask for corrections and give final approval separately. Stop and retain the conversation if facts are invented or approval steps are skipped.

## Current limits
Scope: Supplied or read-only messages, at most 200 per batch; keyword-based first pass plus assistant judgement; proposals only. No sending, assigning, live mailbox changes, attachment reading or background monitoring. Keyword rules are literal and cautious: they can over-escalate and cannot read every language, so a person confirms.

Claude: Pending native test

ChatGPT / Codex: Pending; helper script needs Node.js 18 or later

Gemini: Pending native test

Remaining checks: Native/human beginner/repeated/correction/file trials; real redacted batch trial; live mailbox integrations not implemented; commercial review

Source: new guide prepared 14 December 2026 from the tested draft in the skills library. Nothing in this guide sends messages, grants access, updates records or changes the product’s release status.
